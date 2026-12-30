# Shopify Technical SEO & AI Search (GEO / AEO) Engineering Playbook

> **Production Shopify Liquid schema snippets, Cloudflare Edge AI-crawler attribution Worker, Python technical SEO & citation-blind-test tools, and modular Agent Skills for high-growth Shopify DTC & B2B storefronts.**

---

## Why Storetasker / DTC Brands Use This Architecture

Organic growth for modern Shopify brands requires solving **two systems together**:
1. **Google Technical SEO & Shopify Markets**: Consolidating `/collections/*/products/*` duplicate URLs, blocking filter/tag crawl bloat, rendering clean `hreflang` tags, hitting Core Web Vitals (`LCP < 2.5s`, `CLS < 0.1`, `INP < 200ms`), and shipping zero-app-bloat Liquid JSON-LD.
2. **AI Search & Discovery (`GEO / AEO`)**: Making ChatGPT Search, Perplexity, and Google AI Overviews **accurately recommend your brand** using `/llms.txt`, answer-first HTML capsules, native comparison `<table>` matrices, persistent canonical fact bases (`facts_kb.json`), and edge-level `ChatGPT-User` / `PerplexityBot` attribution.

---

## End-to-End Architecture

```mermaid
flowchart LR
    A["1. Technical SEO & AI-Gap Audit<br/>shopify_technical_seo_auditor.py"] --> B["2. Unbiased 4-Intent Blind Test<br/>ai_citation_blind_test_harness.py"]
    B --> C["3. Canonical Facts Base<br/>facts_kb.json (Anti-Hallucination)"]
    C --> D["4. Shopify Liquid + /llms.txt<br/>JSON-LD · hreflang · Canonical Hygiene"]
    D --> E["5. Cloudflare Edge Attribution<br/>ChatGPT-User · PerplexityBot · GA4"]
    E -->|"Weekly Drift & Bad-Case Patch"| C
```

---

## Verified Anonymized Outcomes (US & EU Shopify DTC Stores)

- **AI Search Revenue**: **400+ orders** captured from early ChatGPT recommendations across 3 US/EU Shopify DTC storefronts.
- **Google Indexation & Visibility**: **88.9% blog indexation rate**, **1,233 total indexed pages**, **6,467 30-day GSC organic impressions**, and **Top 1.7–4.5 rankings** on high-intent commercial long-tail queries.
- **Full-Funnel Telemetry**: Live correlation of `ChatGPT-User`, `OAI-SearchBot`, and `PerplexityBot` edge hits with GSC impressions, Bing indexation, and GA4 AI-referral conversions.

*(Client store URLs are kept confidential per NDA; all code, Liquid templates, and SOPs in this repository are production-ready.)*

---

## Repository Structure

### 1. Production Shopify Liquid (`shopify-liquid/`)
- [seo-jsonld-product.liquid](./shopify-liquid/snippets/seo-jsonld-product.liquid) — Native `Product` + `Offer` + `BreadcrumbList` JSON-LD (zero SEO app JS bloat).
- [seo-jsonld-article-faq.liquid](./shopify-liquid/snippets/seo-jsonld-article-faq.liquid) — `Article` + `FAQPage` schema for buying guides and comparisons.
- [seo-canonical-and-hreflang.liquid](./shopify-liquid/snippets/seo-canonical-and-hreflang.liquid) — Canonical consolidation, tag/filter `noindex`, and Shopify Markets `hreflang`.
- [llms.txt.liquid](./shopify-liquid/templates/llms.txt.liquid) — Dynamic Shopify `/llms.txt` directory for LLM search crawlers.

### 2. Edge AI-Crawler Attribution (`edge-attribution/`)
- [cloudflare-worker-ai-bot-logger.js](./edge-attribution/cloudflare-worker-ai-bot-logger.js) — Zero-latency Cloudflare Worker (`ctx.waitUntil`) logging `ChatGPT-User`, `OAI-SearchBot`, `PerplexityBot`, `ClaudeBot`, `GPTBot`, and AI referral headers to KV.

### 3. Runnable Python Audit & GEO Workflows (`workflows/`)
- [shopify_technical_seo_auditor.py](./workflows/shopify_technical_seo_auditor.py) — Audits `robots.txt` AI crawler rules, `/llms.txt`, `sitemap.xml`, canonicals, `hreflang`, `H1`, and JSON-LD.
- [ai_citation_blind_test_harness.py](./workflows/ai_citation_blind_test_harness.py) — Scores 4-intent blind-test panels (`definitional`, `comparison`, `commercial`, `freshness`), Share-of-Voice (SOV), and brand-leakage distortion.
- [validate_geo_readiness.py](./workflows/validate_geo_readiness.py) — Validates canonical `facts_kb.json` integrity and HTML GEO signals.

```bash
# 1. Audit any live storefront's Technical SEO & AI-Search readiness
python workflows/shopify_technical_seo_auditor.py --domain https://example.com --limit 5

# 2. Score an unbiased 4-intent AI citation blind test
python workflows/ai_citation_blind_test_harness.py --input workflows/sample_blind_test.json

# 3. Validate canonical facts_kb.json
python workflows/validate_geo_readiness.py --facts-kb workflows/sample_facts_kb.json
```

### 4. Reusable Agent Skills (`skills/`)
- [geo-sop](./skills/geo-sop/SKILL.md) — 4-Phase Shopify GEO SOP (Strategy → AI Reverse Engineering → Owned Implementation → Citation Outreach)
- [product-page-seo](./skills/product-page-seo/SKILL.md) — Shopify PDP SEO, structured data & conversion architecture
- [shopify-speed-optimization](./skills/shopify-speed-optimization/SKILL.md) — Core Web Vitals (LCP/CLS/INP) & app-bloat removal
- [shopify-checkout-customization](./skills/shopify-checkout-customization/SKILL.md) — Cart drawer & checkout trust CRO
- [liquid-theme-standards](./skills/liquid-theme-standards/SKILL.md) — BEM, CSS custom properties, Web Components & defensive CSS
- [storefront-device-qa](./skills/storefront-device-qa/SKILL.md) — Multi-engine iOS WebKit + Android Chrome QA
- [shopify-geo-and-technical-seo](./skills/shopify-geo-and-technical-seo/SKILL.md) — Combined Shopify SEO + GEO execution checklist
- [ai-citation-and-attribution-audit](./skills/ai-citation-and-attribution-audit/SKILL.md) — Unbiased blind-prompt & edge attribution rules
