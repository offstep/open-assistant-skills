import { createHash, randomBytes, timingSafeEqual, randomUUID } from "node:crypto";
import type { Pool } from "pg";
import { config } from "./config.js";

export interface Principal { id: string; connectorId?: string; name: string; scopes: string[]; }
export const hashApiKey = (key: string) => createHash("sha256").update(key).digest("hex");
export const hasScope = (principal: Principal, scope: string) => principal.scopes.includes("*") || principal.scopes.includes(scope);

function safeEqual(left: string, right: string) {
  const a = Buffer.from(left); const b = Buffer.from(right);
  return a.length === b.length && timingSafeEqual(a, b);
}

export async function authenticateRequest(request: Request, db: Pool): Promise<Principal | null> {
  const authorization = request.headers.get("authorization") ?? "";
  const match = /^Bearer ([A-Za-z0-9._-]{32,})$/.exec(authorization);
  if (!match) return null;
  const digest = hashApiKey(match[1]!);
  if (safeEqual(digest, hashApiKey(config.OA_ADMIN_API_KEY))) return { id: "owner", name: "Owner", scopes: ["*"] };
  const result = await db.query(
    `SELECT k.id, k.connector_id, k.name, k.scopes
       FROM api_keys k JOIN connectors c ON c.id = k.connector_id
      WHERE k.key_hash = $1 AND k.revoked_at IS NULL AND c.status = 'active' LIMIT 1`,
    [digest]
  );
  const row = result.rows[0];
  if (!row) return null;
  void db.query("UPDATE api_keys SET last_used_at = NOW() WHERE id = $1", [row.id]).catch(() => undefined);
  return { id: String(row.id), connectorId: String(row.connector_id), name: String(row.name), scopes: row.scopes as string[] };
}

export function createConnectorKey() {
  const secret = `oask_${randomBytes(32).toString("base64url")}`;
  return { id: randomUUID(), secret, hash: hashApiKey(secret) };
}
