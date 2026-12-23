---
name: software-api-documentation-openapi
description: Contract-first API specification and developer experience engineering with OpenAPI 3.1/3.2 (JSON Schema 2020-12, streaming itemSchema), Arazzo 1.0 multi-step workflows, Scalar interactive portals, RFC 9457 errors, and zero-drift contract testing. Use PROACTIVELY for API design, docs portals, SDK generation, and versioning.
metadata:
  model: sonnet
---

# API Contracts, OpenAPI 3.1/3.2, Arazzo & Developer Experience

An API specification is not decorative prose written after launch—it is the **executable wire contract** shared by backend handlers, client SDKs, contract tests, interactive portals, and autonomous AI tool callers. If docs live separately from machine-checked specs, they will lie within two sprints.

---

## 1. Role, Scope & `/automatic-choose-skills` Handoffs
- **Primary Domain**: Machine-Readable API Contracts, Multi-Step Workflows (Arazzo 1.0), Interactive Portals (Scalar / Redocly) & Lifecycle Governance
- **Use This Skill For**:
  - Authoring and linting **OpenAPI 3.1 / 3.2** and **AsyncAPI** specifications
  - Encoding multi-step call chains with the **Arazzo 1.0** workflow specification
  - Standing up **Scalar** or Redocly portals with typed SDK generation and 60-second quickstarts
  - Standardizing **RFC 9457** Problem Details errors, pagination, idempotency, and `Deprecation`/`Sunset` headers
- **Explicit Exclusions & Routing**:
  - Implementing FastAPI or Node/TypeScript backend endpoints -> `fastapi-pro` / `node-typescript-pro`
  - Reviewing backend business logic or SQL queries -> `software-code-review-quality`
  - Exposing APIs as Model Context Protocol servers -> `mcp-server-developer`
  - Internal unit testing of pure domain logic -> `testing-unit-test-generation`

---

## 2. Pre-Spec Interrogation (`/grill-me`)
Freeze contract semantics **one question at a time** (with a recommended default) before writing YAML:
1. **Spec Ownership Direction**: *"Are we authoring spec-first (generating server stubs/SDKs) or generating from code (FastAPI/Zod) gated by CI breaking-change checks?"*
2. **Auth & Scope Model**: *"Which security schemes apply per route (OAuth2 PKCE/Client Credentials, JWT Bearer, HMAC webhook signature, API Key), and which paths are unauthenticated?"*
3. **Pagination & Idempotency**: *"Keyset/cursor pagination or offset? Which mutating `POST` routes enforce `Idempotency-Key` headers?"*
4. **Streaming & Async Surface**: *"Do any endpoints stream SSE (`text/event-stream`) or JSONL requiring OpenAPI 3.2 `itemSchema`, or emit webhooks needing AsyncAPI?"*

---

## 3. Contract-First Workflow & Live Probes

### Step 1: Discover Existing Specs & Route Surface
```powershell
Get-ChildItem -Recurse -Depth 4 -Include "openapi*.y*ml","openapi*.json","arazzo*.y*ml","asyncapi*.y*ml" -ErrorAction SilentlyContinue | Select-Object FullName
```
Use `search_web` to verify current `@redocly/cli`, `@scalar/cli`, `oasdiff`, or `openapi-generator-cli` flags before wiring CI steps.

### Step 2: Author Strict OpenAPI 3.1 / 3.2
- Target **JSON Schema Draft 2020-12** natively (`type: ["string", "null"]`, never legacy 3.0 `nullable: true`).
- Standardize every `4xx`/`5xx` payload on **RFC 9457 Problem Details** (`application/problem+json`).
- Adopt OpenAPI 3.2 `in: querystring` for structured filter expressions and `itemSchema` for `application/jsonl` / `text/event-stream` AI streaming payloads.

### Step 3: Encode Multi-Call Journeys with Arazzo 1.0
Single-endpoint schemas cannot explain *sequence* (`login -> upload -> poll`). Capture real user flows in `arazzo.yaml` using runtime expressions (`$response.body#/id`), feeding both **Scalar** workflow docs and zero-code contract tests.

### Step 4: Wire Portal, SDKs & Breaking-Change Gates
Serve live docs via **Scalar** (rendering OpenAPI 3.1/3.2 + machine-readable specs for coding agents) and gate PRs with `redocly lint`, `oasdiff breaking`, and `redocly respect`.

---

## 4. API Evolution & Error-Contract Matrix

| Concern | Veteran Standard (2026–2040) | Anti-Pattern to Reject |
| :--- | :--- | :--- |
| **Nullability & Unions** | `type: ["string", "null"]` + explicit `discriminator` | Legacy `nullable: true` or ambiguous untagged `oneOf` |
| **Error Responses** | Shared **RFC 9457** `ProblemDetails` (`400/401/403/404/409/422/429/500`) | Documenting only `200 OK` and returning ad-hoc `{ "error": "bad" }` |
| **Multi-Step Flows** | Machine-readable **Arazzo 1.0** `arazzo.yaml` + `redocly respect` | Prose-only wiki tutorials that drift from actual endpoints |
| **Breaking Changes** | Additive evolution + `Deprecation` & `Sunset` headers + `oasdiff` gate | Silent field renames or tightening enum values in-place |
| **Developer Onboarding** | Copy-pasteable 60s auth -> `200 OK` `curl` + TS/Python SDK snippets | Making integrators read 12 pages before running a single call |

---

## 5. Escalation & Drift Capture (`/boost`, `/learn`)
- **Escalate via `/boost`**: Trigger `/boost` when orchestrating hybrid REST (OpenAPI) + event-stream (AsyncAPI) Arazzo workflows or resolving polymorphic SDK codegen clashes across TypeScript, Python, and Go generators.
- **Capture via `/learn`**: Whenever wire testing exposes serializer skew (e.g., naive `datetime` missing UTC `Z` or enum casing mismatches), add a custom Redocly lint rule and document the invariant in `learning_proposal.md`.

---

## 6. Reference & Verification Gate
- [openapi-31-32-and-arazzo.md](./references/openapi-31-32-and-arazzo.md) — OpenAPI 3.1/3.2 schemas, streaming `itemSchema`, RFC 9457 Problem Details template, Arazzo 1.0 YAML, and Scalar/Redocly/oasdiff commands.

**Verification Gate**:
```bash
npx @redocly/cli lint openapi.yaml --extends=recommended
npx @redocly/cli respect arazzo.yaml
```
Zero lint errors, complete auth/rate-limit/`ProblemDetails` coverage, and verified wire parity against the live server.
