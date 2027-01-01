---
version: 1.0.0
name: cost-allocation-analysis
description: "Allocate COGS, shipping, marketing, and overhead costs across products, channels, and orders to calculate true per-unit and per-order profitability"
category: data-analytics
risk: safe
source: curated
date_added: "2026-03-12"
tags: [cost-allocation, profitability, cogs, gross-margin, contribution-margin, overhead, unit-economics, analytics, sql]
triggers: ["cost allocation", "true profitability", "allocate costs to products", "product margin analysis", "COGS allocation", "order profitability", "overhead allocation", "cost per order", "fully-loaded cost"]
tools: [claude-code, cursor, gemini-cli, copilot, codex-cli]
platforms: [shopify, woocommerce, bigcommerce, custom]
difficulty: intermediate
---

# Cost Allocation Analysis

## Overview

Cost allocation analysis goes beyond simple revenue minus COGS to compute the fully-loaded cost of serving each order, product, and channel. Without proper cost allocation, high-revenue products may appear profitable while actually generating negative margin once fulfillment, marketing, and allocated overhead are factored in.

This skill guides you through allocating four cost buckets — COGS, variable fulfillment costs, direct marketing spend, and shared overhead — down to the product and order level using your existing platform tools, apps, and accounting integrations.

## When to Use This Skill

- When the business needs to identify which products, SKUs, or channels are genuinely profitable after all costs
- When building a P&L view that goes below gross margin to contribution margin and net margin
- When evaluating channel economics — understanding that marketplace orders carry marketplace fees on top of COGS
- When product managers need to make pricing decisions backed by fully-loaded cost data
- When finance is building monthly management accounts and needs automated cost allocation
- When the business is scaling and shared overhead is growing faster than revenue

## Core Instructions

### Step 1: Determine your platform and get your cost data

The first step is getting accurate COGS into your platform or analytics tool. Without cost data at the product level, every margin calculation will be wrong.

---

#### Shopify

**Enter product costs in Shopify:**
1. Go to **Products → [Product Name] → Variants**
2. Scroll to the **Cost per item** field in each variant
3. Enter the product/variant acquisition or manufacturing cost in the field; Shopify documents this field as excluding taxes, shipping, and other costs
4. Shopify profit reports use the cost recorded when the order was created; verify which reports and plan features are available in the current store

**View cost allocation reports in Shopify:**
- Use Shopify's current Profit Margin reports, including gross profit by product/variant and profit margin by order; the documented profit reports do not provide a universal 'profit by channel' report

**For more detailed cost allocation, evaluate an app only after verifying its current plan, data sources, permissions, privacy terms, and supported metrics:**
- Compare current vendors against a written requirement for shipping/3PL costs, payment fees, refunds, marketing spend, and order-level reconciliation; do not assume any named app supports every connector or metric on every plan

**Vendor integrations:** verify the current app's supported connectors, permissions, historical-cost behavior, data retention, and pricing before relying on its outputs.

---

#### WooCommerce

**Enter product costs in WooCommerce:**
- Use a maintained WooCommerce extension or custom field whose current price, version compatibility, and historical-cost behavior have been verified to add a cost field to every product and variant
Alternatively, use a maintained inventory/cost extension after verifying its current feature set, price, and compatibility.

Use a current reporting extension or warehouse model only after validating its source fields, historical-cost semantics, refund treatment, and reconciliation to the general ledger.

**For fulfillment cost allocation:**
- If using ShipStation or Shippo for label generation, these tools track actual shipping costs per order; export monthly reports and reconcile against WooCommerce order totals

---

#### BigCommerce

1. Verify whether the current BigCommerce catalog/API and merchant plan expose a cost-price field and whether it is variant-specific
2. Use a current report or warehouse model whose cost fields and metric definitions have been verified
3. For advanced cost allocation, compare currently supported accounting/inventory integrations and confirm they still accept new customers and support the required landed-cost fields
4. Verify the current availability, integration scope, and plan limits of any retail operations platform before adopting it

---

### Step 2: Allocate the four cost categories

**Cost Category 1: COGS (product cost)**
- Record product acquisition/manufacturing cost in the commerce platform according to that field's definition. Track inbound freight, duties, customs, and prep separately in a landed-cost ledger when the platform field excludes them; avoid double counting.
- Update costs whenever supplier pricing changes — use "effective date" tracking so historical orders are not affected
- Verify which platforms/apps can import each cost component and preserve its effective date

**Cost Category 2: Fulfillment costs (shipping + pick/pack)**
- **Direct website orders:** Pull actual label costs from your shipping platform (ShipStation, EasyPost, Shippo) and match to orders by order ID
- **FBA orders:** Pull fulfillment fees from the Amazon Settlement Report (see @marketplace-fee-reconciliation for details)
- **3PL orders:** Match 3PL invoices to order volume; most 3PLs charge per-order pick/pack fees that can be allocated directly

**Cost Category 3: Marketing spend**
- Record actual campaign spend by channel and period. Attribution allocates reporting credit, not causal incremental sales; keep channel-attributed CAC separate from blended CAC and experimentally estimated incremental CAC.
- A descriptive channel cost per attributed order may be calculated as channel spend / attributed orders, but label it as an allocation convention and do not treat it as each order's causal marketing cost.

**Cost Category 4: Overhead (warehouse, software, headcount)**
- Create cost pools and allocate shared costs using defensible causal drivers (warehouse area, labor hours, order lines, shipments, storage days, seats/licenses). Use revenue share only when it reasonably reflects resource consumption; leave unallocable corporate overhead at the period level.
- Example: If a cost pool is $20,000 and its causal driver is 1,000 labor hours, the rate is $20/hour; an order using 0.25 labor hours receives a $5 allocation

### Step 3: Build the cost waterfall

Use this structure for your cost analysis (whether in a spreadsheet or your profit analytics app):

```
Gross Revenue (selling price × units sold)
  - Discounts & coupons applied
  - Returns & refunds
= Net Revenue

  - Product cost / COGS (landed cost per unit)
  - Inbound freight & duties (if not included in COGS)
= Gross Profit
  Gross Margin % = Gross Profit / Net Revenue × 100

  - Outbound shipping (actual label cost or carrier estimate)
  - Pick & pack fees (3PL per-order fee)
  - Payment processing fees (actual processor statement and contract for region, card type, currency, plan, refunds, and disputes)
  - Marketplace fees (Amazon referral + FBA fees; eBay final value fees)
  - Packaging materials
= Fulfillment-Adjusted Gross Profit

  - Direct marketing spend (actual campaign cost; report attribution separately from causal incrementality)
= Contribution Margin
  Contribution Margin % = Contribution Margin / Net Revenue × 100

  - Allocated overhead (warehouse, software, headcount × overhead rate)
= Allocated Operating Result per Order (management view)
```

### Step 4: Identify negative-margin orders and products

After building the cost waterfall, run these analyses:

**Find negative-margin products:**
- In the selected reporting system, sort the validated product/variant contribution-margin view ascending and inspect the underlying cost records
- In the selected WooCommerce reporting system, filter for contribution margin < 0 after validating the definition
- In Shopify's current Profit Margin reports, inspect gross profit by product variant and order-level margins

**Common causes of negative margin at the product level:**
1. Product acquisition cost, inbound freight, duties, and prep costs are missing or double-counted across platform and management ledgers
2. High return rate for that SKU (returns eat into margin)
3. Heavy discounting on that product (check average discount rate per product)
4. Shipping cost exceeds margin on low-priced, heavy items (dimensional weight problem)

**Find negative-margin channels:**
- Marketplace orders may have fulfillment, referral, storage, returns, advertising, and other fees; use the actual settlement report and current fee schedule for the product category, size, market, and period
- Compare your website contribution margin vs. Amazon contribution margin for the same SKU side by side

## Best Practices

- **Use time-effective product costs** — preserve the cost recorded at order creation and verify how each platform/app handles historical changes; do not assume automatic history for every tool
- **Include applicable inbound costs in management landed cost** — allocate freight, duties, and prep consistently, while respecting the commerce platform's Cost per item definition and avoiding double counting
- **Handle marketplace fees as a cost layer, not a revenue reduction** — Amazon and eBay fees should appear as a fulfillment/selling cost in your waterfall, not netted against revenue
- **Reconcile allocated costs against actuals monthly** — the sum of all allocated shipping costs should match your actual shipping invoices; any gap indicates orders where costs were not tracked
- **Estimate returns using observed probability and expected net recovery cost** — segment by SKU/channel and account separately for refunds, reverse freight, inspection, restock, write-offs, and non-refundable fees
- **Separate fixed and variable overhead** — shipping and pick/pack are usually variable; warehouse rent is usually fixed; treating fixed costs as variable inflates per-order costs in low-volume periods

## Common Pitfalls

| Problem | Solution |
|---------|----------|
| Gross margin is positive but cash flow is negative | Overhead and fulfillment costs are not in the gross margin calculation; build the full waterfall to contribution margin before concluding a product is profitable |
| Historical margin changes when COGS is updated | Use point-in-time cost records and verify whether the platform/app preserves historical cost values |
| Marketing costs not allocated to orders | Reconcile actual spend by campaign and period; label attribution-based allocations as descriptive and keep incremental CAC separate |
| Overhead allocation rate fluctuates wildly month-to-month | Choose a capacity- or activity-based driver and a stable measurement window; test allocation sensitivity and avoid masking unused capacity by spreading fixed costs over unusually low volume |
| Negative-margin orders are hidden by channel averages | View profit at the individual order level, not just channel averages; a high-volume channel can average positive margin while hiding a tail of unprofitable orders |
| SKU margins differ between variants | Enter cost at the variant level (not just product level); a product with multiple sizes may have different per-unit costs |

## Accounting, allocation, and reconciliation controls

- Distinguish gross sales, discounts, refunds, net sales, VAT/sales tax collected, COGS, contribution margin, and operating profit. Taxes collected on behalf of a tax authority are generally liabilities, not sales revenue; follow the entity's jurisdictional accounting policy.
- Shopify's documented Cost per item excludes taxes, shipping, and other costs for purchased products; it is recorded on the order at creation time. Add inbound freight/duties in a separate cost ledger or inventory-costing process when required by the accounting policy, and do not subtract them twice.
- Match every cost to a source record, currency, effective date, order/line ID, and allocation driver. Reconcile allocated totals to processor, carrier, supplier, marketplace, ad-platform, and general-ledger statements.
- Use a consistent inventory valuation policy (such as FIFO or weighted average where permitted), account for purchase-price/FX variances, damaged/unsellable returns, refunds, chargebacks, and inventory write-offs.
- A fully loaded per-order allocation is a management view, not automatically statutory net profit. Document assumptions and obtain qualified accounting/tax review for statutory reporting.

## Related Skills

- @profit-margin-analysis
- @unit-economics-tracking
- @financial-analytics-dashboard
- @marketing-spend-analysis
- @attribution-modeling
- @sales-reporting-dashboard

## References consulted for this review

- Shopify, Cost per item: https://help.shopify.com/en/manual/products/details/product-pricing/cost-per-item
- Shopify, Profit reports: https://help.shopify.com/en/manual/reports-and-analytics/shopify-reports/report-types/default-reports/profit-reports
