#!/usr/bin/env python3
"""Fetch public YouTube playlist videos and write _data/youtube_videos.json.

Fetch priority per playlist (server-side friendly, resilient to GitHub Actions RSS 503):
1. YouTube Data API v3 (`YOUTUBE_API_KEY` env var, when configured)
2. YouTube playlist RSS feed (`feeds/videos.xml`) with retry/backoff
3. Public playlist page HTML (`ytInitialData`) fallback (zero-secret)
"""

from __future__ import annotations

import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

PLAYLIST_IDS: dict[str, str] = {
    "landscape": "PLXVgReDnqtlg",
    "shorts": "PLN_9hnY8ZxHs",
    "trending": "PLR_TfgrjbF1M",
}

# Trending video titles carry the article date as 【M/D】 (e.g. 【12/30】今日のAI開発トレンド｜...)
TRENDING_TITLE_DATE_RE = re.compile(r"【\s*(\d{1,2})/(\d{1,2})\s*】")

API_PLAYLIST_ITEMS_URL = "https://www.googleapis.com/youtube/v3/playlistItems"
RSS_URL_TEMPLATE = "https://www.youtube.com/feeds/videos.xml?playlist_id={playlist_id}"
PLAYLIST_URL_TEMPLATE = "https://www.youtube.com/playlist?list={playlist_id}"
WATCH_URL_TEMPLATE = "https://www.youtube.com/watch?v={video_id}"
MAX_ITEMS_PER_LIST = 12
JST = timezone(timedelta(hours=9))
BROWSER_USER_AGENT = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)

VALID_VIDEO_ID_RE = re.compile(r"^[A-Za-z0-9_-]{6,20}$")
YT_INITIAL_DATA_PATTERNS = (
    re.compile(r"var\s+ytInitialData\s*=\s*(\{.*?\});\s*</script>", re.DOTALL),
    re.compile(r'window\["ytInitialData"\]\s*=\s*(\{.*?\});\s*', re.DOTALL),
)
WATCH_DATE_PATTERNS = (
    re.compile(r'"publishDate"\s*:\s*"([^"]+)"'),
    re.compile(r'"uploadDate"\s*:\s*"([^"]+)"'),
    re.compile(r'<meta\s+itemprop="datePublished"\s+content="([^"]+)"'),
)


def _local_name(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def _find_child(parent: ET.Element, name: str) -> ET.Element | None:
    for child in parent:
        if _local_name(child.tag) == name:
            return child
    return None


def parse_iso_datetime(value: str) -> datetime:
    normalized = value.strip()
    if normalized.endswith("Z"):
        normalized = normalized[:-1] + "+00:00"
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", normalized):
        normalized = f"{normalized}T00:00:00+00:00"
    dt = datetime.fromisoformat(normalized)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt


def _format_published(dt: datetime) -> tuple[str, str]:
    dt_utc = dt.astimezone(timezone.utc)
    dt_jst = dt.astimezone(JST)
    return dt_utc.isoformat(), dt_jst.strftime("%Y.%m.%d")


def _extract_thumbnail_url(entry: ET.Element, video_id: str) -> str:
    default_url = f"https://i.ytimg.com/vi/{video_id}/hqdefault.jpg"
    media_group = _find_child(entry, "group")
    if media_group is None:
        return default_url
    thumb_el = _find_child(media_group, "thumbnail")
    if thumb_el is None:
        return default_url
    candidate = (thumb_el.attrib.get("url") or "").strip()
    return candidate if candidate.startswith("https://") else default_url


def _parse_entry(entry: ET.Element) -> tuple[datetime, dict[str, str]] | None:
    video_id_el = _find_child(entry, "videoId")
    title_el = _find_child(entry, "title")
    published_el = _find_child(entry, "published")
    if video_id_el is None or title_el is None or published_el is None:
        return None

    video_id = (video_id_el.text or "").strip()
    title = (title_el.text or "").strip()
    published_raw = (published_el.text or "").strip()
    if not VALID_VIDEO_ID_RE.match(video_id) or not title or not published_raw:
        return None

    dt = parse_iso_datetime(published_raw)
    published_iso, published_date = _format_published(dt)

    return (
        dt,
        {
            "id": video_id,
            "title": title,
            "url": f"https://youtu.be/{video_id}",
            "published": published_iso,
            "published_date": published_date,
            "thumbnail": _extract_thumbnail_url(entry, video_id),
        },
    )


def parse_playlist_feed(xml_text: str, max_items: int = MAX_ITEMS_PER_LIST) -> list[dict[str, str]]:
    root = ET.fromstring(xml_text)
    items: list[tuple[datetime, dict[str, str]]] = []
    seen_ids: set[str] = set()

    for child in root:
        if _local_name(child.tag) != "entry":
            continue
        parsed = _parse_entry(child)
        if parsed is None:
            continue
        video_id = parsed[1]["id"]
        if video_id in seen_ids:
            continue
        seen_ids.add(video_id)
        items.append(parsed)

    items.sort(key=lambda pair: pair[0], reverse=True)
    return [item for _, item in items[:max_items]]


def parse_api_playlist_items(
    payload: dict[str, Any], max_items: int = MAX_ITEMS_PER_LIST
) -> list[dict[str, str]]:
    items: list[tuple[datetime, dict[str, str]]] = []
    seen_ids: set[str] = set()

    for raw in payload.get("items") or []:
        snippet = raw.get("snippet") or {}
        content = raw.get("contentDetails") or {}
        resource = snippet.get("resourceId") or {}
        video_id = (content.get("videoId") or resource.get("videoId") or "").strip()
        title = (snippet.get("title") or "").strip()
        if (
            not VALID_VIDEO_ID_RE.match(video_id)
            or not title
            or title in {"Deleted video", "Private video"}
            or video_id in seen_ids
        ):
            continue

        published_raw = (
            content.get("videoPublishedAt") or snippet.get("publishedAt") or ""
        ).strip()
        if not published_raw:
            continue
        dt = parse_iso_datetime(published_raw)
        published_iso, published_date = _format_published(dt)

        thumbs = snippet.get("thumbnails") or {}
        thumb_url = f"https://i.ytimg.com/vi/{video_id}/hqdefault.jpg"
        for key in ("high", "medium", "default"):
            candidate = ((thumbs.get(key) or {}).get("url") or "").strip()
            if candidate.startswith("https://"):
                thumb_url = candidate
                break

        seen_ids.add(video_id)
        items.append(
            (
                dt,
                {
                    "id": video_id,
                    "title": title,
                    "url": f"https://youtu.be/{video_id}",
                    "published": published_iso,
                    "published_date": published_date,
                    "thumbnail": thumb_url,
                },
            )
        )

    items.sort(key=lambda pair: pair[0], reverse=True)
    return [item for _, item in items[:max_items]]


def _extract_yt_initial_data(html_text: str) -> dict[str, Any]:
    for pattern in YT_INITIAL_DATA_PATTERNS:
        match = pattern.search(html_text)
        if match:
            return json.loads(match.group(1))
    raise ValueError("Could not locate ytInitialData JSON in playlist HTML")


def _extract_watch_published(html_text: str) -> datetime | None:
    for pattern in WATCH_DATE_PATTERNS:
        match = pattern.search(html_text)
        if match:
            try:
                return parse_iso_datetime(match.group(1))
            except ValueError:
                continue
    return None


def _http_get_text(url: str, timeout_sec: float = 15.0) -> str:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": BROWSER_USER_AGENT,
            "Accept-Language": "ja,en-US;q=0.9,en;q=0.8",
        },
    )
    with urllib.request.urlopen(req, timeout=timeout_sec) as resp:
        return resp.read().decode("utf-8", errors="replace")


def fetch_watch_published(video_id: str, timeout_sec: float = 10.0) -> datetime | None:
    try:
        html_text = _http_get_text(
            WATCH_URL_TEMPLATE.format(video_id=video_id), timeout_sec=timeout_sec
        )
    except OSError:
        return None
    return _extract_watch_published(html_text)


def parse_playlist_html(
    html_text: str,
    max_items: int = MAX_ITEMS_PER_LIST,
    existing_by_id: dict[str, dict[str, str]] | None = None,
    watch_date_fetcher: Any = None,
) -> list[dict[str, str]]:
    data = _extract_yt_initial_data(html_text)
    renderers: list[dict[str, Any]] = []

    def walk(node: Any) -> None:
        if isinstance(node, dict):
            if "playlistVideoRenderer" in node and isinstance(node["playlistVideoRenderer"], dict):
                renderers.append(node["playlistVideoRenderer"])
            for value in node.values():
                walk(value)
        elif isinstance(node, list):
            for value in node:
                walk(value)

    walk(data)

    existing = existing_by_id or {}
    items: list[dict[str, str]] = []
    seen_ids: set[str] = set()

    for renderer in renderers:
        video_id = (renderer.get("videoId") or "").strip()
        if not VALID_VIDEO_ID_RE.match(video_id) or video_id in seen_ids:
            continue

        title_obj = renderer.get("title") or {}
        if "runs" in title_obj:
            title = "".join(r.get("text", "") for r in title_obj.get("runs") or []).strip()
        else:
            title = (title_obj.get("simpleText") or "").strip()
        if not title or title in {"Deleted video", "Private video"}:
            continue

        cached = existing.get(video_id) or {}
        published_iso = (cached.get("published") or "").strip()
        published_date = (cached.get("published_date") or "").strip()

        if (not published_iso or not published_date) and watch_date_fetcher is not None:
            dt = watch_date_fetcher(video_id)
            if dt is not None:
                published_iso, published_date = _format_published(dt)

        seen_ids.add(video_id)
        items.append(
            {
                "id": video_id,
                "title": title,
                "url": f"https://youtu.be/{video_id}",
                "published": published_iso,
                "published_date": published_date,
                "thumbnail": f"https://i.ytimg.com/vi/{video_id}/hqdefault.jpg",
            }
        )
        if len(items) >= max_items:
            break

    if not items:
        raise ValueError("No playlist videos found in ytInitialData")
    return items


def fetch_api_playlist_items(
    playlist_id: str, api_key: str, timeout_sec: float = 15.0
) -> dict[str, Any]:
    params = urllib.parse.urlencode(
        {
            "part": "snippet,contentDetails",
            "playlistId": playlist_id,
            "maxResults": "50",
            "key": api_key,
        }
    )
    url = f"{API_PLAYLIST_ITEMS_URL}?{params}"
    return json.loads(_http_get_text(url, timeout_sec=timeout_sec))


def fetch_feed_xml(
    playlist_id: str,
    timeout_sec: float = 15.0,
    max_retries: int = 3,
    backoff_sec: float = 1.0,
) -> str:
    url = RSS_URL_TEMPLATE.format(playlist_id=playlist_id)
    last_err: Exception | None = None
    for attempt in range(max_retries):
        try:
            return _http_get_text(url, timeout_sec=timeout_sec)
        except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError, OSError) as exc:
            last_err = exc
            if isinstance(exc, urllib.error.HTTPError) and exc.code < 500 and exc.code != 429:
                raise
            if attempt + 1 < max_retries and backoff_sec > 0:
                time.sleep(backoff_sec * (2**attempt))
    assert last_err is not None
    raise last_err


def fetch_playlist_html(playlist_id: str, timeout_sec: float = 15.0) -> str:
    url = PLAYLIST_URL_TEMPLATE.format(playlist_id=playlist_id)
    return _http_get_text(url, timeout_sec=timeout_sec)


def load_existing_items_by_id(path: Path) -> dict[str, dict[str, str]]:
    if not path.exists():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    by_id: dict[str, dict[str, str]] = {}
    for key in ("landscape", "shorts", "trending"):
        for item in data.get(key) or []:
            vid = item.get("id")
            if isinstance(vid, str) and vid:
                by_id[vid] = item
    return by_id


def load_existing_trending_items(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return []
    items = data.get("trending")
    if not isinstance(items, list):
        return []
    return [item for item in items if isinstance(item, dict) and item.get("id")]


def annotate_trending_article_dates(items: list[dict[str, str]]) -> list[dict[str, str]]:
    """Add article_date (YYYY-MM-DD) parsed from the 【M/D】 title prefix.

    The year comes from the publish date (JST), adjusted across the year
    boundary (a 【12/31】 video published on Jan 1 belongs to the prior year).
    Items without a parseable title date or publish date are left unchanged.
    """
    annotated: list[dict[str, str]] = []
    for item in items:
        enriched = dict(item)
        match = TRENDING_TITLE_DATE_RE.search(enriched.get("title") or "")
        published_raw = (enriched.get("published") or "").strip()
        if match and published_raw:
            try:
                published_jst = parse_iso_datetime(published_raw).astimezone(JST)
            except ValueError:
                published_jst = None
            if published_jst is not None:
                month, day = int(match.group(1)), int(match.group(2))
                year = published_jst.year
                if month == 12 and published_jst.month == 1:
                    year -= 1
                elif month == 1 and published_jst.month == 12:
                    year += 1
                try:
                    article_date = datetime(year, month, day).date()
                except ValueError:
                    article_date = None
                if article_date is not None:
                    enriched["article_date"] = article_date.isoformat()
        annotated.append(enriched)
    return annotated


def fetch_playlist_videos_resilient(
    playlist_id: str,
    *,
    api_key: str = "",
    existing_by_id: dict[str, dict[str, str]] | None = None,
    api_fetcher: Any = fetch_api_playlist_items,
    rss_fetcher: Any = fetch_feed_xml,
    html_fetcher: Any = fetch_playlist_html,
    watch_date_fetcher: Any = fetch_watch_published,
    max_items: int = MAX_ITEMS_PER_LIST,
) -> tuple[list[dict[str, str]], str]:
    errors: list[str] = []

    if api_key:
        try:
            api_payload = api_fetcher(playlist_id, api_key)
            items = parse_api_playlist_items(api_payload, max_items=max_items)
            if items:
                return items, "api"
            errors.append("api: empty playlist items")
        except (OSError, ValueError) as exc:
            errors.append(f"api: {exc}")

    try:
        xml_text = rss_fetcher(playlist_id)
        items = parse_playlist_feed(xml_text, max_items=max_items)
        if items:
            return items, "rss"
        errors.append("rss: empty feed")
    except (ET.ParseError, OSError, ValueError) as exc:
        errors.append(f"rss: {exc}")

    try:
        html_text = html_fetcher(playlist_id)
        items = parse_playlist_html(
            html_text,
            max_items=max_items,
            existing_by_id=existing_by_id,
            watch_date_fetcher=watch_date_fetcher,
        )
        return items, "html"
    except (OSError, ValueError) as exc:
        errors.append(f"html: {exc}")

    raise RuntimeError(f"All YouTube fetchers failed for {playlist_id} ({'; '.join(errors)})")


def build_videos_payload(
    playlist_ids: dict[str, str] | None = None,
    fetcher: Any = None,
    *,
    api_key: str | None = None,
    existing_by_id: dict[str, dict[str, str]] | None = None,
    existing_trending: list[dict[str, str]] | None = None,
) -> dict[str, Any]:
    ids = {**PLAYLIST_IDS, **(playlist_ids or {})}
    if fetcher is not None:
        landscape_items = parse_playlist_feed(fetcher(ids["landscape"]))
        shorts_items = parse_playlist_feed(fetcher(ids["shorts"]))
        try:
            trending_items = parse_playlist_feed(fetcher(ids["trending"]))
            trending_src = "rss"
        except (ET.ParseError, OSError, ValueError):
            trending_items = list(existing_trending or [])
            trending_src = "fallback"
        sources = {"landscape": "rss", "shorts": "rss", "trending": trending_src}
    else:
        resolved_key = (
            os.environ.get("YOUTUBE_API_KEY", "").strip() if api_key is None else api_key.strip()
        )
        landscape_items, landscape_src = fetch_playlist_videos_resilient(
            ids["landscape"], api_key=resolved_key, existing_by_id=existing_by_id
        )
        shorts_items, shorts_src = fetch_playlist_videos_resilient(
            ids["shorts"], api_key=resolved_key, existing_by_id=existing_by_id
        )
        # Trending is a newer, separate series: a fetch failure there must not
        # break the existing landscape/shorts data or the site build.
        try:
            trending_items, trending_src = fetch_playlist_videos_resilient(
                ids["trending"], api_key=resolved_key, existing_by_id=existing_by_id
            )
        except (ET.ParseError, OSError, RuntimeError, ValueError) as exc:
            trending_items = list(existing_trending or [])
            trending_src = "fallback"
            print(
                f"Warning: Failed to refresh trending playlist ({exc}); "
                f"keeping {len(trending_items)} existing trending item(s).",
                file=sys.stderr,
            )
        sources = {
            "landscape": landscape_src,
            "shorts": shorts_src,
            "trending": trending_src,
        }

    return {
        "updated_at": datetime.now(JST).isoformat(),
        "sources": sources,
        "landscape_playlist_url": PLAYLIST_URL_TEMPLATE.format(playlist_id=ids["landscape"]),
        "shorts_playlist_url": PLAYLIST_URL_TEMPLATE.format(playlist_id=ids["shorts"]),
        "trending_playlist_url": PLAYLIST_URL_TEMPLATE.format(playlist_id=ids["trending"]),
        "landscape": landscape_items,
        "shorts": shorts_items,
        "trending": annotate_trending_article_dates(trending_items),
    }


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent
    output_path = repo_root / "_data" / "youtube_videos.json"
    existing_by_id = load_existing_items_by_id(output_path)
    existing_trending = load_existing_trending_items(output_path)

    try:
        payload = build_videos_payload(
            existing_by_id=existing_by_id, existing_trending=existing_trending
        )
    except (ET.ParseError, OSError, RuntimeError, ValueError) as exc:
        if output_path.exists():
            print(
                f"Warning: Failed to refresh YouTube playlists ({exc}); keeping existing {output_path}.",
                file=sys.stderr,
            )
            return 0
        print(
            f"Error: Failed to fetch YouTube playlists and no fallback exists: {exc}",
            file=sys.stderr,
        )
        return 1

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    sources = payload.get("sources") or {}
    print(
        f"Updated {output_path} "
        f"(landscape={len(payload['landscape'])} [{sources.get('landscape', '?')}], "
        f"shorts={len(payload['shorts'])} [{sources.get('shorts', '?')}], "
        f"trending={len(payload['trending'])} [{sources.get('trending', '?')}])"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
