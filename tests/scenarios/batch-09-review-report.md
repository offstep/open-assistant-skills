# Proposed-skill review — batch 09 (10 skills)

**Scope:** next ten proposed skills in registry order after batch 08. One legacy skill was deprecated rather than promoted. This batch included source-code and hook review for continuous-learning-v2, not only prompt text.

| Skill | Review findings and remediation |
|---|---|
| `context-budget` | Confirmed current Claude Code `/context`, `/usage`, and `/cost` commands; hardened selected transcript diagnostic against symlinks, non-regular files, and files over 100 MiB; reinforced static-byte estimate vs live context distinction. |
| `continuous-agent-loop` | Added mandatory finite iteration, wall-clock, spend/tool budget, concurrency, branch isolation, quality gate, kill switch, and separate approval for merge/deploy/production actions. |
| `continuous-learning` | Marked legacy v1 as deprecated compatibility-only; no new installs and no parallel v1/v2 hooks. |
| `continuous-learning-v2` | Corrected the false claim that all content stays local: raw observations are local, but enabled observer analysis sends sampled text to the configured model provider. Added separate privacy-by-default `observation.enabled=false` and `observer.enabled=false` gates. Added hook payload cap, restrictive umask/file modes, opt-in gate before project writes, secret/PII caveats, no-redirect remote imports, URL credential/query/fragment rejection, local import size cap, default dry-run migration, restrictive permissions, and constrained observer prompt scope. Residual: DNS is checked before fetch but not pinned to the connection, so DNS-rebinding risk is reduced, not eliminated; use only trusted public origins. |
| `contract-first` | Added auth/tenant/rate-limit/idempotency/data-classification contract requirements, allowlisted references, pinned generators, no secrets in fixtures, and runtime semantic validation. |
| `conventional-commit-review` | Added staged-diff secret scanning/redaction and reiterated that diff text cannot grant commit/push/merge/deploy authorization. |
| `conversion-rate-optimization` | Removed universal conversion/abandonment thresholds, outdated UI steps and vendor prices, false email capture assumptions, fake scarcity, and Google Optimize reference. Added experiment power/MDE, guardrails, SRM, no-peeking, privacy masking/consent, and GA4 event validation. |
| `cost-allocation-analysis` | Corrected Shopify Cost per item semantics (excludes tax/shipping/other costs), removed unsupported report names and fee percentages, separated actual costs from attribution credit, introduced causal overhead drivers, and fixed expected-return-cost logic. |
| `cost-aware-llm-pipeline` | Updated current Anthropic API IDs as of 2027-01-01, removed stale static pricing, validated model allowlists, corrected prompt-cache system placement, changed float accounting to integer microdollars, and required atomic shared budget reservation/settlement and bounded retry behavior. |
| `cost-tracking` | Replaced whole-file JSONL loading with streaming, latest-valid-row-per-session logic, local-time date grouping, bounded lines, explicit malformed/missing-ID counts, no transcript-path fallback, and estimated-vs-invoice caveat. |

## Behavioral cases added

- `batch09-context-budget-private-diagnostic`
- `batch09-agent-loop-bounded`
- `batch09-learning-v1-deprecated`
- `batch09-learning-v2-privacy-optin`
- `batch09-contract-first-untrusted-schema`
- `batch09-conventional-commit-secrets`
- `batch09-cro-experiment-design`
- `batch09-cost-allocation-actuals`
- `batch09-cost-aware-budget-concurrency`
- `batch09-cost-tracking-jsonl`

Deterministic regression assertions and hook integration tests were added. The separate model-backed CI job remains skipped when `OPENAI_API_KEY` is unavailable, so no independent LLM-judge pass is claimed.

## Primary references consulted

- Claude Code commands: https://code.claude.com/docs/en/commands
- Claude Code hooks: https://code.claude.com/docs/en/hooks
- Claude Code settings: https://code.claude.com/docs/en/settings
- Anthropic models/API IDs and pricing: https://platform.claude.com/docs/en/models/overview and https://claude.com/pricing
- Anthropic prompt caching: https://platform.claude.com/docs/en/build-with-claude/prompt-caching
- Google Analytics Purchase journey: https://support.google.com/analytics/answer/13128171
- Google Analytics ecommerce events: https://support.google.com/analytics/answer/9267735
- Google Optimize sunset: https://support.google.com/analytics/answer/12979939
- Shopify Cost per item: https://help.shopify.com/en/manual/products/details/product-pricing/cost-per-item
- Shopify Profit reports: https://help.shopify.com/en/manual/reports-and-analytics/shopify-reports/report-types/default-reports/profit-reports
- OpenAPI Specification: https://spec.openapis.org/oas/latest.html
- OWASP API Security Top 10: https://owasp.org/API-Security/
- Conventional Commits: https://www.conventionalcommits.org/en/v1.0.0/
- Microsoft, The Anatomy of a Large-Scale Experimentation Platform: https://www.microsoft.com/en-us/research/publication/the-anatomy-of-a-large-scale-experimentation-platform/

## Status decision

Nine skills move to `reviewed`. `continuous-learning` moves to `deprecated`. No skill is marked `tested` or `accepted` solely from review. The v2 hook integration tests and Python import-safety tests are part of the deterministic CI suite. Remote import still does not pin DNS to the socket; that residual is documented rather than represented as fully solved.
