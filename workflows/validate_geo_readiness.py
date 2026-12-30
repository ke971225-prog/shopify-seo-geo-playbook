"""Reference validator for GEO/AEO site readiness (facts_kb.json, /llms.txt, and JSON-LD).

Usage:
    python workflows/validate_geo_readiness.py --facts-kb path/to/facts_kb.json
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any


REQUIRED_FACT_FIELDS = ("id", "claim", "value", "source_url", "verified_date")


def validate_facts_kb(data: dict[str, Any]) -> list[str]:
    """Ensure every canonical fact has an ID, value, verifiable source URL, and date."""
    errors: list[str] = []
    facts = data.get("facts")
    if not isinstance(facts, list) or not facts:
        return ["facts_kb.json must contain a non-empty 'facts' list."]
    seen_ids: set[str] = set()
    for idx, item in enumerate(facts):
        if not isinstance(item, dict):
            errors.append(f"facts[{idx}] is not an object.")
            continue
        for key in REQUIRED_FACT_FIELDS:
            if not str(item.get(key) or "").strip():
                errors.append(f"facts[{idx}] missing required field '{key}'.")
        fid = str(item.get("id") or "").strip()
        if fid in seen_ids:
            errors.append(f"Duplicate fact id '{fid}'.")
        seen_ids.add(fid)
    return errors


def validate_html_geo_signals(html: str) -> dict[str, bool]:
    """Check whether a rendered Shopify/editorial HTML page exposes core GEO signals."""
    low = html.lower()
    return {
        "has_jsonld": "application/ld+json" in low,
        "has_canonical": bool(re.search(r'<link[^>]+rel=["\']canonical["\']', low)),
        "has_h1": "<h1" in low,
        "has_semantic_table": "<table" in low,
        "has_meta_description": bool(re.search(r'<meta[^>]+name=["\']description["\']', low)),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate GEO facts_kb.json readiness.")
    parser.add_argument("--facts-kb", required=True, help="Path to facts_kb.json")
    args = parser.parse_args()
    payload = json.loads(Path(args.facts_kb).read_text(encoding="utf-8"))
    errs = validate_facts_kb(payload)
    if errs:
        for e in errs:
            print("ERROR:", e)
        return 1
    print(f"OK: validated {len(payload.get('facts', []))} canonical facts.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
