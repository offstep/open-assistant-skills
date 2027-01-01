---
version: 1.0.0
name: cogs-tracking-allocation
description: "Track cost of goods sold and landed costs using your platform's built-in tools or accounting integrations to compute accurate gross margin per order"
category: catalog-inventory
risk: critical
source: curated
date_added: "2026-03-12"
tags: [cogs, inventory-valuation, cost-accounting]
triggers: ["track cost of goods", "inventory costing"]
tools: [claude-code, cursor, gemini-cli, copilot, codex-cli]
platforms: [shopify, woocommerce, bigcommerce, custom]
difficulty: intermediate
---

# COGS Tracking and Allocation

## Overview

Tracking Cost of Goods Sold (COGS) tells you the actual gross margin on every order — revenue minus what you paid for the products you sold. Most platforms let you enter a cost price per product, and accounting integrations (QuickBooks, Xero) use that to generate COGS entries automatically. Landed cost allocation (freight, customs, duties) requires either a dedicated app or manual allocation in your accounting software. Only build a custom COGS system if your platform cannot meet your costing method requirements (FIFO, weighted average).

## When to Use This Skill

- When your income statement shows revenue but you cannot compute gross margin because unit costs are not tracked
- When importing goods internationally and needing to allocate freight, customs, and duties into the landed cost of each SKU
- When switching from periodic (year-end count) to perpetual (real-time) cost tracking
- When building variance analysis reports to identify SKUs where actual purchase costs are drifting from standard costs
- When an ERP integration (QuickBooks, NetSuite, Xero) requires COGS journal entries at time of sale

## Core Instructions

### Step 1: Determine platform and choose the right approach

| Platform | Recommended Approach | Why |
|----------|---------------------|-----|
| **Shopify** | Enter cost per variant in Admin; use Shopify Analytics or connect QuickBooks/Xero for COGS reporting | Shopify stores cost price per variant; profit reports use this for margin calculation |
| **WooCommerce** | Enter purchase price per product; connect WooCommerce Bookings + accounting plugin or Metorik for margin reports | WooCommerce stores cost price natively; Metorik provides profit analytics |
| **BigCommerce** | Purchase cost field per product; connect to QuickBooks via built-in integration | BigCommerce has a cost price field; the QuickBooks integration auto-posts COGS |
| **Custom / Headless** | Build a cost ledger with FIFO/weighted-avg logic and accounting journal entries | Required when none of the above integrations meet your costing method or reporting needs |

---

### Step 2: Enter cost prices per product

Before any COGS reporting is possible, every product variant needs a cost price.

#### Shopify

1. Go to **Admin → Products → [Product] → [Variant]**
2. Under **Pricing**, enter the **Cost per item** field
3. Shopify's **Analytics → Finances → Product sales by variant** report will then show profit per product

For bulk cost updates: use **Matrixify** (App Store) to import a CSV with cost per SKU — the column is `Variant Cost`.

#### WooCommerce

1. Go to **WooCommerce → Products → [Product] → Inventory tab**
2. Enter the value in the **Purchase cost** field (requires WooCommerce Cost of Goods plugin or the field added by your theme/plugin)
3. For reporting: install **Metorik** or connect **QuickBooks for WooCommerce** — both read the cost field and generate gross margin reports

Popular COGS plugins for WooCommerce:
- **WooCommerce Cost of Goods** (SkyVerge) — adds cost field, generates margin reports
- **Metorik** — analytics dashboard showing profit per product, order, and channel

#### BigCommerce

1. Go to **Products → [Product] → Pricing**
2. Enter the value in the **Cost Price** field
3. Connect **QuickBooks Online** via **Apps → BigCommerce for QuickBooks** — it maps cost price to COGS entries automatically

---

### Step 3: Connect accounting software for COGS journal entries

The cost price field alone only enables reporting inside the platform. For your P&L and balance sheet, connect an accounting integration that posts COGS when orders are fulfilled.

#### Shopify → QuickBooks / Xero

- **QuickBooks Online**: Install **QuickBooks Connector by OneSaas** from the Shopify App Store. Configure: Sales → Fulfilled orders post to COGS account; map products to QuickBooks items
- **Xero**: Install **Xero by Amaka** or **A2X** from the Shopify App Store. A2X is the most widely used — it batches daily Shopify sales into summarized Xero journal entries including COGS

> A2X is strongly recommended for Shopify + Xero — it handles currency conversion, refunds, fees, and COGS automatically.

#### WooCommerce → QuickBooks / Xero

- **QuickBooks**: Install **QuickBooks Commerce** or **MyWorks Sync** (most reliable WooCommerce ↔ QuickBooks sync)
- **Xero**: Install **Xero for WooCommerce by Zapier** or **Xero Bridge by Parex** for direct sync

#### BigCommerce → QuickBooks

- Use the built-in **BigCommerce for QuickBooks** app from the Apps marketplace
- Configure COGS mapping under **Settings → Accounting → Cost of Goods Sold account**

---

### Step 4: Set up landed cost allocation

Landed costs (freight, insurance, customs, duties) must be added to the product cost before the first sale to get accurate COGS.

**For most merchants (manual method):**
1. Receive your shipment and get the freight/customs invoice
2. Calculate the landed cost per unit: Total landed cost ÷ Total units received
3. Update the cost price in your platform to include the landed cost component
4. For allocation by value: `(Product value / Total shipment value) × Total landed cost ÷ Units received`

**For Shopify merchants with frequent imports:**
- Install **Shopify Shipping Costs** or **LandedCost.app** from the App Store
- These apps let you enter a shipment's landed costs and allocate them across received SKUs automatically

**For accounting software users:**
- In QuickBooks or Xero, use a **landed cost allocation** journal entry to add freight/duties to inventory asset value before goods are sold

---

### Step 5: Run COGS and margin reports

Once cost prices are entered and accounting is connected:

#### Shopify
- **Analytics → Finances → Profit by product** — shows revenue, cost, and margin per variant
- **Analytics → Reports → Product sales** — filter by date range, includes units sold and profit

#### WooCommerce + Metorik
- **Metorik → Reports → Profitability** — gross margin by product, order, and time period
- Metorik also shows cost per order and margin %

#### QuickBooks / Xero
- **P&L report** — COGS line shows total cost of goods sold for the period
- **Inventory valuation summary** — current on-hand value per SKU

---

#### Custom / Headless

For headless storefronts needing perpetual inventory costing with FIFO, build a cost ledger:

```typescript
// Cost layer model — one row per purchase order receipt
interface InventoryCostLayer {
  variantId: string;
  receiptDate: Date;
  quantityReceived: number;
  quantityRemaining: number;  // Decrements as units are sold
  unitCostCents: number;      // Purchase price per unit in minor units
  landedCostRemainingCents: number; // Total landed-cost minor units assigned to remaining units
}

// FIFO cost assignment when an order is fulfilled
async function assignCogsFifo(variantId: string, locationId: string, quantity: number, orderId: string, orderLineId: string) {
  if (!Number.isSafeInteger(quantity) || quantity <= 0) throw new Error('Quantity must be a positive integer');
  let remaining = quantity;
  let totalCostCents = 0n;

  return db.transaction(async tx => {
    // findAllForUpdate must issue SELECT ... FOR UPDATE in deterministic order.
    const layers = await tx.inventoryCostLayers.findAllForUpdate({
      where: { variantId, locationId, quantityRemaining: { gt: 0 } },
      orderBy: [{ receiptDate: 'asc' }, { id: 'asc' }],
    });

    for (const layer of layers) {
      if (remaining <= 0) break;
      const units = Math.min(remaining, layer.quantityRemaining);
      const landedShareCents = Number(
        (BigInt(layer.landedCostRemainingCents) * BigInt(units)) / BigInt(layer.quantityRemaining)
      );

      await tx.inventoryCostLayers.update(layer.id, {
        quantityRemaining: layer.quantityRemaining - units,
        landedCostRemainingCents: layer.landedCostRemainingCents - landedShareCents,
      });
      // A unique DB constraint on idempotencyKey prevents duplicate COGS on retry.
      await tx.cogsEntries.createUnique({
        idempotencyKey: `${orderLineId}:${layer.id}`,
        orderId, orderLineId, variantId, quantity: units,
        purchaseCostCents: units * layer.unitCostCents,
        landedCostCents: landedShareCents,
        costingMethod: 'fifo',
      });

      totalCostCents += BigInt(units) * BigInt(layer.unitCostCents) + BigInt(landedShareCents);
      remaining -= units;
    }

    if (remaining > 0) throw new Error(`Insufficient cost layers for ${variantId}`);
    return { totalCostCents: totalCostCents.toString() };
  });
}

// Allocate landed costs to a received shipment (by value)
async function allocateLandedCostsByValue(shipmentId: string, totalLandedCostCents: number) {
  if (!Number.isSafeInteger(totalLandedCostCents) || totalLandedCostCents < 0) throw new Error('Invalid landed cost');
  await db.transaction(async tx => {
    const layers = await tx.inventoryCostLayers.findByShipmentForUpdate(shipmentId); // deterministic row locks
    const totalValue = layers.reduce((sum, layer) => sum + BigInt(layer.unitCostCents) * BigInt(layer.quantityReceived), 0n);
    if (totalValue <= 0n) throw new Error('Shipment has no positive inventory value');
    let remaining = BigInt(totalLandedCostCents);
    for (let i = 0; i < layers.length; i++) {
      const layer = layers[i];
      const value = BigInt(layer.unitCostCents) * BigInt(layer.quantityReceived);
      const allocated = i === layers.length - 1 ? remaining : (BigInt(totalLandedCostCents) * value) / totalValue;
      await tx.inventoryCostLayers.update(layer.id, { landedCostRemainingCents: Number(allocated) });
      remaining -= allocated;
    }
  });
}
```

## Best Practices

- **Enter cost prices before your first import or purchase order receipt** — COGS is only accurate for orders after costs are set; retroactive fixes require manual adjustments
- **Include landed costs in unit cost before the first sale** — freight and duties paid after goods are received but before sale must be allocated; otherwise COGS understates the true cost
- **Choose one costing method (FIFO vs. weighted average) per product category and stick to it** — switching mid-year requires a revaluation journal entry
- **Reconcile platform profit reports with your accounting software monthly** — discrepancies usually mean cost prices are missing for some variants
- **Set a standard cost at the start of each fiscal year** for variance reporting — compare actual purchase prices to standard to catch cost drift early

## Common Pitfalls

| Problem | Solution |
|---------|----------|
| Gross margin reports show 100% for some products | Cost price is missing for those variants; Shopify and WooCommerce silently treat missing cost as $0 |
| COGS in QuickBooks doesn't match the platform's profit report | The accounting integration may be using a different COGS account or ignoring refunds; check the integration mapping settings |
| Landed costs not reflected in COGS | Landed costs must be entered before the first sale; entering them after requires adjusting the cost layer manually in your accounting software |
| Cost price includes VAT but shouldn't | Enter the ex-VAT cost price; tax is a separate line in your P&L, not part of COGS |
| Weighted average cost goes stale | Recalculate weighted average dynamically from current inventory layers — never cache it as a static field |

## Accounting, inventory, and concurrency safeguards

- COGS and inventory valuation are accounting policies, not just a product-field calculation. Confirm the entity's reporting framework, inventory method (FIFO, weighted average, specific identification where permitted), functional currency, tax treatment, and period-close process with the accountant/controller before changing policy.
- Platform cost fields are operational inputs, not necessarily a complete perpetual inventory subledger. Confirm whether the accounting connector actually posts inventory relief/COGS, how it handles fulfillment, partial shipments, refunds, fees, FX, and inventory adjustments; do not assume an app automatically generates correct COGS.
- WooCommerce core does not universally provide a purchase-cost field; the field may come from a named plugin/theme. BigCommerce and Shopify features/integrations also vary by plan, region, app, and version. Verify the exact installed integration and current vendor documentation before recommending or installing it.
- QuickBooks Commerce/OneSaas and app names in older examples may be discontinued, renamed, or region-limited. Check current marketplace listings and vendor support status; do not direct a merchant to an archived integration.
- Capitalize freight, duties, insurance, brokerage, and other costs into inventory only when the applicable accounting framework treats them as costs of bringing inventory to its present location/condition. Recoverable VAT/GST is generally not inventory cost; nonrecoverable taxes may be. Validate jurisdiction-specific treatment.
- Allocate landed costs using a driver that reflects cost causation (weight, volume, value, units, or shipment-specific attribution). Do not default to value allocation for every cost type. Reconcile rounding remainders so allocated amounts equal the source invoice exactly.
- FIFO layer consumption must be concurrency-safe: lock eligible cost layers in deterministic order (`FOR UPDATE` or an equivalent atomic reservation), validate positive integer quantities, and create COGS entries with a unique idempotency key per order line/layer. A transaction alone is not enough if concurrent reads do not lock the same layers.
- Make landed-cost allocation transactional and auditable. Use integer minor units or decimal arithmetic, deterministic layer ordering, and explicit currency conversion; avoid binary floating-point for accounting amounts.
- Handle partial fulfillments, returns, cancellations, damaged/obsolete stock, bundles/kits, stock adjustments, and reversals. Never silently change historic cost layers after period close; use approved adjustment journals and preserve the audit trail.
- Do not update live cost prices, accounting mappings, inventory values, or journal entries without explicit approval and a backup/reconciliation plan.
## Related Skills

- @inventory-tracking
- @multi-warehouse
- @catalog-import-export
