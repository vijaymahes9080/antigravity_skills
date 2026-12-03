---
name: secure-coding-review
description: Static analysis, OWASP Top 10 mitigation, secret scanning, SQLi/XSS/SSRF prevention, and least-privilege verification. Use when reviewing code for security vulnerabilities, conducting PR audits, or hardening endpoints. [Consolidated Master Skill: appsec-owasp-audit]
---

# Master Secure Coding & Vulnerability Review

> [!NOTE]
> **Consolidated Master Workflow**: This skill is the PR/code-review alias for [appsec-owasp-audit](../appsec-owasp-audit/SKILL.md). All static code analysis, OWASP ASVS verification, secret scanning, injection mitigation, and defense-in-depth API hardening are executed through the unified AppSec engine.

## 1. Intended Role & Domain
- **Primary Domain**: Application Security (AppSec) & Defensive Code Review
- **Target Roles**: Security Engineer, Staff Backend/Fullstack Engineer, PR Reviewer
- **Architectural Layer**: All Layers (API Edge, Auth/Session, Data Access, Dependencies)
- **Supported Invocations**: `/secure-coding-review`, `/appsec-owasp-audit`, `/audit`

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: "security review", "check for vulnerabilities", "OWASP audit", "harden endpoint", "secret scan".
- **Contextual Inferences**: Reviewing PRs touching authentication, authorization, file uploads, raw SQL/ORM queries, or external HTTP calls.
- **Explicit Exclusions**:
  - Do **NOT** use for cloud IAM/VPC/Terraform posture -> use `/cloud-security-hardening`.
  - Do **NOT** use for full-repo architectural/debt audit -> use `/repo-audit`.

## 3. Real-Time Execution & Research Workflow

### Step 1 - Automated Secret, History & Dependency Scan
Run fast local pattern checks for leaked credentials, git history exposure, and vulnerable packages:
```bash
# Scan for common secret patterns (API keys, private keys, tokens)
rg -n "(AKIA[0-9A-Z]{16}|-----BEGIN (RSA|EC|OPENSSH) PRIVATE KEY-----|ghp_[a-zA-Z0-9]{36}|sk-[a-zA-Z0-9]{32,})" .

# Dependency vulnerability audit (run applicable ecosystem)
npm audit --audit-level=high 2>$null; pip-audit 2>$null

# Inspect PR context or recent commits if reviewing a branch
gh pr view --json title,files,additions,deletions 2>$null; git log -n 5 --oneline
```
- **Live CVE & Advisory Lookup**: Use `search_web` to verify latest CVEs, NVD advisories, or framework-specific security patches (e.g., Next.js, Express, FastAPI, Spring) for any flagged dependency.

### Step 2 - Injection & Sink Tracing (SQLi / XSS / SSRF / Command Injection)
Trace untrusted user input (`req.body`, `req.query`, `req.params`, form data) to dangerous sinks:
- **SQLi**: Flag string interpolation in queries (`SELECT ... ${id}`). Require parameterized queries or ORM bindings.
- **XSS**: Flag `dangerouslySetInnerHTML`, `innerHTML`, or unescaped template rendering. Require sanitization (DOMPurify) or framework auto-escaping.
- **SSRF**: Flag `fetch(userUrl)` or `axios.get(userUrl)` without an explicit domain allowlist and private-IP (RFC 1918 / `169.254.169.254`) blocking.
- **Command Injection**: Flag `exec()` / `os.system()` with concatenated strings; require `execFile()` / `subprocess.run([...], shell=False)`.

### Step 3 - Auth, Session & Access Control (BOLA/IDOR)
- Verify every mutating or sensitive route enforces **both** authentication (valid session/JWT) and **object-level authorization** (`resource.ownerId === req.user.id`).
- Confirm password hashing uses `Argon2id` or `bcrypt` (cost >= 10), and token comparisons use `crypto.timingSafeEqual`.

### Step 4 - Defensive Remediation & Report
Deliver findings ordered by severity (**Critical -> High -> Medium -> Low**) with exact `file:line` references and drop-in patched code.

## 4. Efficiency, Effectiveness & Creativity
- **Taint-First Triage**: Start at route entry points and work inward to data sinks rather than reading files linearly.
- **Secure Defaults**: Recommend framework-level protections (Helmet CSP/HSTS, CSRF tokens, rate limiting) to eliminate entire vulnerability classes at once.

## 5. Verification Gates & Quality Standards
- **Zero Critical/High Findings**: All Critical/High issues have verified patches or documented mitigations.
- **Regression Security Tests**: Add unit/integration tests proving unauthorized users receive `401`/`403` and malicious payloads are rejected (`400`).
- **Clean Secret Scan**: Zero hardcoded secrets in tracked files.

## 6. Anti-Patterns & Edge Cases
- **Anti-Pattern — Relying on Client-Side Validation**: Never treat frontend form validation as a security boundary.
- **Anti-Pattern — JWT `alg: none` or Missing `exp`**: Always enforce explicit algorithm allowlists (`algorithms: ['RS256']`) and short expiration times.
- **Edge Case — Prototype Pollution**: In JS/TS, guard `Object.assign` or recursive merge utilities against `__proto__`, `constructor`, and `prototype` keys.
