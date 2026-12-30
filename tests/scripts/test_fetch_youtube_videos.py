import json
import unittest
from datetime import datetime, timezone

from scripts.fetch_youtube_videos import (
    annotate_trending_article_dates,
    build_videos_payload,
    fetch_playlist_videos_resilient,
    parse_api_playlist_items,
    parse_playlist_feed,
    parse_playlist_html,
)

SAMPLE_FEED_XML = """<?xml version="1.0" encoding="UTF-8"?>
<feed xmlns:yt="http://www.youtube.com/xml/schemas/2015" xmlns:media="http://search.yahoo.com/mrss/" xmlns="http://www.w3.org/2005/Atom">
  <entry>
    <yt:videoId>olderVideo01</yt:videoId>
    <title>Older Video</title>
    <published>2026-12-12T10:03:04+00:00</published>
    <media:group>
      <media:thumbnail url="https://i3.ytimg.com/vi/olderVideo01/hqdefault.jpg" width="480" height="360"/>
    </media:group>
  </entry>
  <entry>
    <yt:videoId>newerVideo02</yt:videoId>
    <title>Newer Video</title>
    <published>2026-12-13T16:00:00+00:00</published>
    <media:group>
      <media:thumbnail url="https://i3.ytimg.com/vi/newerVideo02/hqdefault.jpg" width="480" height="360"/>
    </media:group>
  </entry>
</feed>
"""

SAMPLE_API_PAYLOAD = {
    "items": [
        {
            "snippet": {
                "title": "Deleted video",
                "publishedAt": "2026-12-14T00:00:00Z",
                "resourceId": {"videoId": "deletedVid00"},
            },
            "contentDetails": {
                "videoId": "deletedVid00",
                "videoPublishedAt": "2026-12-14T00:00:00Z",
            },
        },
        {
            "snippet": {
                "title": "Older API Video",
                "publishedAt": "2026-12-12T10:00:00Z",
                "resourceId": {"videoId": "olderApi0001"},
                "thumbnails": {
                    "high": {"url": "https://i.ytimg.com/vi/olderApi0001/hqdefault.jpg"},
                },
            },
            "contentDetails": {
                "videoId": "olderApi0001",
                "videoPublishedAt": "2026-12-12T10:03:04Z",
            },
        },
        {
            "snippet": {
                "title": "Newer API Video",
                "publishedAt": "2026-12-13T15:00:00Z",
                "resourceId": {"videoId": "newerApi0002"},
                "thumbnails": {
                    "high": {"url": "https://i.ytimg.com/vi/newerApi0002/hqdefault.jpg"},
                },
            },
            "contentDetails": {
                "videoId": "newerApi0002",
                "videoPublishedAt": "2026-12-13T16:00:00Z",
            },
        },
    ]
}

SAMPLE_PLAYLIST_HTML = (
    "<html><head></head><body><script>var ytInitialData = "
    + json.dumps(
        {
            "contents": {
                "playlistVideoListRenderer": {
                    "contents": [
                        {
                            "playlistVideoRenderer": {
                                "videoId": "newestHtml01",
                                "title": {"runs": [{"text": "Newest HTML Video"}]},
                            }
                        },
                        {
                            "playlistVideoRenderer": {
                                "videoId": "cachedHtml02",
                                "title": {"simpleText": "Cached HTML Video"},
                            }
                        },
                    ]
                }
            }
        }
    )
    + ";</script></body></html>"
)


class TestFetchYoutubeVideos(unittest.TestCase):
    def test_parse_playlist_feed_sorts_newest_first_and_formats_jst_date(self) -> None:
        items = parse_playlist_feed(SAMPLE_FEED_XML)
        self.assertEqual(len(items), 2)
        self.assertEqual(items[0]["id"], "newerVideo02")
        self.assertEqual(items[0]["url"], "https://youtu.be/newerVideo02")
        # 2026-12-13T16:00:00+00:00 is 2026-12-14 01:00:00 JST
        self.assertEqual(items[0]["published_date"], "2026.12.14")
        self.assertEqual(items[1]["id"], "olderVideo01")
        self.assertEqual(items[1]["published_date"], "2026.12.12")

    def test_build_videos_payload_uses_both_playlists(self) -> None:
        payload = build_videos_payload(
            playlist_ids={
                "landscape": "PL_MAIN",
                "shorts": "PL_SHORTS",
                "trending": "PL_TRENDING",
            },
            fetcher=lambda _pid: SAMPLE_FEED_XML,
        )
        self.assertEqual(payload["landscape_playlist_url"], "https://www.youtube.com/playlist?list=PL_MAIN")
        self.assertEqual(payload["shorts_playlist_url"], "https://www.youtube.com/playlist?list=PL_SHORTS")
        self.assertEqual(
            payload["trending_playlist_url"],
            "https://www.youtube.com/playlist?list=PL_TRENDING",
        )
        self.assertEqual(len(payload["landscape"]), 2)
        self.assertEqual(len(payload["shorts"]), 2)
        self.assertEqual(len(payload["trending"]), 2)

    def test_build_videos_payload_trending_failure_keeps_existing(self) -> None:
        existing = [{"id": "trendVideo01", "title": "【12/30】今日のAI開発トレンド"}]

        def fetcher(pid: str) -> str:
            if pid == "PL_TRENDING":
                raise OSError("HTTP Error 503: Service Unavailable")
            return SAMPLE_FEED_XML

        payload = build_videos_payload(
            playlist_ids={
                "landscape": "PL_MAIN",
                "shorts": "PL_SHORTS",
                "trending": "PL_TRENDING",
            },
            fetcher=fetcher,
            existing_trending=existing,
        )
        self.assertEqual(len(payload["landscape"]), 2)
        self.assertEqual(payload["trending"], existing)
        self.assertEqual(payload["sources"]["trending"], "fallback")

    def test_annotate_trending_article_dates(self) -> None:
        items = annotate_trending_article_dates(
            [
                {
                    "id": "trendVideo01",
                    "title": "【12/30】今日のAI開発トレンド｜緊急セキュリティ3件ほか",
                    "published": "2026-12-30T05:30:00+00:00",
                },
                {
                    "id": "trendVideo02",
                    "title": "【12/31】今日のAI開発トレンド",
                    # Published Jan 1 JST: belongs to the previous year.
                    "published": "2026-12-31T16:30:00+00:00",
                },
                {
                    "id": "trendVideo03",
                    "title": "日付なしタイトル",
                    "published": "2026-12-30T05:30:00+00:00",
                },
            ]
        )
        self.assertEqual(items[0]["article_date"], "2026-12-30")
        self.assertEqual(items[1]["article_date"], "2026-12-31")
        self.assertNotIn("article_date", items[2])

    def test_parse_api_playlist_items_filters_deleted_and_sorts_newest_first(self) -> None:
        items = parse_api_playlist_items(SAMPLE_API_PAYLOAD)
        self.assertEqual(len(items), 2)
        self.assertEqual(items[0]["id"], "newerApi0002")
        self.assertEqual(items[0]["published_date"], "2026.12.14")
        self.assertEqual(items[1]["id"], "olderApi0001")
        self.assertEqual(items[1]["published_date"], "2026.12.12")

    def test_parse_playlist_html_preserves_order_and_resolves_dates(self) -> None:
        existing = {
            "cachedHtml02": {
                "id": "cachedHtml02",
                "published": "2026-12-12T10:03:04+00:00",
                "published_date": "2026.12.12",
            }
        }
        items = parse_playlist_html(
            SAMPLE_PLAYLIST_HTML,
            existing_by_id=existing,
            watch_date_fetcher=lambda vid: (
                datetime(2026, 12, 14, 16, 0, 0, tzinfo=timezone.utc)
                if vid == "newestHtml01"
                else None
            ),
        )
        self.assertEqual([it["id"] for it in items], ["newestHtml01", "cachedHtml02"])
        self.assertEqual(items[0]["published_date"], "2026.12.15")
        self.assertEqual(items[1]["published_date"], "2026.12.12")

    def test_resilient_fetcher_falls_back_from_rss_to_html(self) -> None:
        def failing_rss(_pid: str) -> str:
            raise OSError("HTTP Error 503: Service Unavailable")

        items, source = fetch_playlist_videos_resilient(
            "PL_TEST",
            api_key="",
            rss_fetcher=failing_rss,
            html_fetcher=lambda _pid: SAMPLE_PLAYLIST_HTML,
            watch_date_fetcher=lambda _vid: datetime(2026, 12, 15, 0, 0, 0, tzinfo=timezone.utc),
        )
        self.assertEqual(source, "html")
        self.assertEqual(len(items), 2)
        self.assertEqual(items[0]["id"], "newestHtml01")

    def test_resilient_fetcher_prefers_api_when_key_present(self) -> None:
        items, source = fetch_playlist_videos_resilient(
            "PL_TEST",
            api_key="test-key",
            api_fetcher=lambda _pid, _key: SAMPLE_API_PAYLOAD,
            rss_fetcher=lambda _pid: (_ for _ in ()).throw(AssertionError("RSS should not run")),
            html_fetcher=lambda _pid: (_ for _ in ()).throw(AssertionError("HTML should not run")),
        )
        self.assertEqual(source, "api")
        self.assertEqual(items[0]["id"], "newerApi0002")


if __name__ == "__main__":
    unittest.main()
