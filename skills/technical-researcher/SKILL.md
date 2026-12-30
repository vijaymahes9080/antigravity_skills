---
name: technical-researcher
description: Conduct rigorous technical research, literature reviews, primary source verification, academic citation (APA/BibTeX), benchmark evaluation, and technology radar assessments.
---

# Technical Research, Primary Source Verification & Technology Radar

## 1. Core Mental Model: Adversarial Source Triangulation & Expiration-Dated Evidence
Every engineering claim decays with time and degrades across secondary retellings. Treat technical research like **forensic evidence gathering**:
- **Primary Source Priority**: Never accept a summary blog post as evidence when the underlying RFC, release tag, benchmark harness, CVE advisory, or peer-reviewed PDF is inspectable.
- **Expiration-Dated Recommendations**: A benchmark or architectural trade-off without an **evaluation date**, **exact software version**, **hardware envelope**, and **invalidation trigger** (*"Revisit if X drops below Y"*) is opinion, not research.

## 2. Activation Boundaries & Exclusions
- **Activate for**: Literature reviews, SOTA comparisons, primary source/DOI/RFC audits, reproducible benchmark synthesis, license/lock-in due diligence, and Adopt/Trial/Assess/Hold Technology Radars.
- **Exclude**: Routine feature coding without research trade-offs, promotional marketing copy, or fabricating benchmark numbers when primary measurements do not exist.

## 3. Five-Phase Research Execution Pipeline
1. **Falsifiable Research Framing**: Convert vague prompts (*"Is X better than Y?"*) into bounded hypotheses specifying workload profile, latency/cost constraints, licensing limits, and citation format (APA 7th, IEEE, BibTeX). Probe local repo manifests first:
   ```powershell
   Get-Content package.json, pyproject.toml, Cargo.toml, go.mod -ErrorAction SilentlyContinue | Select-Object -First 40
   ```
2. **Parallel Primary-Source Discovery**: Run targeted `search_web` queries across peer-reviewed indices (arXiv, ACM, IEEE, OpenAlex), standards bodies (IETF, W3C, NIST), official changelogs, and issue trackers. For formal literature reviews, apply **PRISMA-compliant** screening protocols to avoid selection bias. For OSS dependencies, inspect live maintenance velocity (`gh repo view <owner/repo>` or release cadence).
3. **API-Backed Citation & Health Verification**: Verify DOIs, retraction status, OpenAlex/arXiv IDs, and NVD/GHSA advisories using [references/primary-source-verification.md](references/primary-source-verification.md).
4. **Benchmark & License Normalization**: Reject saturated single-number leaderboards and apples-to-oranges vendor charts. Map a **capability shape** across 3–4 production axes (correctness, p95/p99 tail latency, security/guardrails, unit cost) and evaluate copyleft/BSL license traps per [references/benchmark-and-radar-rubric.md](references/benchmark-and-radar-rubric.md).
5. **Decision Synthesis & Invalidation Triggers**: Deliver a comparative matrix, explicit Technology Radar ring (**Adopt / Trial / Assess / Hold**) using **conservative action scoring** (where the lower of *Market Readiness* vs. *Impact* governs ring placement) and **thematic clustering**, exact citations with access dates, and concrete conditions that would flip the recommendation.

## 4. Production Failure Modes (How Technical Research Goes Wrong)
1. **Secondary-Source Echo Chambers**: Five "2026 comparison" blogs all copy the same flawed 2022 microbenchmark without re-running it on modern runtimes. *Countermeasure*: Trace every number to its original GitHub benchmark repo or paper table; discard unattributed claims.
2. **Vendor Microbenchmark Survivorship Bias**: Synthetic "hello-world" throughput numbers measured with TLS off, zero persistence, warm caches, and hand-picked payload sizes. *Countermeasure*: Require p95/p99 tail latency, memory/RSS footprint, cold-start cost, and realistic failure-injection behavior.
3. **License & Ecosystem Trap Blindness**: Recommending an AGPL-3.0, SSPL, or Business Source License (BSL) engine to a proprietary SaaS product without flagging commercial licensing exposure, or adopting a single-maintainer repo with 18 months of stale PRs.
4. **Hallucinated Persistent Identifiers**: Inventing plausible-looking DOIs, RFC numbers, or arXiv IDs (`2403.xxxxx`) from parametric memory. *Countermeasure*: Every DOI/arXiv/RFC/CVE cited must resolve cleanly in live verification.
5. **Missing Invalidation Triggers**: Presenting a static winner without stating *"Choose A while volume < 10 TB; switch to B once cross-region write latency or compaction cost dominates."*

## 5. `/grill-me`, `/learn`, `/boost` & Skill Orchestration
- **`/grill-me` (Decision-Criteria Lock)**: Before launching a multi-source evaluation, ask one constraint question at a time: (1) *Decision horizon & risk appetite* (production greenfield vs brownfield migration vs exploratory R&D)? (2) *Hard constraints* (OSI-permissive license only, air-gapped deployment, max monthly spend)? (3) *Primary bottleneck* (p99 latency, developer velocity, compliance, or unit cost)?
- **`/learn` (Evidence & Radar Ledger)**: Persist verified architectural trade-offs, deprecated-API discoveries, and vendor gotchas via `/learn` into workspace docs or ADRs so teams do not re-litigate settled evaluations every quarter.
- **`/boost` (Contradictory-Evidence Reconciliation)**: Escalate to `/boost` when credible primary sources contradict each other (e.g., two peer-reviewed benchmarks disagreeing by 3x due to hidden allocator, kernel, or batching configs) and you need systematic hypothesis isolation.
- **`/automatic-choose-skills` Hand-Offs**: Route formal IMRaD/LaTeX paper drafting to `academic-report-writer`, 20-point OSS portfolio project planning to `maji-engineering-intelligence`, architectural RFC + Goldfish review to `google-elephant-goldfish`, and dataset/experiment reproducibility audits to `reproducible-data-science`.

## 6. 2026–2040 Verification Invariants
- State the **exact research date** and **software/spec version** beside every empirical claim.
- Distinguish **Measured Primary Evidence** from **Vendor Claim** and **Unverified Hypothesis**—never blend them in the same comparative table cell.

## 7. Open-Source Deep Research & Literature Review Patterns
When automating or scaling research workflows, leverage proven OSS architectures:
- **Iterative Search-Scrape-Synthesize**: `dzhng/deep-research` (minimalist recursive query expansion) and `langchain-ai/open_deep_research` (multi-provider + MCP tool orchestration).
- **Hybrid RAG Literature Synthesis**: `LitLLM/LitLLM` (hybrid keyword + embedding retrieval with plan-based generation for Related Work sections).
- **Systematic Scoping & Agent Skills**: `K-Dense-AI/scientific-agent-skills` and `brycewang-stanford/lit-review-agent-tools` for structured database querying (arXiv, PubMed, Semantic Scholar) and living literature reviews.
