---
name: mcp-server-developer
description: >-
  Develop, harden, test, and publish Model Context Protocol (MCP) servers using TypeScript
  (@modelcontextprotocol/sdk) or Python (FastMCP). Implements Tools, Resources, Prompts,
  JSON-RPC 2.0 handlers, stdio subprocesses, Streamable HTTP transports, OAuth 2.1 with
  PKCE/RFC 9728, and tool-poisoning defense. Do not use for plain REST/GraphQL APIs or
  consumer UI apps without MCP protocol exposure.
---

# MCP Server Engineering

## 1. Mental Model: The Token-Tax & Trust-Boundary Budget

Every MCP server pays two compounding costs across an agent session:
1. **Context Token Tax**: Every tool's `name`, `description`, and JSON Schema `inputSchema` is injected into **every turn** of the model's prompt. Exposing 45 fine-grained CRUD tools (`create_user`, `update_user_email`, `update_user_role`...) silently burns 8k–15k input tokens per turn and degrades tool-selection accuracy. Consolidate into coarse, intent-oriented verbs or lean CLI wrappers.
2. **Bidirectional Untrusted Boundary**: The server must distrust **both** incoming tool arguments (path traversal, SQLi, SSRF) and **outgoing** external data wrapped in tool responses (indirect prompt injection embedded in fetched web pages, Jira tickets, or database rows).

See [Streamable HTTP & OAuth 2.1 Spec](references/streamable-http-and-oauth21.md) for remote server transport, RFC 9728 Protected Resource Metadata, and confused-deputy prevention, and [Tool Poisoning & Context Budgeting](references/tool-poisoning-and-context-budget.md) for schema trimming, disk-artifact returns, and prompt-injection hardening.

---

## 2. Production Failure Modes (30-Year Systems Craft)

1. **The `stdout` Framing Poisoning Bug**: On `stdio` transport, `stdout` is exclusively reserved for newline-delimited JSON-RPC 2.0 frames. A single stray `console.log("DB connected")`, Python `print()`, or third-party library writing ANSI banners to `stdout` instantaneously breaks the client's JSON parser and drops the MCP connection. Route **100%** of diagnostics to `stderr` (`console.error` / `sys.stderr`).
2. **Legacy SSE Sticky-Session Collapse**: Deploying deprecated dual-endpoint SSE (`GET /sse` + `POST /messages`) behind horizontal autoscalers breaks whenever `POST` lands on pod B while the SSE stream lives on pod A. Standardize remote servers on **Streamable HTTP** (`POST /mcp` + optional `GET /mcp` SSE stream) so stateless tool calls scale cleanly behind standard load balancers.
3. **Confused-Deputy & Token Passthrough**: Accepting an upstream client OAuth token and blindly forwarding it to downstream Google/GitHub APIs without validating `aud` (RFC 8707 Resource Indicators) allows cross-service privilege escalation. An MCP server MUST act as a strict **OAuth 2.1 Resource Server** verifying audience-bound tokens.
4. **Symlink & Path-Prefix Escape**: Checking `requestedPath.startsWith(allowedRoot)` without resolving symlinks (`fs.realpath` / `Path.resolve()`) lets `/workspace/safe_link/../../etc/passwd` slip past naive string checks. Always canonicalize both root and target via `realpath` before comparing.
5. **Context Window Detonation**: Returning a raw 4 MB log dump, 500-row SQL table, or full DOM snapshot inside `content: [{ type: 'text', text: ... }]` exhausts the agent's context window in one call. Write large payloads to a scoped temp/artifact file and return a compact summary + path/URI + byte offset pagination parameters.

---

## 3. Implementation Workflow

### Step 1: Probe Runtime, Spec & Client Config
Check current MCP specification updates (`modelcontextprotocol.io/specification`) via `search_web` when integrating new features (e.g., Elicitation, Tasks, Streamable HTTP revisions), then inspect local SDK versions:
```powershell
node -v; python --version
Get-Content package.json -ErrorAction SilentlyContinue | Select-String "@modelcontextprotocol/sdk"
python -m pip show mcp fastmcp 2>$null
```
Inspect client registrations (`~/.gemini/config/mcp_config.json` or `.agents/mcp_config.json`) without printing env secrets.

### Step 2: Build Minimal Typed Server (`TypeScript` or `Python FastMCP`)
Prefer **Zod** (TS) or **Pydantic** (Python) schemas with `.describe()` annotations on parameters, explicit timeouts (`AbortSignal`), and `isError: true` returns for recoverable domain errors (letting the LLM self-correct rather than crashing the transport):

```python
from pathlib import Path
from mcp.server.fastmcp import FastMCP
from pydantic import Field

mcp = FastMCP("workspace-metrics", log_level="WARNING")  # logs strictly to stderr
SAFE_ROOT = Path("/var/app/artifacts").resolve()

@mcp.tool()
def read_artifact_slice(
    rel_path: str = Field(description="Relative path inside workspace artifacts directory"),
    offset: int = Field(default=0, ge=0, description="Line offset for pagination"),
    limit: int = Field(default=80, ge=1, le=200, description="Max lines to return"),
) -> str:
    """Read a bounded slice of an artifact file. Use offset/limit rather than dumping whole logs."""
    target = (SAFE_ROOT / rel_path).resolve()
    if not target.is_relative_to(SAFE_ROOT) or not target.is_file():
        raise ValueError(f"Access denied or missing file: {rel_path}")
    lines = target.read_text(encoding="utf-8", errors="replace").splitlines()
    chunk = lines[offset : offset + limit]
    return f"Lines {offset}..{offset + len(chunk)} of {len(lines)}:\n" + "\n".join(chunk)

if __name__ == "__main__":
    mcp.run(transport="stdio")
```

### Step 3: Lifecycle, Graceful Shutdown & Origin Security
- Trap `SIGINT` / `SIGTERM` to abort in-flight HTTP requests and drain DB pools cleanly within `5s`.
- For local Streamable HTTP servers bound to `127.0.0.1`, strictly reject requests whose `Origin` header does not match `localhost` / allowlisted hosts to block browser **DNS rebinding** attacks.

---

## 4. Verification Gates (Must Pass Before Shipping)

1. **Zero Stdout Pollution Gate**: Pipe a single `initialize` + `tools/list` sequence into `stdin` and verify **every** line on `stdout` parses as valid JSON-RPC 2.0 (exit non-zero if any plain log text hits `stdout`):
   ```bash
   printf '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"probe","version":"1.0"}}}\n{"jsonrpc":"2.0","id":2,"method":"tools/list"}\n' | node dist/index.js | jq -e '.jsonrpc == "2.0"'
   ```
2. **Interactive Schema & Error Audit**: Run `npx @modelcontextprotocol/inspector <command> <args>` to verify tool descriptions, required fields, `isError: true` recovery, and Resource/Prompt URIs.
3. **Path-Escape & Schema Fuzz Gate**: Assert `../` traversal, symlink escapes, oversized integer bounds, and missing auth headers (on Streamable HTTP) return structured JSON-RPC/HTTP `401` rejections without stack-trace secret leaks.

---

## 5. Interactive Workflow Integration

- **`/grill-me` (Pre-Build Interrogation)**: Before writing server scaffolding, ask one question at a time with defaults: *"Will this server run locally as a single-user `stdio` subprocess, or remotely for multi-user access over Streamable HTTP + OAuth 2.1 (default: local `stdio` first, keeping transport decoupled)?"*, *"Which tools mutate external state and must declare `destructiveHint: true` or dry-run previews?"*, and *"What is the hard byte/line ceiling per tool response before spilling to disk artifacts (default: 16 KB / 200 lines)?"*
- **`/boost` (Deep Protocol Escalation)**: Escalate to `/boost` when designing stateless Streamable HTTP resumption with `Last-Event-ID`, implementing OAuth 2.1 RFC 9728 PRM discovery across enterprise IdPs (Okta/Entra/Keycloak), or debugging deadlocks in bidirectional sampling/elicitation flows.
- **`/learn` (Incident-to-Invariant Capture)**: Whenever an MCP client drops frames due to an SDK dependency printing to `stdout`, or an agent loops endlessly on an underspecified parameter, record the concrete schema/logging fix via `/learn` into the project's server template.
- **`/automatic-choose-skills` (Cross-Domain Handoffs)**: Delegate client `mcp_config.json` registration, risk-matrix classification, and CLI-vs-MCP token-cost comparisons to `tool-integration-intelligence`, backend FastAPI/TypeScript async internals to `fastapi-pro` or `node-typescript-pro`, and OAuth/OWASP threat modeling to `appsec-owasp-audit`.
