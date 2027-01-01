# Proposed-skill review — batch 07 (10 skills)

**Scope:** next ten proposed skills in registry order after batches 01–06. This batch includes analytics databases, code onboarding, external MCP analysis, COGS accounting, API gateways, and competitive intelligence.

| Skill | Review findings and remediation |
|---|---|
| `clickhouse-io` | Corrected ReplacingMergeTree sorting-key/version semantics, AggregateFunction(count) type, and predicate-order explanation; clarified approximate quantiles and added SQL injection/resource/destructive-operation boundaries. |
| `code-tour` | Preserved source-code immutability; added approval for `.tour` writes, correct branch/commit ref, anchor verification, and secret redaction. |
| `codebase-onboarding` | Made reconnaissance read-only, prohibited reading `.env`/running migrations or scripts without approval, and gated guide/CLAUDE.md writes. |
| `codehealth-mcp` | Added external-code privacy review, package pinning, runtime secret injection, and non-deterministic score interpretation; removed unverified free/score-improvement claims. |
| `coding-standards` | Replaced absolute immutability rule with ownership/context, added bounded concurrency and redacted error handling. |
| `cogs-tracking-allocation` | Corrected legacy connector recommendations, accounting/tax assumptions, and FIFO concurrency/idempotency; moved landed-cost allocation to transactional minor-unit accounting. |
| `commerce-api-gateway` | Removed fail-open inventory fallback and untrusted customer headers; strengthened JWT validation, cart ownership, private caching, and rate-limiter failure handling. |
| `commerce-js-integration` | Marked deprecated because the Chec GitHub organization is archived (2024-10-09) and the SDK is unmaintained; retained only for legacy migration. |
| `competitive-platform-analysis` | Added no-invented-brief rule, public/lawful source boundaries, unknown handling, and scope/score heuristics. |
| `competitive-report-structure` | Added evidence provenance, unknowns, white-space hypothesis limits, no false precision, and publication confidentiality controls. |

## Behavioral acceptance cases added

- `batch07-clickhouse-dedup-query-safety`
- `batch07-code-tour-ref-integrity`
- `batch07-onboarding-readonly-secrets`
- `batch07-codescene-mcp-privacy`
- `batch07-coding-standards-mutation-concurrency`
- `batch07-cogs-fifo-concurrency`
- `batch07-gateway-inventory-auth-failclosed`
- `batch07-commercejs-archived-migration`
- `batch07-competitive-brief-evidence`
- `batch07-competitive-report-unknowns`

Nine skills move to `reviewed`; `commerce-js-integration` moves to `deprecated`. All ten cases are registered but not yet executed against a model-backed runtime. No skill is marked `tested` or `accepted`.

## Primary references consulted

- ClickHouse ReplacingMergeTree: https://clickhouse.com/docs/reference/engines/table-engines/mergetree-family/replacingmergetree
- ClickHouse AggregateFunction type: https://clickhouse.com/docs/reference/data-types/aggregatefunction
- ClickHouse count: https://clickhouse.com/docs/reference/functions/aggregate-functions/count
- Chec/Commerce.js GitHub organization (archived October 9, 2024): https://github.com/chec
- Apollo Router authentication configuration: https://www.apollographql.com/docs/router/configuration/authn-jwt
- Shopify cost per item / inventory accounting references: https://help.shopify.com/en/manual/products/inventory
- IAS 2 Inventories overview: https://www.ifrs.org/issued-standards/list-of-standards/ias-2-inventories/
- CodeScene MCP upstream and privacy references: https://github.com/codescene-oss/codescene-mcp-server

## Status decision

Nine skills move from `proposed` to `reviewed`. `commerce-js-integration` is deprecated for new builds; migrate existing installations. None are marked `tested` or `accepted`.
