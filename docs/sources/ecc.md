# ECC upstream import

- Source: https://github.com/affaan-m/ECC
- Pinned upstream tree commit: `88e768f5966094ce7ee163d205ce61c0a566ae31`
- License: MIT (copyright notice retained in `docs/sources/ECC-LICENSE-MIT.txt`)
- Upstream catalogue: 329 skill directories at the pinned commit.
- Imported in this change: 326 new skill directories and their supporting files.
- Existing name collisions preserved without overwrite: 3 (browser-qa, e2e-testing, frontend-slides).
- Registry lifecycle: every imported entry is `proposed`; no skill is marked reviewed, tested, or accepted by this bulk import.

Only the upstream `skills/` tree is imported. ECC agent definitions, commands, hooks, rules, MCP configurations, installer scripts, and runtime configuration are intentionally excluded. Supporting files inside an imported skill directory are retained as reference resources only: this library does not install, enable, or execute them. Agents must retrieve skills on demand from this library.
