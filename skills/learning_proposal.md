# Learning Proposal: Cross-Skill Pro-Max Patterns (2026–2040)

> **Scope**: Reusable engineering, workflow, and skill-authoring invariants synthesized across **all 70 skills** in `C:\Users\vijay\.gemini\config\skills\` during the Pro-Max 30-year-veteran upgrade (commits `bc65565`, `bced6b2`, and this full repository upgrade).

## 1. Classification: Rules vs. Skills

| Pattern Learned | Type | Scope | Target Owner |
| :--- | :--- | :--- | :--- |
| **CLI + Disk-Snapshot Over Inline MCP** (4–10× token savings) | Skill + Routing | Universal agent tooling | `playwright-cli`, `tool-integration-intelligence`, `mcp-server-developer`, `automatic-choose-skills` |
| **Explore Once → Graduate to Zero-Token Gate** | Universal Invariant | All testing, QA & CI workflows | `harness-engineering`, `testing-playwright-browser-automation`, `testing-unit-test-generation` |
| **Progressive Disclosure & Context-as-L1-Cache** (`SKILL.md` crisp, deep specs in `references/`) | Skill-Authoring Standard | All 70 skills | `agy-customizations`, `automatic-choose-skills` |
| **Zero-Duplication Single-Owner Skill Design** | Repository Hygiene | All 70 skills | Enforced by automated uniqueness checks + `automatic-choose-skills` handoffs |
| **Protected Local-Work & Evidence-First Delivery** | Behavioral Guardrail | All code/media/infra tasks | `harness-engineering`, `video-edit-and-generator`, `git-release-prep` |
| **One-Question `/grill-me` + Pre-Edit `/learn` Gate** | Meta-Workflow | Ambiguous/multi-domain tasks | `automatic-choose-skills` + per-skill `Workflow Integration` sections |
| **Resilience to Subagent Quota/Restart Interruptions** | Orchestration Practice | `/teamwork` & `/boost` runs | Audit partial working-tree progress before restarting so completed work is preserved, never lost |

## 2. Concrete Reusable Learnings by Domain Cluster

### A. Browser, QA & Verification (`playwright-cli`, `testing-playwright-browser-automation`, `testing-unit-test-generation`, `web-accessibility-wcag`)
- Prefer **`@playwright/cli`** disk-based YAML accessibility snapshots during interactive coding loops; reserve Playwright MCP for short human-supervised debugging and `@playwright/test` `.spec.ts` suites for zero-token CI.
- Treat `playwright-cli snapshot` as the primary source of truth for accessible roles/names before pixel-polishing.
- Enforce deterministic time, seeded PRNGs, property-based tests, and zero `waitForTimeout()` calls.

### B. DevOps, Platform, SRE & Security (`devops-ci-cd-github`, `platform-engineering`, `site-reliability-sre`, `docker-containerization`, `appsec-owasp-audit`, `cloud-security-hardening`, `privacy-engineering`, `quantum-computing-readiness`)
- **Build Once, Sign Once, Promote Immutable Digests**: SHA-pin GitHub Actions, bind untrusted `${{ github.event.* }}` via `env:`, adopt OIDC keyless federation, and promote verified digests with SLSA v1.0 provenance.
- **Thinnest Viable Platform**: Pair every Day-1 golden-path template with a Day-2 automated update mechanism (`workflow_call` + Renovate/scorecards) so repos never rot into snowflakes.
- **SLO Control Loops**: Alert on multi-window multi-burn-rate user impact—never raw CPU thresholds—and guard Prometheus labels against PII and unbounded cardinality.

### C. AI, Agents, Data & Databases (`ai-agent-architect`, `ai-production`, `ai-rag-retrieval-engineering`, `ai-evaluation-safety`, `ai-inference-infrastructure`, `local-llm-integration`, `multi-agent-orchestration`, `data-*`, `database-postgresql-performance-optimization`)
- Benchmark **retrieval (`Recall@k`/`MRR`)** with pre-filter ACLs before tuning generation prompts.
- Keep tool outputs compact and disk-backed, checkpoint durable execution before irreversible actions, and version prompts/evals alongside code.
- Enforce expand-and-contract zero-downtime migrations and `EXPLAIN (ANALYZE, BUFFERS)` verification before adding database indexes.

### D. Languages, Backend, Mobile, Frontend & Media (`python-pro`, `fastapi-pro`, `node-typescript-pro`, `java-modern`, `modern-cpp`, `embedded-firmware-c`, `mobile-flutter-application-engineering`, `react-nextjs-pro`, `3d`, `video-edit-and-generator`, `image-generate`)
- Isolate pure synchronous domain logic from I/O shells; enforce runtime schema validation at every boundary (`Pydantic V2`, `Zod`, OpenAPI 3.1).
- In **3D & Spatial Web** (`3d`): default to `WebGPURenderer` + **TSL** node materials, **React 19 / R3F v9** (`frameloop="demand"`), **Spark.js + `.SPZ`** 3D Gaussian Splatting, **`gltf-transform` (Draco/Meshopt + KTX2)**, dual **`.glb` + `.usdz` WebXR**, and wireframe/clay-to-PBR breakdown modes.
- In **Video Production** (`video-edit-and-generator`): preserve `env_check.py` + `ffmpeg_resolver.py` + 16-point `render_validator.py` gates, `BT.709` SDR/HDR hygiene, `H.264`/`AV1`/`HEVC` codec ladder, beat-synced pacing, and C2PA provenance.

### E. Meta-Orchestration & Career/Docs (`automatic-choose-skills`, `harness-engineering`, `task-decomposition`, `architecture-system-design-review`, `google-elephant-goldfish`, `deepseek-superagent`, `root-cause-debugging`, `document-maker`, `academic-report-writer`, `writing-humanizer-prose-polish`, `ats-resume-optimizer`, `github-portfolio-analyst`, `tech-interview-coach`)
- **Ratchet Failures into Harness Gates**: Every non-obvious production bug or agent mistake should graduate into a fast lint/validator/test rule—never just a chat note.
- **Separate Elephant (Context-Rich Author) from Goldfish (Fresh-Eyed Auditor)** on high-stakes specs and skill libraries.

## 3. Repository-Wide Quality Standard (Future-Proof Through 2040)
Every `SKILL.md` in this repository follows these invariants:
1. Valid YAML frontmatter with `name:` matching its folder name exactly and a crisp, trigger-rich `description:`.
2. Clear **Boundary Scope & Hand-Offs** (zero overlapping ownership or duplicated boilerplate blocks).
3. Grounded **Veteran Mental Model + Real Failure Modes/War Stories + 2026–2040 Invariants**.
4. Actionable **Verification Gates** (commands + pass criteria).
5. Deep reference guides stored under `./references/` with **100% verified relative links**.
6. Explicit **`/grill-me`, `/learn`, `/boost`, and `/automatic-choose-skills`** workflow hooks where relevant.

## 4. Verification Snapshot
- Automated audit across all **70 skill directories**: `0` frontmatter errors, `0` broken relative links (across `SKILL.md` AND `references/*.md`), `0` verbatim 3-line boilerplate blocks repeated across skills.
- `3d/scripts/validate_skill.py`: **PASSED** (13 references + 4 examples verified).
- `video-edit-and-generator/scripts/*.py`: `py_compile` **PASSED**.
