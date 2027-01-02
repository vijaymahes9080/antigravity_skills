# Security, Safety & Governance for Agentic Systems

Aligned with **OWASP LLM Top 10 (2025)** and least-privilege distributed systems design.

## 1. Defense-in-Depth Checklist

1. **Least-Privilege Permissions**: Separate read-only vs. write vs. admin tool identities; use strict tool allowlists per agent role.
2. **Input & Output Validation**: Enforce strict schemas on user inputs, tool arguments, tool responses, and inter-agent messages (`LLM05:2025`).
3. **Prompt-Injection Resistance**: Delimit `<trusted_instructions>` vs. `<untrusted_data>`; never execute directives inside retrieved docs, emails, web pages, or MCP metadata (`LLM01:2025`).
4. **Sandboxing**: Execute generated or untrusted code only inside isolated containers/microVMs/sandboxes with resource, filesystem, and network limits.
5. **Credential & PII Protection**: Never expose `.env`, API keys, or secrets to LLM contexts or logs; apply pre-injection redaction (`LLM02:2025`).
6. **Workspace Boundaries**: Reject path traversal (`..`) and out-of-scope file mutations; enforce explicit `owned_paths`.
7. **Agent Identity & Auth**: Authenticate remote/A2A agents and validate scoped OAuth tokens (`RFC 8707` Resource Indicators for MCP HTTP).
8. **Human Approval Gates (HITL)**: Require explicit confirmation for destructive deletes, credential changes, financial actions, external sends, and scope expansion (`LLM06:2025`).
9. **Resource Limits**: Enforce max iterations, timeouts, concurrency caps, token/cost budgets, and loop circuit breakers (`LLM10:2025`).
10. **Audit Logging & Safe Failure**: Log consequential actions (redacted) and fail closed on permission/validation errors.

## 2. Hard Prohibitions

- Never modify environment files, secrets, or credentials without explicit authorization.
- Never bypass security controls, sandboxes, or approval gates.
- Never perform destructive operations outside approved scope.
- Never fabricate tool executions, security pass results, or compliance claims.
