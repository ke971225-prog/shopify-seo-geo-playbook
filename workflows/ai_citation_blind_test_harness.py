"""Unbiased 4-Intent AI Citation Blind-Test Scorer & Brand-Leakage Guard.

Evaluates raw ChatGPT / Perplexity / Google AIO blind-test records across 4 buyer intents
(definitional, comparison, commercial, freshness), enforces brand-free prompt hygiene,
and computes Share-of-Voice (SOV), missing-source rate, hallucination rate, and
web-search trigger rate.

Usage:
    python workflows/ai_citation_blind_test_harness.py --input workflows/sample_blind_test.json
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any

INTENTS = ("definitional", "comparison", "commercial", "freshness")
DOMAIN_RE = re.compile(r"^(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,24}$")


def is_clean_domain(raw: str) -> bool:
    d = str(raw or "").strip().lower().removeprefix("www.")
    return bool(d and " " not in d and DOMAIN_RE.match(d))


def check_brand_leakage(prompts: list[dict[str, Any]], brand_names: list[str]) -> list[str]:
    """Flag brand-seeded prompts outside comparison queries (prevents ~15x sampling distortion)."""
    leaks: list[str] = []
    brands = [b.strip().lower() for b in brand_names if b.strip()]
    for item in prompts:
        if item.get("intent") == "comparison":
            continue
        q = str(item.get("query") or "").lower()
        for b in brands:
            if b in q:
                leaks.append(f"{item.get('qid')}: brand '{b}' leaked into {item.get('intent')} prompt")
    return leaks


def score_blind_test(records: list[dict[str, Any]]) -> dict[str, Any]:
    completed = [r for r in records if r.get("status") == "completed"]
    n = len(completed)
    if n == 0:
        return {"completed_n": 0, "error": "No completed records"}

    by_intent: dict[str, Any] = {}
    for intent in INTENTS:
        sub = [r for r in completed if r.get("intent") == intent]
        ni = len(sub)
        by_intent[intent] = {
            "n": ni,
            "missing_indep_rate": round(sum(1 for r in sub if not r.get("has_local_indep_review_top3")) / ni, 4) if ni else 0.0,
            "ai_gap_rate": round(sum(1 for r in sub if r.get("ai_error_or_conflict")) / ni, 4) if ni else 0.0,
        }

    domain_counts: dict[str, int] = {}
    total_cites = 0
    for r in completed:
        for key in ("chatgpt_top3_domains", "perplexity_top3_domains"):
            for dom in r.get(key) or []:
                d = str(dom).strip().lower().removeprefix("www.")
                if is_clean_domain(d):
                    domain_counts[d] = domain_counts.get(d, 0) + 1
                    total_cites += 1

    ws_items = [r for r in completed if "web_search_triggered" in r]
    ws_rate = round(sum(1 for r in ws_items if r.get("web_search_triggered")) / len(ws_items), 4) if ws_items else None

    return {
        "completed_n": n,
        "missing_local_indep_rate": round(sum(1 for r in completed if not r.get("has_local_indep_review_top3")) / n, 4),
        "ai_error_or_gap_rate": round(sum(1 for r in completed if r.get("ai_error_or_conflict")) / n, 4),
        "web_search_triggered_rate": ws_rate,
        "by_intent": by_intent,
        "competitor_sov": [
            {"domain": d, "mentions": c, "share_pct": round(c / total_cites * 100, 1) if total_cites else 0.0}
            for d, c in sorted(domain_counts.items(), key=lambda x: (-x[1], x[0]))[:10]
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Score unbiased 4-intent AI citation blind tests.")
    parser.add_argument("--input", required=True, help="JSON file with 'records' and optional 'brand_names'")
    args = parser.parse_args()
    payload = json.loads(Path(args.input).read_text(encoding="utf-8"))
    leaks = check_brand_leakage(payload.get("records") or [], payload.get("brand_names") or [])
    result = {
        "brand_leakage_warnings": leaks,
        "scorecard": score_blind_test(payload.get("records") or []),
    }
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
