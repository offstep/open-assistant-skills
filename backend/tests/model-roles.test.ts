import assert from "node:assert/strict";
import test from "node:test";
import type { Pool } from "pg";
import { activeProvider, listModelRoles, setModelRole } from "../src/providers.js";

function fakePool(handler: (sql: string, values?: unknown[]) => { rows: unknown[]; rowCount?: number }) {
  return {
    query: async (sql: string, values?: unknown[]) => handler(sql, values)
  } as unknown as Pool;
}

test("activeProvider prefers the model assigned to the requested role", async () => {
  const db = fakePool((sql) => {
    if (sql.includes("provider_model_roles")) {
      return { rows: [{ id: "provider-1", name: "Specialist", baseUrl: "https://api.example.com/v1", model: "reasoner-v2", encryptedApiKey: "cipher" }] };
    }
    return { rows: [{ id: "legacy", model: "legacy-model" }] };
  });
  const provider = await activeProvider(db, "improvement");
  assert.equal(provider.model, "reasoner-v2");
  assert.equal(provider.name, "Specialist");
});

test("activeProvider falls back to the legacy active provider when role is unassigned", async () => {
  const db = fakePool((sql) => sql.includes("provider_model_roles")
    ? { rows: [] }
    : { rows: [{ id: "legacy", model: "legacy-model" }] });
  const provider = await activeProvider(db, "router");
  assert.equal(provider.id, "legacy");
});

test("setModelRole persists an explicit role/provider/model assignment", async () => {
  let captured: unknown[] = [];
  const db = fakePool((sql, values) => {
    if (sql.includes("SELECT id FROM providers")) return { rows: [{ id: "provider-1" }], rowCount: 1 };
    captured = values ?? [];
    return { rows: [{ role: "execution", providerId: "provider-1", model: "fast-v3" }] };
  });
  const assignment = await setModelRole(db, { role: "execution", providerId: "provider-1", model: "fast-v3" });
  assert.deepEqual(captured, ["execution", "provider-1", "fast-v3"]);
  assert.equal(assignment?.model, "fast-v3");
});

test("listModelRoles always returns the three supported roles", async () => {
  const db = fakePool(() => ({ rows: [{ role: "router", providerId: "provider-1", model: "router-v1" }] }));
  const roles = await listModelRoles(db);
  assert.deepEqual(roles.map((item) => item.role), ["router", "execution", "improvement"]);
  assert.equal(roles[0]?.assignment?.model, "router-v1");
  assert.equal(roles[1]?.assignment, null);
});
