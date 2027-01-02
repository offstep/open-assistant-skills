import { readFile } from "node:fs/promises";
import { resolve } from "node:path";
import { Pool } from "pg";
import { config } from "../src/config.js";

const pool = new Pool({ connectionString: config.DATABASE_URL, ssl: config.NODE_ENV === "production" ? { rejectUnauthorized: true } : undefined });
try {
  const sql = await readFile(resolve(process.cwd(), "migrations/001_initial.sql"), "utf8");
  await pool.query(sql);
  console.log("Gateway database migration applied.");
} finally {
  await pool.end();
}
