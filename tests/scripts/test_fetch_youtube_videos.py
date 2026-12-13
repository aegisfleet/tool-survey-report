import unittest

from scripts.fetch_youtube_videos import build_videos_payload, parse_playlist_feed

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
            playlist_ids={"landscape": "PL_MAIN", "shorts": "PL_SHORTS"},
            fetcher=lambda _pid: SAMPLE_FEED_XML,
        )
        self.assertEqual(payload["landscape_playlist_url"], "https://www.youtube.com/playlist?list=PL_MAIN")
        self.assertEqual(payload["shorts_playlist_url"], "https://www.youtube.com/playlist?list=PL_SHORTS")
        self.assertEqual(len(payload["landscape"]), 2)
        self.assertEqual(len(payload["shorts"]), 2)


if __name__ == "__main__":
    unittest.main()
