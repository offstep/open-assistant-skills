import test from "node:test";
import assert from "node:assert/strict";
import type { Pool } from "pg";
import { readEvents } from "../src/events.js";

test("connector event reads are scoped to the authenticated principal", async () => {
  let captured: unknown[] = [];
  const fakeDb = {
    query: async (...args: unknown[]) => { captured = args; return { rows: [] }; }
  } as unknown as Pool;
  await readEvents(fakeDb, 10, 25, "connector-123");
  assert.match(String(captured[0]), /principal_id = \$3/);
  assert.equal((captured[1] as unknown[])[2], "connector-123");
});
