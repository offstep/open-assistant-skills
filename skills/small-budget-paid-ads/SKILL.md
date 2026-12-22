---
name: small-budget-paid-ads
description: Plan and evaluate paid acquisition tests for commerce offers when the monthly advertising budget is very small; prioritize measurable learning and protect cash.
version: 1.0.0
category: commerce-marketing
risk: high
---

# Small-Budget Paid Ads

## Use when
A commerce project wants to acquire customers through paid advertising but has a constrained budget, especially when testing dropshipping products or digital downloads.

## Required inputs
- Initial test budget, current authorized spend cap, possible future reinvestment ceiling, currency, and whether funds are available. Treat future increases as conditional, not pre-authorized.
- Offer type (physical dropshipping or digital product), price, variable costs, and target market.
- Landing page or checkout status.
- Available creative assets and advertising accounts.
- Payment, refund, delivery, shipping, and customer-support constraints.

If these inputs are missing, produce a provisional plan and label unknowns. Never invent expected CPC, CPM, conversion rate, or sales.

## Workflow
1. Calculate the maximum test spend and protect a reserve for refunds, fees, and operational costs.
2. Check that the offer is sellable before advertising: clear value proposition, working checkout, valid payment method, delivery/fulfilment plan, refund policy, and support contact.
3. Calculate contribution per order before advertising:
   - Digital: net selling price minus payment/platform fees, refunds allowance, and variable delivery/support costs.
   - Dropshipping: net selling price minus supplier cost, shipping, duties/taxes borne by the seller, payment/platform fees, refunds/returns allowance, and variable support costs.
4. Calculate break-even customer acquisition cost (CAC) as contribution before advertising. Do not call revenue or platform ROAS profit.
5. Choose one offer, one target geography, one primary platform, and one conversion objective for the first test. Do not split a tiny budget across multiple platforms, products, audiences, or ad sets.
6. Use a small number of distinct creative angles that can be compared fairly. Reuse existing organic content only when the owner has rights to use it in paid ads.
7. Set a hard campaign spend cap equal to the currently approved test amount. Draft campaigns paused by default. A statement that the budget may grow after results is a scaling policy, not permission to spend more. Never activate, increase spend, or create a new charge without explicit authorization for that exact amount, period, and advertising account.
8. Define the measurement chain before launch: UTM tags, landing-page visits, checkout starts, paid orders, refunds, and actual contribution after ad spend. Prefer the order system as the source of truth; platform attribution is directional.
9. Review results only after a predeclared spend/time threshold. Classify the result as:
   - no signal: insufficient traffic or no meaningful engagement;
   - interest without intent: clicks/engagement but no checkout activity;
   - checkout friction: checkout starts but no completed orders;
   - first conversion: at least one verified paid order;
   - potentially repeatable: multiple verified orders with positive contribution after advertising.
10. Stop when the approved cap is reached, the offer is unavailable, tracking is broken, or the downside risk exceeds the agreed limit. Change one major variable at a time and document the reason.
11. Apply a staged budget ladder. Start with the approved validation cap (currently discussed as $20/month for the first test, not a permanent ceiling). Do not raise spend merely because clicks, likes, add-to-carts, or one isolated sale appear. Consider a higher cap only after multiple verified, non-refunded orders and positive contribution after all variable costs and advertising, with tracking and fulfilment operating reliably. Review the actual order-level economics and uncertainty before proposing the next cap.
12. Scale in controlled increments rather than multiplying spend abruptly. State the proposed new total cap, increment, test duration, expected downside, and evidence supporting it. Keep the campaign paused until the user explicitly approves the new cap for the specific account and period. Reassess after each increment; roll back or stop if contribution turns negative or operational quality deteriorates.

## Rules for very small budgets
- With an initial budget around $20/month, treat paid ads as a validation experiment, not a reliable sales engine. The amount is an initial test envelope, not a permanent maximum.
- Do not promise statistical significance or a predictable number of sales from such a small sample.
- Do not spread $20 across Meta and TikTok simultaneously. Select one platform based on the target customer and available creative.
- Avoid retargeting campaigns until there is enough qualified traffic to form a useful audience.
- Prefer one offer with positive unit economics over testing many unrelated products.
- If the minimum viable platform spend or payment threshold exceeds the currently approved budget, do not launch; recommend saving the budget or using non-paid validation first.
- If results justify growth, the budget may expand; require verified profitability evidence and a fresh explicit spend authorization for every higher cap.

## Safety and integrity
- Never claim a campaign is profitable based only on impressions, clicks, add-to-carts, or platform-reported ROAS.
- Never fabricate benchmarks or forecast probabilities without relevant account data.
- Check current ad policies and local legal requirements for the target market and product category.
- Do not advertise counterfeit, prohibited, misleading, unsafe, or unsubstantiated products/claims.
- Do not place orders, publish ads, change budgets, or spend money without explicit authorization.
- Keep access tokens and customer data out of logs, prompts, and repository files.

## Output
A one-page test brief containing: offer, market, platform, budget cap, contribution calculation, creative hypotheses, tracking plan, success/stop criteria, and unresolved risks.

## Failure handling
If the checkout, payment, delivery, tracking, or unit economics are not ready, recommend fixing that blocker before spending. If the available budget cannot produce a useful test, say so plainly rather than dividing it into ineffective fragments.
