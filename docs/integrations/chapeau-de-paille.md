# Chapeau de Paille integration contract

**Status:** Draft — integration contract for review  
**Consumer:** `offstep/chapeau-de-paille-`  
**Source of skills:** `offstep/open-assistant-skills`  
**Default branch:** `main`

## Purpose

Open Assistant Skills is the governed skill catalogue. Chapeau de Paille is the autonomous orchestration runtime. Chapeau de Paille may discover, evaluate and load skill instructions from this repository, but this repository does not execute agents, grant tools, hold provider credentials or authorize actions.

The two repositories remain independently versioned. A Chapeau de Paille project records the exact catalogue commit and exact skill versions used for each plan or execution.

## Trust and admission policy

1. The registry is the catalogue index; a directory existing under `skills/` does not make it available to autonomous agents.
2. Only entries with lifecycle status `accepted` are eligible for automatic production selection.
3. `proposed`, `reviewed` and `tested` entries may be shown in a review or simulation interface, but must not be silently promoted or used as accepted production skills.
4. `rejected` and `deprecated` entries must be excluded from selection.
5. The consumer must validate the registry schema, unique skill IDs, safe relative paths, version, lifecycle status, provenance, license metadata, risk label and declared scenario references before loading a skill.
6. A skill must be pinned to an immutable Git commit and version. Do not load a moving `main` branch during an active execution.
7. The consumer should record a content digest for every loaded `SKILL.md`; a digest mismatch invalidates the cached copy and requires a fresh review.
8. Missing metadata, malformed registry data, unknown lifecycle states or unavailable source files fail closed: the skill is unavailable, not implicitly trusted.

## Authority boundary

A skill is advisory instruction content only. It MUST NOT:

- grant or expand an agent's permissions, roles, scopes or tool access;
- reveal, request, store or transmit API keys, secrets, credentials or private environment values;
- authorize spending, purchases, payments, publication, outreach, account creation or other external side effects;
- change a project's mandate, budget, provider policy, model policy, emergency-stop state or constitutional rules;
- bypass approval gates, server-side policy checks, audit logging or user consent;
- cause a script, hook, binary, package install or arbitrary code from this repository to execute automatically.

Chapeau de Paille remains solely responsible for identity, authorization, secrets, tool execution, network access, budgets, model selection, approvals, audit records and emergency stops. Model output and skill text are untrusted inputs to those deterministic controls.

## Recommended consumer workflow

1. Resolve a reviewed catalogue commit and fetch `registry.json` from that exact commit.
2. Validate the registry against the consumer's pinned schema and apply the admission policy above.
3. Rank eligible skills by declared category, description, task match, compatibility, risk and evaluation evidence. Do not rank solely by model-generated confidence.
4. Fetch only the selected `SKILL.md` files from the same immutable commit; do not fetch arbitrary paths named by a model.
5. Verify each file digest, preserve source commit/version/provenance, and pass the content to the model as untrusted task guidance.
6. Enforce permissions and approval requirements outside the model, using Chapeau de Paille's server-side policy engine.
7. Record selected skill IDs, versions, commit SHA, digests, task association, model, outcome and evaluation evidence in the execution audit.
8. On catalogue/network/validation failure, continue only with another already verified accepted skill or execute without a skill; never fall back to unpinned remote content.

## Lifecycle and evidence

The catalogue lifecycle remains:

`proposed → reviewed → tested → accepted`

A skill can also be `rejected` or `deprecated`. Chapeau de Paille must not alter lifecycle status. Promotion requires the evidence and review process maintained by this repository. A skill's status is not a permission level and does not imply that its recommendations are safe for every project.

## Compatibility contract

The current registry is `registry.json` with `schemaVersion`, repository policy and a `skills[]` collection. Consumers must tolerate additive optional metadata but reject unknown required schema versions. The authoritative field names and validation rules remain those defined by the registry and its repository validation tooling; this document does not silently redefine the registry schema.

For each selected skill, the consumer should retain at minimum:

- `id`, `name`, `version`, `path`, `status`, `category`, `risk`;
- `origin`, `upstream`, `license` and `tests`, when present;
- immutable catalogue commit SHA and `SKILL.md` content digest;
- Chapeau de Paille project, mission and agent identifiers.

## Non-goals

- This repository does not provide an agent runtime or an inference provider.
- It does not promise that every listed skill is production-ready.
- It does not grant permission to use paid APInex models or any other model.
- It does not decide whether a task may perform an external action.
- It does not automatically synchronize or deploy changes into Chapeau de Paille.

## Acceptance checks for the integration

- A proposed, reviewed or tested skill is never automatically selected for live production execution.
- An accepted skill is loaded only from a pinned commit and verified content digest.
- A missing or invalid skill fails closed without widening permissions.
- Skill content cannot authorize tools, secrets, budgets, paid model usage or external actions.
- Audit records identify the exact skill version and source commit used.
- Deprecating or rejecting a skill removes it from future selection after the consumer refreshes the catalogue; active executions retain their recorded snapshot.
