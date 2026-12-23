# Staff+ System Design, AI-Native Architectures & Behavioral STAR+L

## 1. The 45-Minute Staff System Design Cadence

| Window | Focus | Senior vs. Staff+ Differentiator |
|---|---|---|
| **0–5 min** | Functional & non-functional scope, explicit non-goals | Staff clarifies *SLOs, consistency model, read/write ratio, and failure budget* instead of listing 10 features |
| **5–12 min** | Back-of-the-envelope capacity & cost math | Computes QPS, peak 3x multiplier, storage/day, egress, or **LLM token/GPU cost per 1k requests** |
| **12–28 min** | Core API, storage schema & hot-path architecture | Defends *why* (e.g., Postgres + outbox vs Kafka; hybrid BM25+vector vs pure dense) and handles hot partitions |
| **28–40 min** | Deep dive on hardest bottleneck + mid-interview curveballs | Answers *"What breaks when region X fails / traffic spikes 10x / LLM latency jumps 3x?"* calmly |
| **40–45 min** | Observability, rollouts, evals & trade-off summary | Covers tracing, canary/shadow deploys, backpressure, and graceful degradation |

## 2. Modern 2026+ AI-Native System Design Prompts

Prepare concrete architectures for:
- **Multi-Tenant Enterprise RAG**: Document ingestion + ACL/RBAC pre-filtering (never post-filter leaked chunks!), hybrid search + cross-encoder rerank, semantic cache, incremental re-indexing on doc mutation, and citation verification.
- **Agentic Workflow Orchestrator**: Bounded MCP tool loops (step budget, idempotency keys, circuit breakers on flaky tools), durable state checkpoints (Temporal/queue), human-in-the-loop approval gates for destructive actions, and OpenTelemetry span tracing.
- **Continuous Eval & Guardrail Pipeline**: Production trace sampling -> golden dataset regression -> LLM-as-judge calibration against human labels -> shadow routing between frontier and self-hosted quantized models.

## 3. Behavioral Mastery: STAR+L for Senior & Staff+ Loops

- **Structure (2–2.5 minutes crisp)**: **S**ituation (10%, context/stakes) -> **T**ask (10%, your mandate) -> **A**ction (55%, *your* specific technical/organizational decisions, alternatives rejected, conflict navigation) -> **R**esult (15%, quantified impact) -> **L**earning (10%, systemic change you institutionalized afterward).
- **6 Essential Story Bank Archetypes**:
  1. High-severity production outage you led + systemic prevention.
  2. Technical disagreement with a peer/exec resolved with data/prototypes.
  3. Ambiguous cross-team project with shifting requirements.
  4. Costly mistake / flawed architecture call you owned early.
  5. Force-multiplying mentorship / raising engineering bar across teams.
  6. Cutting scope / saying "no" under an aggressive deadline to protect reliability.
