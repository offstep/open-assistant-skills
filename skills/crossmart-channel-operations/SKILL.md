---
name: crossmart-channel-operations
description: Operate a seller catalogue, channel listings, inventory and orders through an authorized Crossmart MCP or REST connection, using its workspace permissions and approval workflow.
version: 1.0.0
---

# Crossmart Channel Operations

## Use when
A seller connects Crossmart to manage products, listings, stock and orders across supported channels such as Shopify and eBay.

## Preconditions
- Confirm the intended Crossmart workspace and connected stores.
- Confirm an authenticated, authorized Crossmart MCP or REST connection.
- Read current channel capability/status documentation for each connected store.
- Verify the actor's permissions and the workspace's proposal/approval settings.
- Keep API keys in the connector's secure secret store, never in prompts or files.

## Workflow
1. Read the workspace, connected stores and current channel status before proposing changes.
2. Use Crossmart's product catalogue and inventory ledger as the source of truth only after confirming the workspace's data model and sync configuration.
3. For new products, provide complete, evidence-backed product data. Create drafts only when the connected tools explicitly support draft creation.
4. For listings, verify channel-specific required attributes, category, price, stock, content limits and current capability status. Shopify and eBay support must be confirmed from live channel state; do not assume planned channels are live.
5. For stock changes, inspect available and reserved quantities and the relevant inventory history. Never overwrite or infer stock from stale external snapshots.
6. For orders, reconcile canonical order IDs, payment state, fulfilment state and duplicate webhook/event IDs before acting.
7. Use the Crossmart proposal/review mechanism. Do not bypass it or change workspace settings to grant an agent more authority.
8. Before applying a change, show the exact product/listing/stock/order changes and obtain approval unless a valid standing mandate covers the specific action.
9. After an approved change, read back the authoritative state and report the resulting IDs, status and activity-log evidence.
10. On timeout, reconcile the current object state before retrying. On API errors, policy warnings or account restrictions, stop the affected operation and report the blocker.

## Authority and safety
- MCP connectivity is not blanket permission. Follow the connected workspace's roles, API-key scopes and approval settings.
- Never ask for or expose marketplace passwords or API keys in chat.
- No supplier purchase, payment, refund, advertising spend or other money movement without a separate explicit financial mandate.
- Do not assume Google Merchant or Etsy support is live; verify current channel status and connector capabilities.
- Do not bypass proposal review, platform restrictions, seller eligibility or rate limits.

## Output
Return workspace/store context, channel capability status, proposed/applied changes, product/listing/order IDs, inventory evidence, approval state, activity-log references and unresolved blockers.

## Documentation
This skill is an original workflow guide based on Crossmart's public agent/MCP documentation. The upstream Crossmart repository's own skill directory is not copied. Verify current API/MCP behavior and channel availability at runtime.
