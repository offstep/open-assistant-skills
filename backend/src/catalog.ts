import { createHash } from "node:crypto";
import { readFile } from "node:fs/promises";
import { dirname, isAbsolute, relative, resolve, sep } from "node:path";
import { fileURLToPath } from "node:url";
import { config } from "./config.js";

export type SkillStatus = "proposed" | "reviewed" | "tested" | "accepted" | "rejected" | "deprecated";
export interface SkillRecord {
  id: string; name: string; version: string; path: string; status: SkillStatus;
  category: string; risk: string; description?: string; origin?: string;
  upstream?: string; license?: string; tests?: string[];
}
interface Registry { schemaVersion: string; skills: SkillRecord[]; }

const repoRoot = process.env.OA_CATALOGUE_ROOT
  ? resolve(process.env.OA_CATALOGUE_ROOT)
  : resolve(dirname(fileURLToPath(import.meta.url)), "../../");
const registryPath = resolve(repoRoot, "registry.json");
const previewStatuses = new Set<SkillStatus>(["proposed", "reviewed", "tested"]);

export function resolveSkillPath(root: string, relativePath: string): string {
  if (!relativePath.startsWith("skills/") || relativePath.includes("\\") ||
      relativePath.split("/").some((part) => part === ".." || part === ".")) {
    throw new Error("Invalid skill path");
  }
  const candidate = resolve(root, relativePath);
  const rel = relative(root, candidate);
  if (!rel || rel.startsWith("..") || isAbsolute(rel) || !candidate.startsWith(resolve(root, "skills") + sep)) {
    throw new Error("Skill path escapes catalogue root");
  }
  return candidate;
}

async function loadRegistry(): Promise<Registry> {
  const raw = JSON.parse(await readFile(registryPath, "utf8")) as Registry;
  if (!raw || typeof raw.schemaVersion !== "string" || !Array.isArray(raw.skills)) throw new Error("Catalogue registry is malformed");
  const seen = new Set<string>();
  for (const skill of raw.skills) {
    if (!skill.id || seen.has(skill.id) || !skill.version || !skill.path ||
        !["proposed", "reviewed", "tested", "accepted", "rejected", "deprecated"].includes(skill.status)) {
      throw new Error("Catalogue contains an invalid or duplicate skill entry");
    }
    seen.add(skill.id);
  }
  return raw;
}

export async function listSkills(options: { query?: string; category?: string; preview?: boolean; limit?: number } = {}) {
  const registry = await loadRegistry();
  const query = options.query?.trim().toLocaleLowerCase();
  return registry.skills
    .filter((skill) => options.preview ? skill.status === "accepted" || previewStatuses.has(skill.status) : skill.status === "accepted")
    .filter((skill) => !options.category || skill.category === options.category)
    .filter((skill) => !query || [skill.id, skill.name, skill.category, skill.description ?? ""].join(" ").toLocaleLowerCase().includes(query))
    .slice(0, Math.min(Math.max(options.limit ?? 50, 1), 100))
    .map(({ id, name, version, status, category, risk, description, origin, upstream, license }) =>
      ({ id, name, version, status, category, risk, description, origin, upstream, license }));
}

export async function getSkill(id: string, preview = false) {
  const registry = await loadRegistry();
  const skill = registry.skills.find((entry) => entry.id === id);
  if (!skill || (skill.status !== "accepted" && !(preview && previewStatuses.has(skill.status)))) return null;
  const path = resolveSkillPath(repoRoot, skill.path);
  const instructions = await readFile(path, "utf8");
  return {
    ...skill, instructions,
    contentDigest: createHash("sha256").update(instructions).digest("hex"),
    catalogueCommit: config.CATALOGUE_COMMIT
  };
}

export async function catalogueSummary() {
  const registry = await loadRegistry();
  const statusCounts: Record<string, number> = {};
  for (const skill of registry.skills) statusCounts[skill.status] = (statusCounts[skill.status] ?? 0) + 1;
  return { schemaVersion: registry.schemaVersion, totalSkills: registry.skills.length, statusCounts, catalogueCommit: config.CATALOGUE_COMMIT };
}

export async function rankSkills(queryText: string, preview = false, limit = 20) {
  const registry = await loadRegistry();
  const tokens = [...new Set((queryText.toLocaleLowerCase().match(/[a-z0-9À-ÿ_-]{3,}/g) ?? []))];
  if (!tokens.length) return [];
  return registry.skills
    .filter((skill) => preview
      ? skill.status === "accepted" || previewStatuses.has(skill.status)
      : skill.status === "accepted")
    .map((skill) => {
      const id = skill.id.toLocaleLowerCase();
      const name = skill.name.toLocaleLowerCase();
      const category = skill.category.toLocaleLowerCase();
      const description = (skill.description ?? "").toLocaleLowerCase();
      const score = tokens.reduce((sum, token) => sum
        + (name.includes(token) ? 5 : 0)
        + (id.includes(token) ? 4 : 0)
        + (category.includes(token) ? 2 : 0)
        + (description.includes(token) ? 1 : 0), 0);
      return { skill, score };
    })
    .filter((entry) => entry.score > 0)
    .sort((a, b) => b.score - a.score || a.skill.id.localeCompare(b.skill.id))
    .slice(0, Math.min(Math.max(limit, 1), 30))
    .map(({ skill, score }) => ({ ...skill, matchScore: score }));
}
