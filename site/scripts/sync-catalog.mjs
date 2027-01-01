import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
const siteRoot = path.resolve(here, "..");
const repoRoot = path.resolve(siteRoot, "..");
const registryPath = path.join(repoRoot, "registry.json");
const skillsRoot = path.join(repoRoot, "skills");
const outputPath = path.join(siteRoot, "src/data/catalog.generated.json");

function readDescription(markdown) {
  const frontmatter = markdown.match(/^---\s*\n([\s\S]*?)\n---/);
  if (!frontmatter) return "";
  const lines = frontmatter[1].split(/\r?\n/);
  for (let i = 0; i < lines.length; i++) {
    const match = lines[i].match(/^description:\s*(.*)$/);
    if (!match) continue;
    const value = match[1].trim();
    if (value === ">" || value === "|") {
      const parts = [];
      for (let j = i + 1; j < lines.length && /^\s+/.test(lines[j]); j++) parts.push(lines[j].trim());
      return parts.join(" ").replace(/\s+/g, " ").trim();
    }
    if ((value.startsWith('"') && value.endsWith('"')) || (value.startsWith("'") && value.endsWith("'"))) return value.slice(1, -1);
    return value;
  }
  return "";
}

function safeHttpsUrl(value) {
  if (typeof value !== "string") return null;
  try {
    const parsed = new URL(value);
    return parsed.protocol === "https:" ? parsed.toString() : null;
  } catch {
    return null;
  }
}

const registry = JSON.parse(fs.readFileSync(registryPath, "utf8"));
if (!Array.isArray(registry.skills)) throw new Error("registry.skills must be an array");

const seen = new Set();
const skills = registry.skills.map((item) => {
  if (!item.id || !/^[a-z0-9][a-z0-9-]*$/.test(item.id)) throw new Error(`Invalid skill id: ${item.id}`);
  if (seen.has(item.id)) throw new Error(`Duplicate skill id: ${item.id}`);
  seen.add(item.id);
  if (typeof item.path !== "string" || !item.path.startsWith("skills/")) throw new Error(`Invalid skill path for ${item.id}`);
  const filePath = path.resolve(repoRoot, item.path);
  if (!filePath.startsWith(skillsRoot + path.sep)) throw new Error(`Path traversal rejected: ${item.path}`);
  if (!fs.existsSync(filePath)) throw new Error(`Missing SKILL.md: ${item.path}`);
  const raw = fs.readFileSync(filePath, "utf8");
  const withoutFrontmatter = raw.replace(/^---\s*[\s\S]*?\n---\s*/, "");
  const excerpt = withoutFrontmatter
    .replace(/^#{1,6}\s+/gm, "")
    .replace(/[*_`>#\[\]{}]/g, "")
    .replace(/\s+/g, " ")
    .trim()
    .slice(0, 420);
  return {
    id: item.id,
    name: item.name || item.title || item.id,
    description: readDescription(raw),
    excerpt,
    version: item.version || "—",
    status: item.status || "proposed",
    category: item.category || "uncategorized",
    risk: item.risk || "unknown",
    origin: item.origin || "unknown",
    license: item.license || null,
    tests: Array.isArray(item.tests) ? item.tests : [],
    path: item.path,
    upstream: safeHttpsUrl(item.upstream)
  };
});

const categories = [...new Set(skills.map((skill) => skill.category))].sort();
const summary = {
  schemaVersion: registry.schemaVersion,
  repository: registry.repository,
  generatedAt: new Date().toISOString(),
  total: skills.length,
  counts: {
    statuses: Object.fromEntries(["proposed", "reviewed", "tested", "accepted", "rejected", "deprecated"].map((status) => [status, skills.filter((s) => s.status === status).length])),
    risks: Object.fromEntries(["low", "medium", "high"].map((risk) => [risk, skills.filter((s) => s.risk === risk).length])),
    withTests: skills.filter((s) => s.tests.length > 0).length,
    missingLicense: skills.filter((s) => !s.license).length
  },
  categories,
  skills
};
fs.mkdirSync(path.dirname(outputPath), { recursive: true });
fs.writeFileSync(outputPath, JSON.stringify(summary, null, 2) + "\n");
console.log(`Synced ${skills.length} skills across ${categories.length} categories.`);