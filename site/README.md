# Open Assistant Skills — Website

Astro static site with a selectively hydrated React Three Fiber hero. The source of truth remains the repository's root `registry.json` and each referenced `skills/**/SKILL.md`; the build script validates and derives a local catalogue snapshot.

## Requirements

- Node.js 20.3+ (Astro 5 runtime requirement)
- npm

## Local development

```sh
cd site
npm install
npm run dev
```

## Quality checks and production build

```sh
npm run check
npm run build
npm run preview
```

Both `check` and `build` run `scripts/sync-catalog.mjs` first. It rejects duplicate/invalid IDs, paths outside `skills/`, and missing skill files. Generated JSON is ignored by Git.

## Architecture

- Astro pages are statically generated and crawlable.
- `registry.json` remains the authoritative source for lifecycle, risk, category, origin, license and test references.
- Skill frontmatter supplies the description. The page links to the original SKILL.md for full instructions.
- React Three Fiber is an optional decorative island on the home page. Catalogue navigation is semantic HTML and does not depend on WebGL.
- The hero listens for changes to `prefers-reduced-motion` and switches to a static render when requested.
- Search and filters run locally over the pre-rendered catalogue.
- External upstream links are restricted to HTTPS URLs; registry paths are constrained to the skills directory.

## Deployment

No deployment workflow is configured by this site folder. The intended public URL is `https://offstep.github.io/open-assistant-skills/`, but publishing requires a separately approved hosting/workflow decision. Do not infer that the repository's existing workflows publish this site.

## Known validation boundary

This implementation has not yet been installed, built, browser-tested, audited with axe/Lighthouse, or tested on a physical mobile device. Run the checks above before treating it as release-ready.
