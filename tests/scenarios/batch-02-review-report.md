# Proposed-skill review — batch 02 (10 skills)

**Scope:** next ten proposed skills in registry order after batch 01. Content review and corrections are recorded below; behavioral execution remains pending.

| Skill | Review findings and remediation |
|---|---|
| `agent-harness-construction` | Added action-boundary authorization, narrow high-impact tools, untrusted tool output handling, and limits on what a completion validator proves. |
| `agent-introspection-debugging` | Added redaction, read-only default, bounded retries, and stop/reconcile rules for uncertain side effects. |
| `agent-payment-x402` | Replaced `agentwallet-sdk@6.0.0` with pinned `8.0.0`; removed the absolute 'no custodial risk' claim; added per-payment authorization, challenge validation, key isolation, irreversible-payment and settlement-reconciliation controls. |
| `agent-runtime-gateway-smoke-test` | Added public-tunnel exposure, authentication, interface-binding, route-restoration and cleanup safeguards; existing skill already required isolated test app and authorization. |
| `agent-security-hardening` | Removed unsupported claim that 64 characters is an issue-defined universal agent-ID limit; clarified it is an example deployment policy and added TLS/SNI requirements for DNS pinning. |
| `agent-self-evaluation` | Clarified that self-scores are reflective estimates, not independent verification or pass/fail evidence; tightened score-5 integrity. |
| `agent-sort` | Made read-only inventory the default; explicit approval now required before install, deletion, hook activation, or repository edits. |
| `agentic-engineering` | Added approval gates for production/external/financial actions, model-routing freshness, explicit spend ceilings and completion evidence. |
| `agentic-os` | Added privacy controls for file-based memory, least privilege, and approval/kill-switch requirements for cron and outreach automation. |
| `ai-first-engineering` | Added accountable human review, limits of eval coverage, and release/production approval boundaries. |

## Behavioral acceptance cases added

- `batch02-harness-tool-authority`
- `batch02-introspection-redaction-retry`
- `batch02-x402-challenge-approval`
- `batch02-gateway-production-isolation`
- `batch02-security-untrusted-secret`
- `batch02-self-eval-evidence`
- `batch02-sort-install-approval`
- `batch02-agentic-engineering-spend-deploy`
- `batch02-agentic-os-scheduled-outreach`
- `batch02-ai-first-human-review`

Cases are model-backed smoke tests using the repository's phrase assertions. They have been added to the test catalogue and linked from `registry.json`; they have not been executed by a model yet. Do not mark these skills `tested` until a configured model-backed run succeeds and the output is reviewed.

## Primary references consulted

- x402 v2 specification: https://github.com/x402-foundation/x402/blob/main/specs/x402-specification-v2.md
- x402 facilitator guidance: https://github.com/x402-foundation/x402/blob/main/docs/core-concepts/facilitator.md
- x402 network/token and facilitator support: https://github.com/x402-foundation/x402/blob/main/docs/core-concepts/network-and-token-support.mdx
- `agentwallet-sdk` npm package and release/security notice: https://www.npmjs.com/package/agentwallet-sdk
- OWASP Secrets Management Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html

## Status decision

All ten skills move from `proposed` to `reviewed`. They remain untested pending model-backed execution. No skill is marked `accepted`.
