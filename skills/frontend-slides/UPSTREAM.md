# Upstream provenance

- **Original project:** https://github.com/zarazhangrui/frontend-slides
- **Author:** Zara Zhang (@zarazhangrui)
- **Upstream license:** MIT (copyright notice retained in `LICENSE`).
- **Imported source:** upstream `main` at tree commit `9906a34d640d2111f724544cbc50f7f130569ae1`.
- **Local version:** portable adaptation for Open Assistant Skills.

## Adaptation notes

The core Frontend Slides workflow and its essential supporting files are retained. The optional 34-template `bold-template-pack` is not vendored in this portable edition. Style discovery therefore uses the 12 curated presets plus a custom wildcard design. References to the optional pack were removed from the adapted `SKILL.md`.

The Vercel deployment and PDF export scripts are included as optional utilities. Deployment is an externally visible production action: obtain explicit user approval before running it. Do not assume that reading this skill grants access to a Vercel account or authorizes deployment.

This skill has been structurally reviewed, but it has not yet passed behavioral scenario tests in this repository.
