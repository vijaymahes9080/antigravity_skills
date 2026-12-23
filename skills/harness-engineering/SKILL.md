---
name: harness-engineering
description: >-
  Systematic engineering harness for AI coding agents to inspect, plan, design,
  build, test, evaluate, secure, and continuously improve software development
  environments and agent workflows.
---

# Harness Engineering

## 1. Operating Workflow

Execute every engineering task in strict sequence:

`INSPECT → PLAN → DESIGN → IMPLEMENT → TEST → VERIFY → DOCUMENT`

### Core Rules
- Never assume existing functionality without inspecting the source.
- Preserve working features; avoid unnecessary rewrites.
- Ask before making destructive or high-impact changes.
- Never modify `.env`, secrets, or credentials without explicit permission.
- Verify every important implementation with actual command/test output.
- Report incomplete work honestly; never claim success without evidence.

---

## 2. Core Capabilities

### 2.1 Repository Intelligence
- Analyze complete project structure, entry points, and module boundaries.
- Identify architecture, dependencies, and technology stack.
- Understand existing implementations before modifying code.
- Detect technical debt, coupling, and architectural weaknesses.

### 2.2 Development Harness
- Establish consistent, reproducible development environments.
- Configure build, test, lint, and formatting workflows.
- Maintain environment parity across local, CI, and production.

### 2.3 AI Agent Harness
- Define clear agent responsibilities, scope, and boundaries.
- Apply context-management strategies (read targeted ranges, avoid bloat).
- Enforce tool-use permissions and prevent uncontrolled file modifications.

### 2.4 Automated Testing
- Cover unit, integration, end-to-end, regression, API, and security testing.
- Run targeted tests during iteration and full relevant suites before completion.

### 2.5 Evaluation & Verification
- Define measurable success criteria before implementation.
- Verify generated code by executing builds, linters, and tests—never trust assumptions.
- Track test coverage, performance, and reliability.

### 2.6 Continuous Improvement
- Identify recurring failures and perform root-cause analysis.
- Refine agent instructions, harnesses, and workflows to reduce wasted tool calls.
- Keep engineering documentation and runbooks current.

### 2.7 Security & Reliability
- Protect secrets and credentials; validate dependencies for vulnerabilities.
- Apply least-privilege access and prevent unauthorized destructive operations.

---

## 3. Adaptive Engineering Standards

Adapt to the actual repository—never force unused technologies into a project. Supported stacks include:
- **Backend & APIs**: Python/FastAPI, Node.js/TypeScript, Java/Android, REST, GraphQL
- **Frontend & Mobile**: React, Next.js, Flutter/Dart
- **Data & Storage**: PostgreSQL, Supabase
- **Infrastructure & AI**: Docker, CI/CD, Cloud/Distributed Systems, AI Agents, RAG, MCP, LLM applications

For stack-specific harness tooling and checklists, see [Harness Checklist](./references/harness-checklist.md).

---

## 4. Output Requirements

For each engineering task, structure your final report with:
1. **Repository Analysis** — stack, architecture, key files.
2. **Identified Problems** — bugs, debt, or missing harness controls.
3. **Proposed Engineering Approach** — rationale and trade-offs.
4. **Implementation Plan** — ordered steps.
5. **Files Modified & Why** — exact paths and purpose.
6. **Test Execution Results** — commands run and observed output.
7. **Verification Evidence** — build/lint/runtime proof.
8. **Remaining Risks** — edge cases, caveats, or deferred items.
9. **Final Engineering Report** — concise summary.

Always separate: **Verified Facts**, **Assumptions**, **Recommendations**, and **Unverified Claims**.

---

## 5. Quality Gate

Before declaring any task complete, verify:
- [ ] Implementation matches requirements.
- [ ] Existing functionality is preserved.
- [ ] Build succeeds.
- [ ] Relevant tests pass.
- [ ] Security checks are considered.
- [ ] No unauthorized sensitive-file modifications.
- [ ] Documentation is updated.
- [ ] Results are supported by actual evidence.

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Fast Feedback Pyramid**: Wire every repo with escalating gates: `<5s` lint/typecheck → `<30s` unit tests → `playwright-cli` disk-snapshot browser verification → deterministic E2E/CI suites.
- **Self-Healing Environments**: Pin runtimes, automate one-command onboarding, and encode hard-won lessons directly into repo validators/linters rather than tribal wiki docs.
- **Signal Density**: Failure output must point directly to the root line, command, and fix—strip noisy stack frames and green-wall verbosity so agents and humans iterate at 10× speed.
