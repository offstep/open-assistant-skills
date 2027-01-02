import { serve } from "@hono/node-server";
import { pool } from "./db.js";
import { config } from "./config.js";
import { createApp } from "./app.js";

const app = createApp(pool);
const server = serve({ fetch: app.fetch, port: config.PORT, hostname: "0.0.0.0" });
console.error(`Open Assistant Skills gateway listening on :${config.PORT}`);

const shutdown = async () => {
  server.close();
  await pool.end();
  process.exit(0);
};
process.on("SIGINT", () => void shutdown());
process.on("SIGTERM", () => void shutdown());
