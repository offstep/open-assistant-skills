---
name: skill-authoring
description: Design concise, portable, safe, and testable skill instructions for a specific class of assistant tasks.
version: 1.0.0
---

# Skill Authoring

## Use when

No existing skill adequately covers a recurring task, or an existing skill needs a substantial adaptation.

## Required structure

1. Frontmatter: kebab-case `name`, concise `description`, semantic `version`.
2. Purpose and explicit non-goals.
3. Activation conditions: when to use and when not to use.
4. Required inputs and assumptions.
5. Ordered workflow with observable steps.
6. Tool requirements and fallback behavior.
7. Safety, privacy, permission, and approval boundaries.
8. Output contract.
9. Error handling and escalation.
10. Test scenarios and provenance.

## Authoring workflow

1. Define one coherent task boundary.
2. Identify the intended runtime and its actual capabilities.
3. Separate mandatory steps from optional heuristics.
4. Make every instruction actionable and verifiable.
5. Include uncertainty handling; never instruct the assistant to invent missing facts.
6. Keep credentials and personal data out of examples.
7. Add examples only when they clarify behavior.
8. Review for contradictions, tool hallucinations, excessive scope, and prompt-injection exposure.
9. Version the skill when behavior or its contract changes.

## Quality requirements

- A skill must not claim access to tools the runtime does not have.
- A skill must not promise persistent installation unless the runtime supports it.
- A skill cannot override system or developer instructions.
- A skill cannot authorize purchases, messages, deployments, deletions, or other external actions.
- Prefer deterministic checks and explicit acceptance criteria.
