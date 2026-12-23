---
name: software-api-documentation-openapi
description: Master API documentation with OpenAPI 3.1, AI-powered tools, and modern developer experience practices. Create interactive docs, generate SDKs, and build comprehensive developer portals. Use PROACTIVELY for API documentation or developer portal creation.
metadata:
  model: sonnet
---

# Master API Documentation & OpenAPI 3.1 Engineering

## 1. Intended Role & Domain
- **Primary Domain**: API Specifications, Developer Experience (DX) & Docs-as-Code
- **Target Roles**: API Architect, Technical Writer, Developer Relations Engineer
- **Architectural Layer**: Layer 2 (Specialized Documentation Skills)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: `"openapi 3.1"`, `"swagger docs"`, `"api documentation"`, `"developer portal"`, `"asyncapi"`, `"generate sdk from openapi"`.
- **Contextual Inferences**: Designing API-first contracts, documenting auth flows (OAuth2/OIDC/JWT/API keys), webhooks, or v1->v2 migration guides.
- **Explicit Exclusions**:
  - Quick internal notes or informal summaries.
  - Pure backend implementation with no API surface to document.

## 3. Real-Time Execution & Research Workflow
1. **Inspect Existing Specs & Routes**:
   ```bash
   find . -maxdepth 4 \( -name "openapi*.yaml" -o -name "openapi*.json" -o -name "swagger*.yaml" -o -name "asyncapi*.yaml" \) 2>/dev/null
   ```
2. **Author OpenAPI 3.1+ Specification**:
   - Define `openapi: 3.1.0`, `servers`, `components.securitySchemes` (OAuth2/Bearer/API Key), strict JSON Schema payloads, and realistic `examples` for both `2xx` and `4xx`/`5xx` error responses.
3. **Build Interactive Docs & SDKs**:
   - Wire Redoc, Swagger UI, Mintlify, or Docusaurus with "Try it now" auth handling.
   - Generate typed SDKs/snippets (TypeScript, Python, Go, `curl`) via `openapi-generator-cli` or `fern`.
4. **Docs-as-Code & Versioning**:
   - Document deprecation headers (`Deprecation`, `Sunset`), changelog automation, and v1->v2 migration guides.

## 4. Efficiency, Effectiveness & Creativity
- **Contract-Driven Testing**: Validate live API responses against the OpenAPI schema in CI and auto-test `curl` examples.
- **Time-to-First-Success**: Lead every portal with a 60-second quickstart (auth -> first `200 OK` call).
- **Live Spec & Generator Check**: Use `search_web` for latest OpenAPI 3.1 JSON Schema dialect rules or `redocly` / `fern` CLI flags before generating SDKs.

## 5. Verification Gates & Quality Standards
- Lint and validate the OpenAPI 3.1 spec:
  ```bash
  npx @redocly/cli lint openapi.yaml
  ```
- Every endpoint documents auth requirements, rate limits, and error schemas.

## 6. Anti-Patterns & Edge Cases
- **Spec Drift**: Hand-editing docs separately from code/spec without CI validation causes stale examples.
- **Missing Error Schemas**: Documenting only `200 OK` leaves integrators guessing on `400`/`401`/`429` payloads.

## Master-Level Verification Gates
- **OpenAPI 3.1 Schema Gate**: Validate the generated spec with zero schema errors, complete request/response examples, and explicit error codes (`400`, `401`, `403`, `404`, `429`, `500`).
- **Auth & Versioning Gate**: Document authentication schemes (`Bearer`, `APIKey`, `OAuth2`) and API versioning strategy clearly.

## Anti-Patterns to Avoid
- **Stale Docs**: Documenting endpoints or payloads that diverge from the actual backend route handlers.

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Contract-First Design**: Treat OpenAPI 3.1 as the single source of truth that generates server stubs, typed SDKs, contract tests, and interactive docs—documentation never drifts from reality.
- **Developer Empathy**: Optimize for time-to-first-200—show copy-pasteable `curl`/TS/Python snippets, realistic error payloads (RFC 9457), pagination rules, and idempotency semantics.
- **Evergreen Compatibility**: Design additive, non-breaking evolutions with clear deprecation windows and changelog visibility.
