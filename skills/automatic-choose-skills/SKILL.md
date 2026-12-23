---
name: automatic-choose-skills
description: >-
  Automatic task analysis, multi-skill discovery, intelligent selection, and execution
  orchestration. Use this skill whenever a user provides a complex, ambiguous, or
  multi-domain prompt, coding request, or project goal without specifying which skills
  to use. Automatically classifies task requirements, discovers installed skills,
  coordinates the optimal execution sequence, and validates deliverables.
---

# Master Automatic Skill Selection & Multi-Skill Orchestration Engine

## 1. Intended Role & Domain
- **Primary Domain**: Autonomous Task Routing, `/plan` Orchestration & Multi-Skill Execution
- **Target Roles**: AI Skill Orchestrator, Task Analyst, Multi-Domain Engineering Lead
- **Architectural Layer**: Layer 0 (Meta-Orchestration & Skill Discovery)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: Complex, ambiguous, or multi-domain user prompts without explicit skill names; `/plan` requests spanning architecture, backend, frontend, security, or testing.
- **Explicit Exclusions**:
  - Do NOT invoke when the user has already named a single specific skill and the task is strictly single-domain.
  - Never invent skill names or capabilities not present in the environment's skill index.

## 3. Real-Time Execution, Planning & Research Workflow

### Step 1: Classify, Ground & Discover
- **Classify**: Map the request into primary and secondary domains (e.g., `fastapi-pro` + `appsec-owasp-audit` + `testing-unit-test-generation`).
- **Real-Time Grounding**:
  - Inspect local workspace state (`git status`, `package.json`, `pyproject.toml`, `gh` CLI) before assuming stack details.
  - Use `search_web` for fast-moving APIs, latest library versions, CVEs, or GitHub developer workflows when local context is insufficient.
- **Discover**: Scan workspace (`.agents/skills/` or `.agent/skills/`), global (`~/.gemini/config/skills/`), and built-in skills.

### Step 2: `/plan`, `/goal` & Plan-State-Aware Skill Assignment
- **Auto-Escalate `/plan` & `/goal`**:
  - **Recommend `/plan`**: When a task spans 3+ files, architectural changes, or irreversible refactors, structure an implementation plan before mutating state.
  - **Recommend `/goal`**: When a task is long-running, multi-phase, or requires exhaustive end-to-end verification.
- **Plan-State-Aware Skill Routing**: Select and load skills dynamically based on the **current `/plan` state** (deferring downstream skills until the plan reaches their state):
  - `State 1: Discovery & Research` → `repo-audit`, `technical-researcher`, `maji-engineering-intelligence`
  - `State 2: Planning & Architecture` → `task-decomposition`, `architecture-system-design-review`, `data-architecture-system-design`, `ai-production`
  - `State 3: Execution (Build)` → Domain specialists (`fastapi-pro`, `react-nextjs-pro`, `frontend-craft-design-engineering`, `ai-agent-architect`, etc.)
  - `State 4: Verification & Audit` → `design-audit`, `appsec-owasp-audit`, `testing-unit-test-generation`, `testing-playwright-browser-automation`
  - `State 5: Release & Delivery` → `git-release-prep`, `devops-ci-cd-github`, `software-code-review-quality`
- **Dynamic Phase Transitions & Recovery**: On plan failure or re-plan, automatically re-route to `root-cause-debugging` or `task-decomposition`.
- **Collect & Decompose**: Break any multi-part request into atomic, dependency-ordered sub-tasks (`T1`, `T2`, `T3`...) with explicit inputs, outputs, and verification commands.
- **Hybrid Parallel + Sequential Execution**:
  - **Parallel Fan-Out (`invoke_subagent`)**: Run independent sub-tasks (e.g., research, audits, non-overlapping file edits) concurrently, passing each subagent its assigned skill path.
  - **Sequential Phases**: Enforce strict dependency order for state-mutating edits:
    `Architecture / /plan` → `Backend / Data` → `Frontend / UI` → `Security / Audit` → `Testing / Verification`.
- **Context-Budgeting**: Load at most 2–3 primary `SKILL.md` files in full in the main context; delegate broad exploration to `research` subagents.

### Step 3: Progressive Disclosure & Bounded Delegation
- Read each selected skill's `SKILL.md` (and only the `./references/` needed for the active phase) before executing.
- Assign each subagent or phase bounded, non-overlapping file ownership and a concrete verification command.

### Step 4: Validate & Deliver
- Verify all deliverables build cleanly and pass domain-specific tests.
- Output a concise **Automatic Skill Selection** summary:
  ```markdown
  ### Automatic Skill Selection
  **Task:** [Identified task & target domain]
  **Selected Skills:**
  1. `[skill-name]` — [Bounded responsibility]
  **Execution Order:** [Parallel Research] → [Skill 1] → [Skill 2] → [Verification]
  **Validation:** [x] Acceptance criteria & tests verified.
  ```

## 4. Current Skill Routing Matrix (Active Index)
Use this domain map to select the exact specialist skill(s) without guessing:
- **Architecture, Planning & Meta**: `architecture-system-design-review`, `task-decomposition`, `deepseek-superagent`, `google-elephant-goldfish`, `harness-engineering`, `repo-audit`, `software-code-review-quality`, `run-workflow`, `automation`
- **Backend, APIs & Languages**: `fastapi-pro`, `node-typescript-pro`, `python-pro`, `java-modern`, `modern-cpp`, `software-api-documentation-openapi`, `mcp-server-developer`, `mcp-app-development`
- **Frontend, UI & 3D**: `react-nextjs-pro`, `frontend-shadcn-component-library`, `frontend-craft-design-engineering`, `modern-web-guidance`, `generative_ui`, `3d`, `design-audit`, `web-accessibility-wcag`
- **AI, Agents & Gemini API**: `ai-agent-architect`, `ai-production`, `ai-rag-retrieval-engineering`, `ai-evaluation-safety`, `ai-inference-infrastructure`, `local-llm-integration`, `multi-agent-orchestration`, `computer-vision-engineer`, `edge-ai-tinyml`, `explainable-ai-xai`, `gemini-api-dev`, `gemini-api-cli`, `gemini-live-api-dev`, `gemini-omni-flash-api`, `genie-4-live-world`
- **Data & Databases**: `data-architecture-system-design`, `data-engineering-pipelines`, `database-postgresql-performance-optimization`, `reproducible-data-science`
- **Cloud, DevOps & SRE**: `docker-containerization`, `devops-ci-cd-github`, `platform-engineering`, `site-reliability-sre`, `finops-cloud-cost-engineering`, `cloud-security-hardening`
- **Security & Privacy**: `appsec-owasp-audit`, `cybersecurity-sast-vulnerability-scan`, `privacy-engineering`, `quantum-computing-readiness`, `firebase-security-rules-auditor`
- **Testing, Debugging & Chrome DevTools**: `playwright-cli`, `testing-unit-test-generation`, `testing-playwright-browser-automation`, `root-cause-debugging`, `chrome-devtools`, `a11y-debugging`, `cookie-debugging`, `debug-optimize-lcp`, `memory-leak-debugging`, `inspect-in-devtools`, `troubleshooting`
- **Firebase & Google Platforms**: `firebase-basics`, `firebase-auth-basics`, `firebase-firestore`, `firestore-rules-creation`, `firebase-hosting-basics`, `firebase-app-hosting-basics`, `firebase-data-connect`, `firebase-ai-logic-basics`, `firebase-crashlytics`, `firebase-remote-config-basics`, `extension-to-functions-codebase`, `xcode-project-setup`, `google-maps-platform`
- **Mobile & Android**: `android-cli`, `android-device-hub`, `compose-preview`, `mobile-flutter-application-engineering`
- **Robotics & MuJoCo**: `mujoco-playground`, `mujoco-playground-rl`, `mujoco-audit`, `mujoco-rendering`, `mujoco-showcase-shot`, `mujoco-studio-sidecar`, `mujoco-studio`, `sim2real-gauntlet`, `sim2real-iteration`, `pick-and-place`, `motion-planning`, `visual-servoing`, `rgb-object-localization`, `workspace-calibration`, `so101-bringup`, `i2rt-yam-bringup`, `i2rt-yam-ik`, `fr3-duo-control`, `blender-creation`, `iteration`
- **Documents, Media & Writing**: `document-maker`, `academic-report-writer`, `writing-humanizer-prose-polish`, `image-generate`, `video-edit-and-generator`, `ats-resume-optimizer`, `github-portfolio-analyst`, `tech-interview-coach`
- **Antigravity & Customizations**: `antigravity-guide`, `agy-customizations`, `plugin`, `conversations`, `migrate-agent-settings`, `migrate-workflows`, `ui-plugin-navigation`, `chrome-extensions`

## 5. Efficiency, Effectiveness & Creativity
- **Specialist Over Generalist**: Always prefer deep domain specialists (e.g., `database-postgresql-performance-optimization`) over generic advice.
- **Flagship Meta-Skill Routing**:
  - Route deep technical research, 16-point analysis, research-to-project conversion, or 2-hour daily learning to `maji-engineering-intelligence`.
  - Route MCP configuration, API auth/scopes, CLI discovery, or integration troubleshooting to `tool-integration-intelligence`.
- **GitHub & CLI Leverage**: Prefer `gh`, `git`, `rg`, and native test runners over manual file-by-file inspection.
- **Clarification Threshold**: If a requirement is materially ambiguous and blocks execution, ask strictly one concise question; otherwise proceed autonomously.

## 6. Verification Gates & Quality Standards
- **Ground Truth Gate**: Every selected skill name exists in the active skill index.
- **Plan-State Alignment Gate**: Every active `/plan` phase has an explicitly assigned skill, and inactive-phase skills are not pre-loaded into context.
- **Coverage Gate**: All user requirements are mapped to at least one selected skill with zero orphaned deliverables.
- **Reference Integrity**:
  - [references/selection-taxonomy.md](./references/selection-taxonomy.md) — 22-domain classification taxonomy.
  - [references/orchestration-workflow.md](./references/orchestration-workflow.md) — Multi-skill conflict resolution.
  - [references/verification.md](./references/verification.md) — Multi-skill validation checklist.

## 7. Anti-Patterns & Edge Cases
- **Keyword-Hit Over-Selection**: Loading 6 skills because the prompt mentioned 6 buzzwords, bloating context and causing conflicting instructions.
- **Sequential Bottlenecking**: Running independent read-only audits sequentially when parallel `invoke_subagent` calls would finish 5x faster.
- **Asking the User to Pick**: Asking *"Which skill should I use?"* instead of selecting autonomously.
- **Token-Heavy Browser MCP Defaults**: Routing long coding-agent browser loops to MCP inline snapshots when `playwright-cli` (disk-based YAML snapshots) saves 4–10× context tokens; reserve MCP for short human-supervised visual debugging and `.spec.ts` suites for zero-token CI.

## 8. 30-Year Veteran Mastery & 2026–2040 Evergreen Invariants
- **Context as Scarce RAM**: Treat the context window like L1 cache—load only the active phase's `SKILL.md`, offload large outputs to disk/artifacts, and prefer CLI/skill tools with compact schemas over bloated inline RPCs.
- **Deterministic Graduation**: Every creative exploration (browser flow, prompt experiment, manual check) should graduate into a reusable deterministic gate (`.spec.ts`, validator script, CI check) so future runs cost zero tokens.
- **Zero-Duplication Ownership**: Before adding instructions to any skill, check the routing matrix above; link/hand off instead of copy-pasting rules across skills.
