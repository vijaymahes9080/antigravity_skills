---
name: repo-audit
description: Master 360-degree repository audit, architecture reconstruction, dependency vulnerability scanning, license compliance, code hygiene, and prioritized technical debt remediation ledger (P0-P3).
---

# Master Repository Audit & 360-Degree Architecture Reconstruction

## 1. Intended Role & Domain
- **Primary Domain**: Software Engineering Leadership, Architecture & Quality
- **Target Roles**: Software Architect, Principal Engineer, Technical Lead, Security Auditor
- **Architectural Layer**: Layer 1 (Core Engineering Standards & System Discovery)
- **Supported Invocations**: `/repo-audit`, `/task-full-repo-audit`

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: "audit repository", "inspect codebase", "repo health check", "evaluate project architecture", "codebase overview", "full repo audit", "360 code audit".
- **Contextual Inferences**: First turn in a new codebase, onboarding to unfamiliar repositories, quarterly technical debt audits, pre-refactoring risk assessments.
- **Explicit Exclusions**:
  - Simple 1-line localized syntax fix or typo fix.
  - Active destructive refactoring requested without an audit requirement.

## 3. Real-Time Execution & Research Workflow

### Step 1: Pre-flight & Topology Mapping (Non-Destructive)
```powershell
git status -s
git log -n 5 --oneline
Get-ChildItem -Directory -Depth 2 | Where-Object { $_.Name -notin @('node_modules','.git','venv','.venv','target','dist','build') } | Select-Object FullName
```

### Step 2: Manifest & Dependency Extraction
Inspect `package.json`, `pyproject.toml`, `Cargo.toml`, `go.mod`, `pom.xml`, and lockfiles to identify frameworks, runtimes, and backing services.

### Step 3: Architecture & Boundary Tracing
Map separation of concerns across API routes, controllers, business services, data models, and database access layers. Produce a Mermaid topology diagram.

### Step 4: Security, Vulnerability & Supply Chain Scan
```powershell
if (Test-Path package.json) { npm audit --json 2>$null | Out-String -Stream | Select-Object -First 40 }
if (Test-Path pyproject.toml) { pip-audit 2>$null }
if (Test-Path Cargo.toml) { cargo audit 2>$null }
```
- Scan for hardcoded credentials and high-entropy secrets using `rg -n "(api_key|secret|password|token)\s*="`.
- For flagged critical CVEs, use `search_web` to verify current CVE severity, affected version ranges, and patched releases.

### Step 5: Code Quality & Test Coverage Assessment
Check test harness presence, coverage metrics, dead code, unhandled exceptions, and unmaintained legacy shims.

### Step 6: Synthesis & Remediation Ledger Delivery
- **P0 / Blocker**: Immediate security hazard, exposed credentials, active data loss vulnerability.
- **P1 / High**: Severe performance bottleneck, missing auth on sensitive routes, zero test coverage on core logic.
- **P2 / Medium**: Deprecated library versions, unindexed DB queries, inconsistent error handling.
- **P3 / Low**: Cosmetic lint warnings, minor doc gaps, dead helper functions.

## 4. Efficiency, Effectiveness & Creativity
- **Evidence-First Citations**: Every finding must cite exact file paths and line numbers (`rg -n "pattern" path/to/file`).
- **90-Day Roadmap**: Group P0–P3 items into Immediate (Week 1), Short-Term (Month 1), and Structural (Quarter 1) phases.

## 5. Verification Gates & Quality Standards
- [ ] Non-destructive execution ONLY: zero files modified, deleted, or committed during audit.
- [ ] Redaction Rule: zero plaintext API keys, passwords, or secrets printed in logs or reports.
- [ ] Every architecture layer in the Mermaid diagram maps to an actual directory in the repository.

## 6. Anti-Patterns & Edge Cases
- **Modifying Code During Audit**: Never refactor or "fix" files while running an audit pass.
- **Generic Advice**: Avoid vague findings like "improve test coverage"; specify the exact untested module and risk.

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Architecture First, Details Second**: Map module boundaries, dependency direction, runtime entrypoints, and data flows before listing micro-nits.
- **Risk-Ranked Remediation Ledger**: Prioritize `P0` security/correctness/data-loss risks ahead of `P1` reliability, `P2` perf/debt, and `P3` style—every finding carries exact file/line evidence and fix effort.
- **Preserve Working Flow**: Distinguish real defects from intentional trade-offs so audits unblock teams instead of demoralizing them.
