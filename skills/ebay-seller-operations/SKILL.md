---
name: ebay-seller-operations
description: Prepare and manage compliant eBay seller workflows: product identification, sold-comparable research, contribution-aware pricing, listing drafts, authorized Sell API operations, order reconciliation and fulfilment tracking.
version: 1.0.0
---

# eBay Seller Operations

## Use when
A seller wants to prepare or operate listings, inventory, orders, or fulfilment on eBay.

## Required inputs
- Seller account, country/site, currency and marketplace.
- Product evidence: photos, identifiers, condition, included items, defects and ownership/source.
- Verified costs, shipping assumptions, fee schedule and target contribution.
- Connected integration and its current documented capabilities/scopes.
- Explicit action mandate for any external write.

## Workflow
1. Identify the exact item from supplied evidence. Ask for missing condition, authenticity, provenance, defects or accessories; never infer them.
2. Research comparable **sold** items using permitted official or licensed sources. Record query, site, date, sample size, condition matching and limitations. If only active listings are available, label the estimate accordingly.
3. Calculate net contribution using current, site-specific fees, shipping, taxes, returns and cost of goods. Verify fee assumptions against current eBay seller documentation; never hard-code stale rates.
4. Draft the title, category, item specifics, condition, description, images, price, shipping and return terms. Ground every claim in evidence.
5. Present the complete draft, price rationale, expected fees and net estimate. Publication remains blocked until the user approves the exact listing unless an explicit standing mandate already covers this exact action and account.
6. Before any write, verify official eBay Sell API support, seller eligibility, scopes, marketplace/site, account state and idempotency strategy. Prefer the official API; never use scraping or browser automation as a workaround.
7. For an approved API write, record the request reference, returned listing/offer ID, state and timestamp. On timeout, reconcile by external reference before retrying.
8. Reconcile orders, fees, refunds, shipment and tracking from authoritative account data. Do not assume an order is paid or shipped from a listing status.
9. Report exceptions, account restrictions, returns, disputes and uncertain settlement states. Never silently retry or conceal a failure.

## Authority and safety
- This skill does not grant API access, account permissions, financial authority or permission to publish.
- No listing publication, price edit, offer, buyer message, refund, purchase, paid promotion or label purchase without the applicable explicit user mandate.
- Never message buyers on the user's behalf unless the user approves the exact message and recipient.
- Never scrape eBay pages. Do not use consumer-UI automation to bypass missing API capabilities.
- Keep credentials in the connected secret store; never place tokens in prompts, skill files, logs or tracking documents.
- Do not treat AI usage budget as inventory capital, advertising budget or seller funds.

## Output
Return a per-item report with evidence, comps methodology, draft URL/ID if created, fee assumptions, expected net, order/fulfilment state, unresolved questions and actions requiring approval.

## Source-specific caveat
This is an adaptation of the workflow structure in pauljones0/ebay-seller-skill. Its helper scripts, local tracking-repository scaffold and any browser-driven steps are not bundled or executed here. Verify every API endpoint and scope against current official eBay documentation before use.
