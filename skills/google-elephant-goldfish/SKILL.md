---
name: google-elephant-goldfish
description: >-
  Context-rich architecture design, independent fresh-eyed review, and specification
  drift detection following the Elephant-Goldfish Model (EGM). Use this skill when
  brainstorming new software features, exploring architectural trade-offs, drafting
  technical specifications section-by-section, conducting independent multi-lens reviews
  via fresh subagents, resolving review findings, and validating code against approved designs.
---

# Master Elephant-Goldfish Model: Architecture Design & Independent Review

> **Attribution & Provenance**: Adapted from [`google/elephant-goldfish-model`](https://github.com/google/elephant-goldfish-model) (Apache-2.0). Independent skill, not an official Google product.

## 1. Intended Role & Domain
- **Primary Domain**: Software Architecture, Technical Specification & Independent Review
- **Target Roles**: Principal Architect, Staff Engineer, Tech Lead
- **Architectural Layer**: Layer 2 (Design & Review Orchestration)

**"Design with an Elephant (persistent context). Review with a Goldfish (fresh, independent eyes)."**

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: "elephant goldfish", "EGM", "draft technical spec", "independent architecture review", "spec drift detection".
- **Contextual Inferences**: Brainstorming new software features, exploring architectural trade-offs, drafting RFCs/specs section-by-section, validating code against approved designs.
- **Explicit Exclusions**:
  - Trivial 1-file bugfixes or cosmetic CSS tweaks.
  - Simulating an independent review in the same context window without dispatching a fresh subagent.

## 3. Real-Time Execution & Research Workflow

### Stage 1: Elephant Design & Drafting
1. Probe the live codebase (`git status -s`, directory structure, existing interfaces) before proposing any architecture.
2. Clarify requirements and produce `concepts_brief.md` (see `references/design-methodology.md`).
3. Draft `design_draft.md` section-by-section (see `references/specification-standards.md`) with explicit user approval gates after each major section.
4. When multiple defensible architectures exist, present up to 3 options with mechanisms, trade-offs, and failure conditions—let the author choose. Use `search_web` to verify external library/API capabilities if needed.

### Stage 2: Independent Goldfish Review
Dispatch fresh subagents (zero conversational memory) across the 5 Goldfish lenses (see `references/review-methodology.md`):
- **Zoom-Out (Skeptical Architect)**: Minimalism, YAGNI, codebase reuse.
- **Comprehension**: Plain-English clarity, zero ungrounded buzzwords.
- **Design Critic**: Scalability, security, 10x failure modes.
- **Codebase Details**: AST, types, and symbol alignment with actual source files.
- **Implementation Readiness**: Unambiguous execution plan, migrations, test assertions.

### Stage 3: Resolution & Drift Detection
1. Ingest Goldfish findings into Elephant context: mark each **ACCEPT**, **CONTEST** (with codebase evidence), or **ALTERNATIVE**.
2. Produce `approved_specification.md`.
3. Post-implementation, run spec-vs-code drift detection (see `references/verification.md`).

## 4. Efficiency, Effectiveness & Creativity
- **Artifact-First Delivery**: Write large specs and review reports to artifact files (`concepts_brief.md`, `design_draft.md`, `approved_specification.md`) and share clickable links with a concise summary.
- **Parallel Goldfish Dispatch**: Launch all 5 Goldfish review lenses concurrently as independent subagents.

## 5. Verification Gates & Quality Standards
- [ ] Plain-English & Anti-Sycophancy ("No Glazing"): zero promotional adjectives (*seamless*, *robust*, *blazingly fast*), zero flattery, zero polite apologies.
- [ ] True independent review via fresh subagents (or explicit disclosure if subagents are unavailable).
- [ ] Every contested finding backed by concrete codebase evidence.

## 6. Anti-Patterns & Edge Cases
- **Self-Review Theater**: Pretending the same conversation has "fresh eyes" defeats EGM.
- **Wall-of-Text Chat Dumps**: Always use artifact files for specifications and multi-lens reports.

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Context-Rich Design, Fresh-Eyed Audit**: Draft specifications deeply (Elephant), then attack them ruthlessly with zero assumed tribal knowledge (Goldfish) to expose hidden ambiguities and bloat.
- **Contradiction Resolution**: Use structural minimalism and YAGNI first—delete unnecessary components before optimizing them.
- **Close the Spec-Drift Loop**: Re-validate final implementation against the approved spec before marking done.
