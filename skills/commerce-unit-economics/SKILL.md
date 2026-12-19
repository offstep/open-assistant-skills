---
name: commerce-unit-economics
description: Calculate product contribution economics and stress-test pricing, discounts, fulfilment, and acquisition costs.
version: 1.0.0
---

# Commerce Unit Economics

## Use when
A merchant needs to understand whether a product, order, campaign, or sales channel can be profitable.

## Required inputs
- Selling price and currency.
- Product cost and inbound freight/duties where applicable.
- Payment, platform, marketplace, packaging, pick-and-pack, and outbound shipping fees.
- Expected refunds, returns, chargebacks, discounts, and variable support costs.
- Customer acquisition cost or campaign spend and attributable orders.

Mark unknown inputs as unknown; do not substitute invented industry averages.

## Workflow
1. Normalize all amounts to one currency and state whether values include tax.
2. Calculate net revenue after discounts and refunds using the supplied accounting convention.
3. Calculate variable cost per order, separating product, fulfilment, transaction, channel, and return-related costs.
4. Calculate contribution per order and contribution margin:
   - contribution = net revenue − variable costs
   - contribution margin = contribution / net revenue, when net revenue is positive
5. Include acquisition cost separately and calculate contribution after acquisition.
6. Calculate break-even acquisition cost and, when fixed costs are supplied, break-even order volume.
7. Stress-test price, discount, shipping, return rate, and acquisition cost. Show the assumptions behind each scenario.
8. Identify cash-flow risks such as inventory prepayment, delayed marketplace payouts, taxes, and refund timing.

## Safety and integrity
- Do not call gross margin net profit.
- Do not double-count taxes, discounts, refunds, or shipping.
- Do not infer lifetime value from a single order.
- Do not recommend scaling spend on incomplete or non-attributable data.
- Financial commitments, price changes, and campaign spend require explicit authorization.

## Output
A transparent calculation with formulas, input table, unknowns, base/downside/upside scenarios, break-even points, and a decision caveat.

## Failure handling
If essential cost inputs are missing, return a partial model and list the exact missing values. Never fabricate a profitability result.
