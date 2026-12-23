---
name: task-decomposition
description: Breaking down complex user epics and software objectives into atomic, testable, and dependency-ordered implementation stages. Use when starting large engineering tasks or structuring complex multi-file changes.
---

# Master Systematic Task Decomposition & Architecture Planning

## 1. Intended Role & Domain
- **Primary Domain**: Software Architecture & Engineering Execution Planning
- **Target Roles**: Software Architect, Technical Lead, Staff Engineer
- **Architectural Layer**: Pre-Implementation Planning & Dependency Ordering Layer

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: "decompose task", "plan implementation", "break down project", "architecture planning", "create execution stages".
- **Contextual Inferences**: Multi-file or cross-subsystem engineering requests where jumping straight into code risks architectural drift.
- **Explicit Exclusions**:
  - Trivial single-file/single-line edits.
  - Tasks already decomposed into an approved step-by-step plan.

## 3. Real-Time Execution & Research Workflow

### Step 1 - Repository & Boundary Inspection
Map existing modules, recent commits, and linked issues before proposing new ones:
```bash
git status --short; git log -n 5 --oneline
gh issue view <number> 2>$null
# Inspect top-level source directories
Get-ChildItem -Directory src/ 2>$null | Select-Object Name
```
Use `search_web` if the epic requires evaluating unfamiliar APIs, SDKs, or architectural patterns before locking in the stage plan.

### Step 2 - Layering & Atomic Chunking
Separate concerns cleanly: **Data Models -> Business Logic -> Service/API -> UI -> Tests**.
Break each layer into atomic, reviewable stages where every stage:
- Has explicit **Inputs**, **Outputs/Files**, and **Verification Command**.
- Leaves the codebase in a compilable, passing state.

### Step 3 - Dependency Graph & Critical Path
Render a Mermaid `flowchart LR` showing stage dependencies and parallelizable tracks, plus a risk mitigation note for any circular dependencies (resolved by extracting a shared interface/contract).

## 4. Efficiency, Effectiveness & Creativity
- **Vertical Slices Over Big-Bang**: Prefer thin end-to-end vertical slices (schema + endpoint + test) over building an entire unused backend before touching the consumer.
- **Parallelizable Leaves**: Explicitly mark independent stages that can be executed concurrently.

## 5. Verification Gates & Quality Standards
- **Per-Stage Gate**: Every stage defines a concrete command (`npm test`, `pytest`, `tsc --noEmit`, `docker build`) that proves completion.
- **Complete Deliverable**: Plan includes (1) Architecture overview + Mermaid diagram, (2) Sequential/parallel stage list, (3) Verification plan, (4) Risk mitigation.

## 6. Anti-Patterns & Edge Cases
- **Anti-Pattern — Vague Milestones**: Never write "Stage 2: Implement backend" without naming the exact modules, endpoints, and tests.
- **Edge Case — Circular Dependencies**: Extract shared types/interfaces into a lower foundation module before implementing consumers.

## Master-Level Verification Gates
- **Atomicity & Dependency Gate**: Each decomposed task must have a clear input, output, verification command, and explicit upstream dependencies.
- **Scope-Isolation Gate**: Tasks should minimize overlapping file edits so they can be executed and tested independently.

## Anti-Patterns to Avoid
- **Vague Subtasks**: Creating steps like "implement backend" without specifying files, interfaces, or acceptance criteria.

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Vertical, Verifiable Slices**: Break epics into atomic units that each produce a testable outcome and concrete verification command—avoid giant horizontal "refactor everything" steps.
- **Dependency Truth**: Map critical paths explicitly so independent work fans out in parallel while state-mutating steps remain cleanly ordered.
- **Exit Criteria Upfront**: Define "done" *before* writing code to prevent scope creep and endless polishing loops.
