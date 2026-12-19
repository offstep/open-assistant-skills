---
name: ci-cd-quality-gates
description: Design and maintain CI/CD pipelines with automated quality gates, secure secrets handling, staged releases, and rollback planning.
version: 1.0.0
---

# CI/CD Quality Gates

## Use when
Creating or modifying CI pipelines, GitHub Actions, build/test automation, release workflows, preview deployments, or deployment verification.

## Inspect first
- Identify repository host, package manager, runtime versions, build system, test commands, deployment provider, and existing workflow conventions.
- Inspect permissions, secrets usage, environment protection, branch rules, and current release process.
- Reuse pinned or supported action versions according to project policy; do not blindly copy old YAML snippets.

## Pull-request quality pipeline
Run the fastest checks first, then progressively more expensive checks:
1. Formatting and lint.
2. Type checking and static analysis.
3. Unit tests.
4. Integration tests against disposable services/data.
5. Production build.
6. Browser E2E for critical journeys when appropriate.
7. Dependency and secret scanning.
8. Artifact/provenance checks where relevant.

- Fail the pipeline on genuine failures; do not disable checks or weaken assertions to obtain green CI.
- Cache dependencies safely without caching secrets or user data.
- Upload test reports and browser traces on failure, with sensitive data scrubbed.
- Keep jobs isolated and use least-privilege workflow permissions.

## Secrets and supply chain
- Never hardcode credentials in workflow YAML or repository files.
- Use environment-scoped secrets and short-lived identity federation/OIDC when supported.
- Pin third-party actions to reviewed immutable revisions where feasible.
- Restrict permissions per job; avoid broad write permissions by default.
- Treat pull-request code and artifacts as untrusted, especially from forks.
- Avoid exposing secrets to untrusted PR workflows.

## Deployment design
- Separate CI verification from deployment.
- Use preview/staging environments before production.
- Require explicit approval or protected-environment gates for production when appropriate.
- Define health checks, smoke tests, monitoring window, and rollback criteria.
- Make deployments repeatable and traceable to a commit/artifact.
- Database migrations need a compatibility and rollback plan; do not assume application rollback reverses data changes.

## Failure diagnosis
- Read the failing step and logs; distinguish code, test, environment, dependency, and permission failures.
- Reproduce locally when practical.
- Do not rerun indefinitely without changing the diagnosis.
- Preserve failure artifacts and report flaky tests honestly.

## Safety
- Creating or editing a pipeline is not authorization to deploy.
- Never trigger production deployment, rollback, secret rotation, or destructive infrastructure changes without explicit approval.
- Do not expose secret values in logs, artifacts, or final reports.
