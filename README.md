# Open Assistant Skills

A curated, tested library of reusable procedures that improve the quality, consistency, and safety of assistant work.

This repository is a **skills source library**. Adding a skill here does not modify a model's weights or automatically install it into every ChatGPT session. Skills are loaded only by compatible runtimes or tools that explicitly support them.

## Principles

- **Evidence before confidence:** distinguish verified facts, assumptions, and unknowns.
- **Test before adoption:** every skill must have acceptance criteria and scenario tests.
- **Least privilege:** a skill may guide work; it cannot grant permissions or authorize external actions.
- **Human approval:** consequential, irreversible, financial, or externally visible actions require explicit user approval.
- **Provenance:** record upstream sources, licenses, adaptations, and version.
- **Small and composable:** one skill should solve one coherent class of tasks.

## Structure

- `skills/` — skill definitions, each in its own directory with a `SKILL.md`.
  - `frontend-slides/` — portable HTML presentation workflow adapted from Zara Zhang's MIT-licensed project.
  - `react-frontend-engineering/` — version-aware React architecture, performance, accessibility, and implementation guidance.
  - `test-driven-development/` — practical red-green-refactor workflow.
  - `verification-before-completion/` — evidence gate before completion claims.
  - `senior-architecture-review/` — evidence-first architecture mapping and risk assessment.
  - `browser-qa/` — reliable browser-based QA with Playwright.
  - `supabase-engineering/` — Supabase Auth, RLS, Storage, Edge Functions, and migrations.
  - `postgres-engineering/` — PostgreSQL schema, query, connection, locking, and security guidance.
  - `neon-postgres-engineering/` — Neon connections, branches, migrations, and cost-aware operations.
  - `application-security/` — threat modeling and web/agent security hardening.
  - `api-contract-design/` — stable API contracts, validation, compatibility, and idempotency.
  - `ci-cd-quality-gates/` — secure CI pipelines, quality gates, and release safeguards.
  - `product-opportunity-research/` — evidence-led product and market validation.
  - `commerce-unit-economics/` — contribution margin, break-even, and pricing stress tests.
  - `supplier-discovery/` — supplier comparison, verification status, and landed-cost checks.
  - `inventory-replenishment-planning/` — stock cover and reorder recommendations.
  - `product-page-conversion/` — evidence-based product-page and accessibility review.
  - `commerce-retention-messaging/` — consent-aware lifecycle messaging drafts.
  - `agent-resource-governance/` — central budgets, quotas, approval gates, brokered credentials, and cost reconciliation.
  - `agent-evaluation-governance/` — repeatable agent evaluations, regression gates, and evidence-based release decisions.
  - `prompt-injection-defense/` — trust-boundary controls for untrusted content, retrieval, and tool use.
  - `agent-incident-response/` — containment, investigation, recovery, and post-incident learning for agent systems.
  - `agent-resilience-testing/` — deterministic sandbox fault tests for retries, checkpoints, and safe recovery.
- `registry.json` — machine-readable catalogue and lifecycle state.
- `docs/` — standards, evaluation methodology, and source provenance.
- `tests/` — scenario plans and validation scripts. `tests/scenarios/` contains acceptance plans for the engineering and commerce collections; model-backed behavioral execution is tracked separately.

## Lifecycle

`proposed → reviewed → tested → accepted`

A skill can also be `rejected` or `deprecated`. Never mark a skill tested or accepted without recorded evidence.

## Adding a skill

1. Create `skills/<skill-id>/SKILL.md`.
2. Use the required frontmatter: `name`, `description`, `version`.
3. Define when to use it, inputs, workflow, safety boundaries, output, and failure handling.
4. Add positive, negative, and edge-case scenarios.
5. Review licensing and provenance.
6. Run validation and record the result in `registry.json`.

## License

No repository-wide license has been selected yet. Until one is added, do not assume the contents are licensed for unrestricted reuse. Each imported skill must retain its upstream license and attribution requirements.
