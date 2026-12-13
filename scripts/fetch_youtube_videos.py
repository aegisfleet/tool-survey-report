#!/usr/bin/env python3
"""Fetch public YouTube playlist RSS feeds and write _data/youtube_videos.json."""

from __future__ import annotations

import json
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

PLAYLIST_IDS: dict[str, str] = {
    "landscape": "PLXVgReDnqtlg",
    "shorts": "PLN_9hnY8ZxHs",
}

RSS_URL_TEMPLATE = "https://www.youtube.com/feeds/videos.xml?playlist_id={playlist_id}"
PLAYLIST_URL_TEMPLATE = "https://www.youtube.com/playlist?list={playlist_id}"
MAX_ITEMS_PER_LIST = 12
JST = timezone(timedelta(hours=9))
USER_AGENT = "Mozilla/5.0 (compatible; tool-survey-report-bot/1.0; +https://github.com/aegisfleet/tool-survey-report)"

VALID_VIDEO_ID_RE = re.compile(r"^[A-Za-z0-9_-]{6,20}$")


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
    dt = datetime.fromisoformat(normalized)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt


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
    dt_jst = dt.astimezone(JST)

    return (
        dt,
        {
            "id": video_id,
            "title": title,
            "url": f"https://youtu.be/{video_id}",
            "published": dt.astimezone(timezone.utc).isoformat(),
            "published_date": dt_jst.strftime("%Y.%m.%d"),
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


def fetch_feed_xml(playlist_id: str, timeout_sec: float = 15.0) -> str:
    url = RSS_URL_TEMPLATE.format(playlist_id=playlist_id)
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout_sec) as resp:
        return resp.read().decode("utf-8")


def build_videos_payload(
    playlist_ids: dict[str, str] | None = None,
    fetcher: Any = fetch_feed_xml,
) -> dict[str, Any]:
    ids = playlist_ids or PLAYLIST_IDS
    landscape_xml = fetcher(ids["landscape"])
    shorts_xml = fetcher(ids["shorts"])

    return {
        "updated_at": datetime.now(JST).isoformat(),
        "landscape_playlist_url": PLAYLIST_URL_TEMPLATE.format(playlist_id=ids["landscape"]),
        "shorts_playlist_url": PLAYLIST_URL_TEMPLATE.format(playlist_id=ids["shorts"]),
        "landscape": parse_playlist_feed(landscape_xml),
        "shorts": parse_playlist_feed(shorts_xml),
    }


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent
    output_path = repo_root / "_data" / "youtube_videos.json"

    try:
        payload = build_videos_payload()
    except (ET.ParseError, OSError, ValueError) as exc:
        if output_path.exists():
            print(
                f"Warning: Failed to refresh YouTube RSS ({exc}); keeping existing {output_path}.",
                file=sys.stderr,
            )
            return 0
        print(f"Error: Failed to fetch YouTube RSS and no fallback exists: {exc}", file=sys.stderr)
        return 1

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(
        f"Updated {output_path} (landscape={len(payload['landscape'])}, shorts={len(payload['shorts'])})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
