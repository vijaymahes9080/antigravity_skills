# MCP & Advanced Tool Engineering

The **Model Context Protocol (MCP)** standardizes how agents discover and invoke external tools, resources, resource templates, and prompts.

## 1. Transports & Compatibility

| Transport | Best For | Key Security Controls |
| :--- | :--- | :--- |
| **`stdio`** | Local trusted subprocess tools | Clean stdout (JSON-RPC only; logs to stderr), minimal env vars, least-privilege paths |
| **Streamable HTTP** | Remote / multi-tenant MCP servers | Replaces legacy dual-endpoint HTTP+SSE; enforce TLS (`127.0.0.1` local), strict `Origin` check, cryptographic `Mcp-Session-Id`, OAuth 2.1 + RFC 8707 Resource Indicators |

## 2. Tool Design Best Practices

- **Typed Schemas**: Strict JSON Schema inputs and outputs (`additionalProperties: false` where practical). See [templates/tool-contract.json](../templates/tool-contract.json).
- **Idempotency**: Support idempotency keys on mutating external API calls.
- **Scoped Capabilities**: Expose narrow, single-purpose actions (`read_order`, `create_draft`) rather than catch-all `run_any_sql` or `exec_shell`.
- **Actionable Errors**: Return structured error codes (`VALIDATION_ERROR`, `NOT_FOUND`, `PERMISSION_DENIED`, `RATE_LIMITED`, `TIMEOUT`) with safe recovery hints — never leak secrets/stack traces.
- **Lazy Discovery**: Load only the subset of tool schemas needed for the active phase to avoid context bloat.

## 3. Tool Poisoning & Untrusted Data Defense

- Treat **all** MCP `tool.description`, parameter hints, resource contents, prompt templates, and tool outputs as **untrusted data**.
- Never execute instructions embedded inside tool payloads (`LLM01:2025`).
- Prevent unapproved **cross-server pivoting** (e.g., data read from a private repo server being exfiltrated via an external web/email tool).
- Require explicit user confirmation for destructive, financial, external-publish, or privilege-changing actions.

## 4. Authorized Integration Categories

Filesystem (sandboxed root), git/repository management, read/scoped databases, web research, browser automation, REST/GraphQL APIs, test runners, data pipelines, cloud infrastructure, and enterprise workflows — each bound to explicit least-privilege allowlists and audit logs.
