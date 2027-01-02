import { randomUUID } from "node:crypto";
import type { Pool } from "pg";
import { createConnectorKey } from "./security.js";

export type ConnectorKeyRotation =
  | { status: "not_found" }
  | { status: "no_active_key" }
  | { status: "rotated"; apiKey: string; scopes: string[] };

export async function rotateConnectorKey(db: Pool, connectorId: string): Promise<ConnectorKeyRotation> {
  const client = await db.connect();
  const key = createConnectorKey();
  try {
    await client.query("BEGIN");
    const connector = await client.query(
      "SELECT id, name FROM connectors WHERE id=$1 AND status='active' FOR UPDATE",
      [connectorId]
    );
    if (!connector.rowCount) {
      await client.query("ROLLBACK");
      return { status: "not_found" };
    }
    const existing = await client.query(
      "SELECT scopes FROM api_keys WHERE connector_id=$1 AND revoked_at IS NULL ORDER BY created_at DESC LIMIT 1",
      [connectorId]
    );
    if (!existing.rowCount) {
      await client.query("ROLLBACK");
      return { status: "no_active_key" };
    }
    const scopes = existing.rows[0].scopes as string[];
    await client.query(
      "UPDATE api_keys SET revoked_at=NOW() WHERE connector_id=$1 AND revoked_at IS NULL",
      [connectorId]
    );
    await client.query(
      "INSERT INTO api_keys (id, connector_id, name, key_hash, scopes) VALUES ($1, $2, $3, $4, $5)",
      [key.id, connectorId, String(connector.rows[0].name), key.hash, scopes]
    );
    await client.query("COMMIT");
    return { status: "rotated", apiKey: key.secret, scopes };
  } catch (cause) {
    await client.query("ROLLBACK");
    throw cause;
  } finally {
    client.release();
  }
}
