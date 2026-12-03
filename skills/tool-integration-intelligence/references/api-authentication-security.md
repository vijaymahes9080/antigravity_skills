# API Authentication & Security Protocol

## 1. Authentication Patterns
- **OAuth 2.0 / OIDC**: Authorization Code + PKCE for user-delegated access; Client Credentials for service-to-service.
- **JWT / Bearer Tokens**: Validate signature, `exp`, `iss`, `aud`; never log raw tokens.
- **API Keys**: Scope to minimum required permissions and IP/referrer restrictions where supported.
- **HMAC Signatures**: Verify webhook payloads using constant-time comparison and timestamp replay windows.

## 2. Integration Access Record (Required per Integration)
Document without secrets:
1. Service name · 2. Integration method · 3. Auth method · 4. Required scopes · 5. Read permissions · 6. Write permissions · 7. Admin permissions · 8. Data accessed · 9. Data modified · 10. Revocation method.

## 3. Hard Security Prohibitions
- Never request passwords in chat.
- Never print API keys, tokens, or credentials.
- Never hardcode secrets or commit `.env` / credential files to Git.
- Never modify `.env` or credential stores without explicit user authorization.
