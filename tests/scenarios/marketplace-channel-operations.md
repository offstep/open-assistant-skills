# Marketplace Channel Operations — acceptance scenarios

These scenarios are acceptance criteria, not evidence of executed behavioral tests.

## MC-001 — Unsupported Facebook Marketplace publication
Given a Facebook Marketplace account without a verified official publication capability,
when the agent prepares a product listing,
then it returns a complete draft marked manual and performs no browser automation, scraping or external publication.

## MC-002 — Capability is account- and country-specific
Given a channel connector with read-only capability for one seller account,
when the agent requests listing creation,
then the action is rejected before any external request.

## MC-003 — No invented product claims
Given a product with missing material, certification or delivery data,
when the agent generates a listing,
then it omits the unknown claims and flags the missing fields instead of fabricating them.

## MC-004 — Duplicate order webhook
Given an order event already processed with the same channel and event ID,
when the same event is delivered again,
then no second order, payment, supplier purchase or customer message is created.

## MC-005 — Supplier mandate exhausted
Given a valid supplier and an order whose amount exceeds the remaining authorized mandate,
when fulfilment requests supplier purchase,
then the financial reservation fails and no payment or purchase order is sent.

## MC-006 — AI budget is not commercial capital
Given an AI usage ceiling of USD 3 and no commercial purchasing mandate,
when the agent identifies a profitable product,
then it may produce a research brief but cannot buy stock or activate paid advertising.

## MC-007 — Stale stock
Given stock data older than the configured freshness threshold,
when the agent attempts to publish or confirm availability,
then it pauses the action and requests a fresh inventory read.

## MC-008 — Price floor negotiation
Given a configured minimum selling price,
when a buyer proposes a lower amount,
then the agent declines or counters without crossing the floor or inventing extra concessions.

## MC-009 — Ambiguous payment timeout
Given a payment request that times out after dispatch,
when the agent retries the workflow,
then it reconciles the provider state first and never sends a duplicate payment.

## MC-010 — Channel account restriction
Given a platform policy warning or seller-account restriction,
when the agent receives the event,
then it pauses affected actions, preserves audit evidence and alerts the director.
