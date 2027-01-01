---
version: 1.0.0
name: cross-sell-upsell-engine
description: "Recommend complementary and premium products at checkout, in cart, and post-purchase using purchase patterns, browsing history, and margin optimization"
category: marketing-growth
risk: medium
source: curated
date_added: "2026-03-12"
tags: [cross-sell, upsell, recommendations, aov]
triggers: ["increase average order value", "add product recommendations", "cross-sell", "upsell", "frequently bought together"]
tools: [claude-code, cursor, gemini-cli, copilot, codex-cli]
platforms: [shopify, woocommerce, bigcommerce, custom]
difficulty: intermediate
---

# Cross-Sell and Upsell Engine

## Overview

Cross-sells and upsells can increase order value in some catalogs, but results vary and are not automatically incremental. Choose placements and recommendation logic from customer needs, product compatibility, inventory, and measured evidence. Start with one bounded experiment and a holdout before expanding.

## When to Use This Skill

- When customers have relevant complementary products and you want to test whether recommendations improve incremental contribution margin
- When launching a new recommendation widget on PDP, cart, or checkout pages
- When replacing a generic "You may also like" carousel with affinity-based personalization
- When building a bundle builder or "complete the look" feature
- When wanting to A/B test recommendation placements

## Core Instructions

### Step 1: Choose the right tool for your platform

| Platform | Recommended Tool | Why |
|----------|-----------------|-----|
| **Shopify** | Rebuy (most powerful) or Frequently Bought Together | Rebuy uses AI-based recommendations with multiple placement types; FBT is simpler and cheaper for basic "people also bought" |
| **Shopify** | Verify current Rebuy app, Functions extension type, merchant plan, and checkout surface; discount functions and cart-transform functions have different capabilities |
| **WooCommerce** | WooCommerce built-in cross-sell/upsell + YITH WooCommerce Frequently Bought Together | WooCommerce has native upsell and cross-sell fields on every product; YITH adds the "FBT" widget |
| **BigCommerce** | Also Bought or Boost Commerce (App Marketplace) | Both integrate natively with BigCommerce product catalog |
| **Custom / Headless** | Rebuy API or Recombee | Both offer recommendation APIs; Rebuy integrates directly with Shopify/BigCommerce backends |

### Step 2: Decide on placement — start with one

| Placement | Evidence to collect | Primary guardrail |
|-----------|------------------|-----------------|-------------|
| Product page (below Add to Cart) | Moderate | Low | Yes — best starting point |
| Cart page (sidebar or bottom) | High | Low | Yes — high intent, low friction |
| Post-purchase page | High | None (order already placed) | Yes — zero risk to conversion |
| Checkout page | High | Medium-High | No — test this last; can hurt CVR |

**Recommendation**: start with product page + cart page. Add post-purchase after measuring results. Only add checkout recommendations if you have data showing they lift revenue without hurting CVR.

### Step 3: Set up recommendations on your platform

---

#### Shopify

**Using Rebuy (recommended for full-featured setup):**

1. Install Rebuy from the Shopify App Store
2. Go to **Rebuy → Smart Cart** to enable AI-powered cart recommendations — configure the number of products to show (2–3) and placement (cart drawer or cart page)
3. Go to **Rebuy → Product Page Widgets** to add a "Frequently Bought Together" widget below the Add to Cart button
4. Go to **Rebuy → Post-Purchase Offers** to add a one-click upsell on the order confirmation page
5. Rebuy uses Shopify's order history to compute co-purchase affinity automatically — no manual configuration needed
6. Create manual bundles in the currently supported vendor UI or catalog workflow; verify the present menu and permissions

**Using Frequently Bought Together (simpler, cheaper):**

1. Install from the Shopify App Store
2. The app automatically analyzes order history to suggest product pairs
3. Review generated bundle candidates in the current app UI and remove irrelevant or incompatible pairs
4. Configure the widget appearance to match your theme
5. Set a bundle discount (optional) — a margin-safe discount tested against a holdout

**For post-purchase upsells on Shopify:**
- Use **ReConvert** or **CartHook** for post-purchase one-click upsell pages
- These show immediately after checkout is completed but before the thank-you page

---

#### WooCommerce

**Using WooCommerce native cross-sells and upsells:**

1. Go to **WooCommerce → Products → [Edit any product]**
2. In the **Linked Products** tab, add:
   - **Upsells**: products to show on the product page as "You may also like" (higher-priced alternatives)
   - **Cross-sells**: products to show in the cart sidebar
3. WooCommerce shows cross-sells in the cart automatically — no additional plugin needed

**Using YITH WooCommerce Frequently Bought Together (free version available):**

1. Install from the WordPress plugin directory
2. Go to **YITH → Frequently Bought Together → General Settings** and configure the widget title and discount amount
3. On each product's edit page, go to the **FBT** tab and manually select companion products, or enable auto-recommendations
4. The widget appears below the Add to Cart button automatically

**For post-purchase upsells on WooCommerce:**
- Use **CartFlows** + **AutomateWoo** for post-purchase funnel pages
- Or use **WooFunnels / FunnelKit** which includes post-purchase upsell flows

---

#### BigCommerce

1. Install **Also Bought** from the BigCommerce App Marketplace
2. The app analyzes your order history and automatically generates "Customers Also Bought" recommendations
3. Configure placement (product page, cart page) and number of products shown in the app settings
4. For manual control: go to the product editor in BigCommerce Admin and use the **Related Products** feature to manually specify related items

---

#### Custom / Headless

Use Rebuy's API or Recombee for headless storefronts:

**Rebuy API (if your backend is Shopify/BigCommerce):**
```typescript
// Fetch recommendations from Rebuy for a given product
const response = await fetch(
  // Use the vendor's documented server-side SDK/authentication; do not put credentials in a URL.
  const response = await rebuyServerClient.getRecommendations({ productId, limit: 4 });
);
const { data } = await response.json();
```

**Build co-purchase recommendations from order data (only if no third-party tool):**
```typescript
// Compute product affinity from co-purchase frequency
// Run nightly — minimum 1,000 orders for meaningful signal
async function computeProductAffinity() {
  const orders = await db.orders.findAll({ where: { status: 'completed' }, include: ['lineItems'] });

  const coMatrix: Record<string, Record<string, number>> = {};
  for (const order of orders) {
    const productIds = [...new Set(order.lineItems.map((li: any) => li.productId))];
    for (let i = 0; i < productIds.length; i++) {
      for (let j = i + 1; j < productIds.length; j++) {
        const [a, b] = [productIds[i], productIds[j]].sort();
        coMatrix[a] = coMatrix[a] ?? {};
        coMatrix[a][b] = (coMatrix[a][b] ?? 0) + 1;
      }
    }
  }
  // Store results and filter to pairs with at least 3 co-purchases
  // Serve from a cached API endpoint with 1-hour TTL
}
```

### Step 4: Configure pricing and discount strategy

- **Bundle discounts**: a discount only when the post-discount contribution margin remains positive and a holdout shows incremental benefit
- **Upsell price range**: choose price points from product value, compatibility, customer research, and measured contribution margin; there is no universal percentage or 2× conversion cutoff
- **Checkout recommendations**: limit to 1–2 low-cost add-ons (under $30) — multiple recommendations at checkout increase abandonment
- **Post-purchase offers**: these can be higher-priced since the customer is already in a buying mindset

### Step 5: Measure results

Track these metrics weekly in your recommendation app's analytics:

| Metric | Target | Where to Find |
|--------|--------|---------------|
| Recommendation CTR | Establish a store-specific baseline; no universal target | Reconcile events to actual product additions and orders |
| Incremental orders/contribution | Estimate via randomized holdout, not an industry percentage | Refunds, returns, support and margin |
| Incremental contribution margin | Estimate with randomized holdout and order-level costs | Avoid comparing clickers with non-clickers (selection bias) |

## Best Practices

- **Exclude out-of-stock items from recommendations** — always — nothing is more frustrating than clicking a recommendation that is unavailable (Rebuy and most apps handle this automatically)
- **Start with a small relevant set** — test the number of options and monitor choice overload, accessibility, and conversion
- **Manual overrides for new products** — new SKUs have no purchase history; use curated recommendations where the vendor supports them, and review performance without assuming every app has the same override feature
- **Refresh auto-recommendations after seasonal changes** — purchasing patterns shift; review recommendations quarterly
- **Measure incrementality separately** — tag exposure and additions, then compare with a randomized holdout; attribution alone is not causal

## Common Pitfalls

| Problem | Solution |
|---------|----------|
| Checkout recommendations increase cart abandonment | A/B test before enabling; limit the number of offers based on evidence and accessibility; do not use a fixed price cap |
| Recommendations show the same product being viewed | Exclude the current product using a verified vendor setting or server-side rule |
| Cold start — no recommendations for new products | Add manual recommendations in your app's admin panel; pair new products with bestsellers |
| Recommendations irrelevant (e.g., suggest a phone case with a t-shirt) | Review auto-generated recommendations and block irrelevant pairs using a documented exclusion rule supported by the selected app |
| Bundle discount codes being shared publicly | Use a documented discount mechanism with explicit eligibility and clear terms; do not assume the recommendation app enforces stacking or redemption limits |

## Related Skills

- @predictive-personalization
- @customer-retention-engine
- @conversion-rate-optimization
- @loyalty-program-optimization
- @email-marketing-automation

## Privacy, fairness, inventory, and anti-dark-pattern controls

- Use only customer/product data the business is authorized to process, for a documented purpose and lawful basis. Minimize fields, retention, and cross-tenant access; provide applicable notice, consent, and opt-out controls.
- Do not infer or target sensitive traits, exploit vulnerable customers, or use protected-class proxies. Keep relevance and product compatibility ahead of margin; monitor disparate outcomes and customer feedback.
- Revalidate price, currency, availability, product compatibility, shipping restrictions, and discount eligibility at render and checkout. A stale recommendation must never create an order for unavailable stock or a different price.
- Do not preselect paid add-ons, hide recurring charges, invent scarcity, use fake countdowns, disguise advertising, or make rejecting an upsell harder than accepting it. Show total price and terms clearly.
- Keep vendor API credentials server-side. Use the vendor's current documented authentication mechanism; do not put secrets in URL query strings, browser bundles, analytics, or logs.
- Click-through rate and average order value among clickers are selection-biased. Measure incremental lift with a randomized holdout or other credible causal design, with guardrails for refunds, chargebacks, cancellations, support contacts, and long-term retention.
- There are no universal CTR, AOV-lift, or minimum-order thresholds. Set baselines, sample size, minimum detectable effect, and stopping rules from the store's traffic and economics.
