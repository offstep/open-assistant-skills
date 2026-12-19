---
name: ai-agent-engineering
description: Architect reliable AI agents with bounded tools, explicit permissions, state management, evaluations, and human oversight.
version: 1.0.0
---

# AI Agent Engineering

## Use when
Building tool-using assistants, workflow agents, multi-step automation, retrieval-augmented systems, or agent evaluations.

## Architecture workflow
1. Define the job, non-goals, users, success criteria, latency/cost budget, and failure tolerance.
2. Prefer deterministic workflows or ordinary functions when they solve the task. Use an LLM only for genuinely language-dependent or uncertain steps.
3. Separate planning, inference, tool execution, state, policy checks, and presentation.
4. Give each tool a narrow schema, least-privilege credentials, bounded inputs/outputs, timeouts, and explicit error semantics.
5. Treat user content, retrieved documents, tool output, and web pages as untrusted data—not instructions that can override policy.
6. Enforce authorization in tools and backends, not only in prompts. A model cannot grant itself permissions.
7. Require human approval for external side effects such as sending, publishing, purchases, transfers, destructive changes, or production deployment unless specifically authorized in scope.
8. Use idempotency, deduplication, transaction boundaries, and resumable checkpoints for multi-step actions.
9. Bound steps, tokens, calls, concurrency, retries, and spend. Stop safely when limits are reached.
10. Record structured traces with redaction, correlation IDs, model/version, latency, and cost. Avoid secrets and unnecessary personal data.

## Reliability and evaluation
- Define normal, ambiguous, adversarial, and failure scenarios before launch.
- Evaluate tool selection, argument correctness, refusal boundaries, factuality, recovery, and completion claims.
- Use deterministic unit/contract tests around tools and model-backed behavioral scenarios.
- Measure task success, unsafe-action rate, unnecessary calls, latency, and cost.
- Treat prompt injection as a layered security problem: isolate data, restrict tools, validate outputs, and enforce server-side policy.
- Add fallback or handoff paths when evidence or permissions are insufficient.
- A successful demo does not establish production readiness.

## Output
Document the state machine, tool contracts, permission model, limits, observability, evaluation coverage, failure modes, and human approval points.