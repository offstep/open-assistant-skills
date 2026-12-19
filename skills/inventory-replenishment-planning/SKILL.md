---
name: inventory-replenishment-planning
description: Prepare stock coverage, reorder, and replenishment recommendations from sales, inventory, and lead-time data.
version: 1.0.0
---

# Inventory and Replenishment Planning

## Use when
A merchant needs to assess stock coverage, reorder timing, safety stock, or excess and obsolete inventory.

## Required inputs
SKU-level on-hand, reserved, and inbound quantities; dated sales history; supplier lead times; MOQ and pack sizes; target service level; storage and cash constraints.

## Workflow
1. Validate SKU identity, units, date ranges, stock status, and whether sales are gross or net of cancellations and returns.
2. Calculate available stock = on-hand − reserved, and show inbound stock separately until its arrival is reliable.
3. Estimate demand rate from a clearly stated historical window. Identify promotions, stockouts, seasonality, and outliers.
4. Calculate days of cover and expected demand during lead time.
5. Set a proposed reorder point using lead-time demand plus a justified safety buffer. State the uncertainty and service-level assumption.
6. Respect MOQ, pack size, supplier calendar, storage capacity, shelf life, and cash constraints.
7. Flag excess, slow-moving, at-risk, and stockout SKUs; distinguish data-quality issues from genuine demand changes.
8. Produce a proposed purchase quantity and a review date. Do not create or submit a purchase order.

## Safety and integrity
- Do not treat unconfirmed inbound stock as available.
- Do not extrapolate through stockout periods without flagging censored demand.
- Do not assume a fixed lead time when supplier performance varies.
- Purchase commitments and inventory write-offs require explicit approval.

## Output
SKU-level stock position, demand assumptions, cover, reorder point, proposed quantity, risk flags, and data gaps.

## Failure handling
If sales history, reservations, or lead time is missing, provide only the calculations supported by available data and identify the missing inputs.
