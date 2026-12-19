---
name: api-contract-design
description: Design stable REST, GraphQL, and module interfaces with explicit contracts, validation, consistent errors, compatibility, and idempotency.
version: 1.0.0
---

# API Contract Design

## Use when
Creating or changing API endpoints, GraphQL schemas, frontend/backend contracts, service interfaces, or public module boundaries.

## Contract-first workflow
1. Identify consumers, trust boundaries, compatibility constraints, and expected traffic.
2. Define request/response schemas, required/optional fields, invariants, errors, pagination, and authorization requirements before implementation.
3. Review existing observable behavior; undocumented behavior may already be relied upon.
4. Implement the contract and tests together.
5. Document versioning, deprecation, and migration expectations.

## REST conventions
- Use resource-oriented paths and HTTP methods consistently.
- Use appropriate status codes: 200/201/202/204, 400, 401, 403, 404, 409, 422, and 500.
- Use one structured error envelope with stable machine-readable codes and safe human-readable messages.
- Do not expose stack traces, SQL errors, tokens, or internal implementation details.
- Define pagination explicitly; use cursor pagination for large or changing datasets where suitable.
- Define filtering, sorting, ordering, and maximum page sizes.
- Use consistent naming and timestamp/enum formats.

## Validation and trust
- Validate external request bodies, query params, headers, and third-party responses at boundaries.
- Treat third-party API payloads as untrusted, even when typed in the client.
- Keep validation schemas close to the contract and derive types where the stack supports it.
- Enforce authorization at the resource level, not merely at the route or role level.
- Avoid leaking database schema details into public API contracts unless intentionally exposed.

## Compatibility
- Prefer additive optional fields over breaking changes.
- Do not silently change field meanings, ordering guarantees, nullability, or error semantics.
- Deprecate in stages: announce, instrument usage, support old and new forms, migrate consumers, then remove with approval.
- Use explicit API versions only when the compatibility model requires them; avoid needless version proliferation.

## Idempotency and concurrency
- For retryable mutations, define idempotency-key scope, retention, conflict behavior, and response replay semantics.
- Claim idempotency keys atomically and bind them to the authenticated principal and operation.
- Use optimistic concurrency/version checks where lost updates are possible.
- Do not generate a fresh idempotency key for every retry.

## Testing
- Contract tests for request/response shape and status codes.
- Negative tests for malformed input, unauthorized access, cross-tenant access, and conflicts.
- Compatibility tests for existing consumers.
- Integration tests for persistence and external dependency behavior.

## Output
Provide endpoint/interface tables, example payloads, error semantics, authorization notes, compatibility strategy, and tests run. Distinguish proposed contracts from implemented behavior.
