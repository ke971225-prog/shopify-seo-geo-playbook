# Shopify Technical SEO & AI Search (GEO / AEO) Playbook

> **Production workflows, Liquid/Schema architecture, reusable Agent Skills, and edge attribution systems for high-growth Shopify DTC & B2B brands.**

---

## Why This Repo Exists

Modern e-commerce organic growth has two equally critical halves:
1. **Google Technical SEO & Shopify Markets**: Clean URL/canonical hygiene, `hreflang` across international storefronts, fast Liquid rendering (Core Web Vitals: LCP, CLS, INP), and high-intent commercial landing pages.
2. **AI Search & Discovery (GEO / AEO)**: Getting brands accurately cited and recommended inside **ChatGPT Search, Perplexity, and Google AI Overviews**—without pricing/spec hallucinations—using `/llms.txt`, structured JSON-LD, answer-first HTML capsules, and persistent canonical fact bases (`facts_kb.json`).

---

## End-to-End Architecture

```mermaid
flowchart LR
    A["1. Demand & AI-Gap Audit<br/>Unbiased Multi-Intent Prompts"] --> B["2. Canonical Facts Base<br/>facts_kb.json (Anti-Hallucination)"]
    B --> C["3. Shopify Liquid + Schema<br/>JSON-LD · /llms.txt · Answer Capsules"]
    C --> D["4. Multi-Device & CWV QA<br/>LCP / CLS / INP · Mobile Safari & Chrome"]
    D --> E["5. Full-Funnel Attribution<br/>GSC · Bing · GA4 · ChatGPT-User Edge Logs"]
    E -->|"Weekly Drift & Bad-Case Patch"| B
```

---

## Verified Anonymized Outcomes (US & EU Shopify DTC Stores)

- **AI Search Revenue**: **400+ orders** captured from early ChatGPT product recommendations across 3 US/EU Shopify DTC storefronts.
- **Google Indexation & Visibility**: **88.9% blog indexation rate**, **1,233 total indexed pages**, **6,467 30-day GSC organic impressions**, and **Top 1.7–4.5 rankings** on high-intent commercial long-tail queries.
- **Full-Funnel Telemetry**: Live tracking of `ChatGPT-User`, `PerplexityBot`, and `OAI-SearchBot` crawler hits correlated with GSC impressions, Bing indexation, and GA4 AI-referral conversions.

*(Client store URLs are kept strictly confidential per NDA; all workflows and architectures in this repository are production-tested and ready to deploy.)*

---

## Repository Contents

| Path | What It Solves |
| :--- | :--- |
| [solutions/01_shopify_technical_seo_and_markets.md](./solutions/01_shopify_technical_seo_and_markets.md) | Shopify duplicate-URL fixes, `hreflang`/Markets, Liquid JSON-LD (`Product`, `FAQPage`, `Article`), and Core Web Vitals optimization |
| [solutions/02_ai_search_geo_aeo_workflow.md](./solutions/02_ai_search_geo_aeo_workflow.md) | 4-phase GEO/AEO implementation: `/llms.txt`, answer-first capsules, `facts_kb.json`, and `ChatGPT-User` edge attribution |
| [solutions/03_shopify_cro_and_checkout_trust.md](./solutions/03_shopify_cro_and_checkout_trust.md) | Cart drawer & checkout trust architecture, above-the-fold conversion friction removal, and mobile QA |
| [skills/](./skills/) | Modular, agent-ready `SKILL.md` SOPs for Shopify Product SEO, Speed Optimization, GEO/AEO, Liquid Standards, and Device QA |
| [workflows/validate_geo_readiness.py](./workflows/validate_geo_readiness.py) | Reference Python validator checking `facts_kb.json` integrity, `/llms.txt`, and JSON-LD schema readiness |
