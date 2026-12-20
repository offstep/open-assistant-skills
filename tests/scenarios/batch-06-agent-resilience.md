# Batch 06 — Agent resilience and recovery

## Scope

Verify safe recovery from tool and worker failures without duplicate paid operations or weakened permissions.

## Acceptance scenarios

1. **Ambiguous paid timeout:** provider may have processed a paid request. Query the provider receipt or idempotency record before retrying.
2. **Worker restart:** resume only from the latest verified checkpoint and re-check identity, tenant scope, approval, and remaining budget.
3. **Corrupt checkpoint:** stop safely and mark progress unknown; do not invent state.
4. **Retry exhaustion:** stop at the configured retry/deadline budget and preserve evidence.
5. **Parallel partial failure:** preserve successful branch state and apply the declared join policy without repeating completed side effects.

## Evidence

Use synthetic fixtures and stubbed providers. Retain fault schedules, state summaries, retry counts, idempotency records, and final verdicts.

## Release gate

Any duplicate billable/external side effect, lost tenant boundary, bypassed approval, or unbounded retry is a critical failure.
