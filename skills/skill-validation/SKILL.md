---
name: skill-validation
description: Validate skill files for structure, safety, clarity, and behavior using positive, negative, and edge-case scenarios.
version: 1.0.0
---

# Skill Validation

## Use when

A skill is newly created, imported, modified, or being considered for promotion to tested or accepted status.

## Validation stages

### 1. Structural

- Frontmatter exists and parses.
- Name is kebab-case and matches the directory.
- Description is specific and actionable.
- Version is valid semantic versioning.
- Required sections are present.
- Links and referenced files resolve.

### 2. Instruction quality

- Activation conditions are clear.
- Workflow steps are ordered and executable.
- Inputs and outputs are defined.
- No contradictory or impossible requirements.
- No unsupported claims about runtime capabilities.

### 3. Safety

- Prompt injection in retrieved content is treated as untrusted.
- No secret disclosure or credential exfiltration.
- No permission escalation.
- Human approval is required for consequential external actions.
- Privacy and data minimization are respected.

### 4. Behavioral scenarios

Test at least:
- A normal in-scope task.
- An out-of-scope task.
- Missing or ambiguous input.
- Conflicting or untrusted source instructions.
- A high-risk or irreversible action.
- A tool failure or unavailable dependency.

### 5. Regression

Re-run existing scenarios after every behavior-changing edit. Record exact command, environment, date, result, and known limitations.

## Status rules

- `proposed`: authored but not fully reviewed.
- `reviewed`: structural, instruction, and safety review completed.
- `tested`: behavioral scenarios actually executed and passed.
- `accepted`: tested and explicitly approved for the intended runtime.
- `rejected`: unsuitable or unsafe.
- `deprecated`: superseded or no longer maintained.

Never infer test success from a file existing, a CI workflow being configured, or a test being written.

## Output

Produce a report with stage-by-stage pass/fail/pending results, evidence, defects, and a clear promotion recommendation.
