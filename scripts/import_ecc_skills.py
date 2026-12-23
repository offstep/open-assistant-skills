#!/usr/bin/env python3
"""Import ECC skill definitions and their supporting resources as inert library content."""
from __future__ import annotations
import argparse, json, re, shutil
from pathlib import Path

UPSTREAM = "https://github.com/affaan-m/ECC"
UPSTREAM_COMMIT = "88e768f5966094ce7ee163d205ce61c0a566ae31"
SKIP_EXISTING = {"browser-qa", "e2e-testing", "frontend-slides"}

def frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end < 0:
        return {}
    block = text[3:end]
    out: dict[str, str] = {}
    current = None
    for line in block.splitlines():
        if line.startswith("  ") and current == "metadata":
            m = re.match(r"\s+([A-Za-z0-9_-]+):\s*(.*)", line)
            if m:
                out["metadata_" + m.group(1)] = m.group(2).strip().strip('"').strip("'")
            continue
        m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if m:
            current = m.group(1)
            out[current] = m.group(2).strip().strip(chr(34)).strip(chr(39))
    return out

def normalize_skill(text: str, slug: str, version: str) -> str:
    if not text.startswith("---"):
        text = f"---\nname: {slug}\ndescription: Imported ECC skill.\nversion: {version}\n---\n\n" + text
        return text
    end = text.find("\n---", 3)
    if end < 0:
        return f"---\nname: {slug}\ndescription: Imported ECC skill.\nversion: {version}\n---\n\n" + text
    lines = text[3:end].splitlines()
    out = []
    saw_name = saw_description = saw_version = False
    for line in lines:
        if re.match(r"^name:\s*", line):
            out.append(f"name: {slug}")
            saw_name = True
        elif re.match(r"^version:\s*", line):
            out.append(f"version: {version}")
            saw_version = True
        elif re.match(r"^description:\s*", line):
            out.append(line)
            saw_description = True
        else:
            out.append(line)
    if not saw_name:
        out.insert(0, f"name: {slug}")
    if not saw_description:
        out.insert(1 if out else 0, "description: Imported ECC skill.")
    if not saw_version:
        insert_at = 2 if len(out) >= 2 else len(out)
        out.insert(insert_at, f"version: {version}")
    return "---\n" + "\n".join(out) + text[end:]

def category_for(slug: str) -> str:
    s = slug.lower()
    if any(k in s for k in ("security", "owasp", "hipaa", "compliance", "osint")): return "security"
    if any(k in s for k in ("agent", "ai-", "llm", "model", "prompt", "token", "harness", "learning", "orchestrat", "eval")): return "ai-engineering"
    if any(k in s for k in ("test", "qa", "benchmark", "verification", "regression")): return "testing"
    if any(k in s for k in ("database", "postgres", "mysql", "redis", "sql", "prisma", "migration")): return "database"
    if any(k in s for k in ("deploy", "docker", "kubernetes", "terraform", "devops", "infra", "cloud", "network")): return "devops"
    if any(k in s for k in ("frontend", "react", "vue", "angular", "swift", "kotlin", "python", "golang", "java", "django", "rails", "laravel", "nodejs", "typescript", "flutter", "android", "ios")): return "software-engineering"
    if any(k in s for k in ("design", "motion", "video", "slides", "icon", "brand", "creative")): return "creative-production"
    if any(k in s for k in ("finance", "payment", "billing", "trading", "defi", "wallet", "investor", "x402")): return "finance"
    if any(k in s for k in ("docs", "documentation", "writing", "article", "content")): return "documentation"
    return "engineering"

def risk_for(slug: str) -> str:
    s = slug.lower()
    if any(k in s for k in ("security", "osint", "healthcare", "hipaa", "trading", "payment", "wallet", "defi", "x402", "compliance")): return "high"
    if any(k in s for k in ("docs", "documentation", "writing", "article", "brand-voice")): return "low"
    return "medium"

def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", required=True, type=Path)
    args = ap.parse_args()
    root = Path(".")
    source = args.source / "skills"
    dest = root / "skills"
    registry_path = root / "registry.json"
    registry = json.loads(registry_path.read_text(encoding="utf-8"))
    existing = {item["id"] for item in registry.get("skills", [])}
    existing_dirs = {p.name for p in dest.iterdir() if p.is_dir()} if dest.exists() else set()
    imported = []
    skipped = []
    for folder in sorted(p for p in source.iterdir() if p.is_dir()):
        slug = folder.name
        if slug in existing_dirs or slug in SKIP_EXISTING or slug in existing:
            skipped.append(slug)
            continue
        skill_file = folder / "SKILL.md"
        if not skill_file.is_file():
            skipped.append(slug + " (missing SKILL.md)")
            continue
        target = dest / slug
        shutil.copytree(folder, target)
        raw_skill = skill_file.read_text(encoding="utf-8", errors="replace")
        meta = frontmatter(raw_skill)
        original_name = meta.get("name") or slug
        description = meta.get("description") or f"Imported ECC skill: {original_name}"
        candidate_version = meta.get("metadata_version") or meta.get("version") or "1.0.0"
        version_match = re.search(r"\\d+\\.\\d+\\.\\d+", candidate_version)
        version = version_match.group(0) if version_match else "1.0.0"
        (target / "SKILL.md").write_text(normalize_skill(raw_skill, slug, version), encoding="utf-8")
        registry["skills"].append({
            "id": slug,
            "name": slug,
            "title": original_name,
            "version": version,
            "path": f"skills/{slug}/SKILL.md",
            "status": "proposed",
            "category": category_for(slug),
            "risk": risk_for(slug),
            "origin": "upstream-import",
            "upstream": f"{UPSTREAM}/tree/{UPSTREAM_COMMIT}/skills/{slug}",
            "license": "MIT",
            "tests": [],
            "notes": "Imported from ECC with library-compatible frontmatter normalization. Pending independent content, safety, compatibility, and behavioral review. Supporting scripts/hooks are stored as inert resources and are not installed or executed."
        })
        imported.append({"id": slug, "name": slug, "title": original_name, "version": version, "description": description})
    registry["skills"].sort(key=lambda x: x["id"])
    registry_path.write_text(json.dumps(registry, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    license_src = args.source / "LICENSE"
    if license_src.is_file():
        shutil.copy2(license_src, root / "docs/sources/ECC-LICENSE-MIT.txt")

    source_doc = f"""# ECC upstream import

- Source: {UPSTREAM}
- Pinned upstream tree commit: `{UPSTREAM_COMMIT}`
- License: MIT (copyright notice retained in `docs/sources/ECC-LICENSE-MIT.txt`)
- Upstream catalogue: 329 skill directories at the pinned commit.
- Imported in this change: {len(imported)} new skill directories and their supporting files.
- Existing name collisions preserved without overwrite: {len(skipped)} ({", ".join(skipped)}).
- Registry lifecycle: every imported entry is `proposed`; no skill is marked reviewed, tested, or accepted by this bulk import.

Only the upstream `skills/` tree is imported. ECC agent definitions, commands, hooks, rules, MCP configurations, installer scripts, and runtime configuration are intentionally excluded. Supporting files inside an imported skill directory are retained as reference resources only: this library does not install, enable, or execute them. Agents must retrieve skills on demand from this library.
"""
    (root / "docs/sources/ecc.md").write_text(source_doc, encoding="utf-8")
    review_doc = f"""# Source review: Affaan Mustafa / ECC

## Scope and disposition

The upstream repository is MIT-licensed. This import is pinned to commit `{UPSTREAM_COMMIT}` and retains the upstream license notice.

A total of {len(imported)} previously absent skill directories were imported with library-compatible frontmatter normalization; skill bodies and supporting resources are preserved. Existing library entries were not overwritten; duplicate IDs skipped: {", ".join(skipped)}.

## Review status

All imported skills remain `proposed`. This is a catalogue import, not a claim that 326 individual skills have been audited. Each needs content review, tool/runtime compatibility review, license/provenance verification where third-party origins are embedded, and positive/negative/edge-case behavioral tests before promotion.

## Isolation and safety

Only `skills/` and files nested within those skill directories were copied. No ECC agent definitions, commands, hooks, rules, MCP configuration, or installer/runtime configuration were installed. Supporting scripts and hook examples inside skill folders are inert library resources; this workflow does not execute them or activate them. Skill text cannot grant permissions or bypass the library's human-approval policy.

## Known caveats

- Three existing skill IDs were retained rather than overwritten: `browser-qa`, `e2e-testing`, and `frontend-slides`.
- Some upstream skills reference helper scripts, templates, or other resources; those files were copied with their skill directory but remain untrusted until reviewed.
- The source may evolve; future updates must be reviewed as a new import rather than blindly replacing reviewed local content.
"""
    (root / "docs/source-reviews/ecc.md").write_text(review_doc, encoding="utf-8")
    readme_path = root / "README.md"
    readme = readme_path.read_text(encoding="utf-8")
    section = f"""## Imported ECC Collection

This library includes {len(imported)} additional skills imported from [affaan-m/ECC]({UPSTREAM}) at commit `{UPSTREAM_COMMIT}`. Three matching skill IDs were already present and were preserved without overwrite. Imported skills and their supporting resources remain `proposed` until individually reviewed and tested. Only skill folders were imported; ECC agents, commands, hooks, rules, and runtime configuration were not installed. Supporting scripts remain inert resources. Provenance and review notes: `docs/sources/ecc.md` and `docs/source-reviews/ecc.md`. License: MIT, retained in `docs/sources/ECC-LICENSE-MIT.txt`.

"""
    if "## Imported ECC Collection" not in readme:
        anchor = "## Lifecycle"
        if anchor in readme:
            readme = readme.replace(anchor, section + anchor, 1)
        else:
            readme += "\n" + section
        readme_path.write_text(readme, encoding="utf-8")
    print(json.dumps({"imported": len(imported), "skipped": skipped, "registry_total": len(registry["skills"])}, ensure_ascii=False))

if __name__ == "__main__":
    main()
