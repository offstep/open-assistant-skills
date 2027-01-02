import test from "node:test";
import assert from "node:assert/strict";
import { resolveSkillPath } from "../src/catalog.js";

test("resolves only canonical skills paths inside the catalogue", () => {
  const root = "/srv/open-assistant-skills";
  assert.equal(resolveSkillPath(root, "skills/example/SKILL.md"), "/srv/open-assistant-skills/skills/example/SKILL.md");
});

test("rejects traversal and non-canonical skill paths", () => {
  const root = "/srv/open-assistant-skills";
  for (const path of ["../secrets.txt", "docs/README.md", "skills/../../secrets.txt", "skills\\example\\SKILL.md", "/etc/passwd"]) {
    assert.throws(() => resolveSkillPath(root, path));
  }
});

import { rankSkills } from "../src/catalog.js";

test("preview router can rank eligible skills by task vocabulary", async () => {
  const matches = await rankSkills("React frontend component engineering", true, 10);
  assert.ok(matches.length > 0);
  assert.ok(matches.some((skill) => skill.id.includes("react") || skill.name.toLowerCase().includes("react")));
});
