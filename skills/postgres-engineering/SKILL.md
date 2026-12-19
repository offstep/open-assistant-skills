---
name: postgres-engineering
description: Design, query, migrate, secure, and troubleshoot PostgreSQL databases with attention to query plans, indexes, concurrency, RLS, pooling, and operational safety.
version: 1.0.0
---

# PostgreSQL Engineering

## Use when
Writing SQL, changing schemas, designing indexes, authoring migrations, tuning queries, configuring connections, reviewing RLS, or diagnosing locks, timeouts, and database load.

## Inspect first
- Identify PostgreSQL version, driver, ORM, migration tool, hosting provider, and connection mode.
- Inspect schema, constraints, indexes, query patterns, data volume assumptions, and existing migration conventions.
- Check whether the workload is OLTP, analytics, background jobs, or mixed.
- Confirm whether a query or migration targets local, staging, branch, or production.

## Query performance
1. Capture the actual SQL and representative parameters.
2. Use `EXPLAIN (ANALYZE, BUFFERS)` only when execution is safe; ANALYZE executes the query.
3. Inspect sequential scans, row-estimate errors, join order, sort/hash spills, buffer reads, and loops.
4. Add indexes to support observed predicates, joins, and ordering; consider partial or composite indexes only when query patterns justify them.
5. Avoid indexing every column: indexes cost storage and slow writes.
6. Select only required columns, paginate large results, and eliminate N+1 access patterns.
7. Re-measure with representative data; do not claim an optimization without evidence.

## Schema design
- Use appropriate types, NOT NULL, CHECK, UNIQUE, and foreign-key constraints to encode invariants.
- Choose primary keys deliberately; use stable identifiers and avoid leaking sequential identifiers as authorization.
- Normalize by default; denormalize only for measured access patterns with a consistency strategy.
- Store timestamps with time zone where they represent real instants; define UTC conventions.
- Use JSONB for flexible/document-like attributes, not as a substitute for relational modeling.
- Plan retention, archival, and deletion behavior for large or sensitive data.

## Migrations
- Make migrations reviewable, ordered, and repeatable where possible.
- Prefer additive expand/migrate/contract changes for live systems.
- Consider lock duration, table rewrites, index build behavior, backfill size, and rollback strategy.
- Use concurrent index creation where appropriate and compatible with the migration runner.
- Test against a disposable database or isolated branch with realistic schema and representative data.
- Never assume rollback is safe after data transformations or destructive DDL.

## Connections and transactions
- Use pooling appropriate to the runtime; understand transaction/session semantics before using a transaction pooler.
- Bound pool sizes across all application instances to avoid exhausting server connections.
- Keep transactions short; do not wait on user input or external APIs inside a transaction.
- Use explicit transaction boundaries and a consistent lock acquisition order.
- Retry serialization failures/deadlocks only when the whole transaction is safe to replay.
- Use idempotency for externally retried writes.

## Concurrency and locking
- Diagnose blocking with pg_stat_activity and lock views before killing sessions.
- Use the narrowest lock and shortest transaction that preserves correctness.
- Use optimistic concurrency/version columns when lost updates are possible.
- Do not use advisory locks as a substitute for a documented ownership model.
- Avoid long-running idle transactions.

## Security and RLS
- Use parameterized queries; never concatenate untrusted input into SQL.
- Apply least-privilege roles and separate application, migration, and admin credentials.
- Enable RLS when clients can access tables directly; write policies for both visibility and mutation.
- Test cross-tenant and non-owner access explicitly.
- Treat SECURITY DEFINER functions, views, triggers, extensions, and search_path as privileged surfaces.
- Never put credentials in migrations, logs, source control, or client bundles.

## Operations
- Monitor query latency, connection saturation, deadlocks, replication lag, disk growth, vacuum health, and error rates.
- Use pg_stat_statements where available.
- Set statement and lock timeouts appropriate to the operation.
- Backups are useful only if restore procedures are tested.
- Before any destructive operation, verify target database, backup/recovery path, and explicit authorization.

## Output
Report the evidence, SQL/migration impact, index trade-offs, locking considerations, tests run, and remaining risks. Separate measured results from hypotheses.
