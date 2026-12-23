---
name: appsec-owasp-audit
description: Defensive Application Security (AppSec), OWASP ASVS 5.0 verification, OWASP API & LLM Top 10 hardening, OAuth2/OIDC & BOLA/BOPLA defense, taint-first code review, and negative security test engineering.
---

# Defensive Application Security & OWASP ASVS 5.0 Auditing

Application security fails when teams treat checklists as theater while authorization invariants rot underneath. A passing TLS grade and zero SQLi hits mean nothing if a tenant can swap a UUID in a GraphQL mutation or bounce an OAuth2 `redirect_uri` through an open redirector.

## 1. Scope, Boundaries & Triage Triggers
- **Engage when**: Auditing web APIs, auth/session layers, OAuth2/OIDC flows, LLM/agent tool boundaries, dependency supply chains, or high-risk PRs against **OWASP ASVS 5.0** (May 2025, 17 chapters), **OWASP API Security Top 10**, or **OWASP LLM Top 10 (2025/2026)**.
- **Hand off via `/automatic-choose-skills`**:
  - Deep multi-language AST/taint rule tuning & SARIF triage -> `cybersecurity-sast-vulnerability-scan`
  - IAM, OIDC workload identity, KMS, and Terraform/K8s posture -> `cloud-security-hardening`
  - PII minimization, DSAR erasure, and DPDP/GDPR compliance -> `privacy-engineering`
  - Hybrid PQC TLS (`X25519MLKEM768`) & CBOM -> `quantum-computing-readiness`
- **Exclude**: Unauthorized offensive testing against external targets, or pure UI styling changes with no input/auth/state boundary.

## 2. Production War Stories & Non-Obvious Failure Modes
- **The OAuth2 Confused-Deputy Redirect Drain**: A SaaS app validated `redirect_uri` with `startsWith("https://app.example.com")` instead of exact canonical origin + path matching. Attackers chained `https://app.example.com/logout?next=https://evil.tld` to steal authorization codes in `Referer` headers and browser history. Always enforce exact registered URI equality, PKCE (`S256`), and single-use `state` bound to an `HttpOnly` session cookie.
- **Gateway Auth Masking GraphQL BOLA/BOPLA**: An API gateway verified JWT signatures at the edge and passed `X-User-Id` downstream, lulling microservices into skipping object ownership checks. Attackers sent batched GraphQL aliases and extra JSON fields (`{"role": "admin"}`) straight into ORM mass-assignment (`API1` BOLA + `API3` BOPLA). Authorization belongs in the data-access boundary (`WHERE id = $1 AND tenant_id = $2`), never solely at the edge.
- **JWT `kid` Header Injection & Key Confusion**: Accepting unvalidated `alg` (`none` or `HS256` signed with a public RSA PEM key) or interpolating the `kid` header into a filesystem path (`../../dev/null` -> empty HMAC secret) or SQL query turns stateless auth into universal admin impersonation. Pin expected `alg` server-side in a strict allowlist and resolve keys only by opaque map lookup.

## 3. Core Mental Model: Sink-First Trust-Boundary Ledger
Reading code top-to-bottom wastes audit time on plumbing. Trace **backward from dangerous sinks** to untrusted sources across every trust boundary:
1. **Enumerate Sinks**: SQL/ORM raw fragments, `subprocess`/`exec`, SSRF HTTP clients, template/DOM renderers, deserializers, file I/O, and LLM tool dispatchers.
2. **Trace Backward**: Follow data provenance through middleware, DTO mappers, and async queues. Flag every hop lacking type-enforced validation or context-specific escaping.
3. **Assert Ownership at the Leaf**: Every query or mutation touching tenant-scoped state must require an explicit `actor` context parameter—never an optional filter.
4. **Prove Rejection**: Every resolved finding earns an automated **negative security test** asserting `400`/`403` on the exact exploit payload so regressions cannot sneak back in.

## 4. Real-Time Audit & Hardening Workflow

### Step 1: Secret & Supply-Chain Baseline
Scan working tree and recent commit history for leaked credentials and reachable dependency CVEs (always redact secret values in reports):
```bash
gitleaks detect --source . --redact --verbose
rg -n "(AIzaSy|sk-[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16}|-----BEGIN (RSA|EC|OPENSSH) PRIVATE KEY-----)"
osv-scanner --lockfile=package-lock.json 2>/dev/null || pip-audit 2>/dev/null || cargo audit 2>/dev/null
```
Verify disclosed CVEs, EPSS exploitability, and patched versions via `search_web` before prescribing upgrades.

### Step 2: Sink-First Code & Framework Audit
Hunt dangerous sinks and missing auth guards directly:
```bash
rg -n "(execute\(f[\"']|rawQuery\(|\.raw\(|dangerouslySetInnerHTML|child_process\.exec\(|shell=True|yaml\.load\()" src/
rg -n "(jwt\.decode\(|verify=False|rejectUnauthorized:\s*false|Access-Control-Allow-Origin.*\*)" src/
```
Map findings to **OWASP ASVS 5.0** chapters and **CWE** identifiers using [ASVS 5.0 & API Hardening Reference](references/asvs5-and-api-hardening.md).

### Step 3: Agentic & LLM Boundary Verification (If Applicable)
If the codebase invokes LLMs, RAG stores, or MCP/function tools, audit prompt-data separation, indirect prompt injection (`LLM01`), tool capability scoping (`LLM06` Excessive Agency), and tenant metadata filtering (`LLM08`) using [Agentic & LLM AppSec Controls](references/agentic-llm-appsec-controls.md).

### Step 4: Auth, Session & Browser Defense Hardening
- Enforce Argon2id (`m=19456, t=2, p=1` minimum) for password hashing; compare opaque tokens with `crypto.timingSafeEqual` / `hmac.compare_digest`.
- Set session cookies to `HttpOnly; Secure; SameSite=Lax` (or `Strict` for sensitive admin portals) with `__Host-` prefix.
- Ship nonce-based Content-Security-Policy (`script-src 'nonce-...' 'strict-dynamic'`) rather than `'unsafe-inline'`, paired with HSTS (`max-age=63072000; includeSubDomains; preload`) and `X-Content-Type-Options: nosniff`.

## 5. Deep Reference Guides
- [OWASP ASVS 5.0 & API Hardening Reference](references/asvs5-and-api-hardening.md) — Chapter-aligned ASVS 5.0 L1/L2/L3 verification matrix, BOLA/BOPLA/SSRF defenses, and negative test patterns.
- [Agentic & LLM AppSec Controls](references/agentic-llm-appsec-controls.md) — OWASP LLM Top 10 (2025/2026) mitigation architecture, tool-execution sandboxing, and RAG tenant-isolation invariants.

## 6. Antigravity Workflow Hooks (`/grill-me`, `/learn`, `/boost`)
- **`/grill-me` (Pre-Audit Interrogation)**: Before writing patches or certifying a service, interrogate one question at a time with a recommended default: (1) target ASVS 5.0 Level (L1 baseline vs L2 standard vs L3 high-assurance)? (2) multi-tenant isolation model (shared-schema RLS vs schema-per-tenant)? (3) session architecture (opaque server cookies vs short-lived JWT + DPoP/refresh rotation)? (4) external webhooks/URL fetchers needing egress SSRF proxy isolation?
- **`/boost` (Deep Reasoning Escalation)**: Escalate via `/boost` when untangling multi-hop OAuth2/OIDC token-exchange chains, cross-service distributed authorization race conditions (TOCTOU double-spend), or subtle prototype-pollution / deserialization gadget chains.
- **`/learn` (Post-Audit Rule Capture)**: After closing a subtle bypass (e.g., an unguarded GraphQL resolver or missing `SameSite`/CSRF check), extract the exact sink pattern into a repository Semgrep rule and record the invariant so sibling endpoints never repeat the flaw.

## 7. Verification Gates & 2026–2040 Invariants
- **Verification Gate**:
  1. `gitleaks detect --redact` exits `0` across recent commits and staged diffs.
  2. Negative security tests fail if BOLA/IDOR, SQLi, SSRF (`169.254.169.254`, `127.0.0.1`, IPv6 `::ffff:127.0.0.1`), or mass-assignment payloads return `200`/`201`.
  3. Every finding in the audit ledger cites CWE, ASVS 5.0 section, CVSS v4.0/EPSS context, and a verified patch.
- **2026–2040 Invariants**: Passkeys/WebAuthn + OIDC with sender-constrained tokens (DPoP / mTLS) supersede static bearer secrets; structural query builders and capability-scoped agent tools eliminate entire injection and confused-deputy classes rather than chasing regex blocklists.
