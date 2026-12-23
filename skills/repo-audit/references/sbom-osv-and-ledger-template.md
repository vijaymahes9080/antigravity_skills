# SBOM, OSV-Scanner & P0–P3 Remediation Ledger Reference

## 1. Supply-Chain & SBOM Commands (2026 Standard)

```powershell
# 1. Google OSV-Scanner across lockfiles (supports package-lock, uv.lock, poetry.lock, go.sum, Cargo.lock)
osv-scanner -r .

# 2. Generate CycloneDX SBOM and scan it (for CRA / SOC2 / VEX pipelines)
npx @cyclonedx/cdxgen -o sbom.cdx.json .
osv-scanner --sbom=sbom.cdx.json

# 3. Alternative multi-ecosystem SBOM via Syft (containers + repos)
syft dir:. -o spdx-json=sbom.spdx.json

# 4. Safe fallback to native ecosystem auditors if osv-scanner is absent
if (Test-Path package-lock.json) { npm audit --omit=dev --json }
if (Test-Path pyproject.toml) { pip-audit }
if (Test-Path Cargo.toml) { cargo audit }
```

*(Note: Write temporary SBOM outputs to system temp/scratch paths, never pollute the audited repository's working tree.)*

---

## 2. Read-Only Code Hygiene & Secret Probes

```powershell
# Potential hardcoded secrets (redact matches immediately in report)
rg -n -i "(api_key|secret_key|private_key|password|bearer\s+[a-z0-9\-_\.]{16,}|AKIA[0-9A-Z]{16})" --glob "!*.lock"

# Skipped or neutered tests hiding broken behavior
rg -n "(\.skip\(|xit\(|xdescribe\(|@pytest\.mark\.skip|t\.Skip\()"

# Unpinned GitHub Actions (supply-chain hijack risk)
rg -n "uses:\s+[^@]+@(main|master|v\d+)$" .github/workflows/

# Silent catch blocks swallowing errors
rg -n "catch\s*(\([^)]*\))?\s*\{\s*\}"
```

---

## 3. Risk-Ranked Remediation Ledger Template

| ID | Sev | Category | Evidence (`file:line`) | Risk & Blast Radius | Concrete Fix | Effort |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **F-01** | **P0** | AuthZ / Exposure | `src/api/admin.ts:42` | Missing role check allows any authenticated tenant to export all orgs | Add `requireRole('SUPERADMIN')` + integration test | S |
| **F-02** | **P0** | Supply Chain | `package-lock.json:1840` | Reachable RCE CVE in parser package on public upload route | Bump `pkg@>=4.2.1` via lockfile update + re-scan | S |
| **F-03** | **P1** | Reliability | `src/workers/sync.py:118` | Unbounded retry loop with zero backoff saturates DB pool on outage | Add exponential backoff + jitter + dead-letter queue | M |
| **F-04** | **P2** | Coupling / Debt | `src/legacy/order.ts:1-920` | 920-line god module mixes HTTP parsing, pricing, and SQL | Extract pricing domain unit; cover with characterization tests | L |
| **F-05** | **P3** | Hygiene | `.github/workflows/ci.yml:14` | Action pinned to `@v4` tag instead of immutable commit SHA | Pin to full 40-char commit SHA with Dependabot updates | S |

### 90-Day Sequencing Rule
- **Week 1 (Stop the Bleeding)**: All `P0` exposures, leaked credentials (rotate + scrub), and broken CI gates.
- **Month 1 (Stabilize)**: `P1` reliability bottlenecks, missing timeouts, and test coverage around core money/auth paths.
- **Quarter 1 (Structural)**: `P2` module extraction, SBOM automation in CI, and `P3` hygiene cleanup.
