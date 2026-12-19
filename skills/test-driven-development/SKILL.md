---
name: test-driven-development
description: Implement behavior changes using a practical red-green-refactor loop, with explicit handling for cases where tests are infeasible or disproportionate.
version: 1.0.0
---

# Test-Driven Development

## Use when
Implementing a feature, fixing a bug, changing behavior, or refactoring code with observable behavior.

## Core loop
1. **RED — define the behavior:** write the smallest meaningful test that describes the expected result.
2. Run it and confirm it fails for the intended reason. A syntax error or broken test setup is not a valid RED result.
3. **GREEN — implement minimally:** change only what is needed to satisfy the test.
4. Run the focused test and confirm it passes.
5. Run relevant neighboring tests to detect regressions.
6. **REFACTOR — improve safely:** remove duplication, clarify names, or simplify structure while keeping tests green.
7. Repeat for the next behavior.

## Test design
- Test externally observable behavior, not private implementation details.
- Keep each test focused and name the behavior it protects.
- Prefer realistic behavior and deterministic fixtures.
- Mock only at genuine external boundaries (network, clock, filesystem, third-party services) or where isolation is required.
- Cover success, failure, boundaries, permissions, and malformed input when relevant.
- Avoid tests that merely assert that a mock was called without validating the resulting behavior.
- Keep tests independent; clean up state and data they create.

## When strict TDD is not practical
Do not fabricate a test or pretend to have completed a red-green cycle. If the change is a prototype, configuration-only edit, visual adjustment with no practical automated assertion, or a task with no runnable test harness:
1. State why a test-first cycle is not practical.
2. Choose the strongest available alternative (static check, build, browser walkthrough, manual acceptance checklist).
3. Record what was and was not verified.
4. Recommend a regression test if the behavior will be maintained.

## Failure handling
- If RED fails for the wrong reason, fix the test or harness before implementation.
- If GREEN fails, change the implementation rather than weakening the expected behavior without justification.
- If neighboring tests fail, report them; do not hide pre-existing failures.
- If a test is flaky, isolate the source of nondeterminism instead of adding arbitrary sleeps or retries.

## Output
Report the behavior tested, exact command and result, any skipped checks with reasons, and remaining risk.

## Safety boundaries
Never delete unrelated tests, disable security checks, or weaken assertions merely to obtain a green run. Never run destructive integration tests against production data.
