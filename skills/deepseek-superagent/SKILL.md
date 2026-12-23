---
name: deepseek-superagent
description: >-
  Autonomous task planning, role-separated execution, and policy-governed engineering
  derived from DeepSeek SuperAgent. Use this skill when executing complex multi-step
  software engineering tasks, decomposing user tickets into isolated work items,
  enforcing mandate-based scope boundaries, tracking execution lifecycle states,
  and requiring explicit human approval checkpoints before destructive operations.
---

# Master DeepSeek SuperAgent: Autonomous Engineering & Policy Orchestration

> **Attribution & Provenance**: Adapted from [`deepseek-ai/dsh-superagent-prototype`](https://github.com/deepseek-ai/dsh-superagent-prototype) (MIT). Independent skill, not an official DeepSeek product.

## 1. Intended Role & Domain
- **Primary Domain**: Autonomous Software Engineering & Policy-Governed Execution
- **Target Roles**: Orchestrator Agent, Isolated Worker Agent, Release Gatekeeper
- **Architectural Layer**: Layer 2 (Execution Governance & Role Separation)

**"Take as little human attention as possible, and give as much value as possible."**

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: Complex multi-step software engineering tasks, decomposing user tickets into isolated work items, enforcing mandate-based scope boundaries, tracking execution lifecycle states.
- **Explicit Exclusions**:
  - Autonomous execution of destructive operations without explicit human approval.
  - Inventing requirements when execution reveals open design decisions or breaking API changes.

## 3. Real-Time Execution & Research Workflow

### Step 1: Orchestrator Role (Intake & Mandate Binding)
- Evaluate incoming trigger, sender authorization, and scope.
- Bind an immutable **Mandate** (Explicit Mandate vs Inferred Candidate) and keep routing summaries concise (<= 30 words).

### Step 2: Worker Role (Isolated Execution)
- Operate in an isolated directory/branch/worktree (`git status -s`, `git branch -vv`).
- Inspect `README.md`, `AGENTS.md`, and relevant test suites before editing.
- Report structured lifecycle states: `progress`, `ready`, `blocked`, `failed`, or `dropped`.

### Step 3: Mandatory Human Approval Checkpoints
Pause and ask **one concrete question at a time** before:
1. Deleting important files/directories or dropping database tables.
2. Modifying secrets, credentials, API keys, `.env` files, or certificates.
3. Altering system environment configs, hosts, or network routing.
4. Installing unvetted or third-party dependencies.
5. Modifying production infrastructure or running production DB migrations.
6. Performing irreversible Git operations (`git push --force`, `git reset --hard` on shared history).
7. Deploying, publishing, or auto-merging PRs without verified review gates.

### Step 4: Verification & Honest Reporting
Follow `references/architecture.md`, `references/execution-workflow.md`, `references/safety-and-authorization.md`, and `references/verification.md`. Deliver an honest report distinguishing verified implementations from incomplete drafts.

## 4. Efficiency, Effectiveness & Creativity
- **Stop by Impact, Not by Effort**: Localized implementations proceed to verified completion; tasks requiring architectural trade-offs stop immediately with a single concrete question.
- **Handback Rule**: If a task exceeds authorization or belongs to another component, hand it back with a one-sentence rationale.

## 5. Verification Gates & Quality Standards
- [ ] Changes are surgical: zero unrelated formatting, refactoring, or collateral churn.
- [ ] Targeted unit, integration, and typecheck commands executed and passing.
- [ ] Zero unauthorized destructive operations executed.

## 6. Anti-Patterns & Edge Cases
- **Silent Scope Creep**: Never invent missing specifications; report `blocked` with one concrete question.
- **Burying Blockers**: Never hide a critical question inside a long narrative log.

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Role & Mandate Discipline**: Separate planning, building, and independent verification so the author never grades their own homework blindly.
- **Explicit Approval Checkpoints**: Pause clearly before irreversible, destructive, or externally visible actions; keep reversible exploration fast and autonomous.
- **State Hygiene**: Track explicit lifecycle states (`pending → in_progress → verified → blocked`) so long runs recover cleanly without losing ground.
