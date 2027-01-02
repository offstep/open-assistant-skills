# Skill Gateway API contract (v1)

Base path: `/v1`. JSON responses use UTF-8. All endpoints except `/healthz` require `Authorization: Bearer <key>`.

## Authentication and scopes

- Owner bootstrap key: `OA_ADMIN_API_KEY`; owner-only scopes are implicit.
- External connector keys are generated once and stored only as SHA-256 hashes.
- `skills:read`: search and retrieve accepted skills.
- `skills:preview`: additionally view proposed, reviewed and tested skills.
- `skills:execute`: request model-only remote execution.
- `events:read`: read event history and SSE.
- `events:write`: report external agent skill execution events.
- Owner scopes: `admin:read`, `admin:providers`, `admin:connectors`.

## Automatic skill routing

`POST /v1/skills/request` accepts a natural-language capability request and a delivery mode. The gateway first ranks eligible catalogue entries, then asks the configured routing model to choose among those candidates. The chosen ID is validated against the candidate set before any skill content is returned or executed.

```json
{ "request": "I need to audit a React application for accessibility and performance.", "mode": "instructions" }
```

For `mode: "remote"`, include `idempotencyKey` and grant the connector `skills:execute`. The same routing model is used for selection and the configured execution model runs the chosen skill.

## Delivery modes

### Direct instruction delivery

`POST /v1/skills/{skillId}/deliver`

```json
{ "mode": "instructions" }
```

Returns the full instruction text, semantic version, catalogue commit and SHA-256 digest. The external agent executes it in its own runtime.

### Remote execution

`POST /v1/skills/{skillId}/deliver`

Headers: `Idempotency-Key: <stable-key-for-this-operation>`

```json
{ "mode": "remote", "task": "Summarize these supplied records..." }
```

Returns a run ID, status and model output. The v1 execution engine is model-only and cannot call external tools or perform side effects. A repeated idempotency key with the same request replays a completed result; a different request with the same key returns `409 IDEMPOTENCY_CONFLICT`.

## Recursive improvement

- `POST /v1/improvements/proposals` asks the selected model to propose a revision for a skill. It stores the base version/digest, proposed full instructions, summary, test plan and model identity.
- `GET /v1/improvements/proposals` lists proposals; `GET /v1/improvements/proposals/{id}` retrieves the complete diff candidate.
- `POST /v1/improvements/proposals/{id}/approve` marks a proposal approved for export only if the source skill digest is unchanged. `POST /v1/improvements/proposals/{id}/reject` rejects it.
- Approval does not publish or modify a skill. Automated tests, GitHub PR creation and publication remain a separate controlled stage.

## Other resources

- `GET /v1/skills?q=&category=&limit=&preview=true`
- `POST /v1/skills/request`
- `POST /v1/activity` (requires `events:write`)
- `GET /v1/events?after=0&limit=50`
- `GET /v1/events/stream?after=0` (SSE)
- `GET/POST /v1/providers`, `GET /v1/providers/{id}/models`, `POST /v1/providers/{id}/test`, `PUT /v1/providers/{id}/model`, `POST /v1/providers/{id}/activate`
- `GET/POST /v1/connectors`, `DELETE /v1/connectors/{id}`
- `GET /v1/overview`
- `POST /mcp` (MCP Streamable HTTP; tools include `request_skill`, `search_skills`, `get_skill_instructions`, `run_skill_remotely`, and `report_skill_activity`)

## Error envelope

```json
{ "error": { "code": "SKILL_NOT_FOUND", "message": "Skill not found or not available for this connector." } }
```

Stable status families: 400 malformed or missing idempotency data; 401 unauthenticated; 403 scope denied; 404 unavailable resource; 409 idempotency conflict or active run; 422 invalid input/provider configuration; 502 upstream model failure; 503 provider not configured.
