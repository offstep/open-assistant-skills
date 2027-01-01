---
version: 1.0.0
name: buy-now-pay-later
description: "Offer Klarna, Afterpay, or Affirm installment payments at checkout to reduce purchase hesitation and increase average order value"
category: payments-checkout
risk: critical
source: curated
date_added: "2026-03-12"
tags: [bnpl, klarna, afterpay, affirm, buy-now-pay-later, installments, financing]
triggers: ["buy now pay later", "BNPL", "Klarna integration", "Afterpay integration", "Affirm integration", "pay in installments", "split payment"]
tools: [claude-code, cursor, gemini-cli, copilot, codex-cli, kiro, opencode]
platforms: [shopify, woocommerce, bigcommerce, custom]
difficulty: intermediate
---

# Buy Now, Pay Later (BNPL)

## Overview

Buy Now, Pay Later (BNPL) lets eligible shoppers finance purchases through provider-specific installment or pay-later products. Pay-in-four may be interest-free, while longer financing can carry APR or fees. Conversion and AOV effects vary by merchant and must be measured; provider integrations, merchant eligibility, and supported markets differ by platform and country.

## When to Use This Skill

- When the merchant has evidence that financing options may address a real checkout barrier and the economics/compliance support them
- When analytics show customers abandoning checkout at the payment step due to price
- When competitors offer BNPL and it is becoming a category expectation (fashion, electronics, furniture)
- When adding BNPL to an existing Stripe integration (Klarna and Afterpay are available as Stripe payment methods)

## Core Instructions

### Step 1: Determine your platform and choose the right BNPL approach

| Platform | Recommended Approach | Notes |
|----------|---------------------|-------|
| **Shopify** | Check Shop Pay Installments eligibility and supported third-party providers | Availability depends on merchant entity, customer country, currency, plan, and provider terms; Shop Pay Installments is not universally available |
| **WooCommerce** | Verify the provider's current official gateway/plugin for the merchant's country | Check compatibility, support status, fees, and current API credentials before installation |
| **BigCommerce** | Check current marketplace/provider integrations | App availability and eligibility vary by provider and market |
| **Custom / Headless** | Use Stripe or the provider's current SDK where supported | Verify account, country, currency, amount, API version, and return/redirect requirements; provider eligibility is not universal |

**Provider comparison:**

| Provider | What to verify before enabling |
|----------|-------------------------------|
| Klarna | Supported country, product type, APR/fees, merchant fee, currency, order range, refund process, and current integration |
| Afterpay / Clearpay | Supported market, pay-in-four terms, merchant fee, eligibility limits, refunds, and settlement |
| Affirm | Supported market, monthly financing APR/terms, merchant fee, eligibility, credit disclosures, and refunds |

Merchant fees are separate from consumer APR. Obtain the current signed merchant agreement and exact customer offer; do not use static rates or order ranges from this skill.

### Step 2: Enable BNPL on your platform

---

#### Shopify

**Option A: Via Shopify Payments (recommended)**

1. Confirm the merchant entity and customers meet the current Shop Pay Installments eligibility rules.
2. In Shopify admin, go to **Settings → Payments → Shopify Payments → Manage → More actions → Manage payment methods**.
3. Under Shop Pay, select **Shop Pay Installments** if it is available, then save. Other providers require their own supported integration and eligibility.
4. Add provider-approved messaging only if the app is currently supported for the merchant's region, theme, and Shopify plan; do not imply that it enables the payment method

**Option B: Install the provider's Shopify app directly**

- Klarna: Install **Klarna Payments** from the Shopify App Store
- Afterpay: Install **Afterpay** from the Shopify App Store
- Affirm: Install **Affirm** from the Shopify App Store

Each provider's onboarding and checkout integration differs. Review permissions, fees, supported countries/currencies, data sharing, refunds, and the merchant agreement before activating.

**Adding installment messaging to product pages (Shopify):**

If the current provider app exposes a supported theme app block, add it through the theme editor and preview all supported variants; do not inject undocumented scripts or hard-code installment claims. Display only the exact provider-approved installment amount and disclosures for the customer's market and offer; do not label all financing as interest-free.

---

#### WooCommerce

**Klarna:**
1. Install the **Klarna Payments for WooCommerce** plugin from WordPress.org or the WooCommerce Marketplace
2. Go to **WooCommerce → Settings → Payments → Klarna Payments** and enter your Klarna API credentials
3. Enable the payment method and configure which Klarna products to offer (Pay Now, Pay Later, Slice It)
4. For product page messaging, install the **Klarna On-Site Messaging for WooCommerce** plugin and add your Client ID

**Afterpay:**
1. Install the **Afterpay Gateway for WooCommerce** plugin
2. Go to **WooCommerce → Settings → Payments → Afterpay** and enter your Merchant ID and Secret Key (from your Afterpay merchant portal)
3. Configure the limits from the merchant's current Afterpay/Clearpay agreement and API response; do not hard-code historical ranges
4. Enable the on-site messaging widget to show installment amounts on product pages

**Affirm:**
1. Install the **Affirm Gateway for WooCommerce** plugin
2. Go to **WooCommerce → Settings → Payments → Affirm** and enter your Public API Key and Private API Key (from your Affirm merchant portal)
3. Set thresholds from the current Affirm merchant agreement and eligibility response; do not hard-code a generic minimum

---

#### BigCommerce

1. Go to **Apps → Marketplace** and search for Klarna, Afterpay, or Affirm
2. Install the provider's app and follow the in-app setup wizard — you will need your merchant account credentials from the provider's portal
3. The app automatically adds the BNPL payment method to your checkout and can add product page messaging
4. Configure eligibility amounts in the app settings to match the provider's supported range

---

#### Custom / Headless

**Via Stripe (recommended — enables Klarna and Afterpay with no separate SDK):**

```javascript
// Server: include BNPL methods on the payment intent
const paymentIntent = await stripe.paymentIntents.create({
  amount: orderTotalInCents,
  currency: 'usd',
  payment_method_types: ['card', 'klarna', 'afterpay_clearpay'], // Include only methods enabled for this Stripe account, country, currency, and amount.
  metadata: { order_id: orderId },
});
```

On the client, use Stripe's `PaymentElement` — it displays only payment methods configured and eligible for this Stripe account, country, currency, and order; verify the final methods server-side:

```jsx
import { PaymentElement } from '@stripe/react-stripe-js';

function CheckoutForm() {
  return (
    <form>
      <PaymentElement options={{ layout: 'tabs' }} />
      {/* Tabs render: Card | Klarna | Afterpay based on eligibility */}
    </form>
  );
}
```

**Adding installment messaging to product pages (headless):**

Klarna provides a web component for price messaging. Load the Klarna script and add the component:

```html
<!-- Load Klarna's on-site messaging library -->
<script async src="https://js.klarna.com/web-sdk/v1/klarna.js"
  data-client-id="YOUR_KLARNA_CLIENT_ID">
</script>

<!-- Display "4 payments of $X" on the product page -->
<klarna-placement
  data-key="credit-promotion-auto-size"
  data-locale="en-US"
  data-purchase-amount="9999">
  <!-- Amount in cents: 9999 = $99.99 -->
</klarna-placement>
```

Afterpay provides a similar web component:

```html
<afterpay-placement
  data-locale="en_US"
  data-currency="USD"
  data-amount="99.99"
  data-size="sm">
</afterpay-placement>
```

### Step 3: Verify eligibility rules are enforced

Eligibility depends on provider, merchant account, customer, country, currency, and order. The Payment Element may filter options, but verify the final provider response and never assume a client display proves approval. Test provider eligibility in sandbox using eligible/ineligible amounts, country, currency, and customer profiles. Verify the server-side provider response; a hidden or visible client option is not proof of approval.

## Best Practices

- **Check Shopify eligibility first** — Shop Pay Installments requires an eligible merchant entity and customer/checkout market; other providers use separate integrations
- **Show approved installment messaging only where eligible** — test incremental contribution margin and ensure disclosures are accurate
- **Show BNPL only for provider-confirmed eligible offers** — validate amount, country, currency, customer, and merchant status server-side
- **Monitor provider fees and settlement** — use the merchant agreement, not a generic fee estimate, and model refunds, chargebacks, and payout timing
- **Display exact approved terms** — show the schedule, APR/fees, due dates, and required provider disclosures returned for the offer; use 'interest-free' only when that specific offer says so

## Common Pitfalls

| Problem | Solution |
|---------|----------|
| BNPL option not appearing at checkout | Check that the order amount is within the provider's eligible range; verify the API credentials in the plugin/app settings are for the correct environment (live vs. sandbox) |
| BNPL appearing for ineligible order amounts | Verify server-side provider eligibility and configured country/currency/order constraints; do not rely solely on the Payment Element |
| Product page messaging not updating when variant price changes | Klarna and Afterpay web components read the `data-purchase-amount` attribute; update this attribute in JavaScript when the price changes |
| Customers confused about BNPL terms | Link to the provider's "How it works" page in the messaging widget; each provider has compliant messaging templates you must follow |
| Higher dispute rate with BNPL orders | BNPL disputes go through the provider (Klarna, Afterpay), not your payment processor; ensure your fulfillment process creates clear tracking and delivery confirmation |

## Credit, disclosure, and financial-action safeguards

- BNPL is a credit product, not simply a payment button. Pay-in-four plans may be interest-free, while longer financing can carry APR or fees. Late charges, credit checks, credit reporting, and repayment terms vary by provider, offer, market, and customer eligibility. Never describe every BNPL plan as interest-free.
- Provider markets, merchant eligibility, consumer eligibility, supported currencies, order limits, fees, APR, settlement, and refunds vary and change. Obtain current terms from the provider/merchant agreement and show the exact customer-facing offer; do not rely on static fee/range tables or universal AOV thresholds.
- Merchant processing fees and consumer APR are different things. Do not place an APR in a merchant-fee column or compare a consumer financing rate with card-processing fees.
- Shopify Shop Pay Installments is limited to eligible merchant entities and customers in supported markets; current Shopify documentation lists the US, Canada, UK, and Australia (early access), with country/currency/entity requirements. Do not claim that Klarna and Afterpay are universally built into Shopify Payments.
- Payment-method activation, plugin installation, checkout changes, and financing advertisements are consequential financial/commercial actions. Obtain explicit merchant authorization and legal/compliance review for the applicable jurisdiction before enabling them.
- The lender/provider makes the credit and eligibility decision. Do not infer approval, override eligibility, target vulnerable consumers, or encourage borrowing. Display the exact APR, fees, installment schedule, due dates, and provider disclosures supplied for that offer.
- Returns, cancellations, refunds, chargebacks, and disputes must be reconciled with the BNPL provider and the merchant's order system. Do not assume a merchant refund automatically cancels the customer's loan or scheduled installments.
- Conversion/AOV uplift is not guaranteed. Evaluate incremental contribution margin after provider fees, refunds, returns, disputes, and operational costs; do not optimize only for gross AOV.
## Related Skills

- @stripe-integration
- @checkout-flow-optimization
- @paypal-integration
- @cart-logic
