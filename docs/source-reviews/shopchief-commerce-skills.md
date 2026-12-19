# ShopChief Commerce Skills — source intake review

- Repository: https://github.com/ai-project-official/shopchief-commerce-skills
- Source commit reviewed: e1a98639f7d7b68870199d09d012f999cc94ba82
- Repository license: MIT; upstream copyright notice must be retained for copied portions.
- Published catalog reviewed: 360 skills across 10 commerce categories.
- Review date: 2026-12-19.

## Decision

Use this repository as a curated upstream source, not as a bulk import. The catalogue is large and has skill-level license variation: some packages are MIT and others Apache-2.0. Before importing any individual skill, inspect its complete SKILL.md, bundled references/assets, per-skill LICENSE, upstream metadata and external-tool assumptions. Preserve the exact applicable license and attribution.

Do not copy the entire repository or install its optional ShopChief service integration as a side effect. A skill package does not grant access to a merchant account, Shopify store, DataForSEO, analytics provider, or paid API. Tool names and schemas in the source are host-specific; rewrite integrations to require discovery of the tools actually available in the target runtime.

## Candidate commerce areas for staged intake

Prioritize skills that add distinct merchant workflows and can operate with supplied data or generally available tools:

1. Product opportunity research — evidence-based go/test/no-go decisions, demand vs sales distinctions, uncertainty and market scope.
2. Profit and unit economics — contribution margin, cost attribution, discount profitability and cash-flow constraints.
3. Supplier discovery — comparable supplier evidence, MOQ, lead time, samples and risk checks; no fabricated verification.
4. Inventory and replenishment — stock position, lead-time demand, service level, cash and purchase constraints.
5. Product page conversion — evidence-led product page diagnosis and reviewable copy/layout recommendations.
6. Retention and lifecycle messaging — consent, suppression, frequency caps, truthful claims and draft-before-send.
7. Commerce SEO and structured data — separate technical indexability, product pages, collections and structured-data correctness.
8. Merchant content and creative — verified product facts, rights-cleared assets and publish approval gates.

## Existing overlap and guardrails

The current library already has general application security, API contracts, React frontend engineering, CI/CD, architecture review, browser QA, and database engineering. Do not import near-duplicates that merely rename those topics. ShopChief's Shopify-specific operations should remain distinct from generic frontend engineering and must require the actual connected Shopify tools and current API schemas.

No ShopChief skill is registered as installed by this review. Each selected skill must pass license/provenance review, adaptation, structural validation and behavioral scenarios before its registry status can advance.

## First curated collection authored locally

The first six workflows have now been authored in this library as original procedures, using the public catalogue only to identify useful commerce problem areas. No ShopChief skill text, code, bundled assets, or license-restricted package was copied.

- `product-opportunity-research`
- `commerce-unit-economics`
- `supplier-discovery`
- `inventory-replenishment-planning`
- `product-page-conversion`
- `commerce-retention-messaging`

All six are registered as `reviewed`, not `tested` or `accepted`. Six corresponding behavioral cases and a scenario plan have been added. Structural CI passed on run 50506026641; the model-backed behavioral job was skipped because it is a separate manual workflow requiring the repository's `OPENAI_API_KEY` secret. No skill is eligible for Chapeau import yet.
