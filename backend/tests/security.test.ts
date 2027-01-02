import test from "node:test";
import assert from "node:assert/strict";
import { hashApiKey, hasScope, type Principal } from "../src/security.js";

test("API key hashes are deterministic and do not reveal the original token", () => {
  const token = "oask_test_secret_value_123456789";
  const digest = hashApiKey(token);
  assert.equal(digest, hashApiKey(token));
  assert.notEqual(digest, token);
  assert.equal(digest.length, 64);
});

test("connector scopes are explicit and wildcard is reserved for owner", () => {
  const principal: Principal = { id: "connector-1", name: "External agent", scopes: ["skills:read"] };
  assert.equal(hasScope(principal, "skills:read"), true);
  assert.equal(hasScope(principal, "skills:execute"), false);
  assert.equal(hasScope({ ...principal, scopes: ["*"] }, "admin:providers"), true);
});
