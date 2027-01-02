import "dotenv/config";
import { z } from "zod";

const envSchema = z.object({
  NODE_ENV: z.enum(["development", "test", "production"]).default("development"),
  PORT: z.coerce.number().int().min(1).max(65535).default(8788),
  DATABASE_URL: z.string().url(),
  OA_ADMIN_API_KEY: z.string().min(32),
  PROVIDER_ENCRYPTION_KEY: z.string().optional(),
  PROVIDER_ALLOWED_HOSTS: z.string().default("api.openai.com"),
  MCP_ALLOWED_HOSTS: z.string().default("localhost,127.0.0.1"),
  FRONTEND_ORIGINS: z.string().default("http://localhost:4321"),
  CATALOGUE_COMMIT: z.string().default("working-tree")
});

const parsed = envSchema.safeParse(process.env);
if (!parsed.success) throw new Error("Invalid backend configuration. Check backend/.env.example.");

export const config = {
  ...parsed.data,
  providerAllowedHosts: parsed.data.PROVIDER_ALLOWED_HOSTS.split(",").map((v) => v.trim().toLowerCase()).filter(Boolean),
  mcpAllowedHosts: parsed.data.MCP_ALLOWED_HOSTS.split(",").map((v) => v.trim().toLowerCase()).filter(Boolean),
  frontendOrigins: parsed.data.FRONTEND_ORIGINS.split(",").map((v) => v.trim()).filter(Boolean)
};

if (config.NODE_ENV === "production" && config.CATALOGUE_COMMIT === "working-tree") {
  throw new Error("CATALOGUE_COMMIT must be pinned to an immutable commit in production.");
}
