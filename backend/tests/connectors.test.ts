import assert from "node:assert/strict";
import test from "node:test";
import type { Pool, PoolClient } from "pg";
import { rotateConnectorKey } from "../src/connectors.js";

function fakeDb(handler: (sql: string, values?: unknown[]) => { rows: unknown[]; rowCount?: number }) {
  const calls: Array<{ sql: string; values?: unknown[] }> = [];
  const client = {
    query: async (sql: string, values?: unknown[]) => {
      calls.push({ sql, values });
      return handler(sql, values);
    },
    release: () => { calls.push({ sql: "RELEASE" }); }
  } as unknown as PoolClient;
  const db = { connect: async () => client } as unknown as Pool;
  return { db, calls };
}

test("rotation revokes old keys and preserves scopes in one transaction", async () => {
  const { db, calls } = fakeDb((sql) => {
    if (sql.startsWith("SELECT id, name FROM connectors")) return { rows: [{ id: "connector-1", name: "Research Agent" }], rowCount: 1 };
    if (sql.startsWith("SELECT scopes FROM api_keys")) return { rows: [{ scopes: ["skills:read", "skills:execute"] }], rowCount: 1 };
    if (sql.startsWith("INSERT INTO api_keys")) return { rows: [], rowCount: 1 };
    return { rows: [], rowCount: 1 };
  });

  const result = await rotateConnectorKey(db, "connector-1");
  assert.equal(result.status, "rotated");
  if (result.status !== "rotated") return;
  assert.match(result.apiKey, /^oask_/);
  assert.deepEqual(result.scopes, ["skills:read", "skills:execute"]);
  assert.ok(calls.some((call) => call.sql.startsWith("UPDATE api_keys SET revoked_at")));
  assert.ok(calls.some((call) => call.sql === "COMMIT"));
  assert.equal(calls[0]?.sql, "BEGIN");
  assert.equal(calls.at(-1)?.sql, "RELEASE");
});

test("rotation refuses unknown or revoked connectors without issuing a key", async () => {
  const { db, calls } = fakeDb(() => ({ rows: [], rowCount: 0 }));
  const result = await rotateConnectorKey(db, "missing");
  assert.deepEqual(result, { status: "not_found" });
  assert.ok(calls.some((call) => call.sql === "ROLLBACK"));
  assert.ok(!calls.some((call) => call.sql.startsWith("INSERT INTO api_keys")));
});

test("rotation refuses connectors that have no active key", async () => {
  const { db, calls } = fakeDb((sql) => {
    if (sql.startsWith("SELECT id, name FROM connectors")) return { rows: [{ id: "connector-1", name: "Agent" }], rowCount: 1 };
    if (sql.startsWith("SELECT scopes FROM api_keys")) return { rows: [], rowCount: 0 };
    return { rows: [], rowCount: 1 };
  });
  const result = await rotateConnectorKey(db, "connector-1");
  assert.deepEqual(result, { status: "no_active_key" });
  assert.ok(!calls.some((call) => call.sql.startsWith("INSERT INTO api_keys")));
});
