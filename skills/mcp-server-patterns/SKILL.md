---

name: mcp-server-patterns
version: 1.0.0
description: Build MCP servers with Node/TypeScript SDK — tools, resources, prompts, Zod validation, stdio vs Streamable HTTP. Use Context7 or official MCP docs for latest API. Use when building or debugging an MCP server — tools, resources, prompts, validation, or transport choice.
metadata:
  origin: ECC
---

# MCP Server Patterns

The Model Context Protocol (MCP) lets AI assistants call tools, read resources, and use prompts from your server. Use this skill when building or maintaining MCP servers. The SDK API evolves; check Context7 (query-docs for "MCP") or the official MCP documentation for current method names and signatures.

For the broader routing decision of when a capability should be a rule, a skill, MCP, or a plain CLI/API workflow, see [docs/capability-surface-selection.md](../../docs/capability-surface-selection.md).

## When to Use

Use when: implementing a new MCP server, adding tools or resources, choosing stdio vs HTTP, upgrading the SDK, or debugging MCP registration and transport issues.

## How It Works

### Core concepts

- **Tools**: Actions the model can invoke (e.g. search, run a command). Register with `registerTool()` or `tool()` depending on SDK version.
- **Resources**: Read-only data the model can fetch (e.g. file contents, API responses). Register with `registerResource()` or `resource()`. Handlers typically receive a `uri` argument.
- **Prompts**: Reusable, parameterised prompt templates the client can surface (e.g. in Claude Desktop). Register with `registerPrompt()` or equivalent.
- **Transport**: stdio for local clients (e.g. Claude Desktop); Streamable HTTP is preferred for remote (Cursor, cloud). Legacy HTTP/SSE is for backward compatibility.

The Node/TypeScript SDK may expose `tool()` / `resource()` or `registerTool()` / `registerResource()`; the official SDK has changed over time. Always verify against the current [MCP docs](https://modelcontextprotocol.io) or Context7.

### Connecting with stdio

For local clients, create a stdio transport and pass it to your server’s connect method. The exact API varies by SDK version (e.g. constructor vs factory). See the official MCP documentation or query Context7 for "MCP stdio server" for the current pattern.

Keep server logic (tools + resources) independent of transport so you can plug in stdio or HTTP in the entrypoint.

### Remote (Streamable HTTP)

For Cursor, cloud, or other remote clients, use **Streamable HTTP** (single MCP HTTP endpoint per current spec). Support legacy HTTP/SSE only when backward compatibility is required.

## Examples

### Install and server setup

```bash
npm install @modelcontextprotocol/sdk zod
```

```typescript
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { z } from "zod";

const server = new McpServer({ name: "my-server", version: "1.0.0" });
```

Register tools and resources using the API your SDK version provides: some versions use `server.tool(name, description, schema, handler)` (positional args), others use `server.tool({ name, description, inputSchema }, handler)` or `registerTool()`. Same for resources — include a `uri` in the handler when the API provides it. Check the official MCP docs or Context7 for the current `@modelcontextprotocol/sdk` signatures to avoid copy-paste errors.

Use **Zod** (or the SDK’s preferred schema format) for input validation.

## Best Practices

- **Schema first**: Define input schemas for every tool; document parameters and return shape.
- **Errors**: Return structured errors or messages the model can interpret; avoid raw stack traces.
- **Idempotency**: Prefer idempotent tools where possible so retries are safe.
- **Rate and cost**: For tools that call external APIs, consider rate limits and cost; document in the tool description.
- **Versioning**: Pin SDK version in package.json; check release notes when upgrading.

## Official SDKs and Docs

- **JavaScript/TypeScript**: `@modelcontextprotocol/sdk` (npm). Use Context7 with library name "MCP" for current registration and transport patterns.
- **Go**: Official Go SDK on GitHub (`modelcontextprotocol/go-sdk`).
- **C#**: Official C# SDK for .NET.


## Security boundaries for tools and remote transports

An MCP tool is an executable capability, not merely a function description. Apply these controls in the server implementation:

- Authenticate the connecting principal for every session and authorize each tool call against that principal, tenant, resource, and operation. Transport authentication alone does not authorize every tool or every resource.
- Enforce authorization inside each tool handler immediately before the side effect. Never treat model-generated text, tool descriptions, prompt instructions, resource contents, or a client-supplied `approved: true` field as proof of human approval.
- Separate read and write tools. Give read-only clients credentials that cannot write; scope write credentials to the minimum resources and operations. Require a verifiable, unexpired, single-use approval bound to the exact action, target, and arguments for consequential operations.
- Treat tool arguments, resource contents, remote API responses, and outputs from other tools as untrusted. Validate schemas and semantic constraints, defend against prompt injection, and prevent untrusted content from selecting tools, destinations, credentials, or permission changes.
- For Streamable HTTP, configure TLS, origin/host validation, authentication, session isolation, request size limits, and rate limits. Do not expose an unauthenticated server on a public interface. For stdio, protect the process environment and inherited credentials; do not dump environment variables or secrets into logs.
- Keep secrets in a secret manager, redact tokens and sensitive payloads, and rotate/revoke credentials through an explicitly authorized process. Never pass ambient credentials to arbitrary subprocesses.
- Make write tools idempotent where possible. For timeouts or uncertain outcomes, read back/reconcile using a documented operation ID before retrying. Apply bounded retries and timeouts.
- Test cross-tenant access, missing/expired/replayed approvals, forged approval claims, prompt injection in resource content, malformed arguments, oversized requests, unauthenticated remote access, and duplicate writes.

Resources and prompts are data/context surfaces, not authorization mechanisms. A server must not assume that a client UI will enforce its security policy.
