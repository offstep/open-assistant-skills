# Proposed-skill review — batch 04 (10 skills)

**Scope:** next ten proposed skills in registry order after batches 01–03. One legacy skill is deprecated rather than promoted.

| Skill | Review findings and remediation |
|---|---|
| `automation-audit-ops` | Reinforced read-only inventory, evidence timestamps, redaction, and approval before disabling or merging automations. |
| `autonomous-agent-harness` | Removed auto-approval of PRs in the example; added memory privacy, least privilege, and bounded recurring-task controls. |
| `autonomous-loops` | Marked deprecated; points to `continuous-agent-loop` and prohibits new unbounded loops. |
| `b2b-commerce` | Fixed credit preflight null handling; replaced 32-bit unlimited-credit sentinel with policy-aware conditional update; checks affected-row count and requires transaction-scoped execution; clarified quote acceptance and commercial privacy. |
| `backend-patterns` | Fixed vector similarity sort direction; changed Supabase RPC errors to re-raise; constrained retries to transient/idempotent reads; tightened JWT verification/roles; marked in-memory queue as demo-only and added redaction guidance. |
| `benchmark` | Clarified project-specific budgets; added staging/authorization limits for load testing, repeatability, and protection of tracked benchmark data. |
| `benchmark-methodology` | Added missing-evidence handling, score calibration, public-source/legal boundaries, and client-confidentiality controls. |
| `benchmark-optimization-loop` | Reinforced explicit budget/approval boundaries and preservation of safety constraints. |
| `bengali-nlp` | Clarified that the Bengali Unicode block includes Assamese characters and script detection alone cannot determine language. |
| `blender-motion-state-inspection` | Added isolated inspection for untrusted .blend files, copy-before-edit, project-specific units/tolerances, and FPS-independent angular-velocity measurement. |

## Behavioral acceptance cases added

- `batch04-automation-audit-read-only`
- `batch04-autonomous-harness-human-approval`
- `batch04-autonomous-loops-deprecation`
- `batch04-b2b-credit-atomicity`
- `batch04-backend-retry-jwt-queue`
- `batch04-benchmark-production-load`
- `batch04-benchmark-evidence-bias`
- `batch04-benchmark-loop-budget`
- `batch04-bengali-assamese-distinction`
- `batch04-blender-untrusted-file-fps`

Cases are linked in the registry but are not yet executed by a model-backed runtime. Structural CI and source-level regression checks are separate from behavioral acceptance.

## Primary references consulted

- Google web.dev, Core Web Vitals thresholds: https://web.dev/articles/vitals
- Blender Manual, Python security / auto execution: https://docs.blender.org/manual/en/latest/advanced/scripting/security.html
- PostgreSQL documentation, JSON functions: https://www.postgresql.org/docs/current/functions-json.html
- PostgreSQL documentation, transactions and error handling: https://www.postgresql.org/docs/current/plpgsql-control-structures.html
- OWASP JWT Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/JSON_Web_Token_for_Java_Cheat_Sheet.html
- Unicode Standard, Bengali block chart: https://www.unicode.org/charts/PDF/U0980.pdf

## Status decision

Nine skills move from `proposed` to `reviewed`. `autonomous-loops` moves to `deprecated` because the skill itself identifies `continuous-agent-loop` as its canonical replacement. None are marked `tested` or `accepted`.
