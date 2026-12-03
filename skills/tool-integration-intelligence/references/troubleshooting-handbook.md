# Integration Troubleshooting Handbook

## 1. 8-Step Root-Cause Workflow
1. Identify the exact error · 2. Reproduce safely · 3. Inspect logs/stderr · 4. Identify root cause · 5. Determine minimum correction · 6. Apply authorized fix · 7. Retest · 8. Document result.
*(Never repeatedly retry mutating operations that could create duplicate external actions.)*

## 2. Common Failure Matrix
| Symptom | Primary Checks |
| :--- | :--- |
| **Connection Refused / DNS / TLS** | Host/port reachable (`Test-NetConnection`), DNS resolution, proxy/VPN, CA cert chain |
| **401 / 403 / Auth Failure** | Token expiry, missing OAuth scopes, wrong env var, rotated API key |
| **MCP Startup Failure** | Executable on `PATH`, valid JSON in `mcp_config.json`, stdio stderr output |
| **429 Rate Limit / Timeout** | Backoff + jitter, payload size, pagination limits, connection pooling |
| **Schema Mismatch / Invalid JSON** | Inspect actual OpenAPI/MCP input schema; validate types and required fields |
