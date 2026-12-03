---
name: task-full-repo-audit
description: Execute a complete 360-degree repository audit covering architecture, code hygiene, security vulnerabilities, test coverage, outdated dependencies, and technical debt with an actionable remediation ledger. [Consolidated Master Skill: repo-audit]
---

# Master Full Repository 360-Degree Audit

> [!NOTE]
> **Consolidated Master Workflow**: This skill is the full-scope alias for [repo-audit](../repo-audit/SKILL.md). All 360-degree codebase audit workflows, architecture reconstruction, and prioritized remediation ledger generation are executed through the master `repo-audit` engine.

## 1. Intended Role & Domain
- **Primary Domain**: Principal Engineering & Technical Due Diligence
- **Target Roles**: Principal Architect, Engineering Manager, Tech Lead
- **Architectural Layer**: Cross-Cutting (Architecture, Security, Dependencies, Testing, DevEx)
- **Supported Invocations**: `/task-full-repo-audit`, `/repo-audit`

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: "full repo audit", "360 audit", "codebase health check", "technical debt assessment".
- **Contextual Inferences**: Onboarding onto an unfamiliar repository, pre-acquisition due diligence, or quarterly engineering health reviews.
- **Explicit Exclusions**:
  - Do **NOT** use for a single-file security check -> use `/appsec-owasp-audit`.
  - Do **NOT** use for UI-only compliance -> use `/design-audit`.

## 3. Real-Time Execution & Research Workflow

### Step 1 - Topology & Stack Discovery
Map the repository structure, entry points, contributor activity, and build tooling:
```bash
# List top-level structure, recent history, and open PRs/issues
git status; ls -la
git log -n 5 --oneline
gh repo view --json name,defaultBranchRef,issues,pullRequests 2>$null
# Count files by extension to understand language mix
git ls-files | sed 's/.*\.//' | sort | uniq -c | sort -rn | head -n 15
```
- **Live CVE & EOL Check**: Use `search_web` to verify end-of-life (EOL) status for the detected runtime/framework versions and check for recent critical CVEs.

### Step 2 - Dependency, Security & Hygiene Scan
Run ecosystem-appropriate audits without modifying files:
- **Dependencies**: `npm audit`, `pip-audit`, or `cargo audit` for CVEs and outdated packages.
- **Secrets**: `rg -n "(API_KEY|SECRET|PRIVATE KEY|password\s*=)" .`
- **Test & Lint Baseline**: Run existing `npm test` / `pytest` / `tsc --noEmit` to record current pass/fail health.

### Step 3 - Architecture & Debt Synthesis
- Reconstruct the high-level component topology (Mermaid diagram).
- Identify hotspots: god files (>500 lines), circular dependencies, missing error boundaries, and zero-test critical paths.

### Step 4 - Prioritized P0–P3 Remediation Ledger
Deliver a structured report with:
- **P0 (Immediate Blockers)**: Critical CVEs, leaked secrets, broken builds.
- **P1 (High-Impact)**: Missing auth checks, zero-coverage core logic, N+1 queries.
- **P2 (Medium)**: Outdated dependencies, moderate complexity hotspots.
- **P3 (Hygiene)**: Dead code, lint warnings, documentation gaps.

## 4. Efficiency, Effectiveness & Creativity
- **Read-Only First**: Never mutate code during an audit; gather objective metrics first so the user has an accurate baseline.
- **Evidence-Backed Claims**: Every finding must cite a concrete `file:line` or command output.

## 5. Verification Gates & Quality Standards
- **Complete Coverage**: All 5 pillars (Architecture, Security, Dependencies, Code Quality, Tests) are explicitly assessed.
- **Actionable Ledger**: Every P0/P1 item includes a concrete remediation step and estimated effort.

## 6. Anti-Patterns & Edge Cases
- **Anti-Pattern — Generic Boilerplate**: Never output generic advice ("add more tests") without naming the exact untested modules.
- **Edge Case — Monorepos**: Detect workspaces (`pnpm-workspace.yaml`, `nx.json`, `turbo.json`) and audit per-package boundaries.
