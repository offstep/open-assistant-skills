import { randomUUID } from "node:crypto";
import { createMcpHonoApp } from "@modelcontextprotocol/hono";
import { createMcpHandler } from "@modelcontextprotocol/server";
import { cors } from "hono/cors";
import type { Context } from "hono";
import type { ContentfulStatusCode } from "hono/utils/http-status";
import type { Pool } from "pg";
import { z } from "zod";
import { catalogueSummary, getSkill, listSkills } from "./catalog.js";
import { config } from "./config.js";
import { readEvents, recordEvent } from "./events.js";
import { createImprovementProposal, getImprovementProposal, ImprovementError, listImprovementProposals, reviewImprovementProposal } from "./improvements.js";
import { createMcpServer } from "./mcp.js";
import { activateProvider, createProvider, listModelRoles, listProviderModels, listProviders, setModelRole, testProvider, updateProviderModel } from "./providers.js";
import { GatewayError, runSkillRemotely } from "./runner.js";
import { authenticateRequest, createConnectorKey, hasScope, type Principal } from "./security.js";
import { routeSkillRequest } from "./router.js";

export function createApp(db: Pool) {
  const app = createMcpHonoApp({ host: "0.0.0.0", allowedHosts: config.mcpAllowedHosts });
  app.use("*", cors({
    origin: (origin) => config.frontendOrigins.includes(origin) ? origin : "",
    allowHeaders: ["Authorization", "Content-Type", "Idempotency-Key"],
    allowMethods: ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    maxAge: 600
  }));

  const error = (c: Context, status: number, code: string, message: string) =>
    c.json({ error: { code, message } }, status as ContentfulStatusCode);

  const principalFor = async (c: Context, scope?: string): Promise<Principal | Response> => {
    const principal = await authenticateRequest(c.req.raw, db);
    if (!principal) return error(c, 401, "UNAUTHENTICATED", "A valid bearer API key is required.");
    if (scope && !hasScope(principal, scope)) return error(c, 403, "FORBIDDEN", "This connector is not authorized for this operation.");
    return principal;
  };

  app.get("/healthz", (c) => c.json({ status: "ok", service: "open-assistant-skills-gateway" }));

  app.get("/v1/overview", async (c) => {
    const principal = await principalFor(c, "admin:read");
    if (principal instanceof Response) return principal;
    const [catalogue, provider, runs, events] = await Promise.all([
      catalogueSummary(),
      db.query("SELECT id, name, model FROM providers WHERE is_active=TRUE LIMIT 1"),
      db.query("SELECT status, COUNT(*)::int AS count FROM skill_runs GROUP BY status"),
      db.query("SELECT COUNT(*)::int AS count FROM activity_events WHERE created_at > NOW() - INTERVAL '24 hours'")
    ]);
    return c.json({ catalogue, activeProvider: provider.rows[0] ?? null, runs: runs.rows, eventsLast24h: events.rows[0]?.count ?? 0 });
  });

  app.get("/v1/skills", async (c) => {
    const principal = await principalFor(c, "skills:read");
    if (principal instanceof Response) return principal;
    const preview = c.req.query("preview") === "true";
    if (preview && !hasScope(principal, "skills:preview")) return error(c, 403, "PREVIEW_FORBIDDEN", "Preview access is restricted to authorized reviewers.");
    const parsedLimit = Number(c.req.query("limit") ?? 50);
    const limit = Number.isFinite(parsedLimit) ? parsedLimit : 50;
    const skills = await listSkills({ query: c.req.query("q"), category: c.req.query("category"), limit, preview });
    return c.json({ items: skills, count: skills.length, catalogueCommit: config.CATALOGUE_COMMIT });
  });

  app.get("/v1/skills/:skillId", async (c) => {
    const principal = await principalFor(c, "skills:read");
    if (principal instanceof Response) return principal;
    const preview = c.req.query("preview") === "true" && hasScope(principal, "skills:preview");
    const skill = await getSkill(c.req.param("skillId"), preview);
    if (!skill) return error(c, 404, "SKILL_NOT_FOUND", "Skill not found or not available for this connector.");
    await recordEvent(db, { principalId: principal.id, eventType: "skill.viewed", skillId: skill.id, details: { version: skill.version } });
    return c.json(skill);
  });

  app.post("/v1/skills/:skillId/deliver", async (c) => {
    const principal = await principalFor(c, "skills:read");
    if (principal instanceof Response) return principal;
    const bodySchema = z.object({ mode: z.enum(["instructions", "remote"]), task: z.string().max(20000).optional() });
    const parsed = bodySchema.safeParse(await c.req.json().catch(() => null));
    if (!parsed.success) return error(c, 422, "INVALID_REQUEST", "Body must include mode=\"instructions\" or mode=\"remote\" and an optional task.");
    const { mode, task } = parsed.data;
    if (mode === "instructions") {
      const skill = await getSkill(c.req.param("skillId"), hasScope(principal, "skills:preview"));
      if (!skill) return error(c, 404, "SKILL_NOT_FOUND", "Skill not found or not available for this connector.");
      await recordEvent(db, { principalId: principal.id, eventType: "skill.delivered", skillId: skill.id, details: { mode, version: skill.version } });
      return c.json({ mode, skill });
    }
    if (!hasScope(principal, "skills:execute")) return error(c, 403, "EXECUTION_FORBIDDEN", "This connector cannot request remote execution.");
    if (!task) return error(c, 422, "TASK_REQUIRED", "Remote execution requires a task.");
    const idempotencyKey = c.req.header("Idempotency-Key");
    if (!idempotencyKey) return error(c, 400, "IDEMPOTENCY_KEY_REQUIRED", "Send an Idempotency-Key header for remote execution.");
    try {
      const result = await runSkillRemotely(db, { principalId: principal.id, skillId: c.req.param("skillId"), task, idempotencyKey });
      return c.json({ mode, ...result });
    } catch (cause) {
      if (cause instanceof GatewayError) return error(c, cause.status, cause.code, cause.message);
      throw cause;
    }
  });

  app.post("/v1/skills/request", async (c) => {
    const principal = await principalFor(c, "skills:read");
    if (principal instanceof Response) return principal;
    const schema = z.object({
      request: z.string().min(5).max(12000),
      mode: z.enum(["instructions", "remote"]).default("instructions"),
      idempotencyKey: z.string().min(8).max(128).optional()
    });
    const parsed = schema.safeParse(await c.req.json().catch(() => null));
    if (!parsed.success) return error(c, 422, "INVALID_SKILL_REQUEST", "Provide a task description and a valid delivery mode.");
    if (parsed.data.mode === "remote" && !hasScope(principal, "skills:execute")) {
      return error(c, 403, "EXECUTION_FORBIDDEN", "This connector cannot request remote execution.");
    }
    if (parsed.data.mode === "remote" && !parsed.data.idempotencyKey) {
      return error(c, 400, "IDEMPOTENCY_KEY_REQUIRED", "Remote mode requires an idempotencyKey.");
    }
    try {
      const routed = await routeSkillRequest(db, {
        request: parsed.data.request,
        preview: hasScope(principal, "skills:preview")
      });
      await recordEvent(db, { principalId: principal.id, eventType: "skill.routed", skillId: routed.skill.id, details: { mode: parsed.data.mode, routingModel: routed.routingModel, reason: routed.reason } });
      if (parsed.data.mode === "instructions") {
        return c.json({ mode: "instructions", skill: routed.skill, reason: routed.reason, routingModel: routed.routingModel });
      }
      const execution = await runSkillRemotely(db, {
        principalId: principal.id,
        skillId: routed.skill.id,
        task: parsed.data.request,
        idempotencyKey: parsed.data.idempotencyKey!
      });
      return c.json({ mode: "remote", selectedSkillId: routed.skill.id, reason: routed.reason, routingModel: routed.routingModel, execution });
    } catch (cause) {
      if (cause instanceof GatewayError) return error(c, cause.status, cause.code, cause.message);
      throw cause;
    }
  });

  app.post("/v1/activity", async (c) => {
    const principal = await principalFor(c, "events:write");
    if (principal instanceof Response) return principal;
    const parsed = z.object({
      skillId: z.string().min(1).max(120),
      runId: z.string().uuid().optional(),
      event: z.enum(["started", "step", "completed", "failed"]),
      action: z.string().min(1).max(160),
      message: z.string().max(1000).optional()
    }).safeParse(await c.req.json().catch(() => null));
    if (!parsed.success) return error(c, 422, "INVALID_ACTIVITY_EVENT", "Provide a skillId, event type and short action description.");
    await recordEvent(db, {
      principalId: principal.id,
      eventType: `agent.skill.${parsed.data.event}`,
      skillId: parsed.data.skillId,
      runId: parsed.data.runId,
      details: { action: parsed.data.action, message: parsed.data.message ?? "", source: "external-agent" }
    });
    return c.json({ accepted: true }, 202);
  });

  app.get("/v1/events", async (c) => {
    const principal = await principalFor(c, "events:read");
    if (principal instanceof Response) return principal;
    const after = Number(c.req.query("after") ?? 0);
    const limit = Number(c.req.query("limit") ?? 50);
    const eventPrincipal = hasScope(principal, "admin:read") ? undefined : principal.id;
    const items = await readEvents(db, Number.isFinite(after) ? after : 0, Number.isFinite(limit) ? limit : 50, eventPrincipal);
    return c.json({ items, nextAfter: items.length ? Number(items[items.length - 1].id) : (Number.isFinite(after) ? after : 0) });
  });

  app.get("/v1/events/stream", async (c) => {
    const principal = await principalFor(c, "events:read");
    if (principal instanceof Response) return principal;
    const encoder = new TextEncoder();
    let cursor = Number(c.req.query("after") ?? 0);
    if (!Number.isFinite(cursor) || cursor < 0) cursor = 0;
    let timer: ReturnType<typeof setInterval> | undefined;
    let busy = false;
    const stream = new ReadableStream<Uint8Array>({
      start(controller) {
        const pump = async () => {
          if (busy) return;
          busy = true;
          try {
            const eventPrincipal = hasScope(principal, "admin:read") ? undefined : principal.id;
            const rows = await readEvents(db, cursor, 100, eventPrincipal);
            for (const row of rows) {
              cursor = Number(row.id);
              controller.enqueue(encoder.encode(`id: ${row.id}\nevent: activity\ndata: ${JSON.stringify(row)}\n\n`));
            }
            if (!rows.length) controller.enqueue(encoder.encode(": keep-alive\n\n"));
          } catch {
            controller.enqueue(encoder.encode("event: gateway-error\ndata: {\"code\":\"EVENT_STREAM_FAILED\"}\n\n"));
          } finally { busy = false; }
        };
        controller.enqueue(encoder.encode("retry: 3000\n\n"));
        void pump();
        timer = setInterval(() => void pump(), 1500);
      },
      cancel() { if (timer) clearInterval(timer); }
    });
    c.req.raw.signal.addEventListener("abort", () => { if (timer) clearInterval(timer); }, { once: true });
    return new Response(stream, { headers: { "Content-Type": "text/event-stream", "Cache-Control": "no-cache, no-transform", Connection: "keep-alive" } });
  });

  app.get("/v1/improvements/proposals", async (c) => {
    const principal = await principalFor(c, "admin:improvements");
    if (principal instanceof Response) return principal;
    const status = c.req.query("status");
    if (status && !["proposed", "approved_for_export", "rejected", "stale"].includes(status)) {
      return error(c, 422, "INVALID_PROPOSAL_STATUS", "Unsupported proposal status.");
    }
    const items = await listImprovementProposals(db, {
      skillId: c.req.query("skillId"),
      status,
      limit: Number(c.req.query("limit") ?? 50)
    });
    return c.json({ items });
  });

  app.post("/v1/improvements/proposals", async (c) => {
    const principal = await principalFor(c, "admin:improvements");
    if (principal instanceof Response) return principal;
    const parsed = z.object({
      skillId: z.string().min(1).max(120),
      observations: z.string().max(8000).optional()
    }).safeParse(await c.req.json().catch(() => null));
    if (!parsed.success) return error(c, 422, "INVALID_IMPROVEMENT_REQUEST", "A skillId and optional observations are required.");
    try {
      const proposal = await createImprovementProposal(db, { principalId: principal.id, ...parsed.data });
      return c.json(proposal, 201);
    } catch (cause) {
      if (cause instanceof ImprovementError) return error(c, cause.status, cause.code, cause.message);
      throw cause;
    }
  });

  app.get("/v1/improvements/proposals/:proposalId", async (c) => {
    const principal = await principalFor(c, "admin:improvements");
    if (principal instanceof Response) return principal;
    const proposal = await getImprovementProposal(db, c.req.param("proposalId"));
    if (!proposal) return error(c, 404, "PROPOSAL_NOT_FOUND", "Improvement proposal not found.");
    return c.json(proposal);
  });

  app.post("/v1/improvements/proposals/:proposalId/:decision", async (c) => {
    const principal = await principalFor(c, "admin:improvements");
    if (principal instanceof Response) return principal;
    const decision = c.req.param("decision");
    if (decision !== "approve" && decision !== "reject") return error(c, 404, "ROUTE_NOT_FOUND", "Unknown proposal review action.");
    const parsed = z.object({ note: z.string().max(1000).optional() }).safeParse(await c.req.json().catch(() => ({})));
    if (!parsed.success) return error(c, 422, "INVALID_REVIEW_NOTE", "Review note must be at most 1000 characters.");
    try {
      const result = await reviewImprovementProposal(db, {
        proposalId: c.req.param("proposalId"),
        reviewerId: principal.id,
        decision,
        note: parsed.data.note
      });
      return c.json(result);
    } catch (cause) {
      if (cause instanceof ImprovementError) return error(c, cause.status, cause.code, cause.message);
      throw cause;
    }
  });

  app.get("/v1/providers", async (c) => {
    const principal = await principalFor(c, "admin:providers");
    if (principal instanceof Response) return principal;
    return c.json({ items: await listProviders(db) });
  });

  app.post("/v1/providers", async (c) => {
    const principal = await principalFor(c, "admin:providers");
    if (principal instanceof Response) return principal;
    const schema = z.object({ name: z.string().min(1).max(80), baseUrl: z.string().url(), model: z.string().min(1).max(160).optional(), apiKey: z.string().min(12).max(500) });
    const parsed = schema.safeParse(await c.req.json().catch(() => null));
    if (!parsed.success) return error(c, 422, "INVALID_PROVIDER", "Provider name, HTTPS baseUrl, model and API key are required.");
    try {
      const provider = await createProvider(db, parsed.data);
      await recordEvent(db, { principalId: principal.id, eventType: "provider.created", details: { providerId: provider.id, name: provider.name, model: provider.model } });
      return c.json(provider, 201);
    } catch (cause) {
      return error(c, 422, "PROVIDER_CONFIGURATION_INVALID", cause instanceof Error ? cause.message : "Provider configuration is invalid.");
    }
  });

  app.get("/v1/providers/:providerId/models", async (c) => {
    const principal = await principalFor(c, "admin:providers");
    if (principal instanceof Response) return principal;
    try {
      const models = await listProviderModels(db, c.req.param("providerId"));
      if (models === null) return error(c, 404, "PROVIDER_NOT_FOUND", "Provider not found.");
      return c.json({ items: models });
    } catch {
      return error(c, 502, "PROVIDER_MODELS_UNAVAILABLE", "The provider did not return a compatible model list.");
    }
  });

  app.post("/v1/providers/:providerId/test", async (c) => {
    const principal = await principalFor(c, "admin:providers");
    if (principal instanceof Response) return principal;
    try {
      const result = await testProvider(db, c.req.param("providerId"));
      if (result === null) return error(c, 404, "PROVIDER_NOT_FOUND", "Provider not found.");
      await recordEvent(db, { principalId: principal.id, eventType: "provider.tested", details: { providerId: c.req.param("providerId"), ok: result.ok, modelCount: result.modelCount } });
      return c.json(result);
    } catch {
      await recordEvent(db, { principalId: principal.id, eventType: "provider.test.failed", details: { providerId: c.req.param("providerId") } });
      return error(c, 502, "PROVIDER_CONNECTION_FAILED", "The provider connection test failed. Check the URL, key and provider compatibility.");
    }
  });

  app.put("/v1/providers/:providerId/model", async (c) => {
    const principal = await principalFor(c, "admin:providers");
    if (principal instanceof Response) return principal;
    const parsed = z.object({ model: z.string().min(1).max(160) }).safeParse(await c.req.json().catch(() => null));
    if (!parsed.success) return error(c, 422, "INVALID_MODEL", "A valid model identifier is required.");
    try {
      const models = await listProviderModels(db, c.req.param("providerId"));
      if (models === null) return error(c, 404, "PROVIDER_NOT_FOUND", "Provider not found.");
      if (!models.includes(parsed.data.model)) return error(c, 422, "MODEL_NOT_AVAILABLE", "Choose a model returned by this provider model catalogue.");
    } catch {
      return error(c, 502, "PROVIDER_MODELS_UNAVAILABLE", "Could not validate the selected model against the provider.");
    }
    const provider = await updateProviderModel(db, c.req.param("providerId"), parsed.data.model);
    if (!provider) return error(c, 404, "PROVIDER_NOT_FOUND", "Provider not found.");
    await recordEvent(db, { principalId: principal.id, eventType: "provider.model.updated", details: { providerId: provider.id, model: provider.model } });
    return c.json(provider);
  });

  app.post("/v1/providers/:providerId/activate", async (c) => {
    const principal = await principalFor(c, "admin:providers");
    if (principal instanceof Response) return principal;
    const activated = await activateProvider(db, c.req.param("providerId"));
    if (activated === "not_found") return error(c, 404, "PROVIDER_NOT_FOUND", "Provider not found.");
    if (activated === "model_required") return error(c, 409, "MODEL_SELECTION_REQUIRED", "Discover and select a model before activating this provider.");
    await recordEvent(db, { principalId: principal.id, eventType: "provider.activated", details: { providerId: c.req.param("providerId") } });
    return c.json({ activated: true });
  });

  app.get("/v1/model-roles", async (c) => {
    const principal = await principalFor(c, "admin:providers");
    if (principal instanceof Response) return principal;
    return c.json({ items: await listModelRoles(db) });
  });

  app.put("/v1/model-roles/:role", async (c) => {
    const principal = await principalFor(c, "admin:providers");
    if (principal instanceof Response) return principal;
    const parsed = z.object({
      providerId: z.string().uuid(),
      model: z.string().min(1).max(160)
    }).safeParse(await c.req.json().catch(() => null));
    const role = c.req.param("role");
    if (!["router", "execution", "improvement"].includes(role) || !parsed.success) {
      return error(c, 422, "INVALID_MODEL_ROLE", "Provide a supported role, providerId and model.");
    }
    try {
      const models = await listProviderModels(db, parsed.data.providerId);
      if (models === null) return error(c, 404, "PROVIDER_NOT_FOUND", "Provider not found.");
      if (!models.includes(parsed.data.model)) return error(c, 422, "MODEL_NOT_AVAILABLE", "Choose a model returned by this provider.");
    } catch {
      return error(c, 502, "PROVIDER_MODELS_UNAVAILABLE", "Could not validate the selected model against the provider.");
    }
    const assignment = await setModelRole(db, {
      role: role as "router" | "execution" | "improvement",
      providerId: parsed.data.providerId,
      model: parsed.data.model
    });
    if (!assignment) return error(c, 404, "PROVIDER_NOT_FOUND", "Provider not found.");
    await recordEvent(db, { principalId: principal.id, eventType: "provider.role.assigned", details: assignment });
    return c.json(assignment);
  });

  app.get("/v1/connectors", async (c) => {
    const principal = await principalFor(c, "admin:connectors");
    if (principal instanceof Response) return principal;
    const result = await db.query(
      `SELECT c.id, c.name, c.status, c.created_at AS "createdAt",
              COUNT(k.id)::int AS "keyCount"
         FROM connectors c LEFT JOIN api_keys k ON k.connector_id=c.id AND k.revoked_at IS NULL
        GROUP BY c.id ORDER BY c.created_at DESC`
    );
    return c.json({ items: result.rows });
  });

  app.post("/v1/connectors", async (c) => {
    const principal = await principalFor(c, "admin:connectors");
    if (principal instanceof Response) return principal;
    const schema = z.object({
      name: z.string().min(1).max(100),
      scopes: z.array(z.enum(["skills:read", "skills:preview", "skills:execute", "events:read", "events:write"])).min(1).max(5)
    });
    const parsed = schema.safeParse(await c.req.json().catch(() => null));
    if (!parsed.success) return error(c, 422, "INVALID_CONNECTOR", "A connector name and at least one valid scope are required.");
    const key = createConnectorKey();
    const client = await db.connect();
    try {
      await client.query("BEGIN");
      await client.query("INSERT INTO connectors (id, name) VALUES ($1, $2)", [key.id, parsed.data.name]);
      await client.query("INSERT INTO api_keys (id, connector_id, name, key_hash, scopes) VALUES ($1, $2, $3, $4, $5)",
        [randomUUID(), key.id, parsed.data.name, key.hash, parsed.data.scopes]);
      await client.query("COMMIT");
    } catch (cause) {
      await client.query("ROLLBACK");
      throw cause;
    } finally { client.release(); }
    await recordEvent(db, { principalId: principal.id, eventType: "connector.created", details: { connectorId: key.id, name: parsed.data.name, scopes: parsed.data.scopes } });
    return c.json({ id: key.id, name: parsed.data.name, scopes: parsed.data.scopes, apiKey: key.secret, warning: "This API key is shown once. Store it securely." }, 201);
  });

  app.post("/v1/connectors/:connectorId/rotate-key", async (c) => {
    const principal = await principalFor(c, "admin:connectors");
    if (principal instanceof Response) return principal;
    const connectorId = c.req.param("connectorId");
    const key = createConnectorKey();
    const client = await db.connect();
    let scopes: string[] | undefined;
    try {
      await client.query("BEGIN");
      const connector = await client.query(
        "SELECT id, name FROM connectors WHERE id=$1 AND status='active' FOR UPDATE",
        [connectorId]
      );
      if (!connector.rowCount) {
        await client.query("ROLLBACK");
        return error(c, 404, "CONNECTOR_NOT_FOUND", "Active connector not found.");
      }
      const existing = await client.query(
        "SELECT scopes FROM api_keys WHERE connector_id=$1 AND revoked_at IS NULL ORDER BY created_at DESC LIMIT 1",
        [connectorId]
      );
      if (!existing.rowCount) {
        await client.query("ROLLBACK");
        return error(c, 409, "NO_ACTIVE_CONNECTOR_KEY", "No active key exists to rotate.");
      }
      scopes = existing.rows[0].scopes as string[];
      await client.query(
        "UPDATE api_keys SET revoked_at=NOW() WHERE connector_id=$1 AND revoked_at IS NULL",
        [connectorId]
      );
      await client.query(
        "INSERT INTO api_keys (id, connector_id, name, key_hash, scopes) VALUES ($1, $2, $3, $4, $5)",
        [key.id, connectorId, String(connector.rows[0].name), key.hash, scopes]
      );
      await client.query("COMMIT");
    } catch (cause) {
      await client.query("ROLLBACK");
      throw cause;
    } finally {
      client.release();
    }
    await recordEvent(db, {
      principalId: principal.id,
      eventType: "connector.key.rotated",
      details: { connectorId, scopes }
    });
    return c.json({
      connectorId,
      apiKey: key.secret,
      scopes,
      warning: "The previous key has been revoked. This new key is shown once; store it securely."
    }, 201);
  });

  app.delete("/v1/connectors/:connectorId", async (c) => {
    const principal = await principalFor(c, "admin:connectors");
    if (principal instanceof Response) return principal;
    await db.query("UPDATE connectors SET status='revoked' WHERE id=$1", [c.req.param("connectorId")]);
    await db.query("UPDATE api_keys SET revoked_at=NOW() WHERE connector_id=$1 AND revoked_at IS NULL", [c.req.param("connectorId")]);
    await recordEvent(db, { principalId: principal.id, eventType: "connector.revoked", details: { connectorId: c.req.param("connectorId") } });
    return c.body(null, 204);
  });

  const mcpHandler = createMcpHandler(({ authInfo }) => {
    const mcpPrincipal: Principal = { id: authInfo?.clientId ?? "unknown", name: authInfo?.clientId ?? "connector", scopes: authInfo?.scopes ?? [] };
    return createMcpServer(db, mcpPrincipal);
  });

  app.all("/mcp", async (c: Context) => {
    const principal = await authenticateRequest(c.req.raw, db);
    if (!principal || !hasScope(principal, "skills:read")) {
      return error(c, principal ? 403 : 401, principal ? "FORBIDDEN" : "UNAUTHENTICATED", "A valid connector key with skills:read is required.");
    }
    const authInfo = { token: "validated", clientId: principal.id, scopes: principal.scopes, expiresAt: Math.floor(Date.now() / 1000) + 3600 };
    return mcpHandler.fetch(c.req.raw, { authInfo, parsedBody: c.get("parsedBody") });
  });

  return app;
}
