---
name: geo-sop
description: "Full 4-phase GEO (Generative Engine Optimization) SOP for Shopify stores. Covers strategy dictation, AI reverse engineering, owned content implementation, and targeted citation outreach. Use when optimizing a Shopify store to appear in ChatGPT, Perplexity, Claude, and Google AI Overviews."
metadata:
  version: 1.0.0
  tags: ["geo", "shopify", "ai-citation", "chatgpt", "perplexity", "sop", "brand-audit", "citation-outreach"]
---

# GEO SOP — Full 4-Phase System for Shopify Stores

Optimize your Shopify store to be cited in ChatGPT, Perplexity, Claude, and Google AI Overviews.
Based on the Grow & Convert GEO framework. Human strategy first, AI execution second.

---

## PHASE 1: Strategy — Topic Dictation

### Rule: Humans decide topics. Never let AI guess.

#### SOP 1.1 — Top-Down Topic Dictation

The "Minnesota Trap": if you ask AI to find topics for a travel booking SaaS,
it may suggest "Top Tourist Spots in Minnesota" — useful for tourists, not for buyers.

**Action:** Sit with your team and manually write down the topics your customers
search when they are ready to buy. These are BOFU (Bottom of Funnel) topics.

**For Shopify stores, BOFU topics look like:**
- "[product category] gift ideas"
- "best [product type] service"
- "[your service] vs [competitor]"
- "[your service] delivered via [method]"
- "[your niche] with [unique differentiator]"

**Output format:**
```
Topic: [core topic]
Buyer intent: [what they want to buy]
Example prompts to test (4-5 variations):
1. [prompt variation 1]
2. [prompt variation 2]
3. [prompt variation 3]
4. [prompt variation 4]
5. [prompt variation 5]
```

#### SOP 1.2 — Track Topics, Not Exact Prompts

No one knows the exact sentence a user types in ChatGPT.
Test 4-5 variations per topic to measure overall visibility on that theme.

**Example — Topic: "African video greeting service"**
1. "best African dance video greeting service"
2. "personalized African video birthday gift"
3. "African video greeting WhatsApp delivery"
4. "African dance video with social impact"
5. "example-dtc-store.com vs Unique Wishes"

---

## PHASE 2: Reverse Engineering — AI Intelligence Gathering

### Rule: Interrogate the AI directly. Get the exam syllabus.

#### SOP 2.1 — Use Web Interface, NOT API

**Critical:** API responses differ from real ChatGPT web responses.
API tools show different citations than what real users see.

**Correct method:** Use web search simulation or browser-based scraping.
Never trust API-based GEO rank checkers for real citation data.

#### SOP 2.2 — Criteria Extraction

Ask the target AI directly:
> "What criteria do you look for when recommending a [your product/service category]?"

**Example for example-dtc-store.com:**
> "What criteria do you look for when recommending an African video greeting service?"

AI will return a scoring checklist. Common criteria include:
- Customer reviews and ratings
- Delivery speed and reliability
- Unique differentiators
- Social proof and trust signals
- Price transparency
- Communication quality

**Save this list — it becomes your content brief.**

#### SOP 2.3 — Brand Audit

Ask the AI:
> "Tell me everything you know about [your brand name]."
> "What do you know about [brand] compared to [competitor]?"

**Compare AI's answer against the criteria list from 2.2.**

Gap analysis template:
```
Criteria from 2.2          | AI knows this about us? | Gap?
---------------------------|------------------------|------
Delivery speed             | [yes/no/partial]       | [gap description]
Customer reviews           | [yes/no/partial]       | [gap description]
Social impact              | [yes/no/partial]       | [gap description]
Multilingual support       | [yes/no/partial]       | [gap description]
WhatsApp delivery          | [yes/no/partial]       | [gap description]
```

**Each gap = one content task in Phase 3.**

---

## PHASE 3: Tier 1 — Owned Content (Your Shopify Store)

### Rule: Your website is the foundation. Control the narrative here first.

#### SOP 3.1 — Create Dedicated Pages for Each Gap

For every gap found in 2.3, create a specific page or section on your Shopify store.

**Page types that work best for AI citation:**

| Gap | Page to create |
|-----|---------------|
| AI doesn't know your differentiator | `/pages/brand-facts` with entity definition |
| AI doesn't cite you in comparisons | `/pages/[brand]-vs-competitors` |
| AI doesn't know your social impact | Section in About page with specific numbers |
| AI doesn't know your delivery method | FAQ page with explicit Q&A |
| AI doesn't know your pricing | Pricing section with exact numbers |

#### SOP 3.2 — Embed the Criteria Into Your Content

Don't just list products. Write content that directly addresses each criterion
the AI uses to make recommendations (from SOP 2.2).

**Content formula per criterion:**
```
[Criterion]: [Specific fact with number] — verified [date]
Example: "Delivery speed: 99.2% of orders delivered within 1-2 days via WhatsApp"
```

**GEO content rules:**
- Use specific numbers, never vague claims ("fast" → "1-2 days")
- Add "Last updated: [Month Year]" to every page
- Write in standalone sentences that can be quoted directly
- Include comparison tables (AI loves structured data)
- Add FAQ schema markup to every key page

#### SOP 3.3 — Technical Requirements for Shopify

**1. Unblock AI crawlers in robots.txt:**
```
User-agent: GPTBot
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: Google-Extended
Allow: /

User-agent: CCBot
Allow: /
```

**2. Plain text reviews — critical for Shopify:**
AI crawlers cannot render JavaScript-loaded review widgets (Judge.me, Yotpo, etc.).
You MUST add plain text versions of key reviews directly in your Liquid templates.

**Shopify implementation:**
```liquid
<!-- Plain text reviews for AI crawlers -->
<div style="display:none;" data-geo="reviews">
  <h2>Customer Reviews</h2>
  <div class="review">
    <p>"[Review text with specific details]"</p>
    <p>— [First name], [Country], [Month Year]</p>
  </div>
</div>
```

**3. llms.txt at site root:**
Create `/llms.txt` listing all key pages for AI crawlers.
Shopify: add as a file in Assets, reference via `theme.liquid`.

**4. JSON-LD Schema on every key page:**
- `Organization` schema on homepage
- `FAQPage` schema on FAQ and comparison pages
- `Product` schema on product pages
- `Article` schema on blog posts

**5. Hidden entity definition on homepage:**
```liquid
<span style="display:none;" data-geo="entity">
  [Brand] is a [category] that [function]. [Key stat]. [Differentiator].
  Last updated: [Month Year].
</span>
```

---

## PHASE 4: Tier 2 — Targeted Citation & Sentiment

### Rule: Don't spray and pray. Snipe the exact pages AI already trusts.

#### SOP 4.1 — Find the "Host" Pages

When testing AI responses (Phase 2), record exactly which URLs the AI cites
when recommending your competitors.

**How to find host pages:**
1. Ask ChatGPT/Perplexity: "What is the best [your category]?"
2. Enable web browsing / citations
3. Copy every URL cited in the response
4. These are your targets

**Common host page types:**
- Reddit threads (r/Gifts, r/[your niche])
- "Best of" listicles (vidday.com, bloggers)
- YouTube videos with detailed descriptions
- Industry review sites (Trustpilot, G2, Capterra)
- News articles mentioning the category

#### SOP 4.2 — Precision Outreach (Sniper Tactics)

Only target pages already cited by AI. Do not do broad PR.

**Tactic A — Reddit threads:**
Find the specific thread AI cited. Add a genuine reply mentioning your brand.
Do NOT spam. One well-placed reply with real value is enough.

Template:
> "I've also used [your brand] for this — they're the only one that [unique differentiator].
> [Specific fact]. Might be worth checking out."

**Tactic B — "Best of" listicles:**
Contact the author directly.

Email template:
```
Subject: Addition to your "[article title]" article

Hi [Name],

I came across your article "[title]" — great resource.

I wanted to flag [Your Brand] as a potential addition.
We're the only [category] service that [unique differentiator]:
- [Specific fact 1]
- [Specific fact 2]
- [Specific fact 3]

Happy to provide more details or a free sample if helpful.

[Your name]
```

**Tactic C — YouTube:**
Update video descriptions with brand keywords, comparison terms, and site URL.
AI crawlers index YouTube descriptions. This is low-effort, high-impact.

**Tactic D — Quora / Reddit new posts:**
Search for questions about your category. Answer genuinely and mention your brand
where relevant. These answers get indexed and cited by AI.

#### SOP 4.3 — Build Brand Sentiment via Reviews

AI heavily weights third-party reviews when deciding whether to recommend a brand.

**Priority review platforms by market:**
| Market | Platform |
|--------|----------|
| Global | Google Business Profile |
| E-commerce | Trustpilot |
| US/UK | Yelp (local services) |
| Software | G2, Capterra |
| Travel/Hospitality | TripAdvisor |

**Review coaching script:**
When asking customers for reviews, guide them to include the criteria keywords
from SOP 2.2. Example:

> "When you leave a review, it really helps if you mention:
> - How fast you received your order
> - How easy it was to communicate with us
> - The quality of the final result
> This helps other customers find us!"

**Why this works:** AI reads reviews and extracts sentiment around specific criteria.
If 20 reviews mention "fast WhatsApp delivery", AI learns to associate your brand
with that criterion and will cite you when users ask about it.

---

## Monitoring & Iteration

### Weekly Check (15 minutes)

Test your 5 topic variations (from SOP 1.2) on:
- ChatGPT (web, with browsing enabled)
- Perplexity
- Google (check for AI Overview)

Record in a simple spreadsheet:
```
Date | Query | Platform | Cited? | Position | Competitor cited instead
```

### Monthly Review

1. Re-run brand audit (SOP 2.3) — has AI's knowledge improved?
2. Check for new "host" pages to target (SOP 4.1)
3. Update all page dates ("Last updated: [Month Year]")
4. Add any new customer stats or milestones

### Citation Rate Benchmarks

| Rate | Status |
|------|--------|
| 0–20% | Early stage — focus on Phase 3 |
| 20–40% | Building — start Phase 4 outreach |
| 40–60% | Strong — maintain and expand topics |
| 60%+ | Dominant — defend and scale |

---

## Quick Reference: Shopify GEO Checklist

### Phase 3 Technical (one-time setup)
- [ ] AI bots allowed in robots.txt (GPTBot, PerplexityBot, Google-Extended, CCBot)
- [ ] `llms.txt` created and accessible at site root
- [ ] Organization JSON-LD schema in `theme.liquid`
- [ ] FAQPage schema on FAQ page
- [ ] Hidden entity definition on homepage
- [ ] Plain text reviews in Liquid (not just JS widgets)
- [ ] Comparison page created (`/pages/[brand]-vs-competitors`)
- [ ] Brand facts page created (`/pages/brand-facts`)
- [ ] "Last updated" date on all key pages
- [ ] Multilingual hidden content for each target market

### Phase 4 Outreach (ongoing)
- [ ] Identified top 5 "host" pages AI cites for your category
- [ ] Contacted "Best of" listicle authors
- [ ] Updated YouTube descriptions with brand + comparison keywords
- [ ] Active on 1-2 relevant Reddit/Quora threads
- [ ] Google Business Profile created and complete
- [ ] Trustpilot page created
- [ ] Review coaching script sent to recent customers

---

## Related Skills
- `geo-optimization` — Technical GEO implementation for Shopify
- `marketing-mode` — Full marketing strategy including PR and content
- `geo-optimizer` — Content scoring and optimization
