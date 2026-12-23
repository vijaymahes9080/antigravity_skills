---
name: repo-audit
description: Non-destructive 360-degree repository archaeology, runtime boundary reconstruction, CycloneDX/SPDX SBOM and OSV-Scanner supply-chain audit, secret hygiene scan, and evidence-backed P0-P3 remediation ledger. Use when onboarding, assessing M&A/production readiness, or mapping technical debt.
---

# Repository Audit & 360-Degree Archaeology

A repository audit is **forensic engineering under strict non-interference**: inspect everything, mutate nothing, verify runtime truth over directory illusions, and deliver a risk-ranked ledger that engineers can act on Monday morning instead of a 40-page wall of scanner noise.

---

## 1. Role, Scope & `/automatic-choose-skills` Handoffs
- **Primary Domain**: Non-Destructive Codebase Archaeology, Supply-Chain SBOM/CVE Triage & Risk-Ranked Debt Ledgers
- **Supported Invocations**: `/repo-audit`, `/task-full-repo-audit`
- **Strict Non-Mutation Invariant**: Never edit, reformat, commit, or write temporary artifacts inside the audited repository. Write any scratch SBOM files strictly to system temp/scratch storage.
- **Use This Skill For**:
  - Rapid unfamiliar-codebase onboarding and runtime entrypoint mapping
  - Pre-refactor risk assessment, production-readiness gates, or M&A / EU CRA supply-chain audits
  - Generating evidence-cited **P0–P3** technical debt ledgers with a 90-day sequence
- **Explicit Exclusions & Routing**:
  - Diagnosing and patching an active failing test or crash -> `root-cause-debugging`
  - Designing a multi-service target architecture or ADR -> `architecture-system-design-review`
  - Deep exploit-focused penetration or SAST rule tuning -> `appsec-owasp-audit` / `cybersecurity-sast-vulnerability-scan`
  - Converting an approved P0–P3 ledger into parallel work stages -> `task-decomposition`

---

## 2. Pre-Audit Interrogation (`/grill-me`)
Clarify audit goals **one question at a time** (with a sensible default) before running heavy scans:
1. **Audit Objective**: *"Is this optimized for engineering onboarding, pre-release production readiness, or M&A / compliance (EU CRA / SOC2) due diligence?"*
2. **Primary Runtime Target**: *"Which deployable artifact carries the highest business risk (core API, background worker, CLI, or shared monorepo packages)?"*

---

## 3. 5-Phase Archaeological Workflow

### Phase 1: Topology & Runtime Entrypoint Mapping
```powershell
git status -s; git log -n 8 --oneline
Get-ChildItem -Directory -Depth 2 | Where-Object { $_.Name -notin @('node_modules','.git','venv','.venv','target','dist','build') } | Select-Object FullName
```
Trace actual execution entrypoints (`Dockerfile` `CMD`, `package.json` `scripts`, `pyproject.toml` `[project.scripts]`, `cmd/*/main.go`, CI workflows). Directory trees often contain abandoned v1 folders that never run.

### Phase 2: Lockfile & SBOM / OSV Supply-Chain Audit
Inspect lockfiles (`package-lock.json`, `uv.lock`, `go.sum`, `Cargo.lock`)—70%+ of supply-chain exposure hides 3–4 transitive hops below top-level manifests. Run **OSV-Scanner** and/or generate a **CycloneDX / SPDX SBOM** (see reference); verify critical CVEs and fixed versions via `search_web` before recommending bumps.

### Phase 3: Module Boundary & Coupling Reconstruction
Trace controllers/routes -> domain logic -> persistence/external adapters into a Mermaid topology diagram where **every node maps to a verified repository directory**. Flag circular dependencies, >800-line god modules, and unowned background cron jobs.

### Phase 4: Secret, CI & Test-Harness Hygiene
Probe for committed credentials, unpinned GitHub Actions (`@main` or mutable `@v4` tags instead of commit SHAs), disabled tests (`.skip`, `@pytest.mark.skip`), and silent `catch {}` hotspots.

### Phase 5: Risk-Ranked P0–P3 Ledger & 90-Day Roadmap
Deliver findings ranked `P0` (Blocker) through `P3` (Hygiene), each citing exact `file:line` evidence, blast radius, and `S`/`M`/`L` remediation effort, sequenced into **Week 1 / Month 1 / Quarter 1**.

---

## 4. Severity Triage & Veteran Judgment

| Severity | Criteria | Real Examples |
| :--- | :--- | :--- |
| **P0 (Blocker)** | Active credential exposure, unauthenticated admin/data route, reachable RCE CVE, silent data loss | Hardcoded prod key in git; missing authZ middleware; unguarded destructive migration |
| **P1 (High)** | Severe outage/perf risk, missing timeouts/retries, zero tests on billing/auth core | Unbounded `Promise.all` saturating DB; zero regression suite on checkout |
| **P2 (Medium)** | Unsupported runtime/EOL deps, N+1 queries, tangled god files blocking safe edits | Node 16 / Python 3.8 EOL; 900-line controller mixing HTTP + SQL |
| **P3 (Low)** | Mutable CI action tags, dead helper files, minor docs/lint drift | `uses: actions/checkout@v4` without SHA pin; unused util modules |

**Anti-Panic Rule**: One reachable `P0` auth bypass outweighs 40 unreachable `High` CVEs in an offline dev-only build plugin. Separate **reachable production risk** from raw scanner counts, and acknowledge deliberate pragmatic trade-offs (like a clean modular monolith) instead of lecturing teams to rewrite working code.

---

## 5. Escalation & Institutional Memory (`/boost`, `/learn`)
- **Escalate via `/boost`**: Invoke `/boost` when untangling undocumented polyglot monorepos, cross-repo implicit database contracts, or multi-stage legacy build pipelines.
- **Capture via `/learn`**: Promote unearthed tribal knowledge (e.g., hidden worker entrypoints, undocumented required env vars, fragile shared tables) into onboarding docs and `learning_proposal.md`.

---

## 6. Reference & Verification Gate
- [sbom-osv-and-ledger-template.md](./references/sbom-osv-and-ledger-template.md) — `osv-scanner`, CycloneDX/SPDX SBOM commands, ripgrep secret/skip/CI probes, and the copy-ready P0–P3 Ledger table.

**Verification Gate**:
- `git status` confirms zero files created, modified, or staged inside the audited repo.
- Zero plaintext secrets or tokens printed in reports (redact values; cite `file:line` only).
- 100% of architectural claims and ledger rows cite verified file paths, line numbers, and observed command outputs.
