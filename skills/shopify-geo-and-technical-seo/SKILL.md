---
name: shopify-geo-and-technical-seo
description: Production SOP for Shopify Technical SEO, Markets/hreflang, JSON-LD schema, Core Web Vitals, and AI Search (GEO/AEO) optimization.
---

# Shopify Technical SEO & AI Search (GEO / AEO) Skill

1. **Canonical & URL Hygiene**: Consolidate `/collections/*/products/*` to canonical `{{ product.url }}` and `noindex` filter/tag combinations.
2. **Markets & `hreflang`**: Output reciprocal `hreflang` tags across all active markets with localized currency, shipping, and compliance specs.
3. **Native Liquid JSON-LD**: Render `Product`, `Offer`, `FAQPage`, `Article`, and `BreadcrumbList` directly in Liquid snippets (no bloated JS apps).
4. **AI Search Readiness**: Maintain `/llms.txt`, answer-first HTML capsules, native `<table>` spec matrices, and a single `facts_kb.json` source of truth.
5. **Performance & QA**: Keep LCP < 2.5s, CLS < 0.1, INP < 200ms, and verify mobile Safari/Chrome rendering before every release.
