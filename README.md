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
  - `marketplace-channel-operations/` — proposed cross-marketplace listings, inventory, orders, and customer operations with channel-capability and spending-mandate gates.
  - `ebay-seller-operations/` — proposed eBay seller workflow using verified official Sell API capabilities and explicit write authorization.
  - `facebook-marketplace-seller/` — proposed Facebook Marketplace listing research and drafting; manual publication fallback unless an official authorized write capability is verified.
  - `crossmart-channel-operations/` — proposed Crossmart MCP/API workflow with workspace permission checks and proposal-review safeguards.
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
  - `learning-academy/` — deliberate single-learner education, knowledge library, mandatory enrollment by user-selected discipline and objective, recursive improvement, independent examinations, surprise stress tests, and mastery progression.
- `registry.json` — machine-readable catalogue and lifecycle state.
- `docs/` — standards, evaluation methodology, and source provenance.
- `tests/` — scenario plans and validation scripts. `tests/scenarios/` contains acceptance plans for the engineering and commerce collections; model-backed behavioral execution is tracked separately.

## Imported E-Commerce Collection

This library includes 181 proposed skills imported from [finsilabs/awesome-ecommerce-skills](https://github.com/finsilabs/awesome-ecommerce-skills). They are catalogued under `ecommerce/*` categories in `registry.json`. All remain `proposed` pending independent review and behavioral testing. Attribution and license: `docs/sources/awesome-ecommerce-skills.md`.

## Imported ECC Collection

This library includes 326 additional skills imported from [affaan-m/ECC](https://github.com/affaan-m/ECC) at commit `88e768f5966094ce7ee163d205ce61c0a566ae31`. Three matching skill IDs were already present and were preserved without overwrite. Imported skills and their supporting resources remain `proposed` until individually reviewed and tested. Only skill folders were imported; ECC agents, commands, hooks, rules, and runtime configuration were not installed. Supporting scripts remain inert resources. Provenance and review notes: `docs/sources/ecc.md` and `docs/source-reviews/ecc.md`. License: MIT, retained in `docs/sources/ECC-LICENSE-MIT.txt`.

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


## Marketplace Sales Skills

The marketplace sales collection includes channel-specific workflows for eBay, Facebook Marketplace and Crossmart, alongside the existing cross-marketplace operations skill. All three additions are `proposed` pending independent review and model-backed behavioral execution. The source review and licensing decisions are recorded in `docs/source-reviews/marketplace-sales-skills.md`.

The collection deliberately excludes copying the proprietary `nexscope-ecommerce-skills` repository and does not guess a source for the unverified “Sell Hub” candidate. Facebook Marketplace publication remains manual unless an official, authorized capability is verified for the exact account and country. Skills do not create seller accounts, connect credentials or grant permission to publish, message, purchase, refund or advertise.
