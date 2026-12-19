---
name: e2e-testing
description: Plan and implement reliable end-to-end tests across complete user workflows, APIs, persistence, and external service boundaries.
version: 1.0.0
---

# End-to-End Testing

## Use when
A feature must be verified across multiple application layers. Use browser-qa for focused browser inspection; use this skill for complete cross-layer acceptance behavior.

## Workflow
1. Translate requirements into user journeys and observable acceptance criteria. Identify roles, permissions, initial state, transitions, and failure outcomes.
2. Map each journey to boundaries: client, API, database, queues, storage, and third-party integrations.
3. Prioritize critical revenue/data flows, authentication and authorization, destructive actions, and known regressions.
4. Isolate test data with dedicated test tenants/databases, unique fixtures, deterministic setup, and cleanup. Never run destructive tests against production.
5. Use stable accessible selectors; avoid brittle CSS selectors, arbitrary sleeps, and order-dependent tests.
6. Use documented sandboxes, contract-compatible fakes, or explicit test doubles for external services. Label mocked behavior honestly.
7. Assert user-visible outcomes and important persisted effects. Verify server-side authorization independently of hidden or disabled UI controls.
8. Capture failure diagnostics with secrets redacted: traces, screenshots, console errors, request metadata, and relevant logs.
9. Make tests parallel-safe and bounded. Retries must not conceal product defects.
10. Run targeted journeys and then the relevant suite; report environment, test counts, skipped cases, failures, and artifacts.

## Quality rules
- Test invalid input, expired sessions, permission denial, network interruption, duplicate submission, and partial failure where relevant.
- Validate keyboard and accessible interaction on critical flows.
- Do not use production customer data in fixtures.
- A green E2E run proves only the tested journeys in the tested environment.

## Output
Map each requirement to a scenario, implementation, environment, and observed result. Separate passed, failed, skipped, mocked, and unverified behavior.