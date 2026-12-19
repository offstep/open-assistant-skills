---
name: neon-postgres-engineering
description: Build and operate applications on Neon with Postgres, branching, pooled/direct connections, migrations, autoscaling, and cost-aware query patterns.
version: 1.0.0
---

# Neon Postgres Engineering

## Use when
The project uses Neon, a Neon DATABASE_URL, Neon CLI/MCP, branch-per-PR workflows, pooled connections, autoscaling, scale-to-zero, or Neon-specific operational features.

## Verify current product behavior
Neon evolves quickly. Inspect the project's config and installed CLI/SDK, then verify relevant commands, limits, and features against current documentation: https://neon.com/docs and https://neon.com/docs/ai/skills.

## Connection selection
- Reuse an existing configured DATABASE_URL; do not create another project or fetch a replacement without need.
- Use pooled connections for typical serverless/web request workloads when compatible with the driver and transaction semantics.
- Use direct connections for migrations, pg_dump/restore, logical replication, and session-dependent operations where required.
- Never print connection strings or secrets in logs or final reports.
- Preserve the project's ORM and driver unless there is a concrete reason to change.

## Branch-first workflow
- Use isolated branches to test schema changes and migrations before production.
- Choose a normal branch when realistic data is needed; choose schema-only when data must not be copied and the feature is supported for the use case.
- Branches can contain sensitive data; apply least privilege and cleanup/expiry policies.
- Inspect branch ancestry and target project before creating, resetting, or deleting branches.
- Reset-from-parent is destructive to the child branch's diverged data. Explain the impact and require explicit approval before running it.
- Never reset or delete a production/root branch.

## Schema and migrations
- Manage schema as code with the project's migration tool.
- Test migrations on an isolated branch; use a direct connection where required.
- Inspect generated SQL and expected locks/backfills before applying.
- Prefer expand/migrate/contract for zero-downtime changes.
- Do not mix multiple migration systems for the same schema unless explicitly designed.

## Performance and cost
- Investigate slow queries with plans and representative parameters.
- Reduce overfetching: select needed columns, paginate, avoid N+1 queries, and aggregate close to the data when appropriate.
- Understand compute usage, autoscaling, scale-to-zero, storage growth, and network egress separately.
- Do not claim that scale-to-zero means storage is free.
- Measure before changing compute sizing or architecture.
- Consider read replicas only when workload and consistency needs justify them.

## Operational safety
- Verify project, branch, database, role, and environment before running any command.
- Use scoped credentials and least privilege.
- Treat branch creation, restore, reset, role changes, and connection changes as external actions that require user authorization.
- For destructive operations, require an explicit confirmation after describing exact target and consequence.
- Prefer read-only inspection when user intent is exploratory.

## Output
State project/branch context without exposing secrets, commands executed, verification results, and any unverified assumptions.
