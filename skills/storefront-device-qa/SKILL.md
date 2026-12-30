---
name: storefront-device-qa
description: Mandatory multi-engine (iOS Safari/WebKit + Android Chrome/Chromium), multi-device QA for any Shopify/DTC storefront before declaring work done, publishing, or running ads. Auto-discovers every page type from sitemap.xml, audits build defects, trust signals and UI on 7 device profiles, and outputs a Blocker/Major/Minor report with screenshots. Use after ANY theme/page change, and when asked to "test on mobile", "check all pages", "QA the site", or "is it ready".
---

# Storefront Device QA (Antigravity + Codex)

## 1. Hard rules
1. **Never say "verified" from one Chrome viewport or raw full screen height (`390×844` / `412×915`).** Real iPhone Safari, Android Chrome, and Facebook/Instagram In-App Browsers eat `130px–184px` for status bars, notches, and address/tool bars. Every sign-off run MUST test **WebKit (iPhone Safari + Meta iOS IAB)** AND **Chromium (Samsung + Pixel Chrome + Meta Android IAB)** at **REAL CHROME-SUBTRACTED USABLE HEIGHTS** (`storefront_qa.py` now enforces this automatically and wraps realistic OS browser shells around every mobile screenshot!).
2. **Cover every page type, not just the page you edited**: home, each product, collections, content pages, cart, search, policy pages. The script gets them from `/sitemap.xml` automatically.
3. **Zero-Pollution QA**: `storefront_qa.py` automatically blocks `facebook.com/tr`, `connect.facebook.net`, `clarity.ms`, and `/heatmap/beacon` so QA never pollutes live Meta Ads or VPS heatmaps.
4. **Scroll the whole page before checking** AND **click through every PDP carousel slide (`1→N`)** on both Desktop and Mobile.
5. **Blockers must be fixed before you report done.** Majors go into the reply as a fix list. Do not hide them.
6. **ALWAYS inspect the phone-framed screenshots WITH YOUR OWN EYES (`read_file`) AND run a data-backed Gemini visual/CRO judge** on at least: **iPhone 15 Safari (`390×660`)**, **iPhone SE (`375×548`)**, **Samsung S24 Chrome (`360×640`)**, **Pixel/Android FB IAB (`412×740`)**, and **Desktop (`1440×900`)**. Never trust JSON-only checks without looking at the pixels!

## 2. Run it
```powershell
python "<workspace-path>" --config <project>\ops\qa\<site>.qa.json --pages 12
# quick check of pages you just edited across mainstream iPhone + Android + Meta IAB:
python "<workspace-path>" --config <cfg> --urls https://site.com/products/x --devices ios_safari_iphone15_390x660,ios_safari_iphone_se_375x548,ios_fb_inapp_iphone15_390x690,android_chrome_samsung_s24_360x640,android_chrome_pixel8_412x755,android_fb_inapp_412x740
```
Config (per site, minimal): `{"base_url": "https://site.com", "extra_urls": ["/cart", "/search?q=x"], "trust": {"hide_low_review_count_under": 50}}`. Any key in `DEFAULT_CFG` (CTA selectors, payment-icon selectors, placeholder phrases, policy links) can be overridden.

Output: `qa-runs/<timestamp>/report.md` + `report.json` + `shots/<page>__<device>.png` (real-chrome-subtracted viewport wrapped in realistic iOS Safari / Android Chrome / Meta IAB shell) and `__full.png` (full page). Exit code 1 if any Blocker.

## 3. Mainstream Real-Chrome-Subtracted Device Matrix (8 Profiles)
| Label | Engine | Usable Viewport | Represents (Real Browser Chrome Deducted) |
|---|---|---|---|
| `ios_safari_iphone15_390x660` | WebKit | `390×660` | Mainstream iPhone 14/15/16 Safari (deducts Dynamic Island + bottom URL/toolbar) |
| `ios_safari_iphone_se_375x548` | WebKit | `375×548` | Smallest common iPhone SE Safari — worst case for above-the-fold clipping |
| `ios_fb_inapp_iphone15_390x690` | WebKit | `390×690` | iPhone Facebook / Instagram In-App Browser (primary Meta Ads landing surface) |
| `android_chrome_samsung_s24_360x640` | Chromium | `360×640` | Mainstream compact Android (Samsung Galaxy S23/S24 Chrome) |
| `android_chrome_pixel8_412x755` | Chromium | `412×755` | Mainstream large Android (Pixel 7/8 Chrome) |
| `android_fb_inapp_412x740` | Chromium | `412×740` | Android Facebook / Instagram In-App Browser |
| `desktop_chrome_1366` | Chromium | `1366×768` | Most common laptop |
| `desktop_safari_1440` | WebKit | `1440×900` | Mac Safari / Desktop |

## 4. What it checks (and severity)
**Build / layout — Blocker**: horizontal overflow (names the element), broken images, HTTP 4xx/5xx page, placeholder/draft text (`lorem`, `TODO`, `upload the approved`...), template leaks (`Liquid error`, `undefined`, `NaN`, `Translation missing`), **mixed currencies on one page** (e.g. £ prices next to a $ instalment line), no primary CTA on a product page.
**Build — Major**: stretched/squashed images, JS console errors from the store's own code, failed store/CDN requests, missing H1.
**UI — Major**: mobile tap targets under 40px, more than 3 text blocks under 12px on mobile, primary CTA under 44px tall, floating elements overlapping (chat bubble vs sticky buy bar vs cookie banner).
**Trust — Major/Minor**: no star rating near title, review widget not rendered, fewer than 3 payment icons or icons wrapping to 2 rows, no guarantee/trial/refund wording on PDP, visible "Sold out" buttons, footer missing refund/shipping/privacy/terms links, no contact method, low review count shown above the fold.

## 5. What the script cannot judge — check by eye on the screenshots
- Does the first mobile screen show **image → title → rating → price → CTA** without scrolling past unrelated blocks?
- Are trust elements **native-looking** (Shopify-style payment row, real avatar, verified tick) rather than home-made boxes?
- Is each gallery image information-rich (benefit callouts) rather than a bare product shot?
- Are icons one consistent style (same stroke width, same container), no emoji/Unicode ticks?
- Do people photos follow `real-human-portrait-protocol` (no pure text-to-image faces)?
- Is copy specific (pain point + mechanism) rather than "great product"?

## 6. Reporting template
"Ran storefront-device-qa: N pages × 7 devices (WebKit + Chromium). Blockers: X (all fixed / list). Majors: list. Screenshots checked: list. Not covered: real-device Safari toolbar + in-app browsers — please open <url> on your phone once."
