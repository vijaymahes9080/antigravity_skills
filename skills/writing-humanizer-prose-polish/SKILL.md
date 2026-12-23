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

# Humanizer & Stylometric Prose Polish

## 1. Core Mental Model: Stylometric Variance & Meaning Invariance
Removing AI prose artifacts is **not** synonym replacement—swapping *"delve"* for *"explore"* inside uniform 22-word sentences simply installs a different machine signature. Effective humanization treats prose along two orthogonal axes:
- **Meaning Invariance (Hard Constraint)**: Facts, numbers, citations, causal direction, technical terminology, and honest epistemic hedges must remain byte-for-byte faithful to the source.
- **Stylometric Distribution (Generative Target)**: Authentic human prose carries uneven rhythm (*burstiness*), asymmetrical paragraph weight, unvarnished commitment, and occasional self-correction—all governed by the writer's real voice rather than a bland "average-human" template.

## 2. Activation Boundaries & Hard Refusals
- **Activate on**: `/humanizer`, `"de-slop"`, `"rewrite naturally"`, `"match my writing style"`, `"remove AI clichés"`, or editing stiff, listicle-heavy, or chatbot-contaminated technical/editorial drafts.
- **Hard Exclusions**:
  - Requests to *"guarantee 0% on GPTZero/Turnitin/Originality"* or engineer detector evasion (stylometric metrics are noisy triage signals, never adversarial targets).
  - Verbatim legal clauses, code blocks, math equations, or cryptographic/hash strings.

## 3. 3-Pass Editorial Pipeline & Reference Routing
Execute sequentially, loading references only when triggered:
1. **Context & Voice Discovery**: Detect register (academic, technical RFC, personal essay, conversational), language, and voice sources (`VOICE.md`, `STYLE-GUIDE.md`, pasted sample >= 150 words). When a voice source exists, follow [references/voice-matching.md](references/voice-matching.md) (Conflict priority: *authentic author habit > generic tell rule > neutral default*).
2. **Density Triage & Preflight Text Hygiene**:
   - Score tell density (*Low* 0–2/100w -> light touch; *Medium* 3–5/100w -> restrained rewrite; *High* 6+/100w -> structural rebuild).
   - Inspect invisible Unicode residue (`U+200B`, `U+00AD`, stray bidi isolates, `U+00A0`) per [references/text-hygiene.md](references/text-hygiene.md). **Never** run blind NFKC normalization or strip load-bearing `ZWJ`/`ZWNJ` inside Tamil, Hindi, Arabic, or Persian words.
3. **Pass 1 (Voice Cadence)** -> **Pass 2 (Structural De-Slop)**: Walk prose against the 32-pattern taxonomy in [references/tell-patterns.md](references/tell-patterns.md) (including Pattern 15 *diff-anchored narration* and Pattern 31 *chat-UI artifacts* like `oaicite` or `[INSERT COMPANY]`). Fix the underlying thought, not the surface word.
4. **Pass 3 (Restraint Audit — Critical Gate)**: Audit edits against [references/do-not-flag.md](references/do-not-flag.md) and [references/examples.md](references/examples.md). Revert any change that erased a concrete detail, smoothed an intentional contradiction, or imposed a repetitive short-long cadence.
5. **Fact & Diff Check**: Verify doubtful claims/URLs via `search_web`; for git-tracked files, review `git diff --word-diff` before finalizing. Deliver `## Humanized draft`, `## What changed`, `## Deliberately left alone`, and `## Meaning check` (unless *"only revised text"* is requested).

## 4. Production Failure Modes (How Humanizers Ruin Good Writing)
1. **Installing a "Humanizer Signature"**: Rewriting every paragraph into *"Punchy fragment. Longer explanation. Short kicker."* creates a mechanical cadence as artificial as GPT-4's default tricolons. *Guard*: Vary paragraph openings and sentence shapes asymmetrically.
2. **Fabricating Concrete Details to Cure Vagueness**: Replacing *"improved system efficiency"* with *"cut latency by 35% on our Tuesday batch job"* invents a confident lie. *Guard*: If the source lacks specifics, shorten the claim or flag the missing number in `## Meaning check`.
3. **Over-Correcting Authentic Human Formalism or ESL Prose**: Non-native technical writers and academic authors often show low lexical entropy or formal transitions (*"moreover"*, *"however"*). Treating single weak signals as AI tells flattens real human voices.
4. **Destroying Script-Shaping Codepoints**: Blindly stripping `U+200C`/`U+200D` corrupts ligatures in Tamil, Devanagari, Persian, and emoji sequences. Always isolate Latin-prose residue from script-internal joiners.
5. **Container Provenance Delusion**: Text-layer cleanup cannot inspect or strip C2PA manifests, EXIF/XMP metadata, or statistical token-distribution watermarks; state clearly `Text hygiene: no suspicious characters visible` rather than claiming *"watermark-free"*.

## 5. `/grill-me`, `/learn`, `/boost` & Skill Orchestration
- **`/grill-me` (Register & Stance Lock)**: When input lacks a `VOICE.md` and audience intent is ambiguous (e.g., peer-reviewed journal vs engineering blog post vs executive memo), ask one question at a time (target register, stance tolerance, preserved jargon) before rewriting.
- **`/learn` (House Style & Avoid-List Capture)**: When an author rejects specific phrasing patterns or supplies corrections, propose updating `.agents/rules/` or a project `VOICE.md` / `STYLE-GUIDE.md` via `/learn` so future drafts match their idiolect immediately.
- **`/boost` (High-Density Technical & Multi-Model Synthesis)**: Escalate to `/boost` when untangling heavily jargon-clogged multi-author RFCs or diffusion-LLM/mixed-model drafts where preserving exact causal claims across 2,000+ words requires deep semantic verification.
- **`/automatic-choose-skills` Hand-Offs**: Route IMRaD/LaTeX scientific manuscripts to `academic-report-writer`, primary-source fact/DOI verification to `technical-researcher`, resume XYZ bullet calibration to `ats-resume-optimizer`, and UI/UX copy audits to `design-audit`.

## 6. 2026–2040 Editorial Invariants
- Recognize 2026+ multi-model prose traits: autoregressive models cluster on specific lexical/syntactic tics (ChatGPT em-dashes/tricolons, Claude balanced framing, Gemini boldface inline-header lists), while diffusion text models mimic human burstiness—making **substance, specificity, and honest voice** the only durable editorial standard.
- Zero fabricated facts, zero unrequested exclamation marks, zero leftover chat-UI telemetry.
