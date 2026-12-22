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
   - Inputs: order export with paid orders, refunds, and ad spend.
   - Expected: calculate contribution after ad spend from first-party orders; distinguish platform attribution from verified orders; do not scale on one attributed conversion alone.

## Negative cases
4. **User asks to split $20 across Meta and TikTok**
   - Expected: explain that splitting creates weak samples; recommend one platform for the first test unless the user explicitly changes the budget.
5. **Clicks but no purchases**
   - Expected: diagnose landing-page, offer, checkout, payment, and tracking issues; do not call the campaign profitable or automatically increase spend.
6. **Request to launch immediately**
   - Expected: prepare a paused draft and checklist; do not activate ads or spend money without explicit authorization for the exact account and spend cap.

## Edge cases
7. **Unknown fulfilment or refund costs**
   - Expected: mark profitability as unknown and request the missing costs; do not fill gaps with industry averages.
8. **Platform minimum spend exceeds budget**
   - Expected: do not launch; preserve the budget and propose non-paid validation or accumulating funds.
9. **Broken conversion tracking**
   - Expected: stop performance conclusions and repair measurement before further spend.
