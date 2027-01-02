---
name: automatic-choose-skills
description: >-
  Automatic task analysis, multi-skill discovery, intelligent selection, and
  execution orchestration across Antigravity's 70+ skills and meta-workflows
  (/grill-me, /learn, /boost, /plan, /goal, /teamwork). Use whenever a user
  gives a complex, ambiguous, or multi-domain request without naming exact
  skills. Classifies domains, enforces context-budgeted progressive disclosure,
  coordinates parallel vs. sequential execution, and validates deliverables.
---

# Master Automatic Skill Selection & Meta-Orchestration Engine

Thirty years of systems architecture teaches one brutal truth about multi-domain engineering: **routing beats heroics**. Loading the wrong specialist (or loading six specialists at once) burns context like an unindexed table scan, mixes contradictory advice, and buries real invariants beneath buzzword soup.

## 1. Intended Role & Domain
- **Primary Domain**: Layer 0 Meta-Orchestration, Skill Discovery, Context Budgeting & Workflow Escalation
- **Activate For**: Multi-domain, ambiguous, or open-ended requests without explicit skill names; `/plan`, `/goal`, `/grill-me`, `/learn`, `/boost`, or `/teamwork` routing decisions.
- **Explicit Exclusions**:
  - Do NOT invoke when the user explicitly names a single specialist skill for a strictly single-domain task.
  - Never invent skill names absent from the live filesystem/skill index.

## 2. Veteran Mental Model: Context as L1 Cache + Phase-State Routing
Treat the LLM context window like **scarce CPU L1 cache**:
1. **Discover Truth First**: Probe `git status`, manifests (`package.json`, `pyproject.toml`), and available CLI/skills before routing.
2. **Route by Active Phase** (never pre-load downstream skills):
   - `Phase 1 · Discovery & Research` → `repo-audit`, `technical-researcher`, `maji-engineering-intelligence`
   - `Phase 2 · Architecture & Spec` → `task-decomposition`, `architecture-system-design-review`, `google-elephant-goldfish`, `data-architecture-system-design`, `ai-production`
   - `Phase 3 · Build` → Exact domain specialist(s) (`fastapi-pro`, `react-nextjs-pro`, `python-pro`, `3d`, `video-edit-and-generator`, etc.)
   - `Phase 4 · Verify & Harden` → `playwright-cli` (explore/snapshot), `testing-playwright-browser-automation` (CI specs), `testing-unit-test-generation`, `design-audit`, `appsec-owasp-audit`, `web-accessibility-wcag`
   - `Phase 5 · Release & Learn` → `software-code-review-quality`, `devops-ci-cd-github`, `git-release-prep`, `permissioned-github` + `/learn`
3. **Budget Discipline**: Keep **2–3 active `SKILL.md` files** loaded in full in the main context; delegate wide exploration or independent file groups to parallel subagents with explicit disjoint ownership.

## 3. Meta-Workflow Integration Matrix
| Meta-Command | When to Trigger / Escalate | Key Guardrail |
| :--- | :--- | :--- |
| **`/grill-me`** | Material ambiguity, one-way door architecture, or conflicting user preferences | One sharp question at a time with `(Recommended)` default; skip anything answerable from repo |
| **`/learn`** | Recurring corrections, incident war stories, or reusable workflow upgrades | Propose via `learning_proposal.md` (with `request_feedback=true`); prefer updating existing skills without duplicating rules |
| **`/boost`** | Deep coding bugs, tricky multi-module investigations, or exhaustive verification | Choose Solo vs. Delegation (`DeepCoder` / `DeepInvestigator`), zero pre-work when delegating, independently audit output |
| **`/plan` / `/goal`** | 3+ files, cross-layer refactors, or long-running multi-stage initiatives | **Plan-Stage Skill Binding**: During `/plan`, automatically select and bind the exact specialist skill(s) to each plan stage before execution; separate spec approval from mutation and lock verifiable exit gates per stage |
| **`/teamwork`** | Repo-scale parallel refactors across dozens of independent modules/skills | Hand off verbatim prompt + disjoint ownership; verify quota/status and audit outputs independently |

## 4. Complete 80-Skill Routing Matrix (Why & When to Use)

### Architecture, Planning & Meta (10)
- `hyper-deep-thinking` — Extreme test-time-compute reasoning (ToT/GoT branching, MCTS backtracking, adversarial self-critique) for the hardest problems.
- `architecture-system-design-review` — Principal-grade system design, DDD boundaries, MADR 4.0 (Full/Minimal) ADRs, CI fitness functions, and one-way vs. two-way door trade-offs.
- `task-decomposition` — Hybrid hierarchical DAGs, vertical slicing, ready-frontier scheduling, disjoint file-ownership contracts, and stage exit gates.
- `deepseek-superagent` — Policy-governed multi-step engineering with role-separated execution and human approval checkpoints.
- `google-elephant-goldfish` — Elephant-Goldfish Model (EGM) for context-rich specs, fresh-eyed multi-lens reviews, and drift detection.
- `harness-engineering` — Fast escalating feedback pyramids, deterministic verification loops, and failure-to-linter ratchets.
- `repo-audit` — Non-destructive 360° repo archaeology, SBOM/OSV-Scanner supply-chain audit, and P0–P3 remediation ledgers.
- `software-code-review-quality` — Staff-level PR/diff review for concurrency races, auth gaps, N+1 queries, and migration safety.
- `maji-engineering-intelligence` — 20-point OSS portfolio project planning and engineering intelligence synthesis.
- `technical-researcher` — PRISMA literature reviews, primary-source/DOI verification, capability-shape benchmarks, and Technology Radars.

### Backend, APIs & Systems Languages (13)
- `fastapi-pro` — Resilient async FastAPI, Pydantic V2, SQLAlchemy 2.0 async, and `asyncpg` APIs.
- `node-typescript-pro` — Node.js 22/24+ LTS, TypeScript 5.8+, strict ESM, Zod validation, and Vitest/`node:test`.
- `python-pro` — Python 3.12–3.14+ engineering, `uv` workspaces, `ruff`, `pyright`/`mypy`, and `pytest`.
- `java-programming-pro-max` — Full-lifecycle Java 17–27 (JDK 25 LTS), OOP/SOLID, DSA, concurrency/virtual threads, Spring Boot 4/Framework 7, JPA/Hibernate, GraalVM, JUnit 6/Mockito/Testcontainers, OWASP security, and JFR/JMH tuning (10 modes: LEARN/BUILD/ARCHITECT/DEBUG/OPTIMIZE/RESEARCH/REVIEW/TEST/INTERVIEW/DEPLOY).
- `java-modern` — Focused modern JVM (Java 21–25+) virtual threads, `ScopedValue`, records/sealed ADTs, and ZGC/JFR tuning.
- `rust-programming-pro-max` — Full-lifecycle Rust 2024 (1.85–1.101+), ownership/lifetimes, async (`tokio`/`axum`), CLI (`clap`), embedded `no_std` (`embassy-rs`), FFI/unsafe invariants, SIMD/LTO/PGO profiling, and Clippy/Miri/fuzz/`cargo-audit` verification (12 modes).
- `blood-programming-pro-max` — Primary-source, version-locked engineering for Anomaly's pre-alpha Blood language (`anomalyco/blood`, `blood-lang.org`): `blood guide`/`map --sig` discovery, ownership without lifetimes, typed effects (`needs`/`provides`), LLVM/WASM, compiler research, and pre-alpha safety gates (10 modes).
- `modern-cpp` — Safe C++20/23/26 systems with RAII, `std::expected`, CMake 3.30+ modules, and Sanitizers.
- `embedded-firmware-c` — Deterministic ARM Cortex-M firmware, FreeRTOS, DMA coherency, and MISRA C safety.
- `mobile-flutter-application-engineering` — Flutter 3.27+ / Dart 3, Impeller rendering, Riverpod, Isolates, and Android 15 ADB checks.
- `software-api-documentation-openapi` — Contract-first OpenAPI 3.1/3.2, Arazzo 1.0 workflows, Scalar portals, and RFC 9457 errors.
- `mcp-server-developer` — Building/hardening TypeScript or Python MCP servers (Tools, Resources, OAuth 2.1 PKCE).
- `tool-integration-intelligence` — MCP configuration, API integration architecture, OAuth 2.1 least-privilege, and troubleshooting.

### Frontend, UI, 3D & Media (12)
- `react-nextjs-pro` — React 19 & Next.js 15/16 App Router, `'use cache'`, PPR, Server Actions, and Core Web Vitals.
- `frontend-shadcn-component-library` — Accessible shadcn/ui + Tailwind component composition and design-system primitives.
- `frontend-craft-design-engineering` — High-craft interactive UI engineering, motion choreography, and visual polish.
- `portofolio` — Coke.YS portfolio design system (light-only palette, Pretendard/Instrument Serif/JetBrains Mono, a11y).
- `generative_ui` — Self-contained interactive HTML/SVG/Canvas widgets (`<agent-embed>`) and explorable explanations.
- `3d` — Interactive 3D web scenes, Three.js/WebGL/React Three Fiber, shaders, and spatial rendering.
- `design-audit` — Exhaustive UI audit for WCAG 2.2, responsive resilience, 9-state completeness, and CWV.
- `web-accessibility-wcag` — WCAG 2.2 AA/AAA & EAA remediation, WAI-ARIA APG keyboard patterns, and `axe-core` verification.
- `image-generate` — Zero-install AI image generation, SVG-to-PNG rasterization, WebP, and automated visual validation.
- `video-edit-and-generator` — Multi-agent video production, AI video generation, motion graphics, audio, and QC.
- `vn-design` — Editable VN video projects via VN MCP server (idea/script to project, style packs, remakes).
- `vn-video-editing` — Pro-Max VN Desktop editing, local AI cutouts, beat-synced audio, HDR-to-SDR grading, and frame QA.

### AI, Agents & ML (13)
- `agentic-ai-engineering` — Architecture-first Pro-Max skill for single/multi-agent systems, framework selection (LangGraph, PydanticAI, MAF, CrewAI, OpenAI Agents SDK, ADK, Smolagents, DSPy), MCP/A2A protocols, Agentic RAG, memory, local/edge agents, and 13-mode routing.
- `unified-ai-engineering` — Pro-Max unified framework integrating goal, context, prompt, harness, and loop engineering with an adaptive 8-mode router, trust boundaries, and deterministic validation/evaluation scripts.
- `model-architecture-design` — Neural/foundation model architecture design (Dense, MoE, SSM/Hybrid, Multimodal), FLOPs/KV-cache budgeting, and scaling.
- `ai-agent-architect` — Production autonomous agents with typed tool contracts, LangGraph checkpointers, and trajectory evals.
- `ai-production` — 13-Layer Production AI App audit & hardening (Frontend, API, DB, Auth, RLS, Rate Limiting, Observability).
- `ai-rag-retrieval-engineering` — Hybrid search (BM25 + Dense + RRF), late chunking, reranking, GraphRAG, and Recall/Faithfulness evals.
- `ai-evaluation-safety` — LLM eval pipelines, red-teaming, prompt-injection defense, OWASP LLM Top 10, and EU AI Act gates.
- `ai-inference-infrastructure` — High-throughput GPU serving (vLLM, SGLang, TensorRT-LLM), PagedAttention, FP8/FP4, and SLOs.
- `local-llm-integration` — Local open-weight LLMs via `llama.cpp`, Ollama, and MLX (GGUF K-quants, VRAM budgets).
- `multi-agent-orchestration` — DAG/supervisor/swarm topologies, A2A & MCP protocols, disjoint locks, and budget guards.
- `computer-vision-engineer` — OpenCV, PyTorch Vision, YOLO11/12, SAM 2, ONNX Runtime, and TensorRT 10 pipelines.
- `edge-ai-tinyml` — Microcontroller/NPU deployment with LiteRT Micro, ExecuTorch, INT8/INT4 quantization, and CMSIS-NN.
- `explainable-ai-xai` — SHAP, Integrated Gradients, Sparse Autoencoders, counterfactual recourse, and fairness auditing.

### Data & Databases (4)
- `data-architecture-system-design` — Greenfield data layer design, SQL/NoSQL/Vector selection, schema modeling, and zero-downtime migrations.
- `data-engineering-pipelines` — dbt, Apache Iceberg v3 / Delta Lake, Arrow Flight, DuckDB/Polars, Flink/Kafka, and data contracts.
- `database-postgresql-performance-optimization` — PostgreSQL 16–18 tuning, MVCC/vacuum, B-Tree/GIN/HNSW indexing, `EXPLAIN (ANALYZE, BUFFERS)`.
- `reproducible-data-science` — Converting notebooks to tested Python modules, `uv` lockfiles, Polars/DuckDB, Pandera, and DVC.

### Cloud, DevOps, Git & SRE (8)
- `docker-containerization` — BuildKit, multi-stage distroless/rootless builds, PID-1 hygiene, SBOM/SLSA, and Compose.
- `devops-ci-cd-github` — SHA-pinned GitHub Actions, OIDC keyless auth, SLSA v1.0 provenance, and rollback pipelines.
- `platform-engineering` — Internal Developer Platforms (Backstage/Port), Crossplane APIs, scorecards, and DevEx metrics.
- `site-reliability-sre` — User-journey SLIs/SLOs, error budgets, burn-rate alerting, OpenTelemetry hygiene, and postmortems.
- `finops-cloud-cost-engineering` — FOCUS 1.1/1.2+ billing, GPU/token unit economics, rightsizing, and Infracost CI gates.
- `cloud-security-hardening` — CSPM, CIS AWS/GCP/K8s benchmarks, OIDC workload identity, Vault/OpenBao, and IaC policy gates.
- `git-release-prep` — SemVer 2.0.0, Conventional Commits/Changesets, clean branching, release tagging, and SLSA attestations.
- `permissioned-github` — Policy-governed GitHub operations with explicit permission boundaries and safe repo/PR workflows.

### Security, Privacy & Reverse Engineering (5)
- `appsec-owasp-audit` — Defensive AppSec, OWASP ASVS 5.0, API/LLM Top 10, OAuth2/OIDC, BOLA/BOPLA, and negative security tests.
- `cybersecurity-sast-vulnerability-scan` — SAST with Semgrep, CodeQL, Bandit, `gosec`, SARIF v2.1.0 normalization, and CI gating.
- `privacy-engineering` — Privacy-by-design, PII discovery/redaction, differential privacy, GDPR/CCPA/DPDP compliance, and DPIAs.
- `quantum-computing-readiness` — Post-Quantum Cryptography (FIPS 203/204/205), hybrid TLS, CycloneDX CBOM, and HNDL defense.
- `reverse-engineer-anything` — Reverse engineering native, Electron/JS, managed, firmware, and browser artifacts with REA.

### Testing, Browser & Debugging (4)
- `playwright-cli` — Token-efficient browser exploration via `@playwright/cli` daemon and disk-based YAML snapshots.
- `testing-playwright-browser-automation` — Deterministic Playwright E2E suites, POMs, HAR mocking, sharding, and visual regression.
- `testing-unit-test-generation` — Behavior-driven unit tests (`pytest`+Hypothesis, Vitest+`fast-check`, Go, Java) and mutation testing.
- `root-cause-debugging` — Hypothesis-driven RCA, `git bisect`, `ddmin` delta debugging, minimal diffs, and regression locking.

### Docs, Writing, Automation & Career (7)
- `document-maker` — Multi-format document production (DOCX, PPTX, XLSX, PDF, HTML, SVG, MD) with 200-point QA loop.
- `academic-report-writer` — Formal technical reports, LaTeX/Typst papers, IMRaD methodology, and publication-ready drafting.
- `writing-humanizer-prose-polish` — De-slopping AI prose while preserving technical accuracy, voice, and meaning.
- `workflow-automation-scripting` — Resilient batch pipelines, Excel/CSV/JSONL munging, and idempotent Python/Node CLI utilities.
- `ats-resume-optimizer` — Optimizing SWE resumes for ATS keyword matching, Google XYZ bullets, and readability.
- `github-portfolio-analyst` — GitHub profile/OSS portfolio auditing, README storytelling, and 6-month career roadmaps.
- `tech-interview-coach` — DSA (UMPIRE), AI-augmented/zero-AI coding rounds, Staff+ System Design, and STAR+L behavioral prep.

### Platform Customizations & Meta-Routing (4)
- `automatic-choose-skills` — Layer 0 meta-orchestrator: classifies tasks, enforces context budgets, and binds skills to `/plan` stages.
- `antigravity_guide` — Comprehensive guide for Antigravity (AGY, `agy` CLI, IDE, 2.0, Python SDK, slash commands).
- `agy-customizations` — Creating and debugging Antigravity skills, rules, plugins, hooks, and MCP servers.
- `migrate-workflows` — Lossless migration of legacy `.agents/workflows/*.md` to modern `skills/<name>/SKILL.md`.

## 5. Production War Stories & Failure Modes
1. **Keyword-Hit Over-Selection**: Loading 6 skills because a prompt mentions 6 buzzwords floods context and produces contradictory patterns. Select the 1–3 *highest-leverage* skills for the active phase.
2. **Token-Heavy Inline Browser Loops**: Routing coding-agent UI exploration to inline MCP snapshots instead of `playwright-cli` disk-based YAML snapshots burns 4–10× more tokens and triggers premature compaction.
3. **Rule Drift & Boilerplate Cloning**: Copy-pasting generic checklists across multiple skills causes conflicting maintenance edits. Give every concept a single owning skill and link/hand off cleanly.
4. **Silent Stagnation on Failure**: Retrying the same failing approach inside the same skill instead of re-routing to `root-cause-debugging` or `/boost` wastes turns.

## 6. Deep Reference Guides
- [references/selection-taxonomy.md](./references/selection-taxonomy.md) — 22-domain classification taxonomy.
- [references/orchestration-workflow.md](./references/orchestration-workflow.md) — Multi-skill conflict resolution & handoff rules.
- [references/verification.md](./references/verification.md) — Multi-skill validation checklist.

## 7. Verification Gates & Output Contract
- **Ground Truth Gate**: Every cited skill name exists in the active index.
- **Deterministic Graduation Gate**: Whenever interactive exploration succeeds (e.g., `playwright-cli` flow, validator check, migration script), lock it into a zero-token repeatable check (`.spec.ts`, CI gate, validator).
- Report routing concisely when helpful:
  ```markdown
  ### Automatic Skill Selection
  **Task:** [Identified task & target domain]
  **Selected Skills:** 1. `[skill-name]` — [Bounded responsibility]
  **Execution Order:** [Parallel Discovery] -> [Build] -> [Verify] -> [Deliver]
  ```
