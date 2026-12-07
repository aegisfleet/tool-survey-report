#!/usr/bin/env python3
"""Submit recently added, updated, or deleted report/trending URLs to IndexNow in a batch.

Collects net file changes on the mainline (--first-parent) over the specified
lookback window, maps them to canonical production URLs under
https://aegisfleet.github.io/tool-survey-report/, and submits them in chunks of
up to 10,000 URLs to https://api.indexnow.org/indexnow.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

SITE_HOST = "aegisfleet.github.io"
SITE_BASE_URL = f"https://{SITE_HOST}/tool-survey-report"
INDEXNOW_ENDPOINT = "https://api.indexnow.org/indexnow"
REPO_ROOT = Path(__file__).resolve().parent.parent
INDEXNOW_KEY_FILE = REPO_ROOT / "83e856c2ee85e144726c0d945088e301.txt"
MAX_URLS_PER_BATCH = 10_000
REPORT_RE = re.compile(r"^_reports/([^/]+)\.md$")
TRENDING_RE = re.compile(r"^_trending/(\d{4}-\d{2}-\d{2})\.md$")
TARGET_PATHS = ("_reports", "_trending")


def parse_changed_paths(git_output: str) -> list[str]:
    """Extract changed file paths from `git diff/log --name-status` output."""
    paths: list[str] = []
    for raw_line in git_output.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        parts = line.split("\t")
        if len(parts) < 2:
            continue
        status = parts[0]
        if status.startswith(("R", "C")) and len(parts) >= 3:
            paths.append(parts[1])
            paths.append(parts[2])
        else:
            paths.append(parts[1])
    return paths


def paths_to_urls(paths: list[str], base_url: str = SITE_BASE_URL) -> list[str]:
    """Map changed repository file paths to canonical site URLs (deduplicated & sorted)."""
    base = base_url.rstrip("/")
    urls: set[str] = set()
    has_site_content_change = False

    for path in paths:
        normalized = path.replace("\\", "/")
        report_match = REPORT_RE.match(normalized)
        if report_match:
            slug = urllib.parse.quote(report_match.group(1).lower(), safe="-._~")
            urls.add(f"{base}/reports/{slug}/")
            has_site_content_change = True
            continue

        trending_match = TRENDING_RE.match(normalized)
        if trending_match:
            date_slug = trending_match.group(1)
            urls.add(f"{base}/trending/{date_slug}/")
            urls.add(f"{base}/trending/")
            has_site_content_change = True

    if has_site_content_change:
        urls.add(f"{base}/")

    return sorted(urls)


def _is_shallow_repository(cwd: str | None) -> bool:
    res = subprocess.run(
        ["git", "rev-parse", "--is-shallow-repository"],
        cwd=cwd,
        check=True,
        capture_output=True,
        text=True,
    )
    return res.stdout.strip().lower() == "true"


def collect_changed_paths(hours: int, repo_dir: Path | None = None) -> list[str]:
    """Collect net mainline file changes within the last `hours` hours.

    Uses `--first-parent` so branch commits authored earlier but merged within the
    lookback window are included. Raises RuntimeError if a shallow clone does not
    contain a base commit older than `hours` hours.
    """
    cwd = str(repo_dir) if repo_dir else None
    base_res = subprocess.run(
        ["git", "rev-list", "--first-parent", "-n", "1", f"--before={hours} hours ago", "HEAD"],
        cwd=cwd,
        check=True,
        capture_output=True,
        text=True,
    )
    base_sha = base_res.stdout.strip()

    if base_sha:
        diff_res = subprocess.run(
            ["git", "diff", "--name-status", f"{base_sha}..HEAD", "--", *TARGET_PATHS],
            cwd=cwd,
            check=True,
            capture_output=True,
            text=True,
        )
        return parse_changed_paths(diff_res.stdout)

    if _is_shallow_repository(cwd):
        raise RuntimeError(
            f"Shallow repository does not contain a mainline commit older than {hours} hours; "
            "fetch full history (fetch-depth: 0) to avoid silently missing changed URLs."
        )

    empty_tree_res = subprocess.run(
        ["git", "hash-object", "-t", "tree", "/dev/null"],
        cwd=cwd,
        check=True,
        capture_output=True,
        text=True,
    )
    empty_tree = empty_tree_res.stdout.strip()
    diff_res = subprocess.run(
        ["git", "diff", "--name-status", f"{empty_tree}..HEAD", "--", *TARGET_PATHS],
        cwd=cwd,
        check=True,
        capture_output=True,
        text=True,
    )
    return parse_changed_paths(diff_res.stdout)


def load_key(key_file: Path = INDEXNOW_KEY_FILE) -> str:
    """Read and validate the IndexNow key from its verification text file."""
    key = key_file.read_text(encoding="utf-8").strip()
    if not re.fullmatch(r"[A-Za-z0-9-]{8,128}", key):
        raise ValueError(f"Invalid IndexNow key format in {key_file}")
    if key_file.name != f"{key}.txt":
        raise ValueError(f"Key file name {key_file.name} does not match key content {key}.txt")
    return key


def submit_batch(
    urls: list[str],
    key: str,
    timeout: int = 30,
) -> tuple[int, str, str | None]:
    """POST a single batch of URLs to the official IndexNow API.

    Returns (status_code, response_body, retry_after_header).
    """
    payload = {
        "host": SITE_HOST,
        "key": key,
        "keyLocation": f"{SITE_BASE_URL}/{key}.txt",
        "urlList": urls,
    }
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        INDEXNOW_ENDPOINT,
        data=data,
        method="POST",
        headers={
            "Content-Type": "application/json; charset=utf-8",
            "User-Agent": "tool-survey-report-indexnow/1.0",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.status, resp.read().decode("utf-8", errors="replace"), resp.headers.get("Retry-After")
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        return exc.code, body, exc.headers.get("Retry-After")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Submit recently changed report/trending URLs to IndexNow.")
    parser.add_argument("--hours", type=int, default=13, help="Lookback window in hours (default: 13)")
    parser.add_argument("--dry-run", action="store_true", help="Print URLs without sending HTTP requests")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.hours <= 0:
        print("Error: --hours must be a positive integer", file=sys.stderr)
        return 2

    key = load_key()
    changed_paths = collect_changed_paths(args.hours)
    urls = paths_to_urls(changed_paths)

    if not urls:
        print(f"No changed URLs found in the last {args.hours} hours; skipping IndexNow submission.")
        return 0

    print(f"Found {len(urls)} changed URL(s) in the last {args.hours} hours.")
    if args.dry_run:
        for url in urls[:50]:
            print(f"  [dry-run] {url}")
        if len(urls) > 50:
            print(f"  ... and {len(urls) - 50} more")
        return 0

    for offset in range(0, len(urls), MAX_URLS_PER_BATCH):
        batch = urls[offset : offset + MAX_URLS_PER_BATCH]
        status, body, retry_after = submit_batch(urls=batch, key=key)
        print(f"IndexNow batch ({len(batch)} URLs): HTTP {status}")
        if status in (200, 202):
            continue
        if status == 429:
            msg = (
                f"IndexNow rate limited (HTTP 429). "
                f"Retry-After={retry_after or 'unspecified'}. Skipping without failing."
            )
            print(f"::warning::{msg}")
            return 0
        print(f"::error::IndexNow submission failed (HTTP {status}): {body[:500]}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
