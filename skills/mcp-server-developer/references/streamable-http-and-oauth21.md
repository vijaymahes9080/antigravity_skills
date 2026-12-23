# Streamable HTTP Transport & OAuth 2.1 (MCP 2025/2026+)

## 1. Why Streamable HTTP Replaced Legacy Dual-Endpoint SSE

The legacy 2024 SSE transport split `GET /sse` (server-to-client) and `POST /messages` (client-to-server), requiring sticky in-memory session state. **Streamable HTTP** unifies MCP onto a single endpoint (typically `/mcp`):

| Method | Role | Response Mode |
| :--- | :--- | :--- |
| `POST /mcp` | Client sends JSON-RPC requests, notifications, or responses | Returns either `application/json` (fast single reply) or `text/event-stream` (long-running progress/streaming notifications). |
| `GET /mcp` | Optional client stream for server-initiated notifications | Opens `text/event-stream`; supports `Last-Event-ID` for resumability. |
| `DELETE /mcp` | Explicit session termination (when stateful `MCP-Session-Id` is used) | Frees per-session server state cleanly. |

**Stateless-First Rule**: Whenever tools do not require server-initiated sampling mid-request, run Streamable HTTP in **stateless mode** (validating `MCP-Protocol-Version` and auth per request) so Kubernetes/Cloud Run replicas scale horizontally with zero sticky-session affinity.

## 2. OAuth 2.1 Authorization Flow for Remote MCP Servers

Remote MCP servers act as **OAuth 2.1 Resource Servers**—never mint or proxy raw IdP credentials unless strictly implementing an authorized OAuth server:

1. **Unauthenticated Request -> `401` + PRM Pointer**:
   Return `HTTP 401 Unauthorized` with header:
   `WWW-Authenticate: Bearer resource_metadata="https://mcp.example.com/.well-known/oauth-protected-resource"`
2. **Protected Resource Metadata (RFC 9728)**:
   Serve `/.well-known/oauth-protected-resource` JSON listing `resource` (canonical server URI), `authorization_servers` (trusted IdP issuers), and supported `scopes_supported`.
3. **Auth Server Discovery & Client Onboarding**:
   Clients fetch `/.well-known/oauth-authorization-server` (RFC 8414) or OIDC discovery, using **Client ID Metadata Documents** (preferred over legacy RFC 7591 Dynamic Client Registration in enterprise IdPs).
4. **Mandatory Security Baselines**:
   - **PKCE (`S256`)**: Compulsory on all authorization code exchanges; reject `plain` or missing `code_challenge`.
   - **No Implicit Grant**: Reject `response_type=token`.
   - **Resource Indicators (RFC 8707)**: Verify the incoming JWT `aud` claim equals your MCP server's canonical resource URI—never accept tokens minted for another API ("token passthrough" vulnerability).

## 3. Localhost & Network Hardening Checklist

- Bind local dev HTTP servers strictly to `127.0.0.1` (not `0.0.0.0`).
- Validate `Origin` header on every incoming HTTP request against an explicit allowlist to prevent **DNS rebinding** from malicious browser tabs.
- Enforce per-tool **rate limits** and strict JSON payload size caps (`<= 1 MB`) at the reverse proxy.
