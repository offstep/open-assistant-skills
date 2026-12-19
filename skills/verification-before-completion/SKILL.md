---
name: verification-before-completion
description: Verify code, tests, builds, and task requirements with fresh evidence before reporting completion or success.
version: 1.0.0
---

# Verification Before Completion

## Use when
Before claiming a bug is fixed, a build succeeds, tests pass, a deployment is ready, a task is complete, or a change is safe to merge.

## Verification workflow
1. **Translate the claim into evidence.** Identify the exact command, test, inspection, or acceptance check that would prove it.
2. **Run it now.** Use the current working tree and the complete relevant command, not an old result.
3. **Read the result.** Check exit code, failures, warnings, skipped tests, and whether the output actually covers the claim.
4. **Check scope.** A unit test does not prove the production build; a build does not prove browser behavior; a screenshot does not prove backend persistence.
5. **Compare with requirements.** Re-read the acceptance criteria and inspect the diff or resulting artifact.
6. **Report precisely.** State what passed, what failed, what was not run, and why.

## Evidence mapping
| Claim | Minimum useful evidence |
|---|---|
| Tests pass | Relevant test suite output and exit code |
| Build succeeds | Production build command exits successfully |
| Type-safe | Project type-check command succeeds |
| Lint clean | Configured linter completes with no errors |
| UI works | Browser or device checks for the relevant flows and viewports |
| Bug fixed | A regression check reproduces the old failure before the fix and passes after, where feasible |
| Data persisted | Read-after-write verification through the intended application path |
| Task complete | Acceptance criteria checked individually and changed files/artifacts inspected |

## Important distinctions
- Do not infer a green build from a green linter.
- Do not infer end-to-end correctness from unit tests alone.
- Do not infer deployment success from a local build.
- Do not claim a test passed if it was not run in this task.
- If tooling is unavailable, provide the exact limitation and a manual alternative; mark the result unverified.
- Report pre-existing failures separately, but do not omit them from the verification summary.

## Output template
- **Verified:** checks actually run and their results.
- **Not verified:** checks not run and the reason.
- **Findings:** failures, warnings, and relevant logs.
- **Remaining risk:** behavior not covered by the evidence.

## Safety boundaries
Do not deploy, publish, merge, delete data, or make externally visible changes as part of verification unless the user explicitly authorizes that action. Never suppress or modify a failing test just to produce a passing result.
