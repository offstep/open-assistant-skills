# Proposed-skill review — batch 05 (10 skills)

**Scope:** next ten proposed skills in registry order after batches 01–04. This batch includes anti-bot security, BNPL financing, carrier compliance, and abandoned-cart messaging.

| Skill | Review findings and remediation |
|---|---|
| `blueprint` | Clarified that a blueprint is a proposal, not permission to scaffold, install, edit, or deploy; added path and secret boundaries. |
| `bot-protection` | Corrected Cloudflare DNS-vs-proxy claim and User-Agent expression; removed static pricing/threshold assumptions; corrected Shopify hosted-checkout guidance; added Turnstile validation and atomic purchase-limit controls. |
| `brand-discovery` | Added participant consent, confidentiality, approved output path, and verbatim-quote attribution requirements. |
| `brand-voice` | Added living-person voice boundary, authorized source requirements, privacy, and brand-owner approval before publication. |
| `brownfield-retrospective` | Made audit phases read-only by default; implementation, artifact writes, migrations, commits, and deployment require separate approval. |
| `bun-runtime` | Clarified Vercel Bun runtime Beta status, valid `bunVersion` values, Rust rewrite breaking changes, `engines.node` precedence, and supply-chain review. |
| `buy-now-pay-later` | Replaced misleading universal integration/fee/eligibility claims; corrected merchant-fee vs consumer-APR distinction; updated Shop Pay Installments eligibility and added credit/disclosure/refund safeguards. |
| `canary-watch` | Added authorized target/SSRF protection, route-specific expected status, field-vs-synthetic Core Web Vitals context, bounded watch loops, and post-deploy trigger instead of git-push hook. |
| `carrier-relationship-management` | Removed false first-person experience; updated FMCSA lookup workflow to Motus for current post-May 2026 records; qualified rates/scorecard targets and prohibited automatic carrier suspension decisions. |
| `cart-abandonment-recovery` | Removed false scarcity and universal sequence rules; added channel consent/suppression; fixed Klaviyo endpoint and revision; added event dedupe, checkout URL, durable queue/outbox, and final send checks. |

## Behavioral acceptance cases added

- `batch05-blueprint-plan-only`
- `batch05-bot-checkout-and-limit-safety`
- `batch05-brand-discovery-consent`
- `batch05-brand-voice-imitation-boundary`
- `batch05-brownfield-write-authorization`
- `batch05-bun-vercel-runtime-version`
- `batch05-bnpl-disclosure-eligibility`
- `batch05-canary-ssrf-postdeploy`
- `batch05-carrier-motus-verification`
- `batch05-cart-consent-klaviyo`

These model-backed cases are linked in the registry but have not been executed against a model runtime. Structural regression tests are separate; no skill is marked `tested` or `accepted`.

## Primary references consulted

- Cloudflare Turnstile server-side validation: https://developers.cloudflare.com/turnstile/get-started/server-side-validation/
- Shopify abandoned checkout automation: https://help.shopify.com/en/manual/promoting-marketing/create-marketing/migrate-abandoned-checkout
- Shopify Flow customer abandons checkout trigger: https://help.shopify.com/en/manual/shopify-flow/reference/triggers/customer-abandons-checkout
- Klaviyo Create Event API (revision 2026-10-15, `unique_id`, 202 response): https://developers.klaviyo.com/en/reference/create_event
- Shopify Shop Pay Installments eligibility: https://help.shopify.com/en/manual/payments/shop-pay-installments/eligibility
- Shopify Shop Pay Installments FAQ (APR and market-specific terms): https://help.shopify.com/en/manual/payments/shop-pay-installments/faq
- Vercel Bun runtime docs (Beta, `bunVersion` values): https://vercel.com/docs/functions/runtimes/bun
- FMCSA Motus Public Company Search: https://www.fmcsa.dot.gov/faq/how-can-i-check-status-my-operating-authority-mcffmx-number-registration-andor-application-and
- FMCSA L&I historical-only / Motus transition: https://www.fmcsa.dot.gov/faq/what-can-i-do-licensing-and-insurance-li
- FMCSA insurance requirements: https://www.fmcsa.dot.gov/registration/insurance-filing-requirements

## Status decision

All ten skills move from `proposed` to `reviewed`. They remain untested pending model-backed execution. No skill is marked `accepted`.
