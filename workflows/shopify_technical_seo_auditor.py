"""Shopify Technical SEO & AI-Search Readiness Auditor.

Audits a storefront's robots.txt (AI crawler policy), /llms.txt, sitemap.xml,
and a sample of live pages for canonical tags, hreflang, H1, JSON-LD schema,
and semantic HTML tables.

Usage:
    python workflows/shopify_technical_seo_auditor.py --domain https://example.com --limit 10
"""

from __future__ import annotations

import argparse
import json
import re
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from typing import Any

AI_CRAWLERS = ("OAI-SearchBot", "ChatGPT-User", "PerplexityBot", "ClaudeBot", "GPTBot")


def fetch_text(url: str, timeout: int = 12) -> tuple[int, str]:
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Shopify-GEO-Auditor/1.0 (+https://github.com/ke971225-prog/shopify-seo-geo-playbook)"},
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.status, resp.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as exc:
        return exc.code, ""
    except Exception:
        return 0, ""


def audit_robots_ai_policy(robots_txt: str) -> dict[str, str]:
    """Check whether key AI search crawlers are allowed or explicitly disallowed."""
    lines = [l.strip() for l in robots_txt.splitlines() if l.strip() and not l.strip().startswith("#")]
    blocks: dict[str, list[str]] = {}
    current_agent = "*"
    for line in lines:
        if line.lower().startswith("user-agent:"):
            current_agent = line.split(":", 1)[1].strip().lower()
            blocks.setdefault(current_agent, [])
        elif line.lower().startswith("disallow:"):
            blocks.setdefault(current_agent, []).append(line.split(":", 1)[1].strip())

    policy: dict[str, str] = {}
    wildcard_blocked = "/" in blocks.get("*", [])
    for bot in AI_CRAWLERS:
        bot_rules = blocks.get(bot.lower())
        if bot_rules is not None:
            policy[bot] = "DISALLOWED" if "/" in bot_rules else "ALLOWED"
        else:
            policy[bot] = "DISALLOWED_BY_WILDCARD" if wildcard_blocked else "ALLOWED_DEFAULT"
    return policy


def extract_sitemap_urls(sitemap_xml: str, limit: int = 10) -> list[str]:
    urls: list[str] = []
    try:
        root = ET.fromstring(sitemap_xml)
    except ET.ParseError:
        return urls
    for elem in root.iter():
        if elem.tag.endswith("loc") and elem.text:
            u = elem.text.strip()
            if not u.endswith(".xml"):
                urls.append(u)
                if len(urls) >= limit:
                    break
    return urls


def audit_page_html(url: str, html: str) -> dict[str, Any]:
    low = html.lower()
    canon_m = re.search(r'<link[^>]+rel=["\']canonical["\'][^>]+href=["\']([^"\']+)["\']', html, re.I)
    title_m = re.search(r"<title>(.*?)</title>", html, re.I | re.S)
    h1_count = len(re.findall(r"<h1\b", low))
    jsonld_blocks = re.findall(r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', html, re.I | re.S)
    schema_types: list[str] = []
    for raw in jsonld_blocks:
        try:
            parsed = json.loads(raw.strip())
            if isinstance(parsed, dict):
                if "@type" in parsed:
                    schema_types.append(str(parsed["@type"]))
                for g in parsed.get("@graph") or []:
                    if isinstance(g, dict) and "@type" in g:
                        schema_types.append(str(g["@type"]))
        except Exception:
            schema_types.append("INVALID_JSONLD")
    hreflang_count = len(re.findall(r'hreflang=["\'][^"\']+["\']', low))
    return {
        "url": url,
        "title": re.sub(r"\s+", " ", title_m.group(1)).strip()[:90] if title_m else "",
        "h1_count": h1_count,
        "canonical": canon_m.group(1) if canon_m else "",
        "canonical_matches_url": bool(canon_m and canon_m.group(1).rstrip("/") == url.rstrip("/")),
        "hreflang_links": hreflang_count,
        "schema_types": schema_types,
        "has_semantic_table": "<table" in low,
    }


def run_audit(base_url: str, limit: int = 10) -> dict[str, Any]:
    base = base_url.rstrip("/")
    rob_status, rob_txt = fetch_text(f"{base}/robots.txt")
    llms_status, llms_txt = fetch_text(f"{base}/llms.txt")
    sm_status, sm_xml = fetch_text(f"{base}/sitemap.xml")

    sample_urls = [base]
    for u in extract_sitemap_urls(sm_xml, limit=max(0, limit - 1)):
        if u not in sample_urls:
            sample_urls.append(u)

    pages: list[dict[str, Any]] = []
    for u in sample_urls[:limit]:
        st, body = fetch_text(u)
        if st == 200 and body:
            pages.append(audit_page_html(u, body))
        else:
            pages.append({"url": u, "http_status": st})

    return {
        "domain": urllib.parse.urlparse(base).netloc,
        "robots_status": rob_status,
        "ai_crawler_policy": audit_robots_ai_policy(rob_txt) if rob_status == 200 else {},
        "llms_txt_live": llms_status == 200 and len(llms_txt.strip()) >= 30 and not llms_txt.lstrip().lower().startswith("<!doctype"),
        "sitemap_status": sm_status,
        "pages_audited": len(pages),
        "pages": pages,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit Shopify/DTC Technical SEO & AI-Search Readiness")
    parser.add_argument("--domain", required=True, help="Target storefront URL, e.g. https://example.com")
    parser.add_argument("--limit", type=int, default=5, help="Max pages to audit")
    args = parser.parse_args()
    report = run_audit(args.domain, limit=args.limit)
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
