# Open Assistant Skills Gateway

A separate Node.js service for the Open Assistant Skills catalogue. The Astro site remains static; this service provides the authenticated REST API, remote MCP endpoint, provider configuration, execution audit trail and the two skill-delivery modes.

## Architecture

- **Instruction delivery:** returns full skill instructions, version, immutable catalogue commit and SHA-256 content digest to an external agent.
- **Model roles:** independently assign OpenAI-compatible provider/model pairs to routing, remote execution and recursive improvement. Unassigned roles fall back to the legacy active provider.
- **Remote execution:** sends an accepted skill plus a task to the configured execution model provider. V1 is model-only: it has no browser, shell, arbitrary HTTP tools or authority to perform external side effects.
- **MCP:** Streamable HTTP endpoint at `/mcp`, exposing `request_skill` (natural-language skill selection), `search_skills`, `get_skill_instructions` and `run_skill_remotely`.
- **Recursive improvement:** the selected model analyses a skill and its anonymized 30-day run counts, creates a version-pinned proposal and test plan, then waits for explicit human approval. Approved proposals are marked for export; they do not silently overwrite the catalogue.
- **REST:** management API for the future glass dashboard, connector keys, provider profiles, metrics and activity events.
- **Observability:** persisted events with a Server-Sent Events stream for the live activity screen. External agents can report start/step/completion/failure events through `report_skill_activity` or `POST /v1/activity`, making their local execution visible too.
- **Persistence:** PostgreSQL for connectors, hashed API keys, encrypted provider credentials, runs and events.

## Trust model

- External connectors authenticate with individual bearer keys. Keys are stored only as SHA-256 hashes and are returned once at creation.
- Owner-only operations use `OA_ADMIN_API_KEY`; never expose it in client-side code or commit it.
- Provider credentials are encrypted using AES-256-GCM with `PROVIDER_ENCRYPTION_KEY`.
- Provider base URLs must use HTTPS and a hostname explicitly listed in `PROVIDER_ALLOWED_HOSTS`.
- Only `accepted` skills are available for external production use. `proposed`, `reviewed` and `tested` skills require the owner/reviewer preview scope. `rejected` and `deprecated` skills are never served.
- Skills are untrusted instructions. They cannot grant permissions, reveal secrets, or authorize side effects.
- Remote execution does not expose tools to the model. Any future tool execution requires a separate permission broker and approval system.

## Local setup

Requirements: Node.js 22+, PostgreSQL 14+.

```sh
cd backend
cp .env.example .env
# Set a random 32+ character OA_ADMIN_API_KEY.
# Set PROVIDER_ENCRYPTION_KEY to the output of: openssl rand -base64 32
npm install
npm run db:migrate
npm run check
npm test
npm run dev
```

The service listens on port 8788 by default. Set `OA_CATALOGUE_ROOT` if the service is not run from the repository checkout.

## API overview

- `GET /healthz` — health check.
- `GET /v1/overview` — owner dashboard metrics.
- `GET /v1/skills` and `GET /v1/skills/:skillId` — catalogue discovery and direct skill delivery.
- `POST /v1/skills/request` — central model selects the best eligible skill from a natural-language request, then returns instructions or executes remotely.
- `GET/POST /v1/improvements/proposals`, `GET /v1/improvements/proposals/:id`, `POST /v1/improvements/proposals/:id/approve`, `POST /v1/improvements/proposals/:id/reject` — recursive improvement proposal lifecycle.
- `POST /v1/skills/:skillId/deliver` — `instructions` or `remote` mode. Remote requests require `skills:execute` and an `Idempotency-Key`.
- `POST /v1/activity` — accept scoped execution events from external agents.
- `GET /v1/events` and `GET /v1/events/stream` — persisted activity and SSE.
- `GET/POST /v1/providers`, `POST /v1/providers/:providerId/activate` — owner model-provider management.
- `GET /v1/model-roles`, `PUT /v1/model-roles/:role` — independently assign `router`, `execution` and `improvement` roles to validated provider/model pairs.
- `GET /v1/providers/:providerId/models`, `POST /v1/providers/:providerId/test`, `PUT /v1/providers/:providerId/model` — model discovery, connection test and model selection.
- `GET/POST /v1/connectors`, `DELETE /v1/connectors/:connectorId` — owner connector-key management.
- `POST /v1/connectors/:connectorId/rotate-key` — atomically revoke previous keys and issue a replacement (shown once), preserving connector scopes.
- `POST /v1/connectors/:connectorId/rotate-key` — atomically revoke previous keys and issue a replacement (shown once), preserving connector scopes.
- `POST /mcp` — remote MCP Streamable HTTP endpoint.

Run `npm run db:migrate` before starting the service. Production must set `CATALOGUE_COMMIT` to the deployed immutable Git commit and configure exact allowed hosts/origins. Never run the dashboard with the owner key embedded in browser JavaScript; the dashboard should use a separate authenticated owner session/BFF before production deployment.
