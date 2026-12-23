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
| **`/plan` / `/goal`** | 3+ files, cross-layer refactors, or long-running multi-stage initiatives | Separate spec approval from mutation; lock verifiable exit gates per stage |
| **`/teamwork`** | Repo-scale parallel refactors across dozens of independent modules/skills | Hand off verbatim prompt + disjoint ownership; verify quota/status and audit outputs independently |

## 4. Active 70-Skill Routing Matrix
- **Architecture, Planning & Meta**: `architecture-system-design-review`, `task-decomposition`, `deepseek-superagent`, `google-elephant-goldfish`, `harness-engineering`, `repo-audit`, `software-code-review-quality`, `maji-engineering-intelligence`, `technical-researcher`
- **Backend, APIs & Systems Languages**: `fastapi-pro`, `node-typescript-pro`, `python-pro`, `java-modern`, `modern-cpp`, `embedded-firmware-c`, `mobile-flutter-application-engineering`, `software-api-documentation-openapi`, `mcp-server-developer`, `tool-integration-intelligence`
- **Frontend, UI, 3D & Media**: `react-nextjs-pro`, `frontend-shadcn-component-library`, `frontend-craft-design-engineering`, `portofolio`, `generative_ui`, `3d`, `design-audit`, `web-accessibility-wcag`, `image-generate`, `video-edit-and-generator`
- **AI, Agents & ML**: `ai-agent-architect`, `ai-production`, `ai-rag-retrieval-engineering`, `ai-evaluation-safety`, `ai-inference-infrastructure`, `local-llm-integration`, `multi-agent-orchestration`, `computer-vision-engineer`, `edge-ai-tinyml`, `explainable-ai-xai`
- **Data & Databases**: `data-architecture-system-design`, `data-engineering-pipelines`, `database-postgresql-performance-optimization`, `reproducible-data-science`
- **Cloud, DevOps, Git & SRE**: `docker-containerization`, `devops-ci-cd-github`, `platform-engineering`, `site-reliability-sre`, `finops-cloud-cost-engineering`, `cloud-security-hardening`, `git-release-prep`, `permissioned-github`
- **Security, Privacy & RE**: `appsec-owasp-audit`, `cybersecurity-sast-vulnerability-scan`, `privacy-engineering`, `quantum-computing-readiness`, `reverse-engineer-anything`
- **Testing, Browser & Debugging**: `playwright-cli`, `testing-playwright-browser-automation`, `testing-unit-test-generation`, `root-cause-debugging`
- **Docs, Writing, Automation & Career**: `document-maker`, `academic-report-writer`, `writing-humanizer-prose-polish`, `workflow-automation-scripting`, `ats-resume-optimizer`, `github-portfolio-analyst`, `tech-interview-coach`
- **Platform Customizations**: `antigravity_guide`, `agy-customizations`, `migrate-workflows`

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
