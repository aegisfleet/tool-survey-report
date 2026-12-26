"""Sync _data/integrations.yml with the Muse connector catalog.

The catalog lives on the Muse VM at /opt/hatch/connectors/<id>/CONNECTOR.md
and is not reachable from GitHub Actions, so this script is run from the
Muse side (daily connector task) and the result is committed as a PR.

Schema (extensible to other platforms such as ChatGPT / Claude):

    platforms:
      muse:
        label: Muse
    services:
      ahrefs:
        name: Ahrefs
        report_slug: ahrefs   # null while no report exists yet
        support:
          muse:
            type: connector   # connector / app / mcp / api ...
            verified_at: '2026-12-26'

Entries for platforms other than Muse are preserved untouched. A service
that disappears from the Muse catalog loses its `muse` support entry, and
is dropped entirely when no platform support remains.
"""

from __future__ import annotations

import argparse
import re
from datetime import date
from pathlib import Path

import yaml

HEADER = """\
# AIプラットフォーム対応状況（Muse / ChatGPT / Claude など）
# Muse分は scripts/update_integrations.py が Muse VM のコネクタカタログ
# (/opt/hatch/connectors) から同期する。手で編集する場合は report_slug の
# 付け替え程度に留め、他プラットフォームの support はそのまま保持される。
# report_slug が null のサービスはレポート未収録（追加待ち）。
"""

DEFAULT_CATALOG_DIR = Path("/opt/hatch/connectors")
REPO_ROOT = Path(__file__).resolve().parent.parent


def normalize(value: str) -> str:
    return re.sub(r"[^a-z0-9]", "", value.lower())


def read_connector_catalog(catalog_dir: Path) -> dict[str, str]:
    """Return {connector_id: display_name} from CONNECTOR.md headings."""
    catalog: dict[str, str] = {}
    for entry in sorted(catalog_dir.iterdir()):
        doc = entry / "CONNECTOR.md"
        if not entry.is_dir() or not doc.is_file():
            continue
        match = re.search(
            r"^#[ \t]+([^\n]+)", doc.read_text(encoding="utf-8", errors="ignore"), re.M
        )
        catalog[entry.name] = match.group(1).strip() if match else entry.name
    return catalog


def read_report_index(reports_dir: Path) -> dict[str, str]:
    """Return {normalized slug or tool_name: slug} for existing reports."""
    index: dict[str, str] = {}
    for path in sorted(reports_dir.glob("*.md")):
        slug = path.stem
        index.setdefault(normalize(slug), slug)
        text = path.read_text(encoding="utf-8", errors="ignore")
        match = re.search(r"^tool_name:[ \t]*([^\n]+)", text, re.M)
        if match:
            index.setdefault(normalize(match.group(1).strip().strip("\"'")), slug)
    return index


def match_report_slug(
    connector_id: str, display_name: str, report_index: dict[str, str]
) -> str | None:
    for key in (normalize(connector_id), normalize(display_name)):
        if key in report_index:
            return report_index[key]
    return None


def merge_catalog_service(
    existing_entry: dict | None,
    connector_id: str,
    display_name: str,
    report_index: dict[str, str],
    verified_at: str,
) -> dict:
    entry = dict(existing_entry or {})
    entry["name"] = display_name
    current_slug = entry.get("report_slug")
    if entry.get("no_report_match"):
        entry["report_slug"] = None
    elif current_slug and normalize(str(current_slug)) in report_index:
        entry["report_slug"] = report_index[normalize(str(current_slug))]
    else:
        entry["report_slug"] = match_report_slug(
            connector_id, display_name, report_index
        )
    support = dict(entry.get("support") or {})
    # Keep the original confirmation date while support continues, so a
    # daily sync with no catalog change produces no diff.
    previous = support.get("muse") or {}
    support["muse"] = {
        "type": "connector",
        "verified_at": previous.get("verified_at") or verified_at,
    }
    entry["support"] = support
    return entry


def drop_stale_muse_support(
    services: dict, catalog: dict[str, str], report_index: dict[str, str]
) -> dict:
    """Remove Muse support from services that left the catalog.

    Entries kept for other platforms (e.g. ChatGPT) also get their
    report_slug matched, so a newly added report picks up its badge.
    """
    kept = {}
    for connector_id, raw_entry in services.items():
        if connector_id in catalog:
            kept[connector_id] = raw_entry
            continue
        entry = dict(raw_entry or {})
        support = dict(entry.get("support") or {})
        support.pop("muse", None)
        if support:
            entry["support"] = support
            if entry.get("no_report_match"):
                entry["report_slug"] = None
            elif not entry.get("report_slug"):
                entry["report_slug"] = match_report_slug(
                    connector_id, str(entry.get("name") or ""), report_index
                )
            kept[connector_id] = entry
    return kept


def sync_integrations(
    existing: dict,
    catalog: dict[str, str],
    report_index: dict[str, str],
    verified_at: str,
) -> dict:
    platforms = dict(existing.get("platforms") or {})
    platforms.setdefault("muse", {"label": "Muse"})
    services = dict(existing.get("services") or {})

    for connector_id, display_name in catalog.items():
        services[connector_id] = merge_catalog_service(
            services.get(connector_id),
            connector_id,
            display_name,
            report_index,
            verified_at,
        )
    services = drop_stale_muse_support(services, catalog, report_index)

    return {
        "platforms": platforms,
        "services": {key: services[key] for key in sorted(services)},
    }


def resolve_within_repo(path: Path, label: str) -> Path:
    resolved = path.resolve()
    if not resolved.is_relative_to(REPO_ROOT.resolve()):
        raise SystemExit(f"{label} must be inside the repository: {path}")
    return resolved


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog-dir", type=Path, default=DEFAULT_CATALOG_DIR)
    parser.add_argument(
        "--reports-dir", type=Path, default=REPO_ROOT / "_reports"
    )
    parser.add_argument(
        "--output", type=Path, default=REPO_ROOT / "_data" / "integrations.yml"
    )
    parser.add_argument("--date", default=date.today().isoformat())
    args = parser.parse_args()

    args.reports_dir = resolve_within_repo(args.reports_dir, "--reports-dir")
    args.output = resolve_within_repo(args.output, "--output")
    catalog_dir = args.catalog_dir.resolve()
    if not catalog_dir.is_dir():
        raise SystemExit(f"connector catalog not found: {args.catalog_dir}")

    existing = {}
    if args.output.is_file():
        existing = yaml.safe_load(args.output.read_text(encoding="utf-8")) or {}

    catalog = read_connector_catalog(catalog_dir)
    if not catalog:
        raise SystemExit(f"connector catalog is empty: {args.catalog_dir}")
    report_index = read_report_index(args.reports_dir)
    data = sync_integrations(existing, catalog, report_index, args.date)

    body = yaml.safe_dump(data, allow_unicode=True, sort_keys=False, width=100)
    args.output.write_text(HEADER + body, encoding="utf-8")

    matched = sum(
        1 for entry in data["services"].values() if entry.get("report_slug")
    )
    print(
        f"services={len(data['services'])} with_report={matched} "
        f"without_report={len(data['services']) - matched}"
    )


if __name__ == "__main__":
    main()
