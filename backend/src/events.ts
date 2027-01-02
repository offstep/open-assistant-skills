import type { Pool } from "pg";

export async function recordEvent(db: Pool, input: {
  principalId: string; eventType: string; skillId?: string; runId?: string; details?: Record<string, unknown>;
}) {
  await db.query(
    `INSERT INTO activity_events (principal_id, event_type, skill_id, run_id, details)
     VALUES ($1, $2, $3, $4, $5::jsonb)`,
    [input.principalId, input.eventType, input.skillId ?? null, input.runId ?? null, JSON.stringify(input.details ?? {})]
  );
}

export async function readEvents(db: Pool, afterId = 0, limit = 50, principalId?: string) {
  const result = await db.query(
    `SELECT id, principal_id AS "principalId", event_type AS "eventType",
            skill_id AS "skillId", run_id AS "runId", details, created_at AS "createdAt"
       FROM activity_events WHERE id > $1 AND ($3::text IS NULL OR principal_id = $3) ORDER BY id ASC LIMIT $2`,
    [Math.max(0, afterId), Math.min(Math.max(1, limit), 100), principalId ?? null]
  );
  return result.rows;
}
