import { readdir, readFile } from "node:fs/promises";
import { resolve } from "node:path";
import { Pool } from "pg";
import { config } from "../src/config.js";

const pool = new Pool({ connectionString: config.DATABASE_URL, ssl: config.NODE_ENV === "production" ? { rejectUnauthorized: true } : undefined });
try {
  await pool.query(`CREATE TABLE IF NOT EXISTS schema_migrations (
    filename TEXT PRIMARY KEY,
    applied_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
  )`);
  const directory = resolve(process.cwd(), "migrations");
  const files = (await readdir(directory)).filter((file) => /^\\d+_.*\\.sql$/.test(file)).sort();
  for (const filename of files) {
    const existing = await pool.query("SELECT filename FROM schema_migrations WHERE filename=$1", [filename]);
    if (existing.rowCount) continue;
    const sql = await readFile(resolve(directory, filename), "utf8");
    const client = await pool.connect();
    try {
      await client.query("BEGIN");
      await client.query(sql);
      await client.query("INSERT INTO schema_migrations (filename) VALUES ($1)", [filename]);
      await client.query("COMMIT");
      console.log(`Applied ${filename}`);
    } catch (cause) {
      await client.query("ROLLBACK");
      throw cause;
    } finally {
      client.release();
    }
  }
  console.log("Gateway database migrations are up to date.");
} finally {
  await pool.end();
}
