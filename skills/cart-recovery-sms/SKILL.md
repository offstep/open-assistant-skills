---
version: 1.0.0
name: cart-recovery-sms
description: "Recover abandoned carts with targeted SMS sequences including urgency messaging, product reminders, discount incentives, and TCPA-compliant opt-in flows"
category: marketing-growth
risk: safe
source: curated
date_added: "2026-03-12"
tags: [sms, cart-recovery, abandonment]
triggers: ["set up SMS cart recovery", "reduce cart abandonment with SMS"]
tools: [claude-code, cursor, gemini-cli, copilot, codex-cli]
platforms: [shopify, woocommerce, bigcommerce, custom]
difficulty: intermediate
---

# Cart Recovery SMS

## Overview

SMS cart recovery can be useful for customers who have explicitly opted in, but response and recovery rates vary by market, audience, and offer. Use a permission-based, low-frequency flow and measure incremental margin, complaints, and opt-outs; no read/recovery rate is guaranteed.

> **Note:** For multi-channel cart recovery (email + SMS + push), see @cart-abandonment-recovery. This skill focuses on SMS-only recovery.

## When to Use This Skill

- When a measured, consent-compliant email recovery flow has a documented performance gap and an SMS test is justified
- When evaluating SMS as a new marketing channel and the business has approved the compliance, margin, and customer-experience case
- When re-platforming to a new SMS provider and need to rebuild flows
- When A/B testing recovery channels to find the optimal message mix

## Core Instructions

### Step 1: Choose the right SMS platform

| Platform | Recommended Tool | Why |
|----------|-----------------|-----|
| **Shopify** | Postscript or Attentive | Deep Shopify integration, automatic cart event capture, built-in TCPA compliance, Shopify checkout opt-in widget |
| **WooCommerce** | SMSBump (by Yotpo) or Klaviyo SMS | WooCommerce plugin available, hooks into WooCommerce cart events automatically |
| **BigCommerce** | Attentive or Klaviyo SMS | Native BigCommerce integrations, automatic event tracking |
| **Custom / Headless** | Klaviyo SMS (via API) or Twilio + custom logic | Klaviyo handles compliance and sequencing via API; Twilio for full custom control |

### Step 2: Set up SMS opt-in (compliance first)

TCPA (US) requires express written consent before sending marketing SMS. Build this before any send logic.

---

#### Shopify

**Using Postscript:**

1. Install Postscript from the Shopify App Store
2. Go to **Postscript → Opt-in Tools → Checkout Opt-in**
3. Use a supported checkout extension/surface for a separate, optional marketing-SMS consent checkbox. Review and approve the exact disclosure text; installing the app does not automatically establish compliance
4. Enable **Keyword Opt-in** under **Opt-in Tools → Keywords** — customers can text your keyword to subscribe
5. Configure and test STOP/HELP, suppression sync, quiet hours, and consent records in the actual account; verify behavior end-to-end rather than assuming it is enabled

**Using Attentive:**

1. Install Attentive from the Shopify App Store
2. Attentive's two-tap mobile opt-in (sign-up units) achieves higher opt-in rates than checkbox-only
3. Go to **Attentive → Subscribers → Sign-up Units** to configure placement and offer
4. Checkout integration is automatic after app install

---

#### WooCommerce

**Using SMSBump:**

1. Install SMSBump plugin from WordPress plugin directory
2. Go to **SMSBump → Opt-in → Checkout Opt-in** and enable the checkout checkbox with TCPA language
3. Configure quiet hours using the recipient's local timezone and the strictest applicable local/provider rule; 8 a.m.–9 p.m. is not a universal global rule
4. Go to **SMSBump → Automations → Cart Abandonment** and enable the abandonment flow

---

#### BigCommerce

1. Install **Attentive** from the BigCommerce App Marketplace
2. Configure the two-tap opt-in unit and checkout SMS opt-in through the Attentive dashboard
3. BigCommerce cart events sync automatically after installation

---

### Step 3: Build the cart recovery sequence

Use your SMS platform's automation builder. A testable starting sequence (timing and message count must be tested and comply with consent/frequency rules):

**Message 1 — Reminder (20–30 minutes after abandonment)**
- No discount — most recoveries happen here without one
- Include the product name and a direct checkout link
- Example: "Hi [First Name], you left items in your cart. Review your saved checkout here: [approved link]. Reply STOP to opt out."

**Message 2 — Social proof or urgency (60 minutes)**
- Reference low stock or popularity
- Example: "Your saved checkout is still available: [approved link]. Reply STOP to opt out."

**Message 3 — Discount (24 hours)**
- Only for carts above your minimum threshold (recommend $50+)
- Use a unique single-use code
- Example: "If a merchant-approved offer is available, show its exact terms and expiry here: [approved link]. Reply STOP to opt out."

**Configuration in Postscript:**
1. Go to **Postscript → Automations → New Automation → Checkout Abandoned**
2. Add three messages with the timing above
3. Add a filter on each step: "Has NOT placed an order since starting" — this auto-cancels on conversion
4. For the discount message: use Postscript's built-in unique coupon generation (connects to Shopify's discount system)
5. Set a cart value filter: only send the discount step for carts over $50

**Configuration in SMSBump (WooCommerce):**
1. Go to **SMSBump → Automations → Cart Abandonment**
2. Enable the three-step sequence with the same timing
3. Add "Order Not Placed" condition to each step
4. Connect WooCommerce coupon generation for the discount step

### Step 4: Configure cart value thresholds and discount strategy

1. **Set a minimum cart value** ($30–$50) for SMS recovery — low-value carts have negative ROI after SMS cost
2. **Reserve discounts for the last message only** — offering discounts too early trains customers to abandon on purpose
3. **Use single-use codes** — prevents sharing and controls attribution
4. **Segment by customer value**: new customers get 10% off; repeat customers get free shipping only; VIP customers (5+ orders) get no discount

### Step 5: Measure performance

| Metric | Target | How to Find |
|--------|--------|-------------|
| Recovery rate | 15–25% of abandoned carts | SMS app → Automation analytics |
| Click-through rate | 25–40% of delivered messages | SMS app → Message analytics |
| Opt-out rate per step | < 3% | SMS app → Subscriber analytics |
| Deliverability rate | > 95% | SMS app → Deliverability report |

## Best Practices

- **Separate phone capture from marketing consent** — collect only required checkout details; an optional marketing-SMS opt-in must be separate, unbundled, and recorded
- **Enforce quiet hours** — configure and test provider settings against the recipient's local time and applicable state/country restrictions
- **Keep messages under 160 characters** — longer messages split into multiple SMS and increase cost
- **Provide and process opt-out instructions** — configure STOP/HELP and suppression according to carrier/provider rules; test actual delivery and suppression
- **Set a 7-day suppression after a completed sequence** — if a customer abandons again right after a recovery sequence, give them space

## Common Pitfalls

| Problem | Solution |
|---------|----------|
| SMS sent after order placed | Ensure each message step has "Order Not Placed" condition enabled in your automation |
| Anonymous cart abandonment not captured | collect a number only where the checkout/platform permits it, and keep marketing consent separate from transaction contact data |
| Customers learn to abandon for discounts | Never discount on messages 1 or 2; skip discounts for repeat customers |
| Carrier filtering (messages not delivered) | Avoid all-caps, free link shorteners, and excessive punctuation; use your platform's verified sending number |
| High opt-out rate after first message | Message is too aggressive or cart value threshold is too low; raise the threshold and soften copy |
| TCPA lawsuit exposure | Use provider compliance tools plus legal review; never import phone numbers without auditable channel-specific consent and source records |

## SMS consent, carrier policy, and suppression controls

- Capturing a phone number for shipping or account service is not consent to marketing SMS. Keep transactional and marketing consent separate, optional, unbundled from purchase, and recorded with the exact disclosure, source, timestamp, jurisdiction, and campaign.
- For US marketing texts, obtain the legally required prior express written consent where applicable and comply with TCPA/FCC rules, state mini-TCPA laws, carrier policies, and provider terms. International requirements differ; get jurisdiction-specific review before launch.
- Register US long-code messaging under A2P 10DLC where required; complete toll-free verification or sender-ID registration as applicable. Use the approved brand/campaign, message samples, and sender identity; registration does not itself prove recipient consent.
- Process STOP and other recognized opt-out keywords promptly across all connected systems; maintain a central suppression list. Handle HELP, confirmation messages, frequency disclosures, message/data-rate disclosures, and terms/privacy links according to provider and carrier requirements.
- Schedule only within the recipient's local permitted hours and any stricter state/provider rules. 8 a.m.–9 p.m. is not a universal global safe harbor; resolve timezone reliably and suppress when unknown if policy requires.
- Postscript, Attentive, Klaviyo, SMSBump, and Twilio provide tools, not a guarantee of legal compliance. Verify current opt-in surfaces, checkout extensibility, consent synchronization, STOP/HELP behavior, and quiet-hour settings in the actual merchant account.
- Do not send messages containing false scarcity, unverified stock counts, fake cart expiry, or unsupported shipping promises. Use approved checkout links with safe domains and avoid exposing raw cart tokens or sensitive order details in SMS.
- Measure incremental margin, opt-out/complaint rates, delivery failures, and customer experience with holdouts where possible. Published read/recovery-rate claims are not guaranteed results for this store.
## Related Skills

- @cart-abandonment-recovery
- @sms-marketing
- @email-marketing-automation
- @lifecycle-marketing-automation
- @win-back-reactivation
