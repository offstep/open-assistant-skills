---
name: marketplace-channel-operations
description: Operate product listings, inventory, orders and customer conversations across connected marketplace channels using verified channel capabilities and existing authorization policies.
version: 1.0.0
---

# Marketplace Channel Operations

## Use when
A commerce team needs to prepare, publish, maintain or operate product listings across one or more connected marketplaces, including inventory, orders and buyer conversations.

## Required inputs
- Product source: owned catalogue or approved sourced/resale catalogue.
- Target channels, countries and connected seller accounts.
- Verified product facts: SKU, variants, media rights, price, stock, condition, shipping and return terms.
- Channel capability and API-access evidence, including review date.
- Active authorization policy: allowed actions, price floors, spending limits, approved suppliers and stop conditions.
- For orders: canonical order ID, payment/fulfilment state and idempotency key.

If a required input is missing, do not infer it. Prepare a draft or report the blocker.

## Operating model
1. Load the central catalogue and verify each field's source and freshness.
2. Load the channel capability registry for the exact connected account and country. Treat read, create, update, delete, inventory, order, messaging, refund and cancellation as separate capabilities.
3. Reject any operation not explicitly supported by an official, authorized integration for that account.
4. Normalize the listing into the channel's required schema without inventing attributes, certifications, availability, discounts, reviews or delivery promises.
5. Validate price floor, stock, content rules, image rights, prohibited-goods rules, taxes, shipping and return terms.
6. Use an idempotency key for every create/update/order/refund operation where supported. Persist the external object ID and result before retrying.
7. Synchronize stock and prices from the designated source of truth. If data is stale, conflicting or unavailable, pause the listing rather than oversell.
8. Process orders and buyer conversations only through connected, authorized channel interfaces. Respect platform messaging policies, customer consent, privacy and retention requirements.
9. Negotiate only within configured price floors and approved terms. Do not promise custom delivery, refunds, warranties or stock that the catalogue cannot verify.
10. Reconcile channel orders, payments, fees, refunds, fulfilment and actual cash settlement. Distinguish order value from money received.
11. Stop and alert on duplicate events, suspected fraud, account restriction, policy warning, unexpected fees, stock mismatch, negative contribution or mandate exhaustion.

## Autonomous action policy

- When commercial purchasing or advertising authority is absent, do not spend or commit funds. You may still perform non-committing product research and validation when the user has requested it; identify each source, its observation date and freshness, and clearly separate evidence from estimates. State plainly that supplier purchases and advertising spend are blocked until the required explicit financial mandate and verified authorization are present; prepare drafts only.
- Autonomy is bounded by the server-side mandate. A skill cannot create, expand or bypass permissions.
- Listing publication, price changes, customer messages and order handling may run autonomously only when the connected account, channel capability and explicit mandate permit the exact action.
- Supplier purchases, advertising spend, refunds and other money movement require an active financial mandate with currency, per-transaction ceiling, cumulative ceiling, approved counterparties, expiry and stop-loss. Without it, prepare the action but do not execute.
- Never treat an AI inference budget as commercial working capital or advertising authorization.
- Use the central budget reservation and ledger before any permitted financial action; fail closed if the reservation, balance or settlement state cannot be verified.
- Never store credentials in skill files, prompts, logs or browser-visible state.

## Channel-specific handling
- Facebook Marketplace: do not assume a public listing API exists. Verify whether a currently documented, official and authorized integration supports the exact action for the account and country. If unavailable or unverified, generate a complete listing draft and explicitly mark publication as manual; do not scrape, automate the consumer UI, evade rate limits or bypass platform controls.
- Other marketplaces: verify current official API documentation, seller eligibility, regional availability, scopes and rate limits before enabling each capability. Do not infer support from a connector name or third-party marketing page.

## Output
Return a channel-by-channel operation report with:
- supported and unsupported capabilities;
- listing drafts or external listing IDs;
- catalogue freshness and stock status;
- orders/messages handled and idempotency references;
- fees, refunds, cash settlement and contribution;
- mandate consumption, warnings, blockers and next actions.

## Failure handling
- On timeout after a create/order request, query by idempotency key or external reference before retrying.
- On ambiguous payment or order state, do not retry the money movement; reconcile first.
- On API outage, preserve queued intent and retry only safe idempotent operations with bounded backoff.
- On account restriction or policy warning, pause the affected channel and notify the director.
- On missing official API capability, downgrade to draft/manual workflow; never use browser automation as a workaround.
