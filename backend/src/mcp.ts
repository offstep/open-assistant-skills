import { McpServer } from "@modelcontextprotocol/server";
import * as z from "zod/v4";
import type { Pool } from "pg";
import { getSkill, listSkills } from "./catalog.js";
import { recordEvent } from "./events.js";
import { runSkillRemotely } from "./runner.js";
import { routeSkillRequest } from "./router.js";
import type { Principal } from "./security.js";

export function createMcpServer(db: Pool, principal: Principal) {
  const server = new McpServer({ name: "open-assistant-skills", version: "1.0.0" });

  server.registerTool("search_skills", {
    description: "Search the authenticated skill catalogue. Only accepted skills are returned unless the connector has skills:preview.",
    inputSchema: z.object({
      query: z.string().max(200).optional(),
      category: z.string().max(120).optional(),
      limit: z.number().int().min(1).max(50).optional()
    })
  }, async ({ query, category, limit }) => {
    const preview = principal.scopes.includes("*") || principal.scopes.includes("skills:preview");
    const skills = await listSkills({ query, category, limit, preview });
    await recordEvent(db, { principalId: principal.id, eventType: "skill.search", details: { query: query ?? "", resultCount: skills.length, source: "mcp" } });
    return { content: [{ type: "text", text: JSON.stringify(skills) }], structuredContent: { skills } };
  });

  server.registerTool("get_skill_instructions", {
    description: "Retrieve full, versioned skill instructions so the connected agent can execute them in its own runtime.",
    inputSchema: z.object({ skillId: z.string().min(1).max(120) })
  }, async ({ skillId }) => {
    const preview = principal.scopes.includes("*") || principal.scopes.includes("skills:preview");
    const skill = await getSkill(skillId, preview);
    if (!skill) return { isError: true, content: [{ type: "text", text: "Skill not available for this connector." }] };
    await recordEvent(db, { principalId: principal.id, eventType: "skill.delivered", skillId, details: { mode: "instructions", source: "mcp", version: skill.version } });
    return { content: [{ type: "text", text: JSON.stringify(skill) }], structuredContent: skill };
  });

  server.registerTool("run_skill_remotely", {
    description: "Execute an accepted skill with the owner's selected model provider. V1 is model-only and has no external tools or side-effect authority.",
    inputSchema: z.object({
      skillId: z.string().min(1).max(120),
      task: z.string().min(1).max(20000),
      idempotencyKey: z.string().min(8).max(128)
    })
  }, async ({ skillId, task, idempotencyKey }) => {
    if (!principal.scopes.includes("*") && !principal.scopes.includes("skills:execute")) {
      return { isError: true, content: [{ type: "text", text: "Connector is not authorized to execute skills remotely." }] };
    }
    try {
      const result = await runSkillRemotely(db, { principalId: principal.id, skillId, task, idempotencyKey });
      return { content: [{ type: "text", text: JSON.stringify(result) }], structuredContent: result };
    } catch (cause) {
      const message = cause instanceof Error ? cause.message : "Remote execution failed.";
      return { isError: true, content: [{ type: "text", text: message }] };
    }
  });


  server.registerTool("request_skill", {
    description: "Describe a capability in natural language. The gateway's central model selects the best eligible skill and either returns its instructions for local agent execution or executes it remotely.",
    inputSchema: z.object({
      request: z.string().min(5).max(12000),
      mode: z.enum(["instructions", "remote"]).default("instructions"),
      idempotencyKey: z.string().min(8).max(128).optional()
    })
  }, async ({ request, mode, idempotencyKey }) => {
    if (mode === "remote" && !principal.scopes.includes("*") && !principal.scopes.includes("skills:execute")) {
      return { isError: true, content: [{ type: "text", text: "Connector is not authorized to request remote execution." }] };
    }
    try {
      const routed = await routeSkillRequest(db, {
        request,
        preview: principal.scopes.includes("*") || principal.scopes.includes("skills:preview")
      });
      await recordEvent(db, { principalId: principal.id, eventType: "skill.routed", skillId: routed.skill.id, details: { mode, routingModel: routed.routingModel, reason: routed.reason, source: "mcp" } });
      if (mode === "instructions") {
        const result = { mode, skill: routed.skill, reason: routed.reason, routingModel: routed.routingModel };
        return { content: [{ type: "text", text: JSON.stringify(result) }], structuredContent: result };
      }
      if (!idempotencyKey) return { isError: true, content: [{ type: "text", text: "Remote mode requires an idempotencyKey." }] };
      const execution = await runSkillRemotely(db, { principalId: principal.id, skillId: routed.skill.id, task: request, idempotencyKey });
      const result = { mode, selectedSkillId: routed.skill.id, reason: routed.reason, routingModel: routed.routingModel, execution };
      return { content: [{ type: "text", text: JSON.stringify(result) }], structuredContent: result };
    } catch (cause) {
      const message = cause instanceof Error ? cause.message : "Skill routing failed.";
      return { isError: true, content: [{ type: "text", text: message }] };
    }
  });

  server.registerTool("report_skill_activity", {
    description: "Report a skill execution event from the external agent so the owner's live activity feed can observe local skill execution.",
    inputSchema: z.object({
      skillId: z.string().min(1).max(120),
      runId: z.string().uuid().optional(),
      event: z.enum(["started", "step", "completed", "failed"]),
      action: z.string().min(1).max(160),
      message: z.string().max(1000).optional()
    })
  }, async ({ skillId, runId, event, action, message }) => {
    if (!principal.scopes.includes("*") && !principal.scopes.includes("events:write")) {
      return { isError: true, content: [{ type: "text", text: "Connector is not authorized to report activity." }] };
    }
    const reportedSkill = await getSkill(skillId, false);
    if (!reportedSkill) return { isError: true, content: [{ type: "text", text: "Activity can only be reported for an accepted skill." }] };
    await recordEvent(db, {
      principalId: principal.id,
      eventType: `agent.skill.${event}`,
      skillId,
      runId,
      details: { action, message: message ?? "", source: "external-agent" }
    });
    return { content: [{ type: "text", text: "Activity event accepted." }], structuredContent: { accepted: true } };
  });

  return server;
}
