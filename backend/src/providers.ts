import { createCipheriv, createDecipheriv, randomBytes, randomUUID } from "node:crypto";
import type { Pool } from "pg";
import { config } from "./config.js";

function encryptionKey() {
  if (!config.PROVIDER_ENCRYPTION_KEY) throw new Error("Provider encryption is not configured");
  const key = Buffer.from(config.PROVIDER_ENCRYPTION_KEY, "base64");
  if (key.length !== 32) throw new Error("PROVIDER_ENCRYPTION_KEY must decode to 32 bytes");
  return key;
}

export function encryptSecret(secret: string) {
  const iv = randomBytes(12);
  const cipher = createCipheriv("aes-256-gcm", encryptionKey(), iv);
  const ciphertext = Buffer.concat([cipher.update(secret, "utf8"), cipher.final()]);
  return [iv.toString("base64"), cipher.getAuthTag().toString("base64"), ciphertext.toString("base64")].join(".");
}

export function decryptSecret(payload: string) {
  const [iv, tag, ciphertext] = payload.split(".");
  if (!iv || !tag || !ciphertext) throw new Error("Invalid encrypted provider credential");
  const decipher = createDecipheriv("aes-256-gcm", encryptionKey(), Buffer.from(iv, "base64"));
  decipher.setAuthTag(Buffer.from(tag, "base64"));
  return Buffer.concat([decipher.update(Buffer.from(ciphertext, "base64")), decipher.final()]).toString("utf8");
}

export function validateProviderUrl(baseUrl: string) {
  const url = new URL(baseUrl);
  if (url.protocol !== "https:" || url.username || url.password || url.search || url.hash ||
      !config.providerAllowedHosts.includes(url.hostname.toLowerCase())) {
    throw new Error("Provider URL must use HTTPS and an explicitly allowlisted hostname");
  }
  return url.toString().replace(/\/$/, "");
}

export async function listProviders(db: Pool) {
  const result = await db.query(
    `SELECT id, name, protocol, base_url AS "baseUrl", model, is_active AS "isActive",
            created_at AS "createdAt", updated_at AS "updatedAt"
       FROM providers ORDER BY created_at DESC`
  );
  return result.rows;
}

export async function createProvider(db: Pool, input: { name: string; baseUrl: string; model?: string; apiKey: string }) {
  const id = randomUUID();
  const baseUrl = validateProviderUrl(input.baseUrl);
  const model = input.model ?? "pending-selection";
  const encrypted = encryptSecret(input.apiKey);
  await db.query(
    `INSERT INTO providers (id, name, protocol, base_url, model, encrypted_api_key)
     VALUES ($1, $2, 'openai-compatible', $3, $4, $5)`,
    [id, input.name, baseUrl, model, encrypted]
  );
  return { id, name: input.name, protocol: "openai-compatible", baseUrl, model, isActive: false };
}

export async function activateProvider(db: Pool, id: string) {
  const client = await db.connect();
  try {
    await client.query("BEGIN");
    const found = await client.query("SELECT id, model FROM providers WHERE id = $1 FOR UPDATE", [id]);
    if (!found.rowCount) { await client.query("ROLLBACK"); return "not_found" as const; }
    if (found.rows[0].model === "pending-selection") { await client.query("ROLLBACK"); return "model_required" as const; }
    await client.query("UPDATE providers SET is_active = FALSE, updated_at = NOW() WHERE is_active = TRUE");
    await client.query("UPDATE providers SET is_active = TRUE, updated_at = NOW() WHERE id = $1", [id]);
    await client.query("COMMIT");
    return "activated" as const;
  } catch (cause) {
    await client.query("ROLLBACK");
    throw cause;
  } finally { client.release(); }
}

export async function activeProvider(db: Pool) {
  const result = await db.query(
    `SELECT id, name, base_url AS "baseUrl", model, encrypted_api_key AS "encryptedApiKey"
       FROM providers WHERE is_active = TRUE LIMIT 1`
  );
  return result.rows[0] ?? null;
}

export async function listProviderModels(db: Pool, id: string) {
  const result = await db.query(
    `SELECT base_url AS "baseUrl", encrypted_api_key AS "encryptedApiKey"
       FROM providers WHERE id = $1 LIMIT 1`,
    [id]
  );
  const provider = result.rows[0];
  if (!provider) return null;
  const response = await fetch(`${String(provider.baseUrl).replace(/\/$/, "")}/models`, {
    headers: { Authorization: `Bearer ${decryptSecret(String(provider.encryptedApiKey))}` },
    signal: AbortSignal.timeout(15_000)
  });
  if (!response.ok) throw new Error(`Provider models endpoint returned HTTP ${response.status}`);
  const payload = await response.json() as { data?: Array<{ id?: string }> };
  return (payload.data ?? []).map((item) => item.id).filter((id): id is string => typeof id === "string").sort();
}

export async function updateProviderModel(db: Pool, id: string, model: string) {
  const result = await db.query(
    "UPDATE providers SET model=$2, updated_at=NOW() WHERE id=$1 RETURNING id, name, model, is_active AS \"isActive\"",
    [id, model]
  );
  return result.rows[0] ?? null;
}

export async function testProvider(db: Pool, id: string) {
  const models = await listProviderModels(db, id);
  if (models === null) return null;
  return { ok: models.length > 0, modelCount: models.length, models };
}
