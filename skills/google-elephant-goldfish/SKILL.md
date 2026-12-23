---
name: google-elephant-goldfish
description: >-
  Context-rich architecture design, independent fresh-eyed review, and specification
  drift detection following the Elephant-Goldfish Model (EGM). Use this skill when
  brainstorming new software features, exploring architectural trade-offs, drafting
  technical specifications section-by-section, conducting independent multi-lens reviews
  via fresh subagents, resolving review findings, and validating code against approved designs.
---

# Elephant-Goldfish Model (EGM): Partitioned Design & Adversarial Spec Review

> **Attribution & Provenance**: Adapted from [`google/elephant-goldfish-model`](https://github.com/google/elephant-goldfish-model) (Apache-2.0). Independent skill, not an official Google product.

## 1. Core Mental Model: Epistemic Context Partitioning
Authors fail to spot flaws in their own specifications because they carry **implicit tribal memory**—every hand-wavy sentence in `design_draft.md` makes sense in light of the 40-minute brainstorming chat that preceded it. The Elephant-Goldfish Model solves this structurally via **context isolation**:
- **The Elephant (High-Context Synthesizer)**: Remembers every trade-off, codebase probe, user constraint, and rejected option; drafts `concepts_brief.md` and `design_draft.md` section-by-section with explicit human checkpoints.
- **The Goldfish (Zero-Memory Adversarial Reviewer)**: Dispatched as **fresh subagents** (`invoke_subagent`) receiving *only* the draft artifact and referenced repo files—zero upstream conversation history. If a Goldfish cannot understand a contract from the written spec and source AST alone, **the spec is defective**.

## 2. Activation Boundaries
- **Use for**: New feature RFCs, architectural trade-off exploration, section-by-section technical specs, multi-lens independent reviews, and post-implementation spec-vs-code drift audits.
- **Exclude**: Single-file bugfixes, cosmetic UI tweaks, or "self-reviewing" inside the same context window while claiming Goldfish independence.

## 3. Three-Stage Execution & Reference Map
1. **Stage 1 — Elephant Grounding & Section-by-Section Drafting**:
   - Probe live repository symbols (`git status -s`, actual interfaces/schemas) before proposing components.
   - Run open-ended grounding + YAGNI contrarian check to produce `concepts_brief.md` ([references/design-methodology.md](references/design-methodology.md)).
   - Draft `design_draft.md` adhering to the 8-part canonical spec schema and zero-slop language invariants ([references/specification-standards.md](references/specification-standards.md)), pausing for author sign-off after each major section. When trade-offs fork, present <= 3 concrete options (mechanism, trade-offs, failure conditions) and let the author decide.
2. **Stage 2 — Concurrent 5-Lens Goldfish Dispatch**:
   - Launch fresh `invoke_subagent` reviewers concurrently per [references/review-methodology.md](references/review-methodology.md): **Zoom-Out** (YAGNI/simplicity), **Comprehension** (hand-waving/jargon), **Design Critic** (partitions/idempotence/auth/10x scale), **Codebase Details** (AST/symbol/schema verification), and **Implementation Readiness** (executable tasks/tests/indexes).
3. **Stage 3 — Findings Resolution & Drift Audit**:
   - Adjudicate every Goldfish finding in the Elephant context as **ACCEPT**, **CONTEST** (backed by codebase/constraint citation), or **ALTERNATIVE** to finalize `approved_specification.md`.
   - Post-implementation, audit `approved_specification.md` against actual AST symbols and routes to produce `{YYYY-MM-DD}_DRIFT_REPORT.md` ([references/verification.md](references/verification.md)).

## 4. Production Failure Modes (Why Specs Rot in Real Teams)
1. **Self-Review Theater**: Asking the same LLM session to "pretend you are a critical reviewer" fails because attention remains anchored to earlier justification tokens. *Invariant*: Always dispatch fresh subagents—or explicitly disclose if subagent isolation is unavailable in the current environment.
2. **Context-Window Rot & "Lost-in-the-Middle" Drift**: Dumping a 1,200-line monolithic spec in one shot causes later sections (failure modes, migrations, acceptance criteria) to contradict Section 3 contracts. *Invariant*: Draft incrementally with section gates and verify cross-section contract parity.
3. **Hallucinated Codebase Symbols**: Specs referencing `UserAuthManager.verifyToken()` when the repo actually uses `sessionMiddleware` cause catastrophic implementation stalls. *Invariant*: The Codebase Details Goldfish must verify every named file, type, and symbol against live disk files.
4. **Resumé-Driven Architecture (Premature Microservices/Queues)**: Proposing Kafka, Redis clusters, or sharding for 50 RPS workloads. *Invariant*: Zoom-Out Goldfish ruthlessly deletes unmeasured abstractions before `design_draft.md` freezes.
5. **Promotional Adjective Smuggling**: Words like *"seamless"*, *"robust"*, *"blazingly fast"*, or *"effortless"* hide undefined retry policies, missing SLOs, and unspecified error codes. *Invariant*: Reject every banned qualifier and replace it with explicit numbers (timeouts, p99 ms, error taxonomy).
6. **Silent Spec-to-Code Divergence**: Engineers ship hotfixes during implementation that bypass idempotency keys or alter column names while `approved_specification.md` lies untouched. *Invariant*: Close every delivery with the Stage 3 Drift Audit classifying **BLOCKER**, **STRUCTURAL**, and **DOCUMENTATION** drift.

## 5. `/grill-me`, `/learn`, `/boost` & Skill Orchestration
- **`/grill-me` (Elephant Intake & Option Forks)**: Use `/grill-me` during Stage 1 when non-functional constraints (p99 SLO, data retention, backward-compatibility window, multi-tenancy) are ambiguous—lock one trade-off priority at a time before drafting Section 3.
- **`/learn` (Post-Drift Spec Invariants)**: Whenever Stage 3 Drift Audit uncovers a recurring mismatch (e.g., forgetting idempotency keys on webhook endpoints or omitting rollback migrations), promote that check into `.agents/rules/` or team spec templates via `/learn`.
- **`/boost` (Deep Architectural Contention)**: Escalate to `/boost` when Goldfish findings expose a fundamental conflict (e.g., strong consistency vs offline-first edge sync, or zero-downtime column migration across dual-writing services).
- **`/automatic-choose-skills` Hand-Offs**: Route deep system-design/DDD reviews to `architecture-system-design-review`, database schema/index validation to `data-architecture-system-design` or `database-postgresql-performance-optimization`, execution governance of the approved spec to `deepseek-superagent`, and epic breakdown to `task-decomposition`.

## 6. 2026–2040 Quality Gates
- Write large briefs, drafts, findings ledgers, and drift reports as standalone Markdown artifacts—never dump 1,000-line specs inline in chat.
- Every accepted/contested Goldfish finding carries an explicit trace in `approved_specification.md`, and Section 8 acceptance criteria map 1:1 to automated tests.
