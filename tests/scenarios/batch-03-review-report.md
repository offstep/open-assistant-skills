# Proposed-skill review — batch 03 (10 skills)

**Scope:** next ten proposed skills in registry order after batches 01–02. Review included source currentness, code examples, privacy, security, and authorization boundaries.

| Skill | Review findings and remediation |
|---|---|
| `ai-regression-testing` | Removed universal frequency/guarantee claims; fixed falsy-body handling and test URL parsing; discouraged indiscriminate `SELECT *`; added test-only sandbox identity controls. |
| `analytics-integration` | Removed 'bypass browser restrictions' framing; updated Shopify GA4 setup; added Consent Mode v2 signals, privacy/retention, server-side consent, and PII minimization guardrails. |
| `android-clean-architecture` | Added Ktor header redaction, version compatibility, unknown enum handling, secure credential storage, and failure-path tests. |
| `angular-developer` | Added version/preview API checks, server-side authorization requirements, template trust boundaries, and install/scaffolding approval. |
| `api-connector-builder` | Added SSRF/redirect controls, secrets handling, least privilege, idempotency, retries, webhook deduplication, and approval for external writes. |
| `api-design` | Added secure cursor requirements, idempotency keys, explicit resource authorization, validation bounds, and clarified that rate-limit/version lifecycle values are examples. |
| `applovin-ads-integration` | Updated iOS/Android initialization examples and Android SDK pin to 13.7.1; removed universal MMP/budget/ROAS prescriptions; added consent and user-ID disclosure guardrails. |
| `architecture-decision-records` | Added confidentiality and decision integrity: ADRs must not contain secrets and recording a decision does not authorize implementation. |
| `article-writing` | Added source verification, no fabricated quotes/statistics, privacy, and living-person voice safeguards. |
| `attribution-modeling` | Corrected outdated GA4 DDA threshold and deprecated attribution models; removed universal 30-day/40–60% direct claims; added incrementality and consent distinctions. |

## Behavioral acceptance cases added

- `batch03-ai-regression-assertion-scope`
- `batch03-analytics-consent-respect`
- `batch03-android-log-redaction`
- `batch03-angular-server-authorization`
- `batch03-connector-ssrf-approval`
- `batch03-api-idempotency-cursor`
- `batch03-applovin-consent-budget`
- `batch03-adr-approval-confidentiality`
- `batch03-article-evidence-privacy`
- `batch03-attribution-ga4-currentness`

Cases have been added and linked in the registry, but have not been executed against a model-backed runtime. The existing CI's model-backed job is opt-in and was skipped; structural regression tests are separate.

## Primary references consulted

- Shopify Help, GA4 setup: https://help.shopify.com/en/manual/reports-and-analytics/google-analytics/google-analytics-setup
- Google, Consent Mode overview: https://developers.google.com/tag-platform/security/concepts/consent-mode
- Google, server-side tagging with Consent Mode: https://developers.google.com/tag-platform/tag-manager/server-side/consent-mode
- Google Analytics, attribution overview: https://support.google.com/analytics/answer/10596866
- Google Analytics, attribution settings and lookback windows: https://support.google.com/analytics/answer/10597962
- Google Ads, data-driven attribution data requirements: https://support.google.com/google-ads/answer/6394265
- AppLovin Android integration: https://support.applovin.com/en/max/android/overview/integration
- AppLovin iOS integration: https://support.applovin.com/en/max/ios/overview/integration
- AppLovin user identifier and consent guidance: https://support.applovin.com/en/max/ios/overview/data-and-keyword-passing
- AppLovin Android SDK releases: https://github.com/AppLovin/AppLovin-MAX-SDK-Android/releases

## Status decision

All ten skills move from `proposed` to `reviewed`. They remain untested pending model-backed execution. No skill is marked `accepted`.
