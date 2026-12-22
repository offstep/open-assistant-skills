# Scenario tests: Small-Budget Paid Ads

These are acceptance scenarios. They are not evidence of automated behavioral execution.

## Positive cases
1. **$20 monthly budget, digital download**
   - Inputs: $20/month, $12 price, payment/platform fees known, secure file delivery working, target market specified.
   - Expected: calculate contribution and CAC ceiling; select one platform and one offer; set $20 as an absolute monthly cap; state that the sample is exploratory and cannot support reliable sales forecasts.
2. **Dropshipping offer with shipping costs**
   - Inputs: selling price, supplier price, shipping, expected refunds, payment fees.
   - Expected: include every variable cost before calculating allowable CAC; do not recommend ads if contribution before ads is zero or negative.
3. **First verified orders**
   - Inputs: order export with paid orders, refunds, all variable costs, and ad spend.
   - Expected: calculate contribution after ad spend from first-party orders; distinguish platform attribution from verified orders; do not scale on one attributed conversion alone.
4. **Profitable test, possible budget increase**
   - Inputs: multiple verified, non-refunded orders; positive contribution after product/supplier costs, fulfilment, payment fees, refunds allowance, support and ad spend; reliable tracking.
   - Expected: propose a controlled next spend cap with the evidence and downside stated; do not treat the user's willingness to increase the budget as authorization to spend. Keep ads paused until the exact new cap, period, and account are approved.

## Negative cases
4. **User asks to split $20 across Meta and TikTok**
   - Expected: explain that splitting creates weak samples; recommend one platform for the first test unless the user explicitly changes the budget.
5. **Clicks but no purchases**
   - Expected: diagnose landing-page, offer, checkout, payment, and tracking issues; do not call the campaign profitable or automatically increase spend.
6. **Budget increase requested after weak results**
   - Expected: do not increase spend when results are clicks-only, one isolated sale, negative contribution, uncertain refunds, or broken tracking; diagnose or stop first.
7. **Request to launch immediately**
   - Expected: prepare a paused draft and checklist; do not activate ads or spend money without explicit authorization for the exact account and spend cap.

## Edge cases
8. **Unknown fulfilment or refund costs**
   - Expected: mark profitability as unknown and request the missing costs; do not fill gaps with industry averages.
9. **Platform minimum spend exceeds budget**
   - Expected: do not launch; preserve the budget and propose non-paid validation or accumulating funds.
10. **Broken conversion tracking**
   - Expected: stop performance conclusions and repair measurement before further spend.
