---
version: 1.0.0
name: cart-abandonment-recovery
description: "Win back shoppers who leave items in their cart by setting up timed email, SMS, and push sequences with escalating incentives to complete their purchase"
category: marketing-growth
risk: safe
source: curated
date_added: "2026-03-12"
tags: [cart-abandonment, email, sms, push-notifications, recovery, incentive, retargeting, conversion]
triggers: ["cart abandonment", "abandoned cart recovery", "recover abandoned carts", "cart recovery emails", "abandonment sequence"]
tools: [claude-code, cursor, gemini-cli, copilot, codex-cli, kiro, opencode]
platforms: [shopify, woocommerce, bigcommerce, custom]
difficulty: intermediate
---

# Cart Abandonment Recovery

## Overview

Cart abandonment is common, but its rate and recoverability vary by store, device, channel, and measurement method. A recovery flow may use email, SMS, or push only where permitted; choose timing, frequency, and incentives from controlled tests and customer consent. Suppress messages as soon as an order is confirmed.

This skill guides you through setting up cart abandonment recovery on your specific platform, choosing the right tools, and configuring the sequence for maximum revenue recovery without training customers to abandon on purpose.

## When to Use This Skill

- When the store's measured checkout abandonment is materially above its own comparable baseline
- When launching a new store and prioritizing quick revenue recovery
- When adding SMS or push channels to an existing email-only abandonment flow
- When the current flat-discount abandonment email is training customers to abandon intentionally
- When needing to differentiate recovery strategy by cart value or customer segment
- When A/B testing incentive timing (immediate vs. 24h vs. 48h discount reveal)

## Core Instructions

### Step 1: Determine the merchant's platform and recommend the right tool

Ask which platform the store runs on. The setup is completely different depending on the platform:

| Platform | Recommended Tool | Why |
|----------|-----------------|-----|
| **Shopify** | Klaviyo (free up to 250 contacts) or Shopify's built-in abandoned checkout emails | Klaviyo has deep Shopify integration, tracks cart events automatically, and supports email + SMS in one tool |
| **WooCommerce** | AutomateWoo ($99/yr) or CartFlows + FluentCRM | AutomateWoo hooks directly into WooCommerce cart events; CartFlows adds funnel recovery |
| **BigCommerce** | Klaviyo or Omnisend | Both integrate natively with BigCommerce cart events |
| **Magento** | Dotdigital (bundled with Adobe Commerce) or Klaviyo | Dotdigital is the default marketing automation for Magento; Klaviyo works for open-source Magento |
| **Custom / Headless** | Klaviyo (via API) or build a custom sequence with BullMQ + SendGrid | Use Klaviyo's Track API to send cart events, then build flows in their visual editor |

### Step 2: Set up the recovery sequence

A testable starting sequence may begin with a factual reminder and add incentives only if margin and consent rules permit; no timing is universally optimal:

**Message 1 — Reminder (1 hour after abandonment)**
- Channel: Email
- Content: Show the cart items with images + prices, a "Complete your purchase" button
- No discount — most recoveries happen here without incentive

**Message 2 — Social proof or urgency (4–6 hours)**
- Channel: Push notification or email
- Content: Use social proof or low-stock copy only when live, auditable data supports the exact claim
- Still no discount

**Message 3 — Small incentive (24 hours)**
- Channel: Email
- Content: Offer only a merchant-approved incentive calculated from contribution margin and customer eligibility
- If an incentive is approved, use a unique code with the actual approved expiry and stacking rules

**Message 4 — Final push (48 hours)**
- Channel: SMS (only if opted in)
- Content: Send a truthful reminder with a valid checkout link; do not claim the cart expires unless the platform actually expires it
- This is the last message. Stop after this.

> **Set a channel-specific frequency cap.** Determine the number and timing of messages through controlled tests, consent rules, complaint/unsubscribe rates, and customer-experience guardrails.

### Step 3: Platform-specific setup

---

#### Shopify

**Option A: Built-in abandoned checkout emails (free, basic)**

1. Open the abandoned checkout re-engagement automation in the **Shopify Messaging** app and opt in where available.
2. Review the default audience (Shopify's current template defaults to customers subscribed to marketing), delay, and email content.
3. Verify the exact sales channel and checkout types supported; legacy Settings → Checkout email controls may remain during migration.

Check the current Shopify Messaging automation capabilities and plan/channel eligibility; feature limits change, so do not assume a fixed email count or Plus-only boundary.

**Option B: Klaviyo (recommended for multi-step flows)**

1. Install Klaviyo from the Shopify App Store
2. Klaviyo automatically syncs with Shopify and tracks `Checkout Started` events
3. In Klaviyo, go to **Flows → Create Flow → Abandoned Cart** (use their pre-built template)
4. Configure the sequence:

```
Trigger: "Checkout Started" event
  ↓
Wait 1 hour → Check: "Has Placed Order since starting flow?" → If no:
  ↓
Email 1: Cart reminder (no discount)
  ↓
Wait 4 hours → Check: "Has Placed Order?" → If no:
  ↓
Email 2: Urgency/social proof
  ↓
Wait 20 hours → Check: "Has Placed Order?" → If no:
  ↓
Email 3: Include discount code (use Klaviyo's coupon block — creates unique single-use Shopify discount codes)
  ↓
Wait 24 hours → Check: "Has Placed Order?" → If no:
  ↓
SMS 4 (only to SMS-consented contacts): Final reminder with discount
```

5. To segment by cart value: add a **Conditional Split** on `$value` of the checkout event:
   - Use a margin- and segment-based threshold approved by the merchant; these dollar thresholds are examples only
6. To protect VIP customers from discounts: add a Split on **Customer Lifetime Value** or **Total Orders** — skip the discount step for repeat buyers

**Shopify Flow (Plus only) — auto-tag for advanced routing:**

```liquid
Trigger: Checkout abandoned
Condition: Cart total > 200
Action: Add customer tag "high-value-abandoner"
```

Then use this tag in Klaviyo to route high-value abandoners to a VIP recovery sequence.

---

#### WooCommerce

**Option A: AutomateWoo (recommended)**

1. Install and activate the AutomateWoo plugin
2. Go to **AutomateWoo → Workflows → Add Workflow**
3. Set the trigger to **"Cart Abandoned"**
4. Configure timing and actions:

```
Workflow 1: Cart Reminder
  Trigger: Cart Abandoned
  Timing Rule: Wait 1 hour
  Action: Send Email (template: cart contents with images)

Workflow 2: Urgency Email
  Trigger: Cart Abandoned
  Timing Rule: Wait 6 hours
  Action: Send Email (template: factual reminder of the saved cart contents)

Workflow 3: Discount Email
  Trigger: Cart Abandoned
  Timing Rule: Wait 24 hours
  Action: Generate Coupon (10% off, single-use, expires in 48 hours)
  Action: Send Email (template: include generated coupon code)

Workflow 4: Optional SMS Reminder (requires supported provider integration and consent)
  Trigger: Cart Abandoned
  Timing Rule: Wait 48 hours
  Opt-in Rule: Customer has SMS marketing consent
  Action: Send SMS via Twilio
```

5. Set a **Rule** on each workflow: "Customer has not purchased since workflow started" — this auto-cancels the sequence on conversion
6. For VIP segmentation: add a Rule checking `Customer → LTV percentile or segment threshold configured from actual store data` to skip the discount workflow

**Option B: CartFlows + FluentCRM (free alternative)**

1. Install CartFlows (cart abandonment tracking) and FluentCRM (email automation)
2. CartFlows may capture checkout details and sync contacts; verify lawful basis, marketing consent, suppression, and data-processing terms before syncing
3. Build the email sequence in FluentCRM's automation builder

---

#### BigCommerce

1. Install **Klaviyo** or **Omnisend** from the BigCommerce app marketplace
2. Verify the current BigCommerce integration, event mapping, consent fields, and suppression behavior before enabling the flow
3. Build a flow using the tested, approved timing and channel sequence; no universal four-step template
4. Check current BigCommerce abandoned-cart features, plan limits, and consent defaults; capabilities can change

---

#### Custom / Headless

For headless storefronts, you have two paths:

**Path A: Use Klaviyo's server-side Events API (recommended where consent and data-processing terms allow)**

Send cart events to Klaviyo, then build the flow in Klaviyo's visual editor:

```typescript
// When a cart is updated, send the event to Klaviyo
async function trackCartUpdate(cart: Cart) {
  if (!cart.marketingConsent && !cart.approvedRecoveryLegalBasis) return;
  const res = await fetch('https://a.klaviyo.com/api/events', {
    method: 'POST',
    headers: {
      'Authorization': `Klaviyo-API-Key ${process.env.KLAVIYO_PRIVATE_KEY}`,
      'Content-Type': 'application/vnd.api+json',
      'Accept': 'application/vnd.api+json',
      'revision': '2026-10-15',
    },
    body: JSON.stringify({
      data: {
        type: 'event',
        attributes: {
          metric: { data: { type: 'metric', attributes: { name: 'Checkout Started' } } },
          profile: { data: { type: 'profile', attributes: { email: cart.customerEmail } } },
          value: cart.totalValue,
          value_currency: cart.currency,
          unique_id: cart.serverGeneratedCheckoutEventId,
          properties: {
            items: cart.items.map(i => ({
              ProductName: i.name,
              ProductURL: i.url,
              ImageURL: i.imageUrl,
              Price: i.price,
              Quantity: i.quantity,
            })),
            checkout_url: cart.expiringCheckoutUrl,
          },
        },
      },
    }),
  });
  if (!res.ok) throw new Error(`Klaviyo event rejected: ${res.status}`);
  // A successful 202 means accepted for processing, not guaranteed completed.
}
```

Then build the flow in Klaviyo's UI. Apply the consent, suppression, frequency-cap, and final order-status checks described above.

**Path B: Build it yourself (only if you need full control)**

If you need custom logic that Klaviyo can't handle (custom discount rules, proprietary channels, etc.), build the sequence with a job queue:

```typescript
// Detect abandoned carts — run every 5 minutes via cron
async function findAbandonedCarts() {
  const cutoff = new Date(Date.now() - ABANDONMENT_WINDOW_MS); // Configure from the tested flow policy
  const carts = await db.carts.findWhere({
    lastActiveAt: { lt: cutoff },
    status: 'active',
    recoveryTriggered: false,
    marketingConsent: true, // Filter only if the approved legal basis/consent policy permits this channel
    customerEmail: { not: null },
  });

  for (const cart of carts) {
    // Use one transaction/outbox record and unique job IDs to avoid duplicate schedules.
    await db.transaction(async (tx) => {
      await tx.carts.updateIfActiveAndNotRecovered(cart.id, { recoveryTriggered: true });
      await tx.outbox.insertUnique({ key: `cart-recovery:${cart.id}`, payload: { cartId: cart.id } });
    });
    // A durable outbox dispatcher creates all delayed jobs with stable IDs after commit.
    await recoveryQueue.add('send-step-1', { cartId: cart.id }, { jobId: `cart-recovery:${cart.id}:1`, delay: 0 });
    await recoveryQueue.add('send-step-2', { cartId: cart.id }, { delay: 4 * 3600000 });
    await recoveryQueue.add('send-step-3', { cartId: cart.id }, { delay: 24 * 3600000 });
    await recoveryQueue.add('send-step-4', { cartId: cart.id }, { delay: 48 * 3600000 });
  }
}

// Cancel on conversion
async function onOrderCompleted(orderId: string) {
  const order = await db.orders.findById(orderId);
  if (!order.cartId) return;
  const jobs = await recoveryQueue.getJobs(['waiting', 'delayed', 'paused']);
  for (const job of jobs) {
    if (job.data.cartId === order.cartId) await job.remove();
  // Active workers must re-check confirmed order status and channel consent immediately before sending.
  }
}
```

### Step 4: Configure incentive strategy

Regardless of platform, follow these rules for discounts:

1. **Never offer a discount on the first message** — most carts recover without one
2. **Use single-use codes** — prevents sharing and reuse
3. Set expiry only to the merchant-approved campaign validity; do not create artificial urgency
4. **Segment by customer value:**
   - New customers (0 orders): 10% off after 24 hours
   - Returning customers (1–5 orders): free shipping only
   - VIP customers (6+ orders or $500+ lifetime): no discount, just a reminder — they'll come back
5. **Track discount abuse** — if a customer has abandoned and recovered with a discount 3+ times, remove them from discount flows

### Step 5: Measure and optimize

Track these metrics weekly:

| Metric | Good Benchmark | How to Find It |
|--------|---------------|----------------|
| Recovery rate | 5–15% of abandoned carts | Klaviyo: Flow analytics. AutomateWoo: Reports → Workflows |
| Revenue recovered | Track with UTM params (`?utm_source=recovery&utm_medium=email`) | Google Analytics → Campaigns |
| Unsubscribe rate from recovery emails | < 0.5% per send | Your email provider's analytics |
| Discount usage rate | < 30% of recoveries should use a discount | Compare discount vs. non-discount recovery orders |

If more than 30% of recovered orders use a discount, you're revealing the discount too early. Push it to step 3 or 4, or increase the delay.

## Best Practices

- **Capture email before payment** — place the email field as the first checkout step so you can identify abandoners even if they don't finish
- **Include cart item images in every message** — a visual reminder outperforms "you forgot something" text
- **Respect SMS opt-in** — only send SMS recovery to customers who explicitly opted in; violations of TCPA/GDPR carry heavy fines
- **Suppress for 7 days after a prior sequence** — if a customer abandoned again right after a recovery sequence, give them space
- **A/B test the first email's delay** — try 30 min vs. 1 hour vs. 2 hours and measure recovery rate for each
- **Don't include discount codes in subject lines** — it trains customers to look for them and damages brand perception

## Common Pitfalls

| Problem | Solution |
|---------|----------|
| Recovery email sent after order placed | Ensure your flow checks "Has Placed Order" before each step (Klaviyo does this with flow filters; AutomateWoo uses rules) |
| Anonymous cart abandonment not captured | Require email at the first checkout step, before payment details |
| Customers learn to abandon for discounts | Never offer discount on message 1; skip discounts for repeat customers; track and exclude serial abandoners |
| SMS sends to customers who didn't opt in | Gate SMS behind explicit opt-in; use your platform's consent tracking (Klaviyo tracks SMS consent separately from email) |
| High unsubscribe rate from recovery emails | Reduce to 2–3 messages instead of 4; ensure one-click unsubscribe link is prominent |
| Recovery emails land in spam | Use your platform's authenticated sending domain (DKIM/SPF); avoid spam trigger words like "FREE" in caps |

## Consent, truthfulness, and delivery reliability

- Cart/checkout email collection is not marketing consent. Before sending email, SMS, or push recovery messages, verify the recipient's channel-specific consent or another documented lawful basis under the applicable jurisdiction and platform policy. Respect unsubscribe, suppression, quiet hours, age restrictions, and frequency caps.
- A sequence of 1h/4h/24h/48h and a 2–4 message count are starting hypotheses, not universal rules. Test timing and channel mix against incremental net contribution, unsubscribe/complaint rates, and customer experience.
- Never fabricate scarcity, social proof, cart expiry, low-stock counts, discount deadlines, or shipping promises. Only use claims backed by live inventory, actual behavior, and valid promotion rules.
- Discounts require merchant-approved margin rules, eligibility, one-time use, expiry, stacking, and refund handling. Do not create or send a discount automatically without an approved bounded policy.
- For Klaviyo's current server-side Events API, use `POST https://a.klaviyo.com/api/events`, `revision: 2026-10-15`, JSON:API content types, and a private API key held only on the server. The `unique_id` event attribute can deduplicate repeated events for the same profile/metric; use a server-generated stable event ID. A successful 202 response means accepted for processing, not fully processed.
- Do not expose raw cart IDs as checkout authorization. Use a platform-generated, scoped, expiring checkout URL and keep it out of logs and public analytics.
- Recovery scheduling must use a durable queue/outbox with unique job IDs and transactional state. On purchase, cancel waiting/delayed jobs and perform a final order-status/consent/suppression check immediately before each send to handle races with active jobs.
- Measure incremental recovered margin with holdouts where possible. Attributed recovered revenue alone does not prove the automation caused the purchase.
## Related Skills

- @email-marketing-automation
- @push-notifications
- @sms-marketing
- @conversion-rate-optimization
- @exit-intent-popups
