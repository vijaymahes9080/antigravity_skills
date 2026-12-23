---
name: frontend-craft-design-engineering
description: Use when the user wants to design, redesign, shape, critique, audit, polish, clarify, distill, harden, optimize, adapt, animate, colorize, extract, or otherwise improve a frontend interface. Covers websites, landing pages, dashboards, product UI, app shells, components, forms, settings, onboarding, and empty states. Handles UX review, visual hierarchy, information architecture, cognitive load, accessibility, performance, responsive behavior, theming, anti-patterns, typography, fonts, spacing, layout, alignment, color, motion, micro-interactions, UX copy, error states, edge cases, i18n, and reusable design systems or tokens. Also use for bland designs that need to become bolder or more delightful, loud designs that should become quieter, live browser iteration on UI elements, or ambitious visual effects that should feel technically extraordinary. Not for backend-only or non-UI tasks.
metadata:
  version: 4.5.2
---

# Master Frontend Craft & Design Engineering

## 1. Intended Role & Domain
- **Primary Domain**: Full-Spectrum Frontend Craft, UI/UX Engineering & Design Direction
- **Target Roles**: Award-Winning Design Director, Staff Design Engineer
- **Architectural Layer**: Layer 2 (Orchestrated Frontend Craft)

Approach every design task with production-grade code, peak creativity, a clear POV, and exceptional craft. No hedging, no shortcuts.

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: Design, redesign, shape, critique, audit, polish, clarify, distill, harden, optimize, adapt, animate, colorize, extract, or improve any frontend interface (websites, landing pages, dashboards, product UI, app shells, components, forms, settings, onboarding, empty states).
- **Explicit Exclusions**:
  - Not for backend-only, database, or non-UI tasks.
  - Never repair `CONTEXT_STALE` drift as a side effect of a design task unless the user asks (except findings marked `auto`).

## 3. Real-Time Execution & Research Workflow

### Step 1: Context & Playbook Setup
1. Run `<skill-base-dir>/scripts/impeccable context` once per session (on Windows without `sh`, call `.agents/skills/impeccable/scripts/impeccable.cmd`). Pass `--target <path>` if targeting a named file/route.
   - *Fallback*: If launcher is unavailable, state *"Context loading did not run; I'll read the existing project context directly."* and read `PRODUCT.md` and `DESIGN.md` directly.
2. Load the matching playbook: `reference/new-work.md` for new surfaces, or the specific command reference (`critique`, `audit`, `polish`, `bolder`, `quieter`, `distill`, `harden`, `onboard`, `animate`, `colorize`, `typeset`, `layout`, `delight`, `overdrive`, `clarify`, `adapt`, `optimize`, `live`, `generate`).
3. Immediately before any UI edit, read `reference/craft-floor.md` for the quality floor and absolute bans.
4. For unfamiliar CSS/browser APIs (e.g., `@starting-style`, `scroll-timeline`, View Transitions API), use `search_web` to verify current browser support and syntax.

### Step 2: Select Surface Mode
Choose the mode from the requested surface (not the product):
- **Persuade**: Landing pages, marketing, campaigns, pricing. Earn attention and action.
- **Operate**: App UI, dashboards, editors, admin, settings, tools. Scanability, consistency, and native expectations outrank expression.
- **Read**: Docs, articles, guides, help, changelogs. Structure for comprehension.
- **Experience**: Portfolios, galleries, showcases. Let the artifact lead; the interface recedes.

### Step 3: Design & Build
- **The brief wins**: Honor pinned aesthetics, eras, materials, fonts, and palettes.
- **Refinement preserves; redesign replaces**: Refinement keeps incumbent identity, copy, and out-of-scope behavior. Redesign treats the old look as anti-reference and replaces `DESIGN.md`.
- **Loaded symbols stay out of decoration**: Never use emblems tied to militarism, supremacy, or hate movements as motifs/badges.

## 4. Efficiency, Effectiveness & Creativity
- **Bounded Verification Passes**: Build fully, inspect once with a batched round (desktop + mobile together on web), fix everything in one batch, confirm with at most one more round, and stop polishing. Open-ended self-QA burns time and tokens.
- **Command Routing**:
  - `init` / `teach`: Capture durable product context in `PRODUCT.md`.
  - `document` / `extract`: Generate `DESIGN.md` or pull reusable tokens.
  - `pin <pin|unpin> <command>` / `hooks` / `doctor`: Manage shortcuts, detector hooks, and artifact drift.

## 5. Verification Gates & Quality Standards
- [ ] `PRODUCT.md` / `DESIGN.md` / `craft-floor.md` constraints respected.
- [ ] Batched desktop + mobile visual/functional inspection completed (max 2 rounds).
- [ ] Zero banned anti-patterns, accessible contrast/keyboard navigation, and clean responsive behavior.
- [ ] TypeScript/build check passes (`npm run build` or `npx tsc --noEmit`).

## 6. Anti-Patterns & Edge Cases
- **Splitting the Difference on Redesigns**: Never polish a discarded look; commit to the replacement visual world.
- **Infinite Polish Loops**: Stop after the bounded confirmation pass.

## Consolidated Capabilities (Master UI/UX & Design System)
This Master skill unifies:
- **Design System & Tokens**: Token initialization (`design-init`), persistent design memory (`design-memory`), semantic color & dark-mode parity (`design-colorize`), and typographic scale/pairings (`design-typeset`).
- **Aesthetic Direction & Prototyping**: Anti-slop landing/product UI (`design-taste-frontend`), minimalist editorial & bento grids (`frontend-minimalist-ui-design`), Apple-style physical spring motion (`frontend-apple-design-system`), and multi-direction prototyping (`design-prototype`).
- **Interaction & Polish**: Micro-interactions, `150ms–250ms` ease-out transitions, optical alignment (`design-polish`, `frontend-interaction-design-polish`), and intentional animation architecture (`frontend-ui-animation-design`).

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Taste Is Systematic**: Anchor every layout in deliberate typographic hierarchy, disciplined spacing scales, authentic motion physics, and restrained palettes—zero generic template slop.
- **Details Create Trust**: Nail micro-interactions, empty/loading/error states, hover/focus polish, and optical alignment across both desktop and mobile viewports.
- **Live Visual Proof**: Always inspect rendered pixels across real breakpoints (paired with `playwright-cli screenshot`) rather than assuming CSS looks right in your head.
