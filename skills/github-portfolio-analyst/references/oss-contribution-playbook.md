# Open-Source Leverage, NDA Extraction & 6-Month Roadmap

## 1. High-Signal OSS Contribution Strategy

Unfocused typo PRs in mega-repos carry near-zero hiring signal. Target **mid-sized, actively maintained tools** (1k–25k stars) aligned with the candidate's target stack:

```bash
# Find active, well-triaged issues with clear reproduction scope
gh issue list --repo <org/repo> --state open --label "bug" --limit 20
gh pr list --repo <org/repo> --state merged --limit 10 --json title,author,mergedAt
```

High-leverage PR categories (ranked highest to lowest signal):
1. **Reproducible Bug Fix + Regression Test**: Isolates race condition, edge-case parser crash, or memory leak with a minimal test.
2. **Performance / DX Improvement with Before/After Trace**: Cuts build/query latency with flamegraph or benchmark proof.
3. **Typed SDK / Missing Validation / Test Harness**: Improves reliability without breaking public APIs.

## 2. Converting Private / NDA Work Into Public Proof

When 90% of a candidate's experience is locked inside private corporate repos:
- **Sanitized Utility Extraction**: Rebuild a clean-room, MIT-licensed library solving a generic sub-problem encountered at work (e.g., structured retry middleware, Postgres advisory-lock queue, Playwright visual diff reporter) with zero proprietary code or employer IP.
- **Technical Case Studies**: Publish a pinned `architecture-notes` repo containing anonymized incident postmortems, capacity-math worksheets, and trade-off ADRs.

## 3. The 6-Month Portfolio Transformation Cadence

| Phase | Goal | Concrete Deliverable |
|---|---|---|
| **Weeks 1–2 (Triage)** | Remove noise & secure leaks | Archive/unpin tutorial clones, run `gitleaks`, fix broken demo URLs, rewrite profile bio + 4–6 pinned slots |
| **Months 1–2 (Flagship 1)** | Depth in core backend/systems/AI | Ship 1 real system with CI, benchmarks, Mermaid architecture, and failure-injection tests |
| **Months 3–4 (Flagship 2 + OSS)** | Range + external code review | Ship 1 complementary tool (CLI, compiler/profiler, or full-stack app) + 2–3 substantive merged OSS PRs |
| **Months 5–6 (Polish & Narrative)** | Interview storytelling sync | Align repo ADRs and metrics with `ats-resume-optimizer` bullets and `tech-interview-coach` deep-dive stories |
