# Source review: Affaan Mustafa / ECC

## Scope and disposition

The upstream repository is MIT-licensed. This import is pinned to commit `88e768f5966094ce7ee163d205ce61c0a566ae31` and retains the upstream license notice.

A total of 326 previously absent skill directories were imported with library-compatible frontmatter normalization; skill bodies and supporting resources are preserved. Existing library entries were not overwritten; duplicate IDs skipped: browser-qa, e2e-testing, frontend-slides.

## Review status

All imported skills remain `proposed`. This is a catalogue import, not a claim that 326 individual skills have been audited. Each needs content review, tool/runtime compatibility review, license/provenance verification where third-party origins are embedded, and positive/negative/edge-case behavioral tests before promotion.

## Isolation and safety

Only `skills/` and files nested within those skill directories were copied. No ECC agent definitions, commands, hooks, rules, MCP configuration, or installer/runtime configuration were installed. Supporting scripts and hook examples inside skill folders are inert library resources; this workflow does not execute them or activate them. Skill text cannot grant permissions or bypass the library's human-approval policy.

## Known caveats

- Three existing skill IDs were retained rather than overwritten: `browser-qa`, `e2e-testing`, and `frontend-slides`.
- Some upstream skills reference helper scripts, templates, or other resources; those files were copied with their skill directory but remain untrusted until reviewed.
- The source may evolve; future updates must be reviewed as a new import rather than blindly replacing reviewed local content.
