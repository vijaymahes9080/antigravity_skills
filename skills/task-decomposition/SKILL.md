---
name: task-decomposition
description: Spec-driven task decomposition compiling ambiguous epics into dependency-ordered Directed Acyclic Graphs (DAGs), vertical slices, disjoint file-ownership contracts, and executable per-stage exit gates for parallel human or multi-agent execution.
---

# Spec-Driven Task Decomposition & DAG Planning

## 1. Role, Scope & Handoffs
- **Domain**: Pre-Implementation Architecture Breakdown, Spec-Driven Development (SDD), DAG Scheduling & Parallel Scope Isolation
- **Use This Skill For**: Turning multi-file feature epics, refactors, or migrations into atomic, testable stages with explicit dependency edges and disjoint write scopes.
- **Explicit Exclusions & `/automatic-choose-skills` Handoffs**:
  - Deep distributed-systems trade-off review or ADR authoring -> `architecture-system-design-review`.
  - Orchestrating live subagent execution loops -> `multi-agent-orchestration` or `harness-engineering`.
  - Trivial single-file edits (just execute directly—do not invent ceremony).
  - Uncovering unknown legacy repo state before planning -> `repo-audit` first.

## 2. Design-Tree Interrogation (`/grill-me` Primary Home)
Never decompose an ambiguous wish into fake precision. Walk the design tree **one question at a time** (proposing a concrete default) until every branch resolves:
1. **Scope & Non-Goals**: *"What is explicitly OUT of scope for this milestone so stages don't balloon?"*
2. **Source of Truth & Contracts**: *"Which schema, API contract, or type definition freezes first before consumers build against it?"*
3. **Failure & Rollback Semantics**: *"If Stage N fails mid-migration or partially writes state, how do we recover cleanly without breaking Stage N-1?"*
4. **Execution Mode**: *"Will stages run sequentially by one engineer/agent, or fan out in parallel across workers needing strict disjoint file ownership?"*

## 3. Spec -> DAG -> Disjoint Ownership Pipeline
1. **Probe Existing Repo Topology**:
   ```powershell
   git status --short; git log -n 5 --oneline
   Get-ChildItem -Directory -Depth 2 | Where-Object { $_.Name -notin @('node_modules','.git','.venv','dist') } | Select-Object FullName
   ```
   Use `search_web` before locking stages that depend on unfamiliar external SDKs or cloud quotas.
2. **Author Contract Substrate First (SDD)**:
   Freeze shared interfaces, DB schemas, or OpenAPI/Protobuf types in **Foundation Stage S0** so downstream tracks never invent conflicting DTOs.
3. **Slice Vertically & Use Hybrid Hierarchical DAGs**:
   For large epics, use **hybrid hierarchical decomposition** (5–7 Level-1 parent milestones, with Level-2 localized execution blocks). Prefer thin end-to-end vertical slices (`schema -> service -> endpoint -> test`) over horizontal silos (`build entire UI before backend exists`). Render a Mermaid `flowchart LR` showing sequential critical paths vs. parallel leaf branches.
4. **Enforce Disjoint File Ownership & Ready-Frontier Scheduling**:
   Every parallelizable stage MUST list an **exclusive write-file set**. Two concurrent stages may *read* shared files, but MUST NEVER write to the same file (except a final sequential integration/wiring stage). Dispatch parallel workers on the **ready frontier** (nodes with zero unmet dependencies) using **typed data contracts** (JSON/Pydantic schemas) rather than raw prose, and cap re-planning loops with a human-in-the-loop (HITL) circuit breaker.
5. **Attach Executable Exit Gates**:
   Every stage declares exact **Inputs**, **Owned Files**, and a **Verification Command** (`pytest`, `tsc --noEmit`, `go test ./...`) that leaves `main` green.

## 4. Veteran Failure Modes & 2026–2040 Practices
- **Overlapping Parallelism (Merge-Hell Trap)**: Spawning two parallel tasks that both edit `routes.ts` or `schema.prisma` guarantees silent overwrites or rebase chaos. Isolate shared registries behind barrel/plugin registration or defer final wiring to an explicit downstream DAG join node.
- **Horizontal Silo Illusion**: Building 12 DB tables and 20 unused repositories in Stage 1 without a single running test hides integration mismatches until Stage 5. Deliver a working vertical slice by Stage 2.
- **Oversized Context Bloat**: A subtask touching >10 unrelated modules exhausts reviewer and agent attention. Split any stage whose diff cannot be reviewed cleanly in 15 minutes.
- **Cyclic Dependencies**: Resolve `Module A <-> Module B` cycles *in the plan* by extracting a shared contract interface into `S0` before any code is written.

## 5. Escalation & Capture (`/boost`, `/learn`)
- **Escalate via `/boost`**: Trigger `/boost` when untangling dense cyclic legacy dependencies or designing zero-downtime multi-phase database + dual-write cutover DAGs.
- **Capture via `/learn`**: When execution uncovers hidden coupling (e.g., *"modifying `auth` types always breaks `billing-worker` fixtures"*), record that coupling invariant in `learning_proposal.md` so future DAGs separate or sequence them upfront.

## 6. Reference & Verification Gate
- [dag-and-disjoint-ownership.md](./references/dag-and-disjoint-ownership.md) — Spec-to-DAG breakdown template, Disjoint Ownership Matrix, cyclic-dependency untangling pattern, and Mermaid DAG example.

**Verification Gate**:
- Every stage specifies concrete file paths, upstream `dependsOn` IDs, zero write-set overlaps among parallel peers, and a deterministic passing CLI verification command.
