---
name: shopify-checkout-customization
description: Complete Shopify Basic (non-Plus) & Plus Checkout + Cart Drawer CRO Playbook — covers the 300px-native borderless Retina Checkout Trust Logo system, all free native Shopify Basic Checkout settings (One-Page, Express Wallets, Color Palette, Checkout Language Microcopy Hack, Email/SMS opt-in, Thank You/Order Status blocks), and Cart Drawer upstream trust sync. Mandatory post-build check for every new Shopify DTC storefront.
---

# Shopify Checkout & Cart CRO Playbook (Standard / Basic & Plus)

> Scope: Universal, product-agnostic checkout & cart conversion standard for ANY Shopify DTC store. Enforces what actually works on **Shopify Basic (non-Plus)** without paying `$2,300+/mo` for Shopify Plus.

---

## 1. Platform Reality Check (Basic vs. Plus)

* **Blocked on Basic**: `checkoutBranding` GraphQL API (`ACCESS_DENIED`), custom UI extension blocks inside Information/Shipping/Payment form steps, and deprecated `checkout.liquid` / Header full-width background images.
* **100% Free & Available on Basic**:
  1. **Checkout Header Logo (`max 300 px` width)** — the ONLY image slot in Checkout Header;
  2. **One-Page Checkout** layout + **Express Wallets** (Shop Pay, Apple Pay, Google Pay, PayPal);
  3. **Color Palette & Order Summary background**;
  4. **Checkout Language / Microcopy Editor** (rewrite default system strings for free);
  5. **Email & SMS Marketing Opt-ins** (`Settings → Checkout → Marketing options`);
  6. **Thank You & Order Status App Blocks** + **Post-Purchase Upsells**;
  7. **Slide-Out Cart Drawer & Cart Page** (100% theme-API editable).

---

## 2. Standard 1: 300px-Native Brand-Tailored 3-Row Centered Checkout Trust Logo (Mandatory v3)

Never upload a wide `600px+` banner with tiny text or a cramped left/right split into Shopify Checkout — Shopify caps the Logo slider at **`300 px`**, which shrinks small text to unreadable sizes.

> **ANTI-COOKIE-CUTTER RULE (MANDATORY)**: NEVER blindly copy a generic SCANDLIGHTS template (jet-black pill + neon Trustpilot `#00B67A` green stars + identical stock avatars) across unrelated brands! Every store MUST tailor **palette, star color, real store-owned thumbnails, and niche-specific objection copy** to its own brand aesthetic and buyer psychology, and MUST pass a ruthless **Gemini 2.5 Flash CRO & Brand-Fit Judge (`>= 8.5/10 APPROVED`)** BEFORE uploading to Shopify Files.

* **Design Spec (4× Retina = `1200 px` wide, transparent RGBA PNG, calibrated at `300 px` CSS width)**:
  1. **Zero outer card border**: Make the container background `transparent` with NO border so it blends seamlessly into the white Checkout header.
  2. **Row 1 (Centered Brand Identity)**: Centered Bespoke Brand Mark + bold Wordmark (`20px` at `300px` scale).
  3. **Row 2 (Brand-Matched High-Contrast Pill + Store-Owned Real Thumbnails)**: Full-width rounded pill (`border-radius: 999px`) in a **deep brand-native tone** (e.g., deep charcoal `#111827` for clinical/tech hardware, deep forest green `#1E3A2F` for luxury gift art, berry/rose gradient `#9D174D → #DB2777` for vibrant playful gifts — always `>= 7:1` white text contrast) containing **3 overlapping circular store-specific photos** (`22px`, real finished products / real creator teams / real verified buyers — NEVER reuse generic avatars across different stores!) + **the #1 buyer objection buster for that exact niche** (`10.6px–11px` crisp white text). **NEVER invent fake customer counts like `100,000+` on a new store — always use 100% truthful promises.**
  4. **Row 3 (Rating + Brand-Harmonized 5 Stars + Niche Risk Reversal)**: Centered single line (`10.5px–11px` bold): `[Real Rating]` + **5 stars harmonized with the brand palette** (Trustpilot emerald `#00B67A` ONLY fits clinical/utility/tech brands; luxury gift brands use **warm antique gold `#C59B43`**; vibrant playful brands use **warm amber-gold `#F59E0B`**) + `|` + **`[Primary Niche Risk Reversal]`** + brand-matched shield-check icon.
* **Niche-Specific Checkout Objection & Palette Matrix (Customize Row 2 & Row 3 by Store Type — NEVER Generic)**:
  | Store Category | Brand-Fit Palette (Pill / Stars) | Peak Buyer Anxiety at Checkout | Row 2 Pill Copy + Real Thumbnails | Row 3 Risk Reversal |
  | :--- | :--- | :--- | :--- | :--- |
  | **Functional / Assistive Hardware** (e.g., example-dtc-store.com) | Deep Navy `#0F172A` / Trustpilot Green `#00B67A` | *"Will it actually work for me? Surprise duties/slow shipping?"* | 3 real user portraits + `100-Night Trial · Free UK Delivery` | `4.7/5 ★★★★★ \| 2-Year Warranty` |
  | **Luxury Personalized Physical Gifts** (e.g., example-dtc-store.com Art) | Forest Green `#1E3A2F` / Antique Gold `#C59B43` | *"Will the custom print look cheap or arrive damaged?"* | 3 real finished artwork photos + `Free Design Proof · Gallery Quality` | `4.9/5 ★★★★★ \| Damage-Free Replacement` |
  | **Custom Digital Video / Creator Services** (e.g., example-dtc-store.com) | Berry-Rose `#9D174D→#DB2777` / Warm Gold `#F59E0B` | *"Will real creators deliver before the birthday? What if I need a revision?"* | 3 real creator team portraits + `1–2 Day Express · Real Creators` | `4.8/5 ★★★★★ \| Free Revisions Included` |
* **Visual & Judge QA Gate**: Always render a `1×` (`300px` wide) preview on `#FFFFFF` and run Gemini 2.5 Flash ruthless CRO & Brand-Fit critique (`>= 8.5/10 APPROVED`) before uploading to Shopify `Content → Files`.
* **Checkout Editor Setting**: `Settings → Checkout → Customize → Logo → 300 px`, **Alignment = Center** (matches mobile & desktop seamlessly).

---

## 2.5 Upstream Mobile Funnel Gates (Mandatory Before Paid Ads)

1. **Post-CTA Sticky Mobile Buybar (NEVER Force on Screen 1)**: On mobile (`<=780px`), keep the sticky buybar **HIDDEN on Screen 1** (`r.bottom >= 0`) so cold traffic gets the full `~660px` real iPhone Safari / FB In-App Browser viewport to read hero + rating + H1 + value props without sales pressure. Show the sticky buybar (`Pack/Units + Price (per-unit) + Add to bag`) **ONLY AFTER the user scrolls PAST the main `#pdp-add` CTA** (`r.bottom < 0 && !drawerOpen`), and always lift any chat FAB (`>= 18px` clearance) so zero overlap occurs.
2. **Real-Browser Chrome Height QA (`390×660`, NOT `390×844`)**: Always test mobile Screen 1 at **`390×660`** (actual usable viewport inside real iPhone Safari / Instagram / Facebook In-App Browser after deducting notch + address bar + bottom toolbar), never just `390×844`.
3. **Compact UK/EU GDPR Cookie Banner**: In `Settings → Customer privacy → Cookie banner`, ALWAYS set Position = **Bottom full width** (Light theme) — NEVER Center modal, which blocks mobile screens and kills Meta Pixel LPV rates.

---

## 3. Standard 2: Free Native Shopify Basic Checkout Settings Checklist

Run through ALL 6 free settings on every new store before launching paid ads:

1. **One-Page Checkout (`Settings → Checkout → Customize`)**: Keep **One-page checkout** active (lowest form friction).
2. **Express Checkout Wallets (`Settings → Payments`)**: Enable **Shop Pay**, **Apple Pay**, **Google Pay**, and **PayPal** so mobile traffic converts with 1 tap.
3. **Color Palette & Order Summary (`Customize`)**:
   - Set Primary/Accent color to match your storefront CTA token (e.g., `#1D4ED8`);
   - Set **Order Summary → Background** to a soft neutral tint matching your storefront canvas (e.g., `#F7F5F0`) for visual continuity.
4. **Checkout Language Microcopy Hack (`Online Store → Themes → ... → Edit default theme content → Checkout & system`)**:
   - Upgrade dry default strings for free without apps:
     - Shipping section hint / method subtext → clarify dispatch & tracked delivery (e.g., *"Tracked & insured delivery · Dispatch in 24–48h"*);
     - Express checkout / Pay button / Guarantee labels → clear, reassuring language matching your PDP claims.
5. **Email & SMS Marketing Opt-ins (`Settings → Checkout → Marketing options`)**:
   - Enable Email + SMS opt-in checkboxes (keep compliant with local UK/EU GDPR vs. US rules; do NOT force illegal pre-checks in UK/EU) to feed abandoned checkout & post-purchase flows for free.
6. **Customer Contact & Guest Checkout (`Settings → Checkout`)**:
   - Allow **Guest Checkout** (never force account creation); require Email or Phone, enable **Address Autocomplete**.
7. **Thank You & Order Status Pages (Free Extensibility)**:
   - On Basic, you CAN add App Blocks to **Thank You** and **Order Status** pages (e.g., post-purchase attribution survey *"How did you hear about us?"* or one-click post-purchase upsell to lift AOV without adding checkout friction).

---

## 4. Standard 3: Upstream Cart Drawer Trust Sync (API-Automated)

Because Basic locks the Checkout form body, **the Slide-Out Cart Drawer is your highest-leverage trust staging ground**:
* Directly beneath the `#cart-checkout` primary CTA button, always render:
  1. Compact trust bar: `★★★★★ [Rating] · [Trial] · [Warranty]`
  2. Native `shop.enabled_payment_types` icons (`payment-icon` snippet)
* Also sync the matching standalone **Brand Header Logo** into the storefront header (`sections/*header*.liquid`) so Ad → PDP → Cart Drawer → Checkout share 100% visual continuity.

---

## 5. Verification Gate (Before Marking Any Store Launch-Ready)

- [ ] `1×` (`300px`) Checkout Trust Logo preview inspected & readable; uploaded to Shopify `Content → Files`;
- [ ] Storefront Header Logo & Cart Drawer trust bar verified live (`HTTP 200` + present in HTML);
- [ ] One-Page Checkout, Express Wallets, Guest Checkout, and Order Summary tint configured;
- [ ] Tested end-to-end on mobile (and Instagram In-App Browser before Meta Ads launch).
