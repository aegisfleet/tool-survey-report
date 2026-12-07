#!/usr/bin/env python3
"""Unit and git-history regression tests for scripts/submit_indexnow.py."""

from __future__ import annotations

import os
import subprocess
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest import mock

from scripts import submit_indexnow

DUMMY_TEST_KEY = "00000000111111112222222233333333"


def _git(repo: Path, *args: str, commit_time: datetime | None = None) -> None:
    env = os.environ.copy()
    env.setdefault("GIT_AUTHOR_NAME", "Test User")
    env.setdefault("GIT_AUTHOR_EMAIL", "test@example.com")
    env.setdefault("GIT_COMMITTER_NAME", "Test User")
    env.setdefault("GIT_COMMITTER_EMAIL", "test@example.com")
    if commit_time is not None:
        iso = commit_time.strftime("%Y-%m-%dT%H:%M:%S+00:00")
        env["GIT_AUTHOR_DATE"] = iso
        env["GIT_COMMITTER_DATE"] = iso
    subprocess.run(["git", *args], cwd=str(repo), env=env, check=True, capture_output=True, text=True)


def _write_report(repo: Path, slug: str) -> None:
    target = repo / "_reports" / f"{slug}.md"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(f"---\ntitle: {slug}\n---\n", encoding="utf-8")


def _write_trending(repo: Path, date_str: str) -> None:
    target = repo / "_trending" / f"{date_str}.md"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(f"---\ndate: {date_str}\n---\n", encoding="utf-8")


class SubmitIndexNowTests(unittest.TestCase):
    def test_parse_changed_paths_handles_add_modify_delete_rename(self) -> None:
        raw = "\n".join(
            [
                "A\t_reports/opencli.md",
                "M\t_reports/Meltype.md",
                "D\t_reports/legacy-tool.md",
                "R100\t_reports/old-name.md\t_reports/new-name.md",
                "A\t_trending/2026-12-07.md",
                "",
            ]
        )
        paths = submit_indexnow.parse_changed_paths(raw)
        self.assertEqual(
            paths,
            [
                "_reports/opencli.md",
                "_reports/Meltype.md",
                "_reports/legacy-tool.md",
                "_reports/old-name.md",
                "_reports/new-name.md",
                "_trending/2026-12-07.md",
            ],
        )

    def test_paths_to_urls_lowercases_encodes_and_adds_index_urls(self) -> None:
        paths = [
            "_reports/Meltype.md",
            "_reports/meltype.md",
            "_reports/スマホ保険-mysurance.md",
            "_trending/2026-12-07.md",
            "assets/css/style.css",
        ]
        urls = submit_indexnow.paths_to_urls(paths)
        self.assertEqual(
            urls,
            [
                "https://aegisfleet.github.io/tool-survey-report/",
                "https://aegisfleet.github.io/tool-survey-report/reports/%E3%82%B9%E3%83%9E%E3%83%9B%E4%BF%9D%E9%99%BA-mysurance/",
                "https://aegisfleet.github.io/tool-survey-report/reports/meltype/",
                "https://aegisfleet.github.io/tool-survey-report/trending/",
                "https://aegisfleet.github.io/tool-survey-report/trending/2026-12-07/",
            ],
        )

    def test_paths_to_urls_returns_empty_for_unrelated_files(self) -> None:
        self.assertEqual(submit_indexnow.paths_to_urls(["README.md", "scripts/check_links.py"]), [])

    def test_load_key_validates_filename_and_content(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            key_path = Path(tmpdir) / f"{DUMMY_TEST_KEY}.txt"
            key_path.write_text(DUMMY_TEST_KEY, encoding="utf-8")
            self.assertEqual(submit_indexnow.load_key(key_path), DUMMY_TEST_KEY)

            mismatch_path = Path(tmpdir) / "wrongname.txt"
            mismatch_path.write_text(DUMMY_TEST_KEY, encoding="utf-8")
            with self.assertRaises(ValueError):
                submit_indexnow.load_key(mismatch_path)

    def test_main_handles_429_gracefully(self) -> None:
        with (
            mock.patch.object(submit_indexnow, "load_key", return_value=DUMMY_TEST_KEY),
            mock.patch.object(
                submit_indexnow,
                "collect_changed_paths",
                return_value=["_reports/opencli.md"],
            ),
            mock.patch.object(
                submit_indexnow,
                "submit_batch",
                return_value=(429, "Too Many Requests", "600"),
            ),
        ):
            rc = submit_indexnow.main(["--hours", "13"])
            self.assertEqual(rc, 0)

    def test_collect_changed_paths_includes_delayed_merge_and_direct_commit(self) -> None:
        now = datetime.now(timezone.utc)
        with tempfile.TemporaryDirectory() as tmpdir:
            repo = Path(tmpdir) / "repo"
            repo.mkdir()
            _git(repo, "init", "-b", "main")

            _write_report(repo, "base-tool")
            _git(repo, "add", ".")
            _git(repo, "commit", "-m", "base report", commit_time=now - timedelta(hours=30))

            _git(repo, "checkout", "-b", "feature/delayed-pr")
            _write_report(repo, "delayed-tool")
            _git(repo, "add", ".")
            _git(repo, "commit", "-m", "delayed branch report", commit_time=now - timedelta(hours=20))

            _git(repo, "checkout", "main")
            _write_trending(repo, "2026-12-07")
            _git(repo, "add", ".")
            _git(repo, "commit", "-m", "direct trending", commit_time=now - timedelta(hours=2))

            _git(
                repo,
                "merge",
                "--no-ff",
                "feature/delayed-pr",
                "-m",
                "merge delayed PR",
                commit_time=now - timedelta(hours=1),
            )

            changed = submit_indexnow.collect_changed_paths(13, repo_dir=repo)
            urls = submit_indexnow.paths_to_urls(changed)
            self.assertEqual(
                urls,
                [
                    "https://aegisfleet.github.io/tool-survey-report/",
                    "https://aegisfleet.github.io/tool-survey-report/reports/delayed-tool/",
                    "https://aegisfleet.github.io/tool-survey-report/trending/",
                    "https://aegisfleet.github.io/tool-survey-report/trending/2026-12-07/",
                ],
            )

    def test_collect_changed_paths_raises_on_insufficient_shallow_clone(self) -> None:
        now = datetime.now(timezone.utc)
        with tempfile.TemporaryDirectory() as tmpdir:
            origin = Path(tmpdir) / "origin"
            shallow = Path(tmpdir) / "shallow"
            origin.mkdir()
            _git(origin, "init", "-b", "main")

            _write_report(origin, "base-tool")
            _git(origin, "add", ".")
            _git(origin, "commit", "-m", "base", commit_time=now - timedelta(hours=30))

            _write_report(origin, "recent-tool")
            _git(origin, "add", ".")
            _git(origin, "commit", "-m", "recent", commit_time=now - timedelta(hours=2))

            subprocess.run(
                ["git", "clone", "--depth=1", f"file://{origin}", str(shallow)],
                check=True,
                capture_output=True,
                text=True,
            )

            with self.assertRaises(RuntimeError):
                submit_indexnow.collect_changed_paths(13, repo_dir=shallow)


if __name__ == "__main__":
    unittest.main()
