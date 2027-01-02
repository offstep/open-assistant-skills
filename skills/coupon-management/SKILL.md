---
version: 1.0.0
name: coupon-management
description: "Build a coupon system with percentage and fixed discounts, usage limits per customer, expiration dates, and bulk unique-code generation"
category: pricing-promotions
risk: high
source: curated
date_added: "2026-03-12"
tags: [coupons, discounts, promotions, validation, bulk-generation, promo-codes]
triggers: ["add coupon system", "create promo codes", "discount codes", "coupon validation", "bulk generate coupons"]
tools: [claude-code, cursor, gemini-cli, copilot, codex-cli, kiro, opencode]
platforms: [shopify, woocommerce, bigcommerce, custom]
difficulty: intermediate
---

# Coupon Management

## Overview

Coupon systems let merchants create promotional codes with configurable rules: percentage or fixed-amount discounts, minimum order requirements, usage limits per coupon or per customer, and expiration dates. Every major e-commerce platform includes a built-in coupon system — you almost never need to build one from scratch. This skill walks you through setting up coupon management on each platform and explains when to reach for an app or plugin for advanced requirements like bulk unique codes or campaign tracking.

## When to Use This Skill

- When adding promotional codes to a checkout flow for the first time
- When migrating from a simple discount field to a rule-based coupon engine
- When running marketing campaigns that require unique, single-use codes for each recipient
- When building an admin interface to create and monitor coupon performance
- When enforcing complex coupon rules such as product/category exclusions or customer segment restrictions

## Promotion economics and publication controls

- Treat coupon creation as a commercial change. Before configuring a live code, confirm the authorized offer, eligible products/customers, start/end time and timezone, redemption cap, stacking rules, channel, and accountable approver.
- Calculate the maximum liability and contribution-margin impact under realistic worst-case redemption, including free shipping, returns, taxes, and stacking with existing promotions.
- Generate codes in a disabled/draft state where supported. Test eligibility, expiry boundaries, per-customer limits, concurrency/race conditions, and redemption idempotency with test orders.
- Never publish, activate, distribute, or send a coupon based only on a request to design or implement it. Require explicit human approval of the exact offer and audience before activation or distribution.
- Do not export or expose bulk unique codes in public logs, source control, or unapproved marketing destinations.

## Core Instructions

### Step 1: Determine the merchant's platform and the right tool

| Platform | Built-in Capability | When to Add an App/Plugin |
|----------|-------------------|--------------------------|
| **Shopify** | Shopify Discounts — supports percentage, fixed amount, free shipping, BOGO; usage limits, expiry, minimum purchase | When you need bulk unique codes (Shopify supports import), customer-group-specific coupons, or loyalty integration (Smile.io, LoyaltyLion) |
| **WooCommerce** | WooCommerce Coupons — built into core; percentage, fixed cart, fixed product, free shipping types | When you need bulk unique code generation: WooCommerce Smart Coupons plugin; advanced rules: YITH WooCommerce Dynamic Pricing & Discounts |
| **BigCommerce** | Coupon codes built in — percentage, fixed amount, free shipping, free product types | When you need B2B-specific codes or advanced restrictions; BigCommerce app marketplace has options like Coupon Manager Pro |
| **Custom / Headless** | Must build — see Custom section below | N/A — you are building the system |

### Step 2: Set up standard coupons on your platform

---

#### Shopify

1. Go to **Discounts** in the Shopify admin sidebar
2. Click **Create discount** and choose the type:
   - **Amount off products** — percentage or fixed amount off specific products/collections
   - **Amount off order** — percentage or fixed amount off the entire cart
   - **Buy X get Y** — BOGO and bundle offers
   - **Free shipping** — removes shipping cost when code is applied
3. Configure the code:
   - Enter a code (e.g., `SUMMER20`) or click **Generate code** for a random one
   - Set **Minimum purchase requirements** (minimum subtotal or minimum quantity)
   - Set **Customer eligibility** — all customers, specific customer segments, or specific customers
   - Set **Maximum discount uses** — total uses and/or one use per customer
   - Set **Active dates** — start and optional end date
4. Click **Save discount**

**Bulk unique codes on Shopify:**
1. In the same Discounts screen, choose **Generate codes** instead of entering a single code
2. Set the quantity (up to 100 at a time from the UI; use the Shopify Admin API for larger volumes)
3. All generated codes share the same rules (discount value, expiry, usage limits)
4. Export the codes to CSV for use in your email marketing platform

**Shopify — supported discount customization:**
- Use Shopify Functions discount extensions where the merchant plan and current API support the required logic. Shopify Scripts has been retired; do not build new workflows on it.
- Access via **Apps → Script Editor** in your Shopify admin

---

#### WooCommerce

1. Go to **WooCommerce → Coupons → Add coupon**
2. Set the **Coupon code** (unique identifier customers type at checkout)
3. Under **General** tab:
   - **Discount type**: Percentage discount, Fixed cart discount, Fixed product discount
   - **Coupon amount**: The discount value
   - **Free shipping**: Toggle to make this code grant free shipping
   - **Coupon expiry date**: Date after which the code stops working
4. Under **Usage restriction** tab:
   - **Minimum spend**: Cart subtotal must exceed this amount
   - **Maximum spend**: Cart subtotal cannot exceed this amount
   - **Individual use only**: Cannot be combined with other coupons
   - **Exclude sale items**: Don't apply to already-reduced items
   - **Products** and **Exclude products**: Restrict or exclude specific products
   - **Product categories** and **Exclude categories**: Restrict or exclude by category
   - **Email restrictions**: Limit to specific customer emails
5. Under **Usage limits** tab:
   - **Usage limit per coupon**: Total number of times this code can be used
   - **Usage limit per user**: How many times a single customer can use it
6. Click **Publish**

**Bulk unique codes on WooCommerce:**
- Install **WooCommerce Smart Coupons** (premium extension; verify its current license, pricing, maintenance status, and compatibility before recommending it)
- Go to **WooCommerce → Smart Coupons → Generate Coupons**
- Set quantity, discount amount, expiry, and prefix — generates a CSV of unique codes
- Import or distribute via your email platform

---

#### BigCommerce

1. Go to **Marketing → Coupon Codes → Create Coupon Code**
2. Fill in:
   - **Code**: The code customers enter (or use the auto-generate button)
   - **Type**: Percentage off order, Dollar amount off order, Percentage off product, Dollar amount off product, Free shipping, Free product
   - **Discount amount**: The value
   - **Applies to**: All items, items from specific categories, or specific products
3. Under **Restrictions**:
   - **Minimum order**: Subtotal must exceed this amount
   - **Max uses**: Total redemptions allowed
   - **Max uses per customer**: Per-account limit
   - **Expiration date**: When the code stops working
4. Click **Save**

**Bulk codes on BigCommerce:**
Use the BigCommerce Promotions API (`Use the current BigCommerce Promotions API and confirm the supported promotion/coupon resource and API version.`) to generate codes programmatically, then export for distribution.

---

#### Custom / Headless

For headless stores, you need to build the validation and redemption logic. The key requirements are atomic redemption (prevent race conditions when two customers use the last available redemption simultaneously) and idempotent order processing.

```typescript
// Coupon validation at checkout
async type CouponValidation = {
  valid: boolean;
  discountMinorUnits: number;
  reason?: string;
};

// Pure eligibility calculation; call again inside the redemption transaction.
function validateCouponForOrder(coupon: Coupon, order: Order, now: Date): CouponValidation {
  if (!coupon.isActive) return { valid: false, discountMinorUnits: 0, reason: 'Coupon not applicable' };
  if (coupon.startsAt && now < coupon.startsAt) return { valid: false, discountMinorUnits: 0, reason: 'Coupon not applicable' };
  if (coupon.expiresAt && now >= coupon.expiresAt) return { valid: false, discountMinorUnits: 0, reason: 'Coupon not applicable' };
  if (coupon.usageLimit !== null && coupon.usageCount >= coupon.usageLimit) return { valid: false, discountMinorUnits: 0, reason: 'Coupon not applicable' };
  if (coupon.currency !== order.currency) return { valid: false, discountMinorUnits: 0, reason: 'Coupon not applicable' };
  if (coupon.minOrderMinorUnits !== null && order.subtotalMinorUnits < coupon.minOrderMinorUnits) return { valid: false, discountMinorUnits: 0, reason: 'Coupon not applicable' };
  if (!isEligibleOrder(coupon, order)) return { valid: false, discountMinorUnits: 0, reason: 'Coupon not applicable' };

  if (!Number.isSafeInteger(order.subtotalMinorUnits) || order.subtotalMinorUnits < 0) {
    return { valid: false, discountMinorUnits: 0, reason: 'Invalid order amount' };
  }
  let discountMinorUnits: number;
  if (coupon.type === 'percentage') {
    if (!Number.isFinite(coupon.value) || coupon.value <= 0 || coupon.value > 100) {
      return { valid: false, discountMinorUnits: 0, reason: 'Invalid coupon configuration' };
    }
    discountMinorUnits = Math.round(order.subtotalMinorUnits * coupon.value / 100);
    if (coupon.maxDiscountMinorUnits !== null) {
      discountMinorUnits = Math.min(discountMinorUnits, coupon.maxDiscountMinorUnits);
    }
  } else {
    if (!Number.isSafeInteger(coupon.valueMinorUnits) || coupon.valueMinorUnits <= 0) {
      return { valid: false, discountMinorUnits: 0, reason: 'Invalid coupon configuration' };
    }
    discountMinorUnits = coupon.valueMinorUnits;
  }
  return { valid: true, discountMinorUnits: Math.min(discountMinorUnits, order.subtotalMinorUnits) };
}

async function validateCoupon(
  rawCode: string,
  customerId: string,
  order: Order
): Promise<CouponValidation> {
  const code = rawCode.trim().toUpperCase();
  if (!/^[A-Z0-9-]{6,40}$/.test(code)) return { valid: false, discountMinorUnits: 0, reason: 'Coupon not applicable' };
  const coupon = await db.coupons.findOne({ code, is_active: true });
  if (!coupon) return { valid: false, discountMinorUnits: 0, reason: 'Coupon not applicable' };

  const result = validateCouponForOrder(coupon, order, new Date());
  if (!result.valid) return result;
  if (coupon.perCustomerLimit !== null) {
    const uses = await db.couponRedemptions.count({ couponId: coupon.id, customerId });
    if (uses >= coupon.perCustomerLimit) return { valid: false, discountMinorUnits: 0, reason: 'Coupon not applicable' };
  }
  // Preview only; redeemCoupon repeats every check under a transaction/row lock.
  return result;
}

// Atomic redemption — use inside the order creation transaction
async function redeemCoupon(
  tx: DbTransaction,
  input: { couponId: string; customerId: string; orderId: string; order: Order; now: Date }
): Promise<CouponRedemption> {
  // Enforce a unique (coupon_id, order_id) constraint for idempotent retries.
  const existing = await tx.couponRedemptions.findUnique({
    couponId: input.couponId,
    orderId: input.orderId,
  });
  if (existing) return existing;

  // The row lock serializes global and per-customer limit checks.
  const coupon = await tx.coupons.findForUpdate(input.couponId);
  if (!coupon) throw new Error('Coupon not applicable');

  const validation = validateCouponForOrder(coupon, input.order, input.now);
  if (!validation.valid) throw new Error('Coupon not applicable');

  if (coupon.perCustomerLimit !== null) {
    const uses = await tx.couponRedemptions.count({
      couponId: coupon.id,
      customerId: input.customerId,
    });
    if (uses >= coupon.perCustomerLimit) throw new Error('Coupon not applicable');
  }

  if (coupon.usageLimit !== null && coupon.usageCount >= coupon.usageLimit) {
    throw new Error('Coupon not applicable');
  }
  await tx.coupons.incrementUsageCount(coupon.id);

  return tx.couponRedemptions.create({
    couponId: coupon.id,
    customerId: input.customerId,
    orderId: input.orderId,
    discountMinorUnits: validation.discountMinorUnits,
    currency: input.order.currency,
    redeemedAt: input.now,
  });
}
```

**Bulk code generation for email campaigns:**

```typescript
import crypto from 'node:crypto';

function generateCode(prefix = 'PROMO', length = 10): string {
  const chars = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
  if (!Number.isInteger(length) || length < 8 || length > 32) throw new Error('Code length must be 8–32 characters');
  if (!/^[A-Z0-9-]{0,12}$/.test(prefix)) throw new Error('Invalid coupon prefix');
  return prefix + '-' + Array.from({ length }, () => chars[crypto.randomInt(chars.length)]).join('');
}

async function bulkGenerate(template: CouponTemplate, quantity: number): Promise<string[]> {
  if (!Number.isInteger(quantity) || quantity < 1 || quantity > 10_000) throw new Error('Quantity must be 1–10,000');
  const codes: string[] = [];
  let attempts = 0;
  const maxAttempts = quantity * 5;
  while (codes.length < quantity && attempts < maxAttempts) {
    attempts++;
    const batch = Array.from(
      { length: Math.min(500, quantity - codes.length) },
      () => generateCode(template.prefix)
    );
    const inserted = await db.coupons.insertMany(
      batch.map(code => ({ ...template, code, usage_limit: 1, per_customer_limit: 1 })),
      { onConflict: 'ignore' }
    );
    codes.push(...inserted.map(r => r.code));
  }
  if (codes.length !== quantity) throw new Error('Could not generate requested unique coupon codes');
  return codes;
}
```

## Best Practices

- **Normalize codes to uppercase** — store and compare codes in uppercase and trim whitespace to prevent "code not found" errors from minor formatting differences
- **Use single-use codes for targeted campaigns** — set usage limit to 1 per code when distributing unique codes via email to prevent sharing
- **Validate at order creation, not just at cart** — re-check coupon validity (expiry, usage limits) when the order is actually placed to handle race conditions
- **Soft-delete coupons** — deactivate rather than delete to preserve redemption history for accounting
- **Track discount abuse** — monitor abuse signals such as repeated code guessing, account cycling, unusual redemption velocity, and refund patterns; use proportionate rules and provide a review path rather than a fixed arbitrary threshold
- **Cap maximum discount amounts** — store a currency-specific cap in minor units and document the cap/rounding policy; any example amount is illustrative only

## Common Pitfalls

| Problem | Solution |
|---------|----------|
| Two customers redeem the last use simultaneously | Use atomic `UPDATE ... WHERE usage_count < usage_limit` and verify rowCount === 1 (custom builds); platforms handle this natively |
| Coupon still valid after order cancellation | Apply the documented cancellation/refund policy and verify the platform's behavior; do not automatically restore or consume a use without checking the redemption ledger |
| Per-customer limit bypassed with multiple accounts | Use proportionate anti-abuse signals only where necessary and lawful; do not require extra personal data such as phone numbers by default |
| Bulk-generated codes collide with existing ones | Use `INSERT ... ON CONFLICT DO NOTHING` and regenerate collisions until target quantity is met |
| Free-shipping coupon stacks with a percentage discount unexpectedly | Define your stacking policy explicitly; on Shopify, use the "Can be combined with" settings on each discount |

## Related Skills

- @discount-engine
- @price-rules-engine
- @ab-testing-pricing
- @loyalty-points-system
- @checkout-flow-optimization
