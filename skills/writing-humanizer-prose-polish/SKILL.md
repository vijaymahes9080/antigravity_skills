---
name: writing-humanizer-prose-polish
description: >-
  Humanize and de-slop AI-sounding prose while preserving meaning, factual accuracy,
  technical terms, and the writer's authentic voice. Remove AI fingerprints (inflated
  significance, stock buzzwords, uniform rhythm, sycophancy, formulaic conclusions)
  and perform conservative text-hygiene checks. Use when asked to humanize, de-slop,
  rewrite naturally, match a voice or sample, or improve writing quality.
metadata:
  version: 2.0.0
  source_repos:
    - https://github.com/RealOrangeKun/humanizer
    - https://github.com/hannsxpeter/humanizer
  license: MIT
---

# Master Humanizer & Prose Polish

## 1. Intended Role & Domain
- **Primary Domain**: Editorial Writing, Technical Prose & Voice Preservation
- **Target Roles**: Technical Writer, Editor, Researcher, Content Strategist
- **Architectural Layer**: Layer 2 (Specialized Communication Skills)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: `/humanizer`, `"humanize this"`, `"de-slop"`, `"remove AI buzzwords"`, `"rewrite naturally"`, `"match my writing style"`.
- **Contextual Inferences**: Drafts exhibiting uniform sentence length, stock AI transitions (*"delve"*, *"tapestry"*, *"in conclusion"*), or promotional fluff.
- **Explicit Exclusions**:
  - Requests to "guarantee 0% AI detector score" or defeat specific detectors (never claim or optimize for detector bypass).
  - Legal/code/math blocks that must remain verbatim.

## 3. Real-Time Execution & Research Workflow
1. **Purpose, Audience & Style Context**: Identify register (formal, academic, conversational, technical), language, and any `VOICE.md` / `STYLE-GUIDE.md` / user sample.
2. **Density Pre-Check (Calibrate Pass)**:
   - *Low (0–2 tells/100 words)*: Light edit (fix dead-giveaways only).
   - *Medium (3–5 tells/100 words)*: Standard rewrite with restraint.
   - *High (6+ tells/100 words)*: Full structural rewrite.
3. **Preflight Text Hygiene**: Check for invisible Unicode (zero-width spaces, stray bidi overrides) while strictly preserving load-bearing Indic/Tamil ZWJ/ZWNJ joiners.
4. **3-Pass Humanization**:
   - **Pass 1 (Voice)**: Match supplied sample/author cadence *before* pruning patterns.
   - **Pass 2 (De-Slop)**: Walk prose against `references/tell-patterns.md` (34-pattern catalog). Fix underlying thought rather than mechanical synonym swapping.
   - **Pass 3 (Restraint Audit)**: Check `references/do-not-flag.md`; revert edits that flattened authentic human quirks.
5. **Meaning & Output Contract**: Deliver `## Humanized draft`, `## What changed`, `## Deliberately left alone`, and `## Meaning check` (unless user requests *"only the revised text"*).

## 4. Efficiency, Effectiveness & Creativity
- **Variance Over Substitution**: Alternate short punchy sentences with longer subordinated thoughts, occasional natural fragments, and asymmetrical paragraph development.
- **On-Demand References**: Load `references/tell-patterns.md`, `references/do-not-flag.md`, `references/voice-matching.md`, `references/text-hygiene.md`, or `references/examples.md` only when needed.
- **Live Fact & Citation Check**: When polishing technical or research prose with claims/URLs/dates, verify questionable citations via `search_web` before rewriting so factual accuracy is never compromised.
- **Diff-Driven Review**: For git-tracked docs (`README.md`, blog posts), run `git diff --word-diff` after polishing to verify meaning preservation and zero unintended technical drift.

## 5. Verification Gates & Quality Standards
- **Zero Fabrication Check**: Every fact, number, citation, date, and equation matches the source verbatim.
- **Code & Script Preservation**: All code blocks, formulas, and Indic/non-Latin joiners remain intact.
- **No Over-Editing**: If input is already natural and direct, make minimal/no changes and state why.

## 6. Anti-Patterns & Edge Cases
- **Mechanical Synonym Churn**: Swapping *"delve"* -> *"explore"* while keeping uniform 22-word sentences still reads synthetic.
- **Forced Informality**: Never inject slang or casual contractions into formal, legal, or academic prose.
- **Fabricating Concrete Details**: Never invent statistics or anecdotes to make vague text sound specific.

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Clarity Is Respect**: Cut throat-clearing, inflated buzzwords, and rhythmic AI clichés—replace vague abstractions with concrete verbs, numbers, and real examples.
- **Preserve Authentic Voice**: Keep the author's intent, technical accuracy, and natural cadence intact; never homogenize distinct personality into bland corporate beige.
- **Read-Aloud Test**: Vary sentence length naturally and trim every sentence that doesn't move meaning forward.
