import unittest

from scripts.update_integrations import (
    access_from_tools,
    detect_auth,
    match_report_slug,
    merge_capabilities,
    sync_integrations,
)


class SyncIntegrationsTest(unittest.TestCase):
    def test_adds_muse_support_and_matches_report(self):
        data = sync_integrations(
            {},
            {"ahrefs": "Ahrefs", "agoda": "Agoda"},
            {"ahrefs": "ahrefs"},
            "2026-12-26",
        )
        self.assertEqual(data["platforms"]["muse"]["label"], "Muse")
        self.assertEqual(data["services"]["ahrefs"]["report_slug"], "ahrefs")
        self.assertIsNone(data["services"]["agoda"]["report_slug"])
        self.assertEqual(
            data["services"]["ahrefs"]["support"]["muse"],
            {"type": "connector", "verified_at": "2026-12-26"},
        )

    def test_preserves_other_platforms_and_manual_slug(self):
        existing = {
            "platforms": {"chatgpt": {"label": "ChatGPT"}},
            "services": {
                "ahrefs": {
                    "name": "Ahrefs",
                    "report_slug": "ahrefs-seo",
                    "support": {
                        "chatgpt": {"type": "app", "verified_at": "2026-12-20"}
                    },
                },
                "gone": {
                    "name": "Gone",
                    "report_slug": None,
                    "support": {
                        "muse": {"type": "connector", "verified_at": "2026-12-01"},
                        "chatgpt": {"type": "app", "verified_at": "2026-12-01"},
                    },
                },
                "dropped": {
                    "name": "Dropped",
                    "report_slug": None,
                    "support": {
                        "muse": {"type": "connector", "verified_at": "2026-12-01"}
                    },
                },
            },
        }
        data = sync_integrations(
            existing,
            {"ahrefs": "Ahrefs"},
            {"ahrefsseo": "ahrefs-seo"},
            "2026-12-26",
        )
        ahrefs = data["services"]["ahrefs"]
        self.assertEqual(ahrefs["report_slug"], "ahrefs-seo")
        self.assertEqual(ahrefs["support"]["chatgpt"]["type"], "app")
        self.assertEqual(ahrefs["support"]["muse"]["verified_at"], "2026-12-26")
        # Left the Muse catalog: muse support removed, other platform kept.
        self.assertNotIn("muse", data["services"]["gone"]["support"])
        self.assertIn("chatgpt", data["services"]["gone"]["support"])
        # No support left at all: entry dropped.
        self.assertNotIn("dropped", data["services"])

    def test_verified_at_kept_while_support_continues(self):
        existing = {
            "platforms": {"muse": {"label": "Muse"}},
            "services": {
                "ahrefs": {
                    "name": "Ahrefs",
                    "report_slug": "ahrefs",
                    "support": {
                        "muse": {"type": "connector", "verified_at": "2026-12-26"}
                    },
                }
            },
        }
        data = sync_integrations(
            existing, {"ahrefs": "Ahrefs"}, {"ahrefs": "ahrefs"}, "2026-12-27"
        )
        self.assertEqual(
            data["services"]["ahrefs"]["support"]["muse"]["verified_at"],
            "2026-12-26",
        )

    def test_other_platform_only_entry_kept_and_matched(self):
        existing = {
            "platforms": {
                "muse": {"label": "Muse"},
                "chatgpt": {"label": "ChatGPT"},
            },
            "services": {
                "firecrawl": {
                    "name": "Firecrawl",
                    "report_slug": None,
                    "support": {"chatgpt": {"type": "app", "verified_at": "2026-12-26"}},
                },
                "hex": {
                    "name": "Hex",
                    "report_slug": None,
                    "no_report_match": True,
                    "support": {"chatgpt": {"type": "app", "verified_at": "2026-12-26"}},
                },
            },
        }
        data = sync_integrations(
            existing, {}, {"firecrawl": "firecrawl", "hex": "hex"}, "2026-12-27"
        )
        self.assertEqual(data["services"]["firecrawl"]["report_slug"], "firecrawl")
        self.assertIsNone(data["services"]["hex"]["report_slug"])
        self.assertIn("chatgpt", data["services"]["hex"]["support"])

    def test_capability_classification(self):
        self.assertEqual(access_from_tools(["search-items", "get-item"]), "read_only")
        self.assertEqual(
            access_from_tools(["search-items", "CreateActionItem"]), "read_write"
        )
        self.assertEqual(detect_auth("Run authorize-url for OAuth"), "oauth")
        self.assertEqual(
            detect_auth("approve this device; an API key may be used"),
            "device_approval",
        )

    def test_manual_capability_corrections_survive(self):
        existing = {
            "access": "read_write",
            "summary_ja": "手書き要約",
            "access_override": "read_only",
        }
        extracted = {"access": "read_write", "summary": "auto", "tool_count": 3}
        merged = merge_capabilities(existing, extracted)
        self.assertEqual(merged["access"], "read_only")
        self.assertEqual(merged["summary_ja"], "手書き要約")

    def test_match_by_display_name(self):
        self.assertEqual(
            match_report_slug("google_slides", "Google Slides", {"googleslides": "google-slides"}),
            "google-slides",
        )
        self.assertIsNone(match_report_slug("agoda", "Agoda", {}))


if __name__ == "__main__":
    unittest.main()
