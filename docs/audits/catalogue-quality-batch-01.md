# Catalogue quality audit — Batch 01

Date: 2027-01-02  
Scope: first-pass content review of 10 high-impact / representative skills from the current `main` catalogue. This is a targeted sample, not a certification of all 541 registered skills.

## Method

Reviewed the complete skill files for:
- scope and activation clarity;
- safety boundaries around external or irreversible actions;
- contradictory instructions;
- brittle, time-sensitive product/UI/version claims;
- likely overlap with adjacent skills;
- suitability of the declared risk level.

No skill was promoted, executed, or changed during this review. Static reading is not behavioral validation.

## Findings

### F-01 — Database migration guidance contains a policy contradiction
**Skill:** `database-migrations`  
**Severity:** High  
**Evidence:** The core principles say production migrations are forward-only and rollbacks use new forward migrations. The checklist nevertheless requires every migration to have both UP and DOWN scripts unless explicitly marked irreversible.  
**Impact:** An agent may generate or recommend a DOWN migration and imply that production rollback should be performed by running it, contradicting the forward-only production policy.  
**Recommendation:** Separate local/test reversibility from production recovery. State explicitly that DOWN scripts may support disposable environments, but production recovery uses a reviewed forward corrective migration or a verified restore procedure. Require backup/restore and lock/impact assessment before production execution.

### F-02 — Deployment strategy overstates zero-downtime guarantees
**Skill:** `deployment-patterns`  
**Severity:** Medium  
**Evidence:** The rolling deployment section labels the strategy “Zero downtime” as a general benefit.  
**Impact:** Rolling replacement alone does not guarantee zero downtime; readiness checks, capacity, backward-compatible schema/API changes, load-balancer behavior, and graceful shutdown are required.  
**Recommendation:** Qualify the claim as “can achieve low/no downtime when prerequisites are met” and enumerate those prerequisites. Never describe rollback as instant unless the deployment platform and stateful dependencies support it.

### F-03 — Marketing automation has unqualified performance claims and action boundaries need strengthening
**Skill:** `email-marketing-automation`  
**Severity:** Medium  
**Evidence:** The overview states automated flows achieve “3–5x higher open rates” without a cited source, cohort, or qualification. The skill also gives prescriptive discount and campaign-flow recipes.  
**Impact:** An agent may repeat an unsupported benchmark as fact or configure customer-facing sends/discounts without first validating consent, suppression, jurisdiction, audience, offer economics, and explicit send approval.  
**Recommendation:** Remove or qualify the numeric performance claim; require current platform documentation for feature claims; add a preflight covering lawful basis/consent, suppression and unsubscribe state, frequency caps, test sends, discount approval, and explicit human confirmation before any live campaign.

### F-04 — Account-security instructions rely on brittle platform and plugin defaults
**Skill:** `account-security`  
**Severity:** Medium  
**Evidence:** The skill gives fixed navigation paths, plugin names, and lockout defaults (including attempt counts and durations) for Shopify/WooCommerce.  
**Impact:** UI, plan entitlements, plugin defaults, and platform-managed controls change. Copying example lockout values without threat modelling can also create denial-of-service or account-recovery problems.  
**Recommendation:** Label all numbers as examples, inspect the installed plugin/version and current vendor docs, and test lockout/recovery behavior before production. Distinguish customer-account controls from administrator-account controls.

### F-05 — Payment skill has a large and fast-moving operational surface
**Skill:** `agent-payment-x402`  
**Severity:** High  
**Evidence:** The 38 KB skill spans multiple chains, SDKs, facilitators, buyer/seller flows, and payment execution. It already warns that protocol-level x402 does not itself enforce budgets or approvals and requires live facilitator checks.  
**Impact:** The breadth creates substantial version-drift and transaction-risk exposure. A skill instruction cannot itself enforce signer isolation, recipient allowlists, budget checks, or approval at the actual payment boundary.  
**Recommendation:** Split buyer-side payment execution from seller-side integration and chain-specific setup; keep a short shared safety contract. Require version-pinned vendor docs, testnet-only validation first, signer isolation, recipient/network/amount validation, replay/idempotency controls, and explicit approval before mainnet transactions. Do not treat prompt-level spending instructions as enforcement.

## Positive observations

- `agent-security-hardening` has strong action-boundary language: untrusted content is treated as data, validation is required immediately before side effects, and mock-only tests are not presented as proof of isolation.
- `browser-qa` clearly separates production read-only checks from approved safe test data and prohibits real payment or irreversible flows without authorization.
- `email-ops` is evidence-first: it distinguishes drafted/sent/blocked/awaiting-verification and prohibits claiming a send without Sent-folder evidence.
- `deep-research` explicitly warns that crawled content is untrusted and that MCP names, quotas, and result shapes drift.
- `application-security` and `agent-security-hardening` overlap in security fundamentals but have distinct scopes (general application security vs. agent-runtime trust boundaries); do not merge them solely because of shared vocabulary.

## Follow-up queue

1. Resolve F-01 and F-02 with narrow edits and regression cases.
2. Strengthen F-03 and F-04 before marking those skills behaviorally ready.
3. Consider splitting F-05 only after a dependency map and consumer review; avoid breaking existing skill IDs/links.
4. Continue the catalogue review in risk-prioritized batches, then run semantic duplicate detection across the full corpus.
5. Keep all current lifecycle statuses unchanged until actual runtime evaluations and the required evidence are recorded.

## Limitations

This batch reviewed 10 files, not the entire catalogue. No live vendor documentation was checked in this batch; time-sensitive platform statements are therefore flagged for verification rather than declared false. No behavioral tests were executed.
