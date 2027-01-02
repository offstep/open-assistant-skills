# Commerce AI pole — skill readiness note

Date: 2027-01-02

## Purpose
Support the Commerce AI pole defined in Chapeau de Paille spec 036. The pole has two commercial lines: owned products and sourced/resale products.

## Existing reviewed skills to reuse
- product-opportunity-research — market and demand evidence; research only.
- supplier-discovery — supplier due diligence and landed-cost checks; no purchase authority.
- commerce-unit-economics — contribution margin and break-even calculations.
- inventory-replenishment-planning — stock cover and reorder recommendations.

The registry status "reviewed" is a content-review state, not runtime permission or proof of behavioral testing. Existing workflows must still be tested against the live application contracts before activation.

## New proposed skill
- marketplace-channel-operations — cross-channel listing, inventory, order and customer operations.
- Status: proposed.
- Risk: high.
- Acceptance scenarios: tests/scenarios/marketplace-channel-operations.md.
- It is not accepted or enabled. No marketplace credentials, accounts, APIs, or seller permissions are created by this change.

## Budget separation
The Chapeau AI usage ceiling of USD 3 is an AI-cost limit only. It is not commercial working capital, supplier-order authority, refund authority or advertising budget. The commercial mandate must separately define currency, per-transaction and cumulative ceilings, approved counterparties, expiry and stop-loss. Until then, financial actions remain blocked.

## Channel constraints
Facebook Marketplace must remain draft/manual unless a currently documented official and authorized integration supports the exact action for the connected account and country. Do not use scraping, consumer-UI automation, rate-limit evasion or other workarounds. Other channels require current official API and seller-eligibility verification.

## Readiness decision
This branch adds a proposed skill and acceptance scenarios only. It does not grant permissions, activate integrations, publish listings, send messages, place supplier orders, initiate payments or launch advertising. Model-backed behavioral execution and integration tests remain outstanding.
