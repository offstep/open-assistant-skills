# Commerce pole skill audit — 2026-12-22

## Scope and decision

Reviewed the existing skills most relevant to the Chapeau de Paille Commerce pole: product opportunity research, supplier discovery, dropshipping integration, digital products, Meta Ads, TikTok Ads, marketing spend analysis, unit economics, and attribution.

This is a content and safety review, not a live integration test. Platform UI paths, pricing, availability, API behavior, and legal requirements were not independently verified against current vendor documentation in this pass.

**Decision: do not activate the imported commerce/advertising skills as autonomous execution permissions.** Keep imported skills in `proposed` until their vendor-specific instructions and claims are revalidated. Existing skills already marked `reviewed` remain knowledge references, not permission to spend money or place orders.

## Findings

| Skill | Current registry status | Audit outcome | Main reason |
|---|---|---|---|
| `product-opportunity-research` | reviewed | Suitable as research workflow | Evidence-first, separates attention from demand, requires source dates and reversible tests; explicitly prohibits spending and publishing without authorization. |
| `supplier-discovery` | reviewed | Suitable with human approval gates | Requires evidence and landed-cost checks; explicitly prohibits binding terms, payments, contracts, and purchase orders without approval. |
| `dropshipping-integration` | proposed / critical | Hold; rewrite before execution | Contains automatic order placement/fulfilment and supplier API examples. Vendor/platform capabilities and exact UI steps may change. No explicit idempotency, fraud, cancellation, refund, privacy, or financial approval framework sufficient for unattended order placement. |
| `digital-products` | proposed / critical | Hold; revise before use | Contains product-platform claims and defaults (download limits, expiry windows, plugin availability) presented as standard without source/date. Needs stronger IP/licensing, consumer refund, tax/VAT, privacy, malware scanning, secure file delivery, and chargeback controls. |
| `meta-ads-integration` | proposed / safe | Hold; reclassify risk high and verify | Covers account setup, tracking and campaign structures; claims about attribution loss, EMQ targets, and integration behavior need current official sources. The skill must not imply that ad spend is authorized. |
| `tiktok-ads-integration` | proposed / safe | Hold; reclassify risk high and verify | Vendor-specific UI, product formats, event quality targets, and ROAS thresholds may change. Spark Ads require creator authorization. Any campaign activation or spend must require explicit approval. |
| `marketing-spend-analysis` | proposed / safe | Hold; correct financial definitions | Contains illustrative benchmarks and tool recommendations without dated evidence. Its break-even ROAS calculation must include all variable costs and clearly distinguish revenue ROAS, gross-profit ROAS, and contribution after ad spend. |
| `unit-economics-tracking` | proposed / safe | Hold; correct assumptions | Includes generic CAC/LTV benchmarks and a simplified churn-based LTV formula. For a new store with no repeat-purchase history, projected LTV must not justify acquisition spend. Use observed contribution and verified orders first. |
| `attribution-modeling` | proposed / safe | Hold; update platform claims | Includes potentially stale GA4 thresholds, tool capabilities and platform UI paths. Attribution estimates must not override first-party paid orders, refunds, and actual costs. |

## Special constraint: USD 20/month paid media

The current planning envelope is **USD 20 per month**. This is not spend authorization.

- Do not split this amount across Meta and TikTok simultaneously.
- Do not run prospecting and retargeting as separate campaigns on this budget.
- Do not assume a platform's minimum spend, payment threshold, or delivery volume will make a useful experiment possible.
- Prefer one offer, one target market, one platform, and one capped test only after the checkout and fulfilment path work.
- If a useful paid test cannot be run within the cap, preserve the budget instead of spending it ineffectively.
- Campaigns must remain paused until the user approves the exact ad account, platform, campaign, geography, and maximum spend.

## Recommended skill stack for the pole

1. `product-opportunity-research` — shortlist and disconfirm product hypotheses.
2. `supplier-discovery` — evaluate dropshipping suppliers and landed costs.
3. `digital-products` — after revision, create and deliver original/licensed digital goods.
4. `small-budget-paid-ads` — original workflow added in PR #3; remains proposed and its scenario tests are not automated behavioral tests.
5. `marketing-spend-analysis` + `unit-economics-tracking` — after correcting definitions and removing unsupported benchmarks.
6. `meta-ads-integration` or `tiktok-ads-integration` — only after current vendor-documentation review and with spend approvals.

## Required next validation gates

- Verify vendor-specific instructions against official current documentation and record URLs + review dates.
- Run static checks for frontmatter, required sections, broken internal links, unsafe instructions, and secrets.
- Add scenario tests for supplier outage, price/stock changes, failed fulfilment, duplicate orders, refunds, stolen/copyrighted digital assets, tax uncertainty, broken pixels, attribution overlap, and hard ad-spend caps.
- Keep purchase orders, supplier payments, ad activation, budget increases, and customer-data exports behind explicit human approval.
- Do not label a skill `reviewed` solely because its markdown file exists or a scenario file was written; require actual review and recorded test results.

## Provenance

The curated ecommerce skills originate from the MIT-licensed `finsilabs/awesome-ecommerce-skills` import documented in `docs/sources/awesome-ecommerce-skills.md`. Imported skill instructions are reference material and are not automatically trusted or enabled.
