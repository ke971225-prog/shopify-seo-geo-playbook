# Solution 01: Shopify Technical SEO, Markets (`hreflang`) & Core Web Vitals

## 1. Resolving Shopify's Classic Crawl & Canonical Traps
- **Collection-Product Duplicate URLs**: Enforce canonical `{{ product.url }}` (without `/collections/<handle>/products/<handle>`) across product cards and internal links so crawl budget and link equity consolidate on a single canonical URL.
- **Tag & Filter Parameter Bloat**: Apply `noindex, follow` (or canonicalize to the parent collection) on `/collections/*+*` tag-combination URLs and `?sort_by=` / `?filter.` parameter URLs.
- **Pagination & Sitemap Hygiene**: Keep `sitemap.xml` clean of redirected/out-of-stock/draft URLs and monitor Bing + Google Search Console indexation ratios weekly.

## 2. Shopify Markets & International `hreflang`
- Map each market subfolder/domain cleanly (`en-us`, `en-gb`, `de-de`, `es-es`, `sv-se`) with reciprocal `<link rel="alternate" hreflang="..." />` tags plus `x-default`.
- Localize currency, VAT/tax-inclusive pricing copy, shipping timelines, and voltage/plug specs per locale—preventing cross-market pricing confusion in both Google Shopping and AI search engines.

## 3. Production Liquid JSON-LD Schema Stack
- **Product Pages**: `Product` + `Offer` (live price, `priceCurrency`, `availability`, `shippingDetails`, `hasMerchantReturnPolicy`) + `AggregateRating` (only from verified reviews).
- **Editorial / Buying Guides**: `Article` + `FAQPage` + `BreadcrumbList`, with `dateModified` synced to real content updates.
- **Zero App-Bloat Rule**: Render JSON-LD natively inside Liquid snippets instead of heavy third-party JavaScript apps.

## 4. Core Web Vitals (LCP / CLS / INP) Guardrails
- **LCP < 2.5s**: Preload the hero image (`fetchpriority="high"`), inline critical above-the-fold CSS, and eliminate render-blocking app scripts.
- **CLS < 0.1**: Explicit `width` and `height` (or `aspect-ratio`) on all product/collection images and reserve height for announcement bars and review badges.
- **INP < 200ms**: Defer non-critical third-party widgets (chat/loyalty/heatmaps) until user interaction or idle.
