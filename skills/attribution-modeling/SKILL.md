---
version: 1.0.0
name: attribution-modeling
description: "Understand which marketing channels drive purchases by implementing multi-touch attribution models across UTM-tracked campaigns and channels"
category: data-analytics
risk: safe
source: curated
date_added: "2026-03-12"
tags: [attribution, multi-touch, marketing-analytics, utm, last-click, first-click, data-driven, channel-analysis]
triggers: ["attribution modeling", "multi-touch attribution", "marketing attribution", "channel attribution", "first touch vs last touch", "data-driven attribution", "marketing spend optimization", "UTM attribution"]
tools: [claude-code, cursor, gemini-cli, copilot, codex-cli, kiro, opencode]
platforms: [shopify, woocommerce, bigcommerce, custom]
difficulty: advanced
---

# Attribution Modeling

## Overview

Attribution modeling determines which marketing touchpoints receive credit for a conversion, enabling informed decisions about where to allocate ad spend. Every ad platform (Meta, Google, TikTok) reports attribution using its own model — typically claiming 100% credit — which means the sum of all platform-reported revenue routinely exceeds your actual revenue.

This skill guides you through setting up first-party attribution on your platform, comparing attribution models side by side, and using dedicated attribution tools that do this automatically without building custom pipelines.

## When to Use This Skill

- When marketing channels (Google Ads, Meta, email) each claim different shares of the same revenue
- When needing to make budget allocation decisions across acquisition channels
- When moving beyond last-click attribution to understand the full customer journey
- When building a marketing analytics report that compares channel performance under multiple attribution models
- When implementing first-party attribution to replace data lost from iOS tracking changes
- When affiliate, influencer, and paid search all contributed to the same order and each claims 100% credit

## Core Instructions

### Step 1: Determine your platform and choose the right attribution tool

| Platform | Recommended Tool | Why |
|----------|-----------------|-----|
| **Shopify** | **Triple Whale** or **Northbeam** | Both built specifically for Shopify DTC brands; pull order data via API, de-duplicate cross-platform attribution, and show first-party blended ROAS |
| **Shopify** (budget) | **Shopify Analytics** built-in attribution + UTM tracking | Free; shows last-click attribution by UTM source for all orders |
| **WooCommerce** | **Metorik** + GA4 attribution | Metorik adds UTM tracking to WooCommerce orders; GA4 provides data-driven attribution model |
| **BigCommerce** | **Rockerbox** or **Northbeam** | Both support BigCommerce via API integration; provide multi-touch attribution dashboards |
| **All platforms** (mid-market) | **Rockerbox** or **Affluent** | Platform-agnostic; pull ad spend from all channels and match to first-party order data |
| **Custom / Headless** | Build on **Segment** + **dbt** or use **Triple Whale's pixel API** | Capture touchpoints with Segment, store in warehouse, model attribution in dbt |

### Step 2: Set up UTM tracking correctly across all channels

Good attribution starts with consistent UTM parameters. Without them, some campaign visits may be classified as direct or unassigned; the proportion depends on channel mix, consent, redirects, and analytics configuration.

**UTM naming conventions to enforce across your team:**

| Parameter | Example | Rule |
|-----------|---------|-------|
| `utm_source` | `google`, `meta`, `klaviyo` | Always lowercase; never `Google` or `GOOGLE` |
| `utm_medium` | `cpc`, `email`, `social` | Standardized list; no custom variants |
| `utm_campaign` | `spring-sale-2026` | Consistent format across platforms |

**Platform-specific setup:**

- **Google Ads:** Enable auto-tagging (adds `gclid` automatically); also add UTM parameters under Campaign → Settings → Additional settings → Campaign URL options
- **Meta Ads:** Add UTM parameters under Ad Set → Website URL, or use Meta's URL parameters feature at the account level
- **Klaviyo:** Go to **Account → Settings → UTM Tracking** — enable automatic UTM appending for all email and SMS campaigns
- **Affiliates/influencers:** Generate unique UTM links per creator using a URL builder; track in a spreadsheet

### Step 3: Configure attribution in your chosen tool

---

#### Shopify

**Option A: Built-in Shopify Analytics (last-click, free)**

1. Go to **Analytics → Reports → Sessions over time**
2. Filter by **Referral source** to see which UTM sources drove sessions
3. Go to **Analytics → Reports → Sales by traffic source** for revenue by channel (last-click attribution)
4. Review the current Shopify attribution reports and their documented lookback windows; do not assume a fixed model or window across all report types.

**Option B: Triple Whale (recommended for DTC brands spending $50K+/mo on ads)**

1. Install **Triple Whale** from the Shopify App Store
2. Triple Whale's pixel fires on every page load, capturing the full click path before purchase
3. Go to **Triple Whale → Attribution** to see revenue under four models side by side: first-click, last-click, linear, and Triple Whale's own blended model
4. Connect your ad accounts (Meta, Google, TikTok) under **Integrations** — Triple Whale then compares your platform-reported ROAS against first-party-attributed ROAS
5. Use the **Summary Dashboard** for a daily view of true ROAS by channel

**Option C: Polar Analytics (mid-market, more affordable)**

1. Install **Polar Analytics** from the Shopify App Store
2. Connect ad accounts under **Integrations**
3. Polar provides first-party attribution with multiple models and a "blended ROAS" metric that accounts for all channels

---

#### WooCommerce

**Using Metorik + GA4**

1. Install **Metorik** (metorik.com) and connect to your WooCommerce store
2. Metorik captures UTM parameters on every order automatically — no additional plugin needed once configured
3. In Metorik, go to **Reports → UTM** to see orders and revenue by utm_source, utm_medium, and utm_campaign (last-click)
4. For multi-touch attribution, pair Metorik with **Google Analytics 4:**
   - Install GA4 via **Site Kit by Google** or **MonsterInsights** plugin
   - In GA4, go to **Advertising → Attribution**. Current reports offer data-driven attribution, paid and organic last click, and Google paid channels last click; first click, linear, time decay, and position-based models were deprecated in November 2023. Build custom alternatives in your warehouse if needed.
   - GA4 data-driven attribution does not use the stated 400-conversions-per-month activation threshold; Google Ads has separate data-volume recommendations.

**Alternative: WooCommerce Google Analytics plugin (free)**

- Tracks ecommerce events automatically; provides last-click channel attribution in GA4

---

#### BigCommerce

1. In BigCommerce, go to **Storefront → Script Manager** and add your attribution tool's pixel
2. **Rockerbox** (recommended): Installs via script; pulls BigCommerce orders via API to match to ad touchpoints; provides first-party attribution dashboard
3. Built-in BigCommerce analytics (**Analytics → Marketing**) shows traffic sources by last-click session; limited to top-level source/medium
4. For deeper analysis, connect BigCommerce to **Google Analytics 4** via the official BigCommerce GA4 integration in **Apps → Google**

---

#### Custom / Headless

For headless storefronts, capture touchpoints server-side and store them with orders. Then model attribution in a data warehouse:

**Step 1 — Capture UTM touchpoints on every visit:**

```typescript
// Client-side: capture and store UTM params in localStorage on every page load
function captureUTMTouchpoint() {
  const params = new URLSearchParams(window.location.search);
  if (!params.get('utm_source') && !params.get('gclid') && !params.get('fbclid')) return;

  const touchpoints = JSON.parse(localStorage.getItem('utm_touchpoints') || '[]');
  touchpoints.push({
    source: params.get('utm_source') ?? inferSource(document.referrer),
    medium: params.get('utm_medium') ?? 'organic',
    campaign: params.get('utm_campaign') ?? '(none)',
    touchedAt: new Date().toISOString(),
    landingPage: window.location.pathname,
  });
  // Keep a bounded number of consent-authorized touchpoints; use a documented TTL based on the property's configured lookback window
  localStorage.setItem('utm_touchpoints', JSON.stringify(touchpoints.slice(-10)));
}
```

**Step 2 — Attach touchpoints to the order at checkout:**

```typescript
// Send stored touchpoints with the order creation request
const touchpoints = JSON.parse(localStorage.getItem('utm_touchpoints') || '[]');
await createOrder({ ...orderData, marketingTouchpoints: touchpoints });
```

**Step 3 — Store and model attribution in your data warehouse:**

Export to BigQuery or Snowflake via **Fivetran** or **Stitch**, then build attribution models in **dbt**. Use a dbt package like `dbt-attribution` or write your own last-click, linear, and time-decay models against your orders + touchpoints tables.

### Step 4: Compare attribution models and act on the data

Run these comparisons monthly to guide budget decisions:

| What to compare | How to interpret |
|-----------------|-----------------|
| Platform ROAS vs. first-party ROAS | If platform ROAS is 5x but first-party is 2x, the channel is getting over-credited from view-through attribution |
| Last-click vs. a custom multi-touch model (if implemented outside GA4) | Channels that receive more credit under a custom multi-touch model may be assisting conversions credited elsewhere under last-click; this remains attribution, not causal proof |
| First-touch vs. last-touch | First-touch shows which channels drive awareness; last-touch shows which channels close sales |

**Rule of thumb:** If Meta and Google each claim more revenue than the order system records, expect attribution overlap, different lookback windows, modeled conversions, and duplicate event delivery. Reconcile by order ID and document the differences; a first-party tool does not automatically establish causal lift.

## Best Practices

- **Always compare multiple models** — no single attribution model is "correct"; the comparison reveals which channels are over/under-credited in your current setup
- **Use first-party event data responsibly** — server-side delivery can improve reliability, but it does not bypass consent or make identifiers anonymous
- **Standardize UTM naming conventions strictly** — `utm_source=google` and `utm_source=Google` are treated as different channels; enforce lowercase and a controlled vocabulary
- **Use the configured lookback window** — choose it from the property's actual setting and observed purchase cycle; run sensitivity analysis instead of assuming 30 days is universal
- **Reconcile attributed revenue with actual orders** — document unassigned, consent-limited, refunded, cancelled, and modeled orders; do not force totals to match
- **Report blended ROAS (total revenue / total ad spend) alongside channel ROAS** — blended ROAS is harder to manipulate and gives a true picture of overall marketing efficiency

## Common Pitfalls

| Problem | Solution |
|---------|----------|
| Total platform-reported revenue exceeds actual revenue | Investigate overlapping windows, view-through credit, modeled conversions, duplicate events, refunds, and different eligibility rules; reconcile by order ID and document residual differences |
| A large share of orders show as "direct" or "none" | Audit UTMs, redirects, consent, cross-domain tracking, and channel configuration; do not assume a universal dark-traffic percentage |
| UTM parameters stripped by redirect domains | Test your redirect URLs; some URL shorteners strip UTM params — use Google's URL builder and verify parameters survive |
| Attribution shows email with very low credit | Inspect the touchpoint path and compare the current GA4 models or a clearly labelled custom warehouse model; do not refer to deprecated GA4 first-click reports |
| iOS privacy changes reduced Meta attribution accuracy | Use Meta's Conversions API (CAPI) integration — Klaviyo and Triple Whale both support CAPI to send server-side conversion events back to Meta |

## Attribution limits, privacy, and current platform behavior

- Attribution is not causal lift. It assigns credit under a model; use randomized holdouts, geo experiments, or other incrementality designs before claiming that a channel caused additional sales or reallocating major budgets.
- Google Analytics 4 currently offers data-driven attribution, paid and organic last click, and Google paid channels last click in its attribution reports. First click, linear, time decay, and position-based models were deprecated in November 2023; implement custom models in a warehouse if needed and label them as custom, not GA4 report options.
- GA4 data-driven attribution does not have the stated 400-conversions-per-month activation threshold. Google Ads has separate data-volume recommendations; do not conflate the products.
- GA4 key-event lookback windows are configurable and defaults vary by event type. Document the property's actual setting and analyze sensitivity to alternative windows.
- Do not assert a universal share of direct/dark traffic or that attributed revenue must equal total revenue. Report unassigned/consent-limited traffic, deduplication, refunds, cancellations, and modeled data explicitly.
- Capture UTM/click touchpoints only under the appropriate consent and lawful basis. Use bounded retention, avoid sensitive data, secure server-side association to orders, and validate browser-supplied values.
- Treat first-party identifiers, click IDs, IP addresses, device IDs, and hashed contact details as potentially personal data; hashing is not anonymization. Respect deletion, consent withdrawal, retention, and regional transfer requirements.

## Related Skills

- @influencer-tracking
- @affiliate-program
- @sales-reporting-dashboard
- @customer-analytics
- @ab-testing-ecommerce
