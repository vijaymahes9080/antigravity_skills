---
name: frontend-visual-design-system
description: Guidance for distinctive, intentional visual design when building new UI or reshaping an existing one. Helps with aesthetic direction, typography, and making choices that don't read as templated defaults.
license: Complete terms in LICENSE.txt
---

# Master Frontend Visual Design System

## 1. Intended Role & Domain
- **Primary Domain**: Distinctive Visual Direction, Editorial Craft & Anti-Templated UI Design
- **Target Roles**: Creative Director, Design Engineer, Brand-Focused Frontend Architect
- **Architectural Layer**: Visual Identity, Typography, Layout & UX Copywriting Layer

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: "distinctive visual design", "avoid templated UI", "intentional aesthetic direction", "bespoke landing page or UI".
- **Contextual Inferences**: Greenfield UI or redesigns where generic SaaS card kits, default gradients, or AI-cliché palettes must be avoided.
- **Explicit Exclusions**:
  - Logic-frozen isolated redesigns -> use `/task-ui-redesign-isolated`.
  - Pure WCAG/code compliance audit -> use `/design-audit`.

## 3. Real-Time Execution & Research Workflow

### Step 1 - Ground in Subject Matter & Brief
Identify the concrete product, audience, and primary job. Derive palette, typography, and layout from the subject's real-world materials and vernacular—never from generic SaaS defaults. Use `search_web` to research authentic domain aesthetics or verify font/CSS support, and check `git status --short` before scaffolding.

### Step 2 - Two-Pass Design Plan (Before Writing Code)
Draft a compact token plan:
- **Color**: 4–6 named hex values tailored to the subject.
- **Type**: 1–2 deliberate typefaces with clear scale, weights, and `< 80ch` line length.
- **Layout**: One-sentence concept + ASCII wireframe + explicit alignment strategy.
- **Anti-Cliché Review**: Check the plan against common AI tells (warm cream + terracotta `#D97757`, near-black + acid-green, identical rounded SaaS cards, tracked-out ALL-CAPS eyebrows, `→` on every button). Revise any generic trait before coding.

### Step 3 - Build with Restraint & Intentional Copy
- Spend boldness in **one** memorable place; keep surrounding chrome quiet.
- Use active, plain-language UX copy ("Save changes", not "Submit"; actionable error/empty states).
- Use non-user-triggered motion sparingly—one orchestrated reveal beats scattered fade-up cards.

## 4. Efficiency, Effectiveness & Creativity
- **Single Focal Point**: Let one hero element or interaction carry the visual signature rather than decorating every card.
- **Copy as Design**: Treat button labels, headings, and empty states with the same rigor as spacing and color.

## 5. Verification Gates & Quality Standards
- **Quality Floor**: Responsive down to `375px`, visible `:focus-visible` outlines, `prefers-reduced-motion` respected, and WCAG AA contrast.
- **CSS Specificity Hygiene**: Verify section/component classes do not cancel each other out.

## 6. Anti-Patterns & Edge Cases
- **Anti-Pattern — Numbered Markers (`01 / 02 / 03`) on Non-Sequential Content**: Only number items that are genuinely a sequence or timeline.
- **Anti-Pattern — Single-Word Headline Accents**: Avoid italicizing or recoloring one random word in every headline as a crutch.
- **Edge Case — Missing Client Content**: Write realistic, domain-specific copy instead of Lorem Ipsum.

## Master-Level Verification Gates
- **Intentionality Gate**: Every typographic pairing, spacing step, and surface elevation must serve a clear visual hierarchy.
- **Anti-Slop Gate**: Eliminate generic purple/blue gradients, unstyled default cards, and uniform bento grids without content-driven rhythm.

## Anti-Patterns to Avoid
- **Template Defaults**: Shipping stock component library defaults without adapting typography, spacing, or surface contrast to the brand.
