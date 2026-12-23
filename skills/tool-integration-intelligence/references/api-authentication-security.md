# API Authentication & Security Protocol

## 1. Modern Authentication Patterns (2026+ Baselines)
- **OAuth 2.1 / OIDC**: Authorization Code + mandatory **PKCE (`S256`)** for user-delegated flows (never Implicit grant); **RFC 9728** Protected Resource Metadata + **RFC 8707** Resource Indicators (`aud` binding) for remote MCP servers to prevent confused-deputy token passthrough.
- **JWT / Bearer Tokens**: Validate cryptographic signature, `exp`, `iss`, and `aud`; enforce short TTLs (`<=15m`) with refresh rotation; never log raw bearer strings.
- **API Keys / Fine-Grained PATs**: Scope to the narrowest repository/resource and verb (`read` before `write`), bind IP/referrer allowlists, and rotate out-of-band.
- **HMAC Webhook Signatures**: Verify raw request body signatures with constant-time comparison (`hmac.compare_digest` / `crypto.timingSafeEqual`) plus a `<=5m` timestamp replay window.

## 2. Integration Access Record (Required per Integration)
Document without secrets:
1. Service name · 2. Integration method (`CLI` / `MCP stdio` / `MCP Streamable HTTP` / `REST`) · 3. Auth method · 4. Exact minimal scopes · 5. Read permissions · 6. Write permissions · 7. Admin permissions · 8. Data accessed · 9. Data modified · 10. Revocation method.

## 3. Hard Security Prohibitions
- Never request passwords in chat.
- Never print API keys, tokens, or credentials to stdout/logs.
- Never hardcode secrets or commit `.env` / credential files to Git.
- Never modify `.env` or credential stores without explicit user authorization.
