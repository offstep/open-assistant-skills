# Proposed-skill review — batch 08 (10 skills)

**Scope:** next ten `proposed` skills in registry order after batches 01–07. All ten were reviewed against current official documentation, concrete failure scenarios, and safety boundaries. No skill is marked `tested` or `accepted`; behavioral cases are registered but the model-backed test runner is currently skipped by CI.

| Skill | Review findings and remediation |
|---|---|
| `composable-commerce` | Replaced optimistic inventory fallback with fail-closed unknown state; added deadlines, cancellation, outbox/CDC, at-least-once deduplication, idempotent consumers, failed-entry handling, DLQ/replay, saga/payment idempotency, payload minimization and least-privilege credentials. Clarified modular-monolith-first and data ownership. |
| `compose-multiplatform-patterns` | Fixed stale async search race with cancellation and error-state reset; distinguished Android lifecycle collection from common KMP code; isolated Android APIs; replaced Accompanist status-bar example with AndroidX edge-to-edge/WindowInsets guidance; clarified stable annotation and modifier-order limits. |
| `config-gc` | Added strict read-only-first workflow, root containment and symlink checks, one-item confirmation, overwrite-safe soft-delete, validated atomic settings edits, backups and privacy boundaries. Tightened example commands. |
| `config-health` | Clarified that hooks execute with full user permissions; added explicit hook consent, effective settings/scope review, parser blind-spot reporting, symlink/path containment, bounded execution and caveat that the repository timing is not a universal benchmark. |
| `configure-ecc` | Gated marketplace add/upgrade as separate mutations; required exact version pinning for npm fallback, preview and explicit approval before non-interactive apply; strengthened provider-scope verification and secret handling. |
| `connections-optimizer` | Added current API-access limits, LinkedIn approved-developer and first-degree restrictions, no scraping, personal-data minimization, uncertainty in scoring, per-batch confirmation, and no automatic follow/unfollow/invite/message. |
| `content-commerce` | Corrected GA4 deprecated attribution guidance; added server-side price/variant/availability validation, URL encoding, Product structured-data eligibility, truthful Offer values, consent/privacy and attribution-vs-causality limits; removed unsupported fixed placement heuristics. |
| `content-engine` | Added source factuality, rights/consent, preservation of uncertainty, platform-change verification, accessibility, privacy and exact publication approval gates. |
| `content-hash-cache-pattern` | Added validated hash syntax, symlink/path safety, schema/config-versioned cache keys, untrusted-cache validation, atomic writes, concurrency/size limits, snapshot consistency, privacy/retention and authenticity limits. |
| `context-and-decisions` | Added privacy/confidentiality restrictions for glossaries and ADR links; preserved explicit approval boundaries and unresolved-term handling. |

## Behavioral acceptance cases added

- `batch08-composable-outbox-inventory`
- `batch08-compose-kmp-lifecycle-race`
- `batch08-config-gc-safe-delete`
- `batch08-config-health-hook-threat`
- `batch08-configure-ecc-supply-chain`
- `batch08-social-graph-privacy`
- `batch08-content-commerce-attribution`
- `batch08-content-engine-rights`
- `batch08-content-cache-poisoning`
- `batch08-context-confidential-glossary`

Cases are linked from the registry. The structural CI checks registry/test linkage and targeted regression assertions; the model-backed behavioral smoke-test job is skipped, so the cases are not yet independently executed against a separate model/runtime.

## Primary references consulted

- AWS Prescriptive Guidance, Transactional outbox pattern: https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html
- AWS EventBridge delivery and retry behavior: https://docs.aws.amazon.com/eventbridge/latest/ref/event-delivery-level.html and https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-rule-retry-policy.html
- Android Developers, State in Jetpack Compose: https://developer.android.com/develop/ui/compose/state
- Kotlin Multiplatform, Navigation in Compose: https://kotlinlang.org/docs/multiplatform/compose-navigation.html
- Claude Code, Settings files and precedence: https://code.claude.com/docs/en/settings
- Claude Code, Hooks reference and security considerations: https://code.claude.com/docs/en/hooks
- LinkedIn, Connections API: https://learn.microsoft.com/en-us/linkedin/shared/integrations/people/connections-api
- X API, Get Followers and Follows: https://docs.x.com/x-api/users/get-followers
- Shopify Storefront API, Product query: https://shopify.dev/docs/api/storefront/latest/queries/product
- Google Search Central, Product snippet structured data: https://developers.google.com/search/docs/appearance/structured-data/product-snippet
- Google Analytics, Attribution models: https://support.google.com/analytics/answer/16291112?hl=en

## Status decision

All ten skills move from `proposed` to `reviewed`. None are marked `tested` or `accepted`. A review, source-level correction, and registered scenario are not equivalent to a successful model-backed behavioral test or independent certification.
