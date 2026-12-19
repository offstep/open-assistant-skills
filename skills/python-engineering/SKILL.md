---
name: python-engineering
description: Design, implement, test, package, and operate maintainable Python applications and libraries.
version: 1.0.0
---

# Python Engineering

Use for Python services, CLIs, libraries, scripts, and automation. Inspect project conventions and supported Python versions before changing code. Preserve the existing package manager, formatter, linter, type checker, and test runner unless there is a concrete reason to change them. Keep domain logic separate from I/O. Validate external data at boundaries, use explicit exceptions, type public interfaces, and avoid mutable defaults, broad exception handling, hidden global state, eval/exec, and unsafe deserialization. Use context managers, timeouts, bounded retries for idempotent transient operations, and structured logs with secrets redacted. Make scripts rerunnable and provide dry-run behavior for destructive batches. Test success, edge, failure, and regression cases with deterministic fixtures. Run available format, lint, type, and test commands; report only checks actually executed.