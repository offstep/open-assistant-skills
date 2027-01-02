# Registry lifecycle and promotion evidence

## Purpose

The registry is the source of truth for skill identity, provenance, risk, and lifecycle state. A lifecycle label is a claim about evidence, not a measure of popularity or completeness.

## Status definitions

| Status | Meaning | Minimum evidence |
|---|---|---|
| `proposed` | Authored or imported; not yet fully reviewed | Valid registry entry and skill file |
| `reviewed` | Structural, instruction-quality, safety, provenance, and compatibility review completed | Review findings and disposition recorded in the relevant review record |
| `tested` | Behavioral scenarios were actually executed and passed in a named runtime | At least three positive, negative, and edge-case scenarios; reproducible execution record |
| `accepted` | Tested and explicitly approved for a defined use scope | All `tested` evidence plus a human approval record |
| `rejected` | Not suitable for inclusion or use | Reason recorded in review notes |
| `deprecated` | Superseded or no longer recommended | Replacement or deprecation rationale where applicable |

Never promote a skill because tests merely exist, a workflow is configured, or an LLM claims success without recorded execution.

## Registry evidence contract

Every entry must keep its canonical path at `skills/<id>/SKILL.md`, use a known status, origin, and risk value, and reference only behavioral cases assigned to that skill.

Imported origins (`curated-import`, `upstream-import`, and `adapted-upstream`) must record both an HTTPS `upstream` URL and the source `license`. Adapted upstream skills must also retain a local `LICENSE` and `UPSTREAM.md`. Original skills may omit upstream and license fields while the repository has no global license; that omission must not be interpreted as permission to reuse the content.

A `tested` or `accepted` entry must contain a `validation` object:

- `evaluated_at`: RFC 3339 timestamp with timezone.
- `commit`: 40-character Git commit SHA for the tested skill contents.
- `runner`: host/runtime and version used for the evaluation.
- `passed_case_ids`: all registered behavioral cases for the skill, with at least three cases covering positive, negative, and edge behavior.
- `report`: committed report path under `docs/evaluations/`.

Every listed case must exist, belong to the skill, and have passed. The report must contain the prompt, relevant runtime/tool context, outcome, and limitations. Do not store secrets or unnecessary personal data in reports.

An `accepted` entry must additionally contain an `approval` object:

- `approved_by`: accountable human reviewer.
- `approved_at`: RFC 3339 timestamp with timezone.
- `scope`: intended runtime and use case for which acceptance applies.

Acceptance is scoped; it does not imply universal compatibility or authorize external actions. Skills cannot grant permissions. Human approval remains required for consequential, irreversible, financial, or externally visible actions.

## Validation

Run the complete structural suite:

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

These checks validate metadata and evidence references. They do not execute LLM behavior or independently establish that a skill works correctly. Model-backed evaluations remain opt-in and must be reported separately from structural CI.
