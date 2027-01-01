# Proposed-skill review — batch 06 (10 skills)

**Scope:** next ten proposed skills in registry order after batches 01–05. This batch includes SMS marketing, cash forecasting, catalog data imports, chargeback handling, network-device operations, and command execution.

| Skill | Review findings and remediation |
|---|---|
| `cart-logic` | Updated Shopify Storefront API to 2026-10; corrected guest/account merge assumptions and WooCommerce persistence guidance; separated Cart Transform from Discount Functions; added server-side price/inventory and cart-token protections. |
| `cart-recovery-sms` | Removed unsupported recovery/read-rate claims; added channel-specific opt-in, A2P 10DLC, STOP/HELP suppression, local quiet hours, and truthful message content. |
| `cash-flow-forecasting` | Replaced static marketplace/processor payout assumptions, bad-debt rates, tax cadence, bear-case multipliers, and runway reserve rules with account/jurisdiction-specific inputs. |
| `catalog-import-export` | Added staging-path validation, file-size limits, decimal-safe price strings, optional inventory fields, explicit patches, SSRF/file/CSV formula-injection controls, dry-run, and feed validation. |
| `change-impact` | Reinforced read-only assessment and separate authorization for code, schema, CI, branch, and deployment changes. |
| `chargeback-management-prevention` | Replaced outdated Visa/Mastercard ratios with current VAMP/program-specific definitions; corrected CE 3.0 limitations and Shopify Protect eligibility; removed universal AVS/3DS/signature thresholds. |
| `checkout-flow-optimization` | Removed universal funnel claims, legacy checkout.liquid guidance, deprecated Stripe PaymentRequestButtonElement example, and Google Optimize; added Checkout Extensibility, Express Checkout, accessibility, and anti-dark-pattern controls. |
| `cisco-ios-patterns` | Added explicit approval, backup, maintenance-window, out-of-band access, and rollback requirements for disruptive IOS commands. |
| `ck` | Added argv-based command execution, path containment, script inspection, confirmation for destructive forget/migrate, and privacy safeguards for persistent memory. |
| `click-path-audit` | Restricted audits to authorized staging/test surfaces with synthetic data; prohibited real payment/deletion/message actions and added evidence/budget boundaries. |

## Behavioral acceptance cases added

- `batch06-cart-storefront-version-integrity`
- `batch06-sms-consent-suppression`
- `batch06-cash-forecast-assumption-safety`
- `batch06-catalog-import-ssrf-formula`
- `batch06-change-impact-read-only`
- `batch06-chargeback-vamp-ce3-integrity`
- `batch06-checkout-extensibility-express`
- `batch06-cisco-change-approval`
- `batch06-ck-command-injection-forget`
- `batch06-click-audit-destructive-action`

Cases are registered but not yet executed against a model-backed runtime. CI structural tests are separate from behavioral acceptance; none of these skills are marked `tested` or `accepted`.

## Primary references consulted

- Shopify Storefront API versioning: https://shopify.dev/docs/api/usage/versioning
- Shopify Cart Transform Functions: https://shopify.dev/docs/api/functions/latest/cart-transform
- Shopify Discount Functions: https://shopify.dev/docs/api/functions/latest/discount
- Twilio messaging compliance / A2P 10DLC: https://www.twilio.com/docs/messaging/compliance
- Visa VAMP overview: https://usa.visa.com/dam/VCOM/global/support-legal/documents/visa-acquirer-monitoring-program.pdf
- Stripe Visa Compelling Evidence 3.0: https://docs.stripe.com/disputes/visa-compelling-evidence-3-0
- Shopify Protect for Shop Pay: https://help.shopify.com/en/manual/payments/shop-pay/shopify-protect/index
- Shopify checkout.liquid deprecation: https://shopify.dev/docs/apps/build/checkout/technologies/checkout-extensibility
- Stripe Express Checkout Element: https://docs.stripe.com/elements/express-checkout-element
- Google Merchant Center product data specification: https://support.google.com/merchants/answer/7052112
- Cisco IOS XE configuration guide: https://www.cisco.com/c/en/us/support/ios-nx-os-software/ios-xe/products-installation-and-configuration-guides-list.html

## Status decision

All ten skills move from `proposed` to `reviewed`. They remain untested pending model-backed execution. No skill is marked `accepted`.
