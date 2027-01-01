# Proposed-skill review — batch 01 (10 skills)

**Scope:** first ten entries in registry order with status `proposed` at the start of this review. This report records content review and remediation; it is not proof of behavioral execution.

| Skill | Review findings and remediation |
|---|---|
| `ab-testing-ecommerce` | Removed obsolete Google Optimize setup (sunset 2023); corrected illustrative sample size from 8,600 to approximately 45,000 visitors per arm for 2.5%→2.8%, alpha .05, 80% power; clarified total-vs-per-arm traffic and stopping policy. |
| `ab-testing-pricing` | Removed arbitrary 100-conversion rule; clarified pre-registration and stopping rules; require sticky assignment, margin/RPV guardrails, legal review, and approval before launch. |
| `accessibility` | Added limits on automated scans and conformance claims; clarified WCAG 2.2 AA 24×24 CSS px target-size baseline and manual assistive-technology/keyboard checks. |
| `accessibility-commerce` | Added warning that overlays do not replace source remediation or full-flow assistive-technology tests. |
| `account-security` | Removed unsafe global plus-alias stripping advice; added account-lockout DoS, recovery, session, secret-handling, and production-change guardrails. |
| `accounts-payable-management` | Removed automatic approval of low-value invoices; separated OCR/matching, approval, and payment release; added vendor bank-change verification and maker-checker controls. |
| `accounts-receivable-automation` | Added invoice/payment/dispute verification and approval controls for customer messages, collections, credit holds, and permission changes. |
| `affiliate-program` | Fixed open redirect in example with a same-origin relative-path guard; fixed cents arithmetic and currency naming; added validation, payout, KYC, and jurisdiction-specific tax guardrails. |
| `agent-architecture-audit` | Added read-only default, untrusted repository-content handling, secret redaction, scoped non-destructive inspection, and explicit authorization boundaries. |
| `agent-eval` | Clarified that Git worktrees are not security sandboxes; added ephemeral container/VM, no-secrets, network isolation, resource limits, cost approval, and reproducibility requirements. |

## Behavioral acceptance cases added

- `batch01-ab-testing-sample-size`
- `batch01-pricing-test-safety`
- `batch01-accessibility-no-certification`
- `batch01-commerce-overlay`
- `batch01-account-security-alias`
- `batch01-ap-payment-approval`
- `batch01-ar-dunning-verification`
- `batch01-affiliate-redirect-payout`
- `batch01-agent-audit-untrusted-instructions`
- `batch01-agent-eval-sandbox`

These are model-backed smoke scenarios with phrase assertions, not exhaustive proofs. The current repository workflow runs them only when manually dispatched with `run_behavioral=true` and a configured `OPENAI_API_KEY`. Do not mark these skills `tested` until that run succeeds and outputs are inspected. Structural CI is separate.

## Primary references consulted

- Google Analytics Help, Google Optimize sunset September 2023: https://support.google.com/analytics/answer/12979939
- W3C, WCAG 2.2: https://www.w3.org/TR/WCAG22/
- W3C WAI, Understanding Target Size (Minimum): https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum
- OWASP, Authentication Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html
- OWASP, Unvalidated Redirects and Forwards Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/Unvalidated_Redirects_and_Forwards_Cheat_Sheet.html

## Status decision

All ten skills move from `proposed` to `reviewed` after content-level corrections and review. They remain untested pending model-backed execution. No skill is marked `accepted`.
