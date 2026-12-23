---
name: mcp-server-developer
description: Develop, debug, and publish Model Context Protocol (MCP) servers using TypeScript or Python SDKs. Implement Tools, Resources, Prompts, JSON-RPC 2.0 protocol handlers, stdio and SSE transports.
---

# Master MCP Server Engineering

## 1. Intended Role & Domain
- **Primary Domain**: AI Agent Tooling, Protocol Bridges & Developer Productivity
- **Target Roles**: Developer Tooling Engineer, AI Integration Architect, Platform Engineer
- **Architectural Layer**: Layer 2 (Specialized Technical Skills)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: `"mcp server"`, `"model context protocol"`, `"build mcp tool"`, `"mcp resources"`, `"mcp prompts"`, `"json-rpc agent tools"`, `"connect mcp to antigravity"`.
- **Contextual Inferences**: Exposing databases, local CLIs, internal APIs, or SaaS platforms as structured tools/resources to AI agents (Antigravity, Claude Desktop, Cursor).
- **Explicit Exclusions**:
  - Consumer web UI components without AI tool/protocol integration.
  - Standard REST/GraphQL APIs that do not implement the MCP JSON-RPC 2.0 schema.

## 3. Real-Time Execution & Research Workflow
1. **Live Spec & Environment Probe**:
   - Check latest MCP protocol spec or SDK breaking changes via `search_web` (`"modelcontextprotocol sdk changelog"` / `"MCP specification tools resources"`).
   - Probe local runtime and installed SDKs:
   ```bash
   node -v; python3 --version
   cat package.json 2>/dev/null | grep -i "@modelcontextprotocol/sdk" || pip list 2>/dev/null | grep -i "mcp"
   ```
   - Inspect Antigravity/Claude/Cursor client config (`mcp_config.json`) to verify transport (`stdio` vs `sse` vs `streamable-http`) and env var injection.
2. **Initialize Server & Capabilities**:
   - Declare `capabilities: { tools: {}, resources: {}, prompts: {} }` only for features actually implemented.
3. **Define Strict Schemas & Handlers**:
   - Use Zod (TypeScript) or Pydantic (Python) for input validation.
   - Return structured content (`{ content: [{ type: 'text', text: ... }] }`) and set `isError: true` on recoverable tool errors instead of throwing uncaught exceptions.
   ```typescript
   import { Server } from '@modelcontextprotocol/sdk/server/index.js';
   import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
   import { CallToolRequestSchema, ListToolsRequestSchema } from '@modelcontextprotocol/sdk/types.js';

   const server = new Server(
     { name: 'universal-mcp-bridge', version: '1.0.0' },
     { capabilities: { tools: {} } }
   );

   server.setRequestHandler(ListToolsRequestSchema, async () => ({
     tools: [{
       name: 'query_system_metrics',
       description: 'Retrieve current CPU, memory, and disk utilization metrics.',
       inputSchema: {
         type: 'object',
         properties: { metricType: { type: 'string', enum: ['cpu', 'memory', 'disk', 'all'] } },
         required: ['metricType'],
       },
     }],
   }));

   server.setRequestHandler(CallToolRequestSchema, async (request) => {
     if (request.params.name === 'query_system_metrics') {
       return { content: [{ type: 'text', text: JSON.stringify({ status: 'healthy', cpu_percent: 18.4 }) }] };
     }
     return { isError: true, content: [{ type: 'text', text: `Unknown tool: ${request.params.name}` }] };
   });

   await server.connect(new StdioServerTransport());
   ```
4. **Transport Binding & Client Registration**:
   - Bind `StdioServerTransport` for local subprocesses or `SSEServerTransport` for remote HTTP streaming.
   - Register in `mcp_config.json` with absolute paths and explicit `env` secrets.

## 4. Efficiency, Effectiveness & Creativity
- **Tool Description Engineering**: Write tool descriptions that state *what* it does, *when* to call it, and *when not* to call it—this directly reduces agent hallucinated tool calls.
- **FastMCP / Decorator Pattern**: In Python, use `FastMCP("name")` with `@mcp.tool()` and type hints to auto-generate JSON Schema without boilerplate.
- **Graceful Shutdown**: Trap `SIGINT` and `SIGTERM` to close DB pools and file descriptors cleanly.

## 5. Verification Gates & Quality Standards
- **Interactive Protocol Inspection**:
  ```bash
  npx @modelcontextprotocol/inspector node dist/index.js
  ```
- **JSON-RPC Smoke Test**: Pipe a `tools/list` JSON-RPC 2.0 request to `stdin` and assert valid JSON on `stdout`:
  ```bash
  echo '{"jsonrpc":"2.0","id":1,"method":"tools/list"}' | node dist/index.js
  ```
- **Zero Stdout Pollution**: Confirm `stdout` emits *only* newline-delimited JSON-RPC frames; all logs go to `stderr`.

## 6. Anti-Patterns & Edge Cases
- **Stdout Logging**: Writing `console.log()` on `stdio` transport corrupts JSON-RPC framing—always use `console.error()` or `process.stderr.write()`.
- **Unchrooted Path Traversal**: Never expose filesystem tools without canonicalizing and validating paths against an allowlisted root directory.
- **Hardcoded Secrets**: Load API keys from `process.env` / `os.environ`, never as default tool arguments.

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Context-Budgeted Tool Design**: Keep tool schemas ultra-terse and orthogonal—every unused parameter taxes every single LLM turn across the entire session.
- **Disk-Artifact Return Pattern**: Return compact summaries + file paths/URIs for large payloads (DOMs, logs, images, tables) instead of dumping megabytes inline into context.
- **Transport & Auth Discipline**: Support `stdio` for local CLI workflows and hardened Streamable HTTP with strict OAuth/origin validation for remote deployments; treat all tool inputs as untrusted.
