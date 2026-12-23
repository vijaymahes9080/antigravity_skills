---
name: appsec-owasp-audit
description: Master defensive Application Security (AppSec), OWASP ASVS verification, secure code review, secret scanning, injection mitigation, dependency vulnerability remediation, and defense-in-depth API hardening.
---

# Master Application Security (AppSec), OWASP ASVS & Secure Code Review

## 1. Intended Role & Domain
- **Primary Domain**: Cybersecurity, Application Defense & DevSecOps
- **Target Roles**: Application Security Engineer, Security Auditor, DevSecOps Specialist, Staff Security Architect
- **Architectural Layer**: Layer 2 (Specialized Technical Security & Defensive Standards)
- **Supported Invocations**: `/appsec-owasp-audit`, `/secure-coding-review`, `/audit`

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: "appsec audit", "owasp asvs", "dependency vulnerability scan", "sast analysis", "secure api audit", "cve remediation", "security review", "scan for secrets", "prevent SQL injection", "XSS audit", "PR security review".
- **Contextual Inferences**: Pre-production security certification, PR reviews touching auth/data sinks, SOC2/ISO 27001 compliance.
- **Chained Predecessors**: `repo-audit` or code authoring workflows.
- **Explicit Exclusions**:
  - Do NOT use for destructive DoS or attacking external third-party targets without explicit authorization, or purely cosmetic CSS reviews.

## 3. Real-Time Execution & Research Workflow

### Step 1: Secret & Credential Discovery
- Scan codebase and recent commits for hardcoded API keys, JWT secrets, or private keys (redact any discovered secrets in outputs):
  ```bash
  rg "AIzaSy|sk-[a-zA-Z0-9]{20,}|AKIA[0-9A-Z]{16}"
  git log -n 5 --diff-filter=A --stat
  ```

### Step 2: Injection Sinks & Input Validation
- Trace untrusted inputs into SQL/NoSQL queries, OS commands, HTML templates, and URL fetches:
  ```bash
  rg "execute\(f[\"']|rawQuery\("
  rg "\beval\(|child_process\.exec\("
  ```
- Enforce parameterized queries everywhere; never concatenate untrusted strings into SQL or shell commands.

### Step 3: Supply Chain & Live Dependency CVE Scan
- Audit lockfiles (`package-lock.json`, `poetry.lock`, `Cargo.lock`, `pom.xml`) for known CVEs and check GitHub security advisories:
  ```bash
  npm audit --json 2>/dev/null || pip-audit 2>/dev/null || cargo audit 2>/dev/null || true
  gh api repos/{owner}/{repo}/dependabot/alerts --jq '.[].security_advisory.summary' 2>/dev/null || true
  ```
- Use `search_web` to verify newly disclosed CVEs, NVD CVSS scores, and patched minimum versions before recommending upgrades.

### Step 4: Auth, Session & HTTP Header Hardening
- Audit BOLA/IDOR on all mutating endpoints, enforce Argon2id/bcrypt for passwords, `HttpOnly; Secure; SameSite=Strict` on cookies, and `crypto.timingSafeEqual` for token comparisons.
- Enforce strict CSP, HSTS, and `Referrer-Policy` headers (e.g., via `helmet` in Express).

## 4. Efficiency, Effectiveness & Creativity
- **Sink-First Taint Tracing**: Start at dangerous sinks (`execute`, `eval`, `exec`, `dangerouslySetInnerHTML`) and trace backward to user input rather than reading every file linearly.
- **Negative Security Tests**: Write automated tests asserting that SQLi, XSS, and unauthorized IDOR payloads are rejected with `400`/`403`.

## 5. Verification Gates & Quality Standards
- **SAST Gate**:
  ```bash
  semgrep --config=auto --error src/ || bandit -r src/ -ll || npm audit --audit-level=high
  ```
- **Ledger Gate**: Findings mapped to CWE, OWASP Top 10 / ASVS v4.0.3, and CVSS v3.1 severity with concrete remediation patches.

## 6. Anti-Patterns & Edge Cases
- **Logging Secrets**: Printing discovered tokens or private IPs in audit reports—always redact.
- **Blacklist Validation**: Filtering `"SELECT"` or `"<script>"` instead of using parameterized queries and context-aware output encoding.

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Assume Breach, Design Least Privilege**: Enforce authorization/ownership on *every* server endpoint and query (never trust client IDs, hidden buttons, or JWT claims without verification).
- **Input/Output Discipline**: Parameterized queries, context-aware output encoding, strict SSRF/path-traversal allowlists, CSRF/SameSite hygiene, and CSP hardening.
- **Supply-Chain & Secret Hygiene**: Scan dependencies, pin lockfiles, rotate leaked keys immediately, and validate fixes with concrete exploit/regression tests.
