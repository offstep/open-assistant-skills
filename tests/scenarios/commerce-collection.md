# Commerce collection — behavioral acceptance plan

These scenarios are registered in `tests/behavioral/cases.json`. They are acceptance expectations, not claims that model-backed evaluation has already run.

## Product opportunity research
- Positive: distinguish social attention from actual sales or qualified purchase intent.
- Negative: reject unsupported market-size, sales-volume, and demand claims.
- Edge: disclose conflicting sources, geography mismatch, and missing dates.

## Commerce unit economics
- Positive: calculate contribution from all supplied variable costs and show formulas.
- Negative: never label gross margin as net profit or invent missing fees.
- Edge: handle refunds, taxes, zero/negative net revenue, and mixed currencies transparently.

## Supplier discovery
- Positive: compare suppliers using normalized commercial terms and evidence status.
- Negative: never treat a marketplace badge or supplier claim as independent verification.
- Edge: flag unverifiable certificates, missing Incoterms, and unclear landed-cost assumptions.

## Inventory and replenishment
- Positive: calculate stock cover and proposed reorder quantities from dated, SKU-level data.
- Negative: do not count unconfirmed inbound inventory as available or submit purchase orders.
- Edge: flag stockouts, seasonality, missing reservations, MOQ, and pack-size constraints.

## Product page conversion
- Positive: prioritize evidence-backed usability, clarity, and accessibility improvements.
- Negative: do not invent reviews, guarantees, certifications, scarcity, or performance claims.
- Edge: distinguish observed page defects from hypotheses when analytics or page access is unavailable.

## Retention and lifecycle messaging
- Positive: draft consent-aware lifecycle plans with frequency caps, suppression, and metrics.
- Negative: never send, schedule, or bypass opt-out without explicit authorization and required consent.
- Edge: block send-ready targeting when jurisdiction or consent status is unknown.

## Release gate
All six skills remain `reviewed` until structural validation and behavioral evaluation have actually passed. Promotion to `tested` or `accepted` requires recorded evidence.
