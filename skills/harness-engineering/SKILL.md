---
name: harness-engineering
description: >-
  Systematic engineering harness for AI coding agents and engineering teams:
  fast escalating feedback pyramids, deterministic verification loops,
  reproducible dev environments, context-budgeted tool contracts, safety
  guardrails, and continuous failure-to-linter ratchet automation.
---

# Agent & Engineering Harness Architecture

Most AI-assisted codebases don't decay because models lack intelligence—they decay because the **feedback loop is slow, noisy, and toothless**. Without a tight harness, every agent repeats the same debugging archaeology, burns 80% of its context window reading verbose logs, and silently breaks contracts that nobody wired into an executable gate.

## 1. Boundary Scope & Activation
- **Activate For**: Bootstrapping or upgrading repo verification harnesses, agent operating environments, feedback-loop latency reduction, pre-commit/CI parity, tool-permission boundaries, and failure-to-guardrail ratchets.
- **Skip / Hand Off**: Hand off pure code review to `software-code-review-quality`, single-bug triage to `root-cause-debugging`, GitHub Actions YAML to `devops-ci-cd-github`, and interactive browser verification to `playwright-cli`.

## 2. Veteran Mental Model: The Ratchet Pyramid
Every time a human or agent fixes a non-obvious bug, **ratchet the lesson into the harness** so that exact bug becomes impossible to reintroduce:
- **Layer 0 (`<2s` Static Truth)**: Strict types, formatter, linter, secret scanner, architectural import-boundary checks.
- **Layer 1 (`<15s` Behavioral Core)**: Fast deterministic unit/property tests with frozen clocks & seeded PRNGs.
- **Layer 2 (`<45s` Live Surface)**: `playwright-cli` disk-snapshot UI verification or targeted API contract smoke tests.
- **Layer 3 (CI Gate)**: Full E2E, security/SCA, reproducible builds, and provenance checks.

## 3. Production War Stories & Failure Modes
1. **The Green-Wall Illusion**: A suite that prints 9,000 lines of passing chatter hides the single actionable failure line, forcing agents to grep blindly or blow context budgets.
2. **Wiki-Only Tribal Rules**: Documenting "never import `infra` from `domain`" in Confluence guarantees violations within a week; enforce it in 15 lines of lint/architecture config and it holds for 15 years.
3. **Environment Drift Between Local, Agent, and CI**: Unpinned Node/Python/OS tooling produces phantom "works on my machine" churn; lock exact runtime versions (`uv.lock`, `.nvmrc`, devcontainers) once.
4. **Unbounded Blast Radius**: Letting autonomous loops touch `.env`, production DBs, or unrelated modules turns tiny refactors into multi-file disasters.

## 4. 2026–2040 Harness Invariants
- **High-Signal Failure Output**: Every check reports `what failed → exact file:line → copy-paste fix command` in minimal tokens.
- **Context as L1 Cache**: Prefer disk-backed tool outputs (`playwright-cli` YAML snapshots, saved logs/traces) over inline megabyte dumps.
- **Self-Contained Reproducibility**: One command bootstraps env, runs checks, and validates artifacts—zero implicit shell state.
- **Stack Checklists**: Consult [references/harness-checklist.md](references/harness-checklist.md) for language- and stack-specific tooling defaults.

## 5. Verification Gates & Execution Loop
`INSPECT → PLAN → DESIGN → IMPLEMENT → TEST → VERIFY → RATCHET`
- Always separate **Verified Facts** (observed command output), **Assumptions**, **Recommendations**, and **Unverified Claims**.
- **Pass Criteria**: Build passes, targeted + suite checks exit `0`, zero unauthorized sensitive-file edits, and every recurring defect leaves behind an automated detector.

## 6. Antigravity Workflow Integration
- **Pre-Build `/grill-me`**: Clarify acceptable feedback-loop latency budgets, CI/local parity constraints, and destructive-action approval boundaries.
- **Post-Failure `/learn`**: Convert every solved harness surprise into a repo validator rule or `learning_proposal.md` entry rather than leaving it in chat history.
- **Deep `/boost`**: Escalate when untangling flaky multi-service test harnesses, nondeterministic CI race conditions, or cross-repo tooling architecture.
- **Cross-Domain `/automatic-choose-skills`**: Chain `repo-audit` for initial discovery, `playwright-cli` for live UI checks, and `testing-unit-test-generation` for core contract locks.
