# Solution 02: AI Search & Discovery (`GEO / AEO`) Workflow for Shopify & B2B Brands

## Why Traditional SEO Alone Misses AI Recommendations
When buyers ask ChatGPT, Perplexity, or Google AI Overviews *"What is the best [category] for [use case]?"*, fast retrieval models (`ChatGPT-User`, `PerplexityBot`, `OAI-SearchBot`) scan clean HTML pages for **verifiable facts, clear comparisons, and explicit limitations**. Brands with vague marketing adjectives get skipped or misquoted.

## 4-Phase Production Workflow

### Phase 1: Unbiased Multi-Intent Prompt Audit
- Test **brand-free prompts** across 4 buyer intents (`definitional`, `comparison`, `commercial`, `freshness`) in clean incognito/temporary-chat sessions.
- Measure:
  - Citation Share of Voice (SOV) vs. competitors;
  - Pricing, compatibility, or policy hallucinations;
  - Citation source types (vendor official vs. independent editorial vs. forums).

### Phase 2: Persistent Canonical Facts Base (`facts_kb.json`)
- Store verified SKUs, pricing tiers, shipping/warranty terms, compliance specs, and known limitations in a single versioned JSON knowledge base.
- Every PDP, comparison article, and FAQ pulls from the same canonical facts—eliminating cross-page contradictions that lower LLM trust.

### Phase 3: AI-Friendly Content & `/llms.txt` Architecture
- **Answer-First Capsules**: Place a crisp 60–110 word direct answer at the top of buying guides and comparison pages.
- **Native Semantic HTML**: Use clean `<table>` matrices for specs/pricing comparisons (never lock comparison data inside images).
- **Root `/llms.txt`**: Publish a concise, machine-readable directory of your flagship products, buying guides, policies, and canonical specs.

### Phase 4: Edge Crawler & Revenue Attribution
- Track `ChatGPT-User`, `PerplexityBot`, and `GPTBot` hits at the CDN/Edge layer alongside GA4 `chatgpt.com` / `perplexity.ai` referral sessions and conversions.
- Use crawler spikes (`ChatGPT-User` hitting a page) as an early leading indicator before referral orders arrive, and patch any wrong AI claims with source-backed evidence.
