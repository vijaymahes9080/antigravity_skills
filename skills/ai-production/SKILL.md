---
name: ai-production
description: >-
  13-Layer Production AI App Engineering & Audit Framework. Use when building,
  reviewing, hardening, or auditing an AI application from prototype to
  production across all 13 layers (Frontend, APIs, Database, Auth, Hosting,
  Cloud, CI/CD, Security/RLS, Rate Limiting, Caching, Scaling, Observability,
  and Availability/Recovery).
---

# AI Production (13 Layers of a Production AI App)

*From prototype to production, layer by layer.*

## 1. Intended Role & Domain
- **Primary Domain**: Production AI Application Architecture, Hardening, and Readiness Audits
- **Target Roles**: Full-Stack AI Engineer, Solutions Architect, Technical Founder
- **Supported Invocations**: `/ai-production`

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: `"AI production"`, `"ai-production"`, `"13 layers"`, `"production AI app"`, `"audit AI app"`, `"production readiness"`.
- **Contextual Inferences**: User is taking an AI prototype (e.g., built with Next.js, FastAPI, Supabase, OpenAI/Anthropic/Gemini) to production, or wants to audit an existing AI codebase for missing security, rate-limiting, caching, observability, or recovery layers.
- **Explicit Exclusions**:
  - Do NOT use for isolated CSS/UI styling tweaks unrelated to production architecture.

## 3. The 13 Layers at a Glance

Read the relevant layer file in `./layers/` when designing, implementing, or auditing that layer:

| # | Layer | The One Question It Answers | Reference |
| :--- | :--- | :--- | :--- |
| 1 | **Frontend Foundations** | What does the user see and touch? | [01-frontend-foundations.md](./layers/01-frontend-foundations.md) |
| 2 | **APIs & Backend Logic** | Where does the real work and secret stuff happen? | [02-apis-backend-logic.md](./layers/02-apis-backend-logic.md) |
| 3 | **Database & Storage** | Where does data live, and in what shape? | [03-database-storage.md](./layers/03-database-storage.md) |
| 4 | **Auth & Permissions** | Who are you, and what are you allowed to do? | [04-auth-permissions.md](./layers/04-auth-permissions.md) |
| 5 | **Hosting & Deployment** | How does code on my laptop become a live URL? | [05-hosting-deployment.md](./layers/05-hosting-deployment.md) |
| 6 | **Cloud & Compute** | What machines run my code, and how do I pay for them? | [06-cloud-compute.md](./layers/06-cloud-compute.md) |
| 7 | **CI/CD & Version Control** | How do I ship changes safely, many times a day? | [07-ci-cd-version-control.md](./layers/07-ci-cd-version-control.md) |
| 8 | **Security & RLS** | How do I stop people seeing or breaking what is not theirs? | [08-security-rls.md](./layers/08-security-rls.md) |
| 9 | **Rate Limiting** | How do I stop one user, bot or bug from burning my budget? | [09-rate-limiting.md](./layers/09-rate-limiting.md) |
| 10 | **Caching & CDN** | How do I make it fast and cheap by not repeating work? | [10-caching-cdn.md](./layers/10-caching-cdn.md) |
| 11 | **Load Balancing & Scaling** | What happens when 10x users show up at once? | [11-load-balancing-scaling.md](./layers/11-load-balancing-scaling.md) |
| 12 | **Error Tracking & Logs** | How do I know something broke before users tell me? | [12-error-tracking-logs.md](./layers/12-error-tracking-logs.md) |
| 13 | **Availability & Recovery** | How do I come back when something big fails? | [13-availability-recovery.md](./layers/13-availability-recovery.md) |

## 4. Workflows

### Mode A: Production Readiness Audit
When asked to audit an AI app or repository:
1. Inspect the codebase against Layers 1–13 in request-travel order.
2. Flag critical AI-specific risks first:
   - **Exposed API keys** in frontend/client bundles (Layer 1–2)
   - **Missing Auth / RLS** allowing cross-tenant data leaks (Layer 4 & 8)
   - **Missing Rate Limiting / Token Budgets** risking runaway LLM bills (Layer 9)
   - **No Streaming / No Caching / No Error Tracking** (Layers 1, 10, 12)
3. Deliver a prioritized remediation checklist referencing [03-next-steps.md](./references/03-next-steps.md).

### Mode B: Architecture & Implementation
When building a new AI feature or app:
1. Start from the user's current layer (usually Layers 1–3) and explicitly plan Layers 4–13 before launch.
2. Load only the specific `./layers/*.md` files needed for the active task to keep context lean.

### Mode C: Study & Assessment
When the user wants to learn or test their knowledge:
1. Use the 8-question exam and scenario in each `./layers/*.md` file.
2. Verify answers against [02-answer-key.md](./references/02-answer-key.md) with one-line explanations.
3. Reference [01-how-to-use.md](./references/01-how-to-use.md) or [00-full-guide.md](./references/00-full-guide.md) for the complete curriculum.

## 5. Verification Gates & Quality Standards
- **Layer Completeness Gate**: Every production AI app must address all 13 layers before launch—especially Layers 4 (Auth), 8 (RLS), 9 (Rate Limiting), 12 (Error Tracking), and 13 (Availability/Recovery).
- **Zero-Secret-Leak Gate**: Confirm no LLM API keys, database service-role keys, or webhook secrets exist in client-side bundles or `NEXT_PUBLIC_*` / `VITE_*` variables.
- **Cost & Abuse Gate**: Verify per-user/per-IP rate limits, token/spend caps, and prompt-size limits are enforced on the server before calling any LLM provider.

## 6. Anti-Patterns & Edge Cases
- **Vibe-Coding Prototype Trap**: Shipping Layers 1–3 (UI + basic API + DB) to production without Layers 4–13, leading to leaked keys, runaway LLM bills, or cross-tenant data exposure.
- **Unbounded Streaming / Missing Timeouts**: Calling LLM APIs without request timeouts, abort signals, or fallback models when upstream providers degrade.
- **Raw HTML Rendering of LLM Output**: Rendering unescaped model output as HTML, creating XSS vulnerabilities.

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Production Over Demo**: Prototype magic collapses without the 13 boring layers—explicit timeouts, rate limits, fallback models, RLS/tenant isolation, structured tracing, cost caps, and graceful degradation.
- **Prompt/Model Version Control**: Version prompts, eval datasets, and model IDs like database migrations; shadow-test new models on real traffic before cutting over.
- **Unit-Cost Economics**: Track tokens, latency (`TTFT`/`p95`), and cost *per successful business outcome* so scaling users never silently bankrupts margins.
