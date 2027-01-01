---
version: 1.0.0
name: bot-protection
description: "Block automated bots from scraping your catalog, scalping limited inventory, and abusing checkout flows using CAPTCHA and behavioral detection"
category: security-compliance
risk: critical
source: curated
date_added: "2026-03-12"
tags: [bot-protection, captcha, scraping, scalping, rate-limiting, cloudflare, turnstile, honeypot]
triggers: ["bot protection", "anti-scraping", "anti-scalping", "captcha commerce", "bot detection", "checkout bots", "inventory scraping"]
tools: [claude-code, cursor, gemini-cli, copilot, codex-cli, kiro, opencode]
platforms: [shopify, woocommerce, bigcommerce, custom]
difficulty: intermediate
---

# Bot Protection

## Overview

Commerce stores face three major bot threats: scrapers that harvest pricing and inventory data for competitors, scalper bots that buy limited-inventory items instantly, and credential-stuffing bots that test stolen usernames and passwords. Effective bot protection layers platform-level defenses, a WAF (Web Application Firewall), CAPTCHA for high-risk actions, and optional behavioral analysis. For most merchants, Cloudflare provides the most effective and lowest-friction protection — it sits in front of your store regardless of platform.

## When to Use This Skill

- When launching limited-edition products prone to scalping (sneakers, concert tickets, gaming consoles)
- When competitors are systematically scraping your product prices or inventory levels
- When account login pages show signs of credential stuffing (high failure rates from distributed IPs)
- When checkout funnel analytics show suspiciously fast completion times (sub-5-second checkout)
- When your infrastructure is overwhelmed by bot traffic consuming catalog API resources

## Core Instructions

### Step 1: Determine the merchant's platform and choose the right tool

| Platform | Built-in Bot Protection | Recommended Additional Layer |
|----------|------------------------|------------------------------|
| **Shopify** | Shopify includes platform-managed bot/fraud protections | Use native controls first; add an external WAF only if Shopify's current DNS/proxy requirements explicitly support the architecture |
| **WooCommerce** | None built in — the login and checkout forms are fully exposed | Wordfence (free) for login protection; Cloudflare for WAF and rate limiting |
| **BigCommerce** | Basic DDoS protection included | Cloudflare for advanced bot management; BigCommerce supports custom scripts for CAPTCHA |
| **High-traffic drops (any platform)** | None | Cloudflare Waiting Room (Business/Enterprise) or Queue-it for managed queue |
| **Custom / Headless** | Must build | Cloudflare + custom rate limiting + behavioral analysis |

### Step 2: Set up foundational bot protection

---

#### Step 2a: Evaluate Cloudflare proxying (only where the origin platform supports it)

Cloudflare WAF and bot controls apply to traffic routed through Cloudflare's proxy; DNS hosting alone does not provide application-layer protection.

1. Confirm the origin platform supports proxied DNS and reverse-proxying; do not assume hosted commerce platforms such as Shopify support an arbitrary Cloudflare proxy.
2. If supported, add the domain to Cloudflare and verify origin TLS, host headers, webhooks, checkout, and provider support before changing nameservers.
3. In Cloudflare dashboard:
   - **SSL/TLS → Overview**: set to "Full (Strict)"
   - **Security → WAF → Managed rules**: enable **Cloudflare Managed Ruleset** (free) and **OWASP Core Ruleset**
   - **Security → Bots → Bot Fight Mode**: enable (free) — blocks known bot user agents
4. For additional protection, create custom **WAF Rules** (Security → WAF → Custom Rules):
   ```
   # Block requests with no User-Agent header
   (http.user_agent eq "" and not cf.client.bot)

   # Rate limit catalog API scraping
   # Under Security → WAF → Rate Limiting Rules:
   # Path: /products/* or /api/products/*
   # Rate: 100 requests per minute per IP
   # Action: Block for 1 hour
   ```

**Cloudflare Bot Management:** feature availability and pricing depend on current plan/contract; check the current vendor plan matrix.
For stores with serious scalping or scraping problems, Cloudflare Bot Management uses machine learning to score every request and challenge or block suspicious traffic; monitor false positives and tune thresholds so legitimate shoppers are not unnecessarily blocked.

---

#### Step 2b: Add CAPTCHA to high-risk forms

Use **Cloudflare Turnstile** as one risk-based challenge option on supported forms; it is not a substitute for authentication, rate limiting, or an accessible alternative. Turnstile may use managed/passive challenges, but provide an accessible fallback for users who cannot complete the challenge.

**Adding Turnstile to a Shopify store:**
1. Sign up for Cloudflare Turnstile at cloudflare.com/products/turnstile (free)
2. Create a new site, select "Managed" mode, note your site key and secret key
3. Add the widget only to a Shopify surface supported by the merchant's current plan and Checkout Extensibility rules. Do not inject a script into hosted checkout from a theme.
4. Verify the token server-side in an authorized custom app/extension; keep the secret key on the server.

**Adding Turnstile to WooCommerce:**
1. Install the **Cloudflare Turnstile** WordPress plugin (search "Cloudflare Turnstile" in the plugin directory)
2. Enter your site key and secret key
3. Configure which forms to protect: login, registration, checkout, comment forms

**Server-side token verification:**
```typescript
async function verifyTurnstile(token: string, ip: string): Promise<boolean> {
  const res = await fetch('https://challenges.cloudflare.com/turnstile/v0/siteverify', {
    method: 'POST',
    body: new URLSearchParams({
      secret: process.env.TURNSTILE_SECRET_KEY!,
      response: token,
      remoteip: ip,
    }),
  });
  const data = await res.json();
  return res.ok && data.success === true && data.hostname === process.env.TURNSTILE_EXPECTED_HOSTNAME && data.action === 'checkout';
}
```

---

#### Step 2c: Set up a Waiting Room for product drops (high-demand launches)

For limited-inventory launches where you expect traffic spikes and scalpers:

**Cloudflare Waiting Room (Business/Enterprise plan):**
1. In Cloudflare dashboard, go to **Traffic → Waiting Room**
2. Click **Create**
3. Configure:
   - **Hostname**: your store domain
   - **Path**: the product URL pattern (e.g., `/products/limited-*` or `/collections/drop`)
   - **Total active users**: maximum concurrent users allowed through (e.g., 500)
   - **New users per minute**: admission rate (e.g., 100 per minute)
4. Customize the waiting room page with your branding
5. Cloudflare queues excess traffic fairly; bot traffic is filtered by Cloudflare's bot detection before entering the queue

---

#### Step 2d: Platform-specific protections

**Shopify — Per-customer purchase limits:**
Shopify does not enforce per-customer purchase limits natively for limited products. Options:
- Use a **Shopify app** like Locksmith or Order Limits by MLveda to restrict purchase quantity per customer
- On Shopify Plus: use **Shopify Functions** to enforce limits at checkout

**WooCommerce — Login brute-force protection:**
1. Install **Wordfence Security** (free)
2. Enable brute-force protection under **Wordfence → Login Security**
3. Enable two-factor authentication for admin accounts

**WooCommerce — CAPTCHA on checkout:**
1. Install **Google Recaptcha for WooCommerce** (free) or the Cloudflare Turnstile plugin
2. Configure to protect: login, registration, checkout, and lost password forms

---

#### Custom / Headless — Application-layer rate limiting

For custom storefronts, add rate limiting at the middleware or edge layer:

```typescript
// Next.js Edge Middleware — rate limiting per IP per route
import { NextRequest, NextResponse } from 'next/server';
import { Ratelimit } from '@upstash/ratelimit';
import { Redis } from '@upstash/redis';

const redis = Redis.fromEnv();
const limiters = {
  checkout: new Ratelimit({ redis, limiter: Ratelimit.slidingWindow(10, '1 m'), prefix: 'rl_checkout' }),
  catalog:  new Ratelimit({ redis, limiter: Ratelimit.slidingWindow(100, '1 m'), prefix: 'rl_catalog' }),
};

export async function middleware(request: NextRequest) {
  const ip = getClientIpFromTrustedProxy(request); // Implement using the hosting platform's trusted proxy configuration; do not parse arbitrary X-Forwarded-For.
  const pathname = request.nextUrl.pathname;

  const limiter = pathname.startsWith('/checkout') ? limiters.checkout
    : pathname.startsWith('/products') ? limiters.catalog
    : null;

  if (limiter) {
    const { success } = await limiter.limit(ip);
    if (!success) return new NextResponse('Too Many Requests', { status: 429 });
  }

  return NextResponse.next();
}
```

**Per-customer purchase limits (custom):**

```typescript
async function enforcePurchaseLimit(customerId: string, productId: string, dropId: string, limit = 1) {
  // Use an authenticated identity and enforce the limit in a database transaction.
  // Reserve the purchase with a unique constraint on (customer_id, product_id, drop_id).
  await db.transaction(async (tx) => {
    const count = await tx.orders.countByCustomerAndProduct(customerId, productId);
    if (count >= limit) throw new Error(`Purchase limit of ${limit} per customer reached`);
    await tx.purchaseReservations.insertUnique({ customerId, productId, dropId });
  });
}
```

## Best Practices

- **Layer multiple defenses** — no single technique stops all bots; combine Cloudflare WAF, Turnstile CAPTCHA, and application-level rate limiting
- **Use invisible CAPTCHAs first** — Cloudflare Turnstile and hCaptcha passive mode challenge only suspicious requests; visible CAPTCHAs on every checkout hurt conversion
- **Use proportionate risk signals** — supplement trusted IP/network data with disclosed session signals; avoid invasive fingerprinting without a valid basis/consent
- **Enforce per-product purchase limits at the database level** — client-side limits are trivially bypassed; enforce with a server-side check or database constraint
- **Monitor blocked-request rate and verified bot signals** — a blocked/total ratio is not a bot-to-human ratio unless both populations are reliably classified
- **Pre-announce high-demand drops with a waitlist** — collecting emails in advance lets you give waitlist members priority access, making the queue fairer and reducing demand at the moment of launch

## Common Pitfalls

| Problem | Solution |
|---------|----------|
| Rate limits blocking legitimate flash sale traffic | Set higher rate limits for authenticated customers with purchase history; apply strict limits only to unauthenticated requests |
| Turnstile CAPTCHA breaking checkout | Test Turnstile in "Always passes" mode during setup; ensure your server-side verification endpoint is working before enabling in production |
| Waiting room not activating for a product drop | Configure Cloudflare Waiting Room 24 hours before the drop and test with a staging URL; ensure the path pattern matches the product URL |
| Purchase limit bypass via multiple accounts | Use proportionate, disclosed identity checks only where justified; consider privacy, accessibility, false positives, and local rules before collecting phone numbers |
| Wordfence blocking legitimate WooCommerce customers | Review blocked IP logs in Wordfence; allowlist legitimate customers and adjust sensitivity settings |

## Platform, privacy, and enforcement guardrails

- Cloudflare WAF and bot rules protect traffic only when the relevant DNS records are proxied through Cloudflare. DNS hosting alone does not put the application behind the WAF; verify proxy status, origin-IP exposure, TLS mode, and plan feature availability.
- Treat rate thresholds, block durations, and vendor pricing as examples. Start with observe/log or challenge mode, measure false positives, and use progressive 429/challenge responses; a long IP block can affect households, offices, mobile carriers, and shared NAT users.
- The expression for an empty User-Agent should test the empty value (for example `http.user_agent eq ""`), not absence of a space. Do not block legitimate crawlers or browsers solely from a simplistic User-Agent heuristic.
- Shopify checkout is a hosted, platform-controlled surface. Do not inject a custom Turnstile script into checkout unless the merchant's current Shopify plan and supported Checkout Extensibility surface explicitly permit that integration. Prefer native platform protections and supported app/extension points.
- Turnstile tokens must be verified server-side with the secret kept server-side. Check HTTP success, `success`, expected `hostname`, `action`, and `cdata` where configured; enforce a timeout and handle single-use/expiry. Never trust an arbitrary client-supplied `X-Forwarded-For` value as the visitor IP.
- Per-customer purchase limits must be enforced atomically in the database or a transactional reservation ledger. A preflight count plus a short Redis lock is not a durable limit; enforce authenticated customer/guest identity, unique reservation/order constraints, expiry, and idempotent release.
- Avoid invasive device fingerprinting. Use proportionate, disclosed, consent-aware signals and provide accessible alternatives to CAPTCHA; a challenge is not authentication or authorization.
- Track blocked-request rate and verified bot classifications, not a literal bot-to-human ratio unless both populations are reliably classified. Review false positives and accessibility impact before tightening rules.
## Related Skills

- @fraud-detection
- @account-security
- @secure-checkout
- @flash-sale-engine
- @monitoring-alerting-commerce
