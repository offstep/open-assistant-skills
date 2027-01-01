---
version: 1.0.0
name: conversion-rate-optimization
description: "Systematically improve your store's revenue per visitor by auditing checkout drop-off, running heatmaps, and implementing CRO best practices"
category: marketing-growth
risk: safe
source: curated
date_added: "2026-03-12"
tags: [cro, conversion-rate, heatmap, funnel, checkout-optimization, a-b-testing, ux, analytics]
triggers: ["conversion rate optimization", "CRO audit", "improve checkout conversion", "heatmap analysis", "funnel optimization", "reduce checkout abandonment"]
tools: [claude-code, cursor, gemini-cli, copilot, codex-cli, kiro, opencode]
platforms: [shopify, woocommerce, bigcommerce, custom]
difficulty: intermediate
---

# Conversion Rate Optimization

## Overview

Conversion rate optimization (CRO) is the systematic process of increasing the percentage of visitors who complete a purchase. Before spending on tools or tests, run a structured audit using free platform analytics and a heatmap tool to identify where users actually drop off. Some issues can be corrected without an experiment, but the number and impact of fixes depend on the store's traffic, baseline, market, and evidence.

## When to Use This Skill

- When conversion or revenue-per-visitor metrics change and you need a structured diagnostic approach
- When preparing an A/B test backlog based on data rather than guesses
- When optimizing a newly launched checkout flow before scaling ad spend
- When post-redesign metrics show a conversion regression and root cause analysis is needed
- When stakeholders need a prioritized roadmap of CRO experiments

## Core Instructions

### Step 1: Install analytics and heatmap tools

| Tool | Cost | What It Shows |
|------|------|---------------|
| **Web analytics** | Verify current plan and consent setup | Funnel events, source/medium, revenue and conversion definitions |
| **Session replay / heatmaps** | Verify current vendor plan | Optional qualitative evidence; requires privacy review, consent, masking and retention controls |

Use the analytics already available and verify event quality first. Heatmaps and recordings are optional, privacy-sensitive tools; sample size and observation windows depend on traffic and the decision being made.

---

#### Shopify

1. Verify the current supported Shopify pixel/customer-events integration and merchant plan.
2. Configure GA4 through the supported integration and validate the ecommerce events in DebugView.
3. Verify checkout coverage, consent behavior, plan requirements, and sensitive-field masking before enabling any session-replay provider.
4. Do not paste arbitrary tracking scripts into checkout or assume a theme tag covers every checkout surface.

---

#### WooCommerce

1. Install the **MonsterInsights** plugin (free tier) — it connects WordPress to GA4 with ecommerce tracking built in
2. For heatmaps: install the **Microsoft Clarity** WordPress plugin (free, official) or **Hotjar** plugin
3. For funnel tracking: MonsterInsights shows checkout funnel steps in WordPress admin under **Insights → Reports → eCommerce**

---

#### BigCommerce

1. Go to **BigCommerce Admin → Advanced Settings → Analytics**
2. Add your GA4 Measurement ID under "Google Analytics"
3. For heatmaps: go to **Apps → Marketplace** and install Microsoft Clarity or Hotjar

---

### Step 2: Run a CRO audit — check these high-impact items first

Review your store against this checklist before running any A/B tests. These are the highest-ROI fixes:

**Checkout friction (fix these first):**
- [ ] Offer guest checkout where it fits the business and fraud/compliance requirements; measure the impact rather than assuming a universal lift
- [ ] Request only the contact details needed for fulfilment; an email address is not captured if the visitor never submits it, and marketing use requires the appropriate consent
- [ ] Express payment methods (Shop Pay, Apple Pay, Google Pay) appear above the fold on mobile
- [ ] Show shipping cost, taxes, delivery estimates, and restrictions as early and accurately as possible; measure their impact on checkout progression
- [ ] Return policy is visible on the checkout page or product page

**Product page friction:**
- [ ] Primary "Add to Cart" button is visible without scrolling on mobile
- [ ] Product images include multiple angles, lifestyle shots, and zoom capability
- [ ] Reviews/ratings are displayed on the product page
- [ ] Show low-stock messaging only when inventory is verified, current, and genuinely low; never invent scarcity

**Trust signals:**
- [ ] Serve checkout over HTTPS and verify certificate/security configuration; do not imitate browser security indicators
- [ ] Only show payment methods the store actually accepts and can process
- [ ] Money-back guarantee or return policy linked from product pages

### Step 3: Identify your highest drop-off step using platform analytics

---

#### Shopify

1. Open the current Shopify analytics reports and verify the available checkout/purchase-funnel report for the merchant's plan and store configuration
2. Confirm the report's actual step definitions, filters, attribution window, and timezone before interpreting drop-off
3. The step with the highest drop-off is your primary target

Also check:
- **Analytics → Reports → Sessions by landing page** — find which pages drive traffic but have low conversion
- **Analytics → Live View** — watch real-time sessions to understand user behavior

---

#### WooCommerce with MonsterInsights

1. Go to **WordPress Admin → Insights → Reports → eCommerce**
2. Review the checkout funnel: Product page → Cart → Checkout → Order Complete
3. High drop-off at "Cart → Checkout" suggests cart page issues; high drop-off at "Checkout → Order Complete" suggests checkout friction

---

#### GA4 (all platforms)

1. Use the current GA4 Purchase journey or Checkout journey report, depending on the question and events implemented
2. This shows the standard Google ecommerce funnel: View Item → Add to Cart → Begin Checkout → Purchase
3. Join analytics to recordings only where the provider supports privacy-safe matching and the user has the required consent; avoid exposing payment/contact fields

### Step 4: Review heatmaps and session recordings

After the observation window required by the decision and available traffic:

1. Open Microsoft Clarity or Hotjar
2. **Heatmaps**: look for rage clicks (red areas users click repeatedly) on product pages and checkout — these indicate user frustration
3. **Session recordings**: watch 10–20 sessions of users who reached checkout but did not purchase — identify specific friction points
4. **Click maps on product pages**: check for confusing affordances, but do not infer user intent from a heatmap alone

### Step 5: Prioritize experiments using ICE scoring

Before building an A/B test backlog, score each hypothesis:

| Hypothesis | Impact (1–5) | Confidence (1–5) | Ease (1–5) | ICE Score |
|-----------|-------------|-----------------|-----------|-----------|
| Enable guest checkout | 5 | 5 | 3 | 75 |
| Add Apple/Google Pay above fold on mobile | 4 | 4 | 4 | 64 |
| Show shipping cost on product page | 4 | 4 | 3 | 48 |
| Clarify delivery cost before checkout | 3 | 3 | 4 | 36 |

Use ICE only as a prioritization heuristic, document assumptions, and check for experiment interference. There is no universal safe number of simultaneous tests; isolate populations or use a designed factorial/experiment framework.

**A/B testing tools by platform:**

- **Shopify**: verify the current plan, checkout extensibility, app permissions, and experiment-provider compatibility before selecting a tool
- **WooCommerce**: verify the current plugin's maintenance, pricing, privacy, and compatibility with the installed WooCommerce version
- **All platforms**: compare current vendor pricing, traffic limits, statistical method, privacy controls, and integration requirements

### Step 6: Implement the highest-impact fixes

For Shopify stores, many of these are theme settings, not code changes:

- **Enable guest checkout**: Shopify Admin → Settings → Checkout → check "Allow customers to check out as guests"
- **Enable Shop Pay**: Shopify Admin → Settings → Payments → Enable Shop Pay
- **Show stock/delivery information** only when it is accurate, current, and useful; do not create fake scarcity or countdowns
- **Show accepted payment methods, clear return terms, contact information, and delivery promises** that the business can actually honor

## Best Practices

- **Fix drop-off at the worst-performing step first** — optimize the highest-volume drop-off before moving to smaller steps
- **Test guest checkout** when forced account creation is a measured friction point and guest orders are operationally acceptable
- **Surface trustworthy information near the payment form** — clear return policy, support contact, delivery terms, and payment methods the store actually accepts
- **Add express payment methods above the fold on mobile** — Shop Pay, Apple Pay, and Google Pay may reduce friction for eligible customers; measure completion and payment failures on the actual device mix
- **Set a minimum detectable effect before running a test** — run tests without a pre-calculated sample size leads to false positives
- **Use revenue per visitor, not just conversion rate** — sometimes a change increases CVR but reduces AOV

## Common Pitfalls

| Problem | Solution |
|---------|----------|
| A/B test shows conflicting results week over week | Use a fixed experiment duration based on statistical power calculation, not "when it looks significant" |
| High cart-to-checkout rate but low checkout completion | The drop-off is inside checkout — review the current commerce checkout analytics and GA4 Checkout journey events to identify the step, validating event coverage first |
| CRO changes improve CVR but reduce AOV | Track revenue per visitor, not just CVR |
| Heatmaps show rage clicks on non-clickable elements | Make these elements interactive (link product images to the product page) or remove the visual affordance |
| Funnel metrics inconsistent between GA4 and Shopify Analytics | Reconcile GA4 events with the commerce order ledger by transaction ID; investigate missing, duplicate, refunded, and consent-limited events rather than treating either count as universally complete |

## Experiment design, privacy, and evidence

- Define the primary metric, guardrail metrics (revenue per visitor, refunds, chargebacks, latency, accessibility, support contacts), unit of randomization, eligibility, minimum detectable effect, alpha/power, and sample-size method before launch.
- Check sample-ratio mismatch, bot/internal traffic, duplicate events, cross-device contamination, novelty effects, seasonality, and overlapping experiments. Do not repeatedly peek and stop when a p-value briefly crosses a threshold; use a predeclared fixed-horizon or valid sequential method.
- Report effect size and uncertainty, not only "winner/loser". If the sample is underpowered, call the result inconclusive rather than declaring no effect.
- Use session replay/heatmaps only after privacy review, consent/legal-basis review, sensitive-field masking, access controls, and retention limits. Never capture payment card fields, passwords, private messages, or unnecessary personal data.
- Google Optimize was sunset on September 30, 2023. Verify current experiment products and platform capabilities; do not recommend the retired service.
- GA4 Purchase journey uses implemented ecommerce events; a report does not create missing events. Validate `view_item`, `add_to_cart`, `begin_checkout`, `add_shipping_info`, `add_payment_info`, `purchase`, and `refund` where relevant.

## Related Skills

- @cart-abandonment-recovery
- @exit-intent-popups
- @cross-sell-upsell-engine
- @social-proof-widgets
- @marketing-attribution-dashboard

## References consulted for this review

- Google Analytics, Purchase journey report: https://support.google.com/analytics/answer/13128171
- Google Analytics, Recommended ecommerce events: https://support.google.com/analytics/answer/9267735
- Google Analytics, Google Optimize sunset: https://support.google.com/analytics/answer/12979939
