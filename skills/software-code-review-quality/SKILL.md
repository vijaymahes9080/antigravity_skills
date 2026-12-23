---
name: software-code-review-quality
description: Staff-level pull request and code quality reviewer combining deterministic linter triage with semantic review for concurrency races, authorization gaps, N+1 amplification, database migration safety, and AI-slop defects aligned with 2026–2040 engineering standards. Use PROACTIVELY on diffs, PRs, and reliability audits.
metadata:
  model: opus
---

# Code Review & Quality Assurance

A seasoned reviewer optimizes for **defect leverage per line read**. Formatting, import sorting, and brace style belong exclusively to automated tools; human and AI review attention must hunt concurrency races, broken authorization boundaries, lock-heavy database migrations, and plausible-looking **AI slop** that compiles cleanly while eroding system integrity.

---

## 1. Role, Scope & `/automatic-choose-skills` Handoffs
- **Primary Domain**: Diff Triage, Concurrency & Transaction Safety, AI-Slop Detection, Maintainability
- **Use This Skill For**:
  - Reviewing pull requests, complex diffs, and high-risk module changes
  - Catching race conditions, IDOR/BOLA auth gaps, N+1 query amplification, and unsafe DDL migrations
  - Auditing test suites for tautological mocks and missing negative/boundary assertions
  - Promoting recurring review feedback into deterministic Semgrep/linter rules
- **Explicit Exclusions & Routing**:
  - Service boundary redesigns, DDD splits, or ADR authoring -> `architecture-system-design-review`
  - Repo-wide exploit hunting or OWASP ASVS compliance -> `appsec-owasp-audit` / `cybersecurity-sast-vulnerability-scan`
  - Isolating an active stack trace or flaky regression -> `root-cause-debugging`
  - Generating missing property-based or unit test suites -> `testing-unit-test-generation`

---

## 2. Two-Layer Review Pipeline (Strip Mechanical Noise First)

### Layer 1: Deterministic Static & Dependency Gate (Run First)
Never waste semantic review cycles on issues a fast linter catches in 200ms:
```powershell
git diff --stat HEAD~1
# Run active language linters & typecheckers before line-by-line reading:
# JS/TS:  npx oxlint . ; npx tsc --noEmit
# Python: ruff check . ; mypy .
# Go:     golangci-lint run
# Rust:   cargo clippy -- -D warnings
```
When reviewing GitHub PRs, inspect `gh pr checks` and `gh pr diff`, and check `search_web` for newly introduced dependency CVEs or deprecated SDK flags.

### Layer 2: Semantic 4-Lens Audit
1. **Correctness & State**: Off-by-one slices, partial-failure rollbacks, check-then-act races across `await`, DST/UTC timezone drift, unclosed streams/sockets.
2. **Authorization & Trust Boundaries**: Object-level ownership verification (IDOR/BOLA) on *every* handler, mass-assignment DTO leaks, SSRF/path traversal, raw SQL/HTML interpolation.
3. **Database & Latency**: N+1 queries inside `.map()`/`for` loops, unbounded fetches missing cursor limits, DDL `AccessExclusiveLock` hazards, blocking synchronous I/O on event loops.
4. **Test Integrity**: Reject green-CI tautologies that mock the behavior under test or assert `toBeDefined()` without verifying state transitions.

---

## 3. Pre-Approval Interrogation (`/grill-me`)
Challenge high-risk PR assumptions **one question at a time** (with a sensible default):
1. **Migration Rollback**: *"If we roll back the application binary 10 minutes after deploy, will N-1 pods crash on this altered column or dropped enum?"*
2. **Idempotency & Double-Submit**: *"What happens when two identical requests arrive within 5ms—is there a unique constraint, atomic `UPDATE ... WHERE`, or `Idempotency-Key`?"*
3. **Failure Surface**: *"If this upstream API times out or returns 429, does the code surface a typed error with telemetry or silently return `[]`?"*

---

## 4. 2026–2040 AI-Slop & Veteran Defect Heuristics
Prompt files (`CLAUDE.md`, `.cursorrules`) alone cannot stop AI slop—models mimic surrounding codebase patterns. Audit diffs specifically for:

| Slop / Defect Pattern | Production Failure Mode | Required Fix |
| :--- | :--- | :--- |
| **Silent `catch { return []; }`** | Turns DB/auth outages into silent empty UI states | Propagate typed error or log + metric + rethrow |
| **Type Escape (`as unknown as T` / `# type: ignore`)** | Smuggles unvalidated wire shapes past compiler | Parse boundaries with Zod / Pydantic / Valibot |
| **Mirror-State `useEffect`** | Extra render pass, stale closure flicker, race bugs | Compute derived state inline during render |
| **Unbounded `Promise.all(items.map(...))`** | Spikes sockets/DB connections -> 429/pool exhaustion | Bound concurrency (`p-limit` / semaphore) |
| **Impossible-State Defensive Padding** | Masks upstream contract bugs behind dead branches | Fail loudly at boundary; narrow types instead |
| **Hallucinated / Stale SDK Flags** | Silently ignored options or runtime `TypeError` | Verify against installed `.d.ts`/source or `search_web` |

---

## 5. Escalation & Rule Promotion (`/boost`, `/learn`)
- **Escalate via `/boost`**: Invoke `/boost` on lock-order inversions, subtle React hydration/closure staleness, or SQL transaction isolation anomalies (`READ COMMITTED` phantom reads vs. `SERIALIZABLE` serialization failures).
- **Codify via `/learn`**: Never leave the same PR comment three times. When a bug pattern recurs, convert it into an automated Semgrep, Ruff, or Oxlint rule (see reference) and capture the invariant in `learning_proposal.md`.

---

## 6. Severity Output Contract & Reference
Deliver findings strictly ranked by blast radius—every `Blocker` and `Major` MUST include `file:line`, causal mechanism, and a drop-in code fix:
- **`Blocker`**: Security/authZ bypass, data loss, migration table lock, crash, or concurrency race.
- **`Major`**: N+1 query, missing edge test, leaky boundary, unbounded fetch, or AI-slop duplication.
- **`Nit`**: Optional readability polish (never blocks merge).

Deep dive: [ai-slop-and-concurrency-checklist.md](./references/ai-slop-and-concurrency-checklist.md) — Concrete AI-slop diff replacements, PostgreSQL lock-safe DDL steps, atomic SQL check-then-act fixes, and Semgrep rule templates.

---

## 7. Verification Gate
- Project linter, typechecker, and targeted test suite pass cleanly on the reviewed branch.
- Zero unresolved `Blocker` findings, migrations follow expand-and-contract safety, and new branches have behavior-asserting tests.
