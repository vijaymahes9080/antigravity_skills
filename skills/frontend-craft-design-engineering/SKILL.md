---
name: frontend-craft-design-engineering
description: Use when the user wants to design, redesign, shape, critique, audit, polish, clarify, distill, harden, optimize, adapt, animate, colorize, extract, or otherwise improve a frontend interface. Covers websites, landing pages, dashboards, product UI, app shells, components, forms, settings, onboarding, and empty states. Handles UX review, visual hierarchy, information architecture, cognitive load, accessibility, performance, responsive behavior, theming, anti-patterns, typography, fonts, spacing, layout, alignment, color, motion, micro-interactions, UX copy, error states, edge cases, i18n, and reusable design systems or tokens. Also use for bland designs that need to become bolder or more delightful, loud designs that should become quieter, live browser iteration on UI elements, or ambitious visual effects that should feel technically extraordinary. Not for backend-only or non-UI tasks.
metadata:
  version: 4.5.2
---

# Master Frontend Craft & Design Engineering

## 1. Role, Mental Model & Scope
- **Domain**: Full-Spectrum Frontend Craft, Design Direction & Modern CSS Systems Engineering
- **Veteran Mental Model — Taste Is Physics & Constraints, Not Decoration**: Every strong interface declares a deliberate visual world (`PRODUCT.md` + `DESIGN.md`), enforces one primary reading path per viewport, and derives color, elevation, spacing, and motion from a tight semantic token system rather than ad-hoc utility stacking.
- **Explicit Exclusions**:
  - Backend-only APIs, database schemas, or non-UI scripts.
  - Pure compliance/regression auditing without creative redesign -> route to `design-audit` or `web-accessibility-wcag`.
  - Repairing `CONTEXT_STALE` drift as an unasked side effect during a scoped UI task (except findings marked `auto`).

## 2. Session Context & Playbook Routing

1. **Initialize Session Context**: Run `<skill-base-dir>/scripts/impeccable context` once per session (on Windows without `sh`, invoke `scripts/impeccable.cmd`, passing `--target <path>` when scoped to a route/file).
   - *Fallback*: If the launcher is unavailable, state *"Context loading did not run; I'll read the existing project context directly."* and inspect `PRODUCT.md`, `DESIGN.md`, and `package.json` directly.
2. **Load Command & Mode Playbooks**: Read [reference/new-work.md](./reference/new-work.md) for greenfield surfaces, [reference/routing.md](./reference/routing.md) for context-aware `$impeccable` suggestions, and [reference/craft-floor.md](./reference/craft-floor.md) immediately before any UI edit.
3. **Select Surface Mode**:
   - **Persuade** ([reference/mode-persuade.md](./reference/mode-persuade.md)): Landing pages, marketing, pricing—earn attention and conversion.
   - **Operate** ([reference/mode-operate.md](./reference/mode-operate.md)): App UI, dashboards, editors, settings—scanability and predictability outrank ornament.
   - **Read** ([reference/mode-read.md](./reference/mode-read.md)): Docs, articles, changelogs—editorial measure (`60–75ch`) and typographic rhythm.
   - **Experience**: Portfolios and showcases—let the artifact lead while chrome recedes.

## 3. 2026–2040 Frontend Craft Invariants
- **Tailwind CSS v4 & OKLCH Semantic Tokens**: Author tokens CSS-first inside `@theme` with perceptually uniform `oklch()` ramps and `color-mix()` surface tints so hover, disabled, and dark-mode surfaces stay harmonious without manual hex guesswork.
- **Component-Driven Container Queries (`@container`)**: Size cards, metric rows, and toolbars to their container (`container-type: inline-size`) rather than viewport breakpoints so components survive sidebars, split-panes, and grids cleanly.
- **Baseline Motion & Top-Layer Primitives**: Use `@starting-style` for zero-JS DOM entry transitions, CSS Anchor Positioning (`position-anchor` / `@position-try`) for tooltips/menus without `z-index` wars, and View Transitions API (`view-transition-name`) for state continuity—always gated behind `@media (prefers-reduced-motion: reduce)`.
- **Browser Surface Polish**: Style text `::selection`, `caret-color`, `scrollbar-gutter: stable`, `text-underline-offset`, `:focus-visible`, and `font-variant-numeric: tabular-nums`—the details that separate handcrafted software from assembled templates.
- **Refinement vs. Redesign**: Refinement preserves incumbent identity and copy; redesign treats the discarded aesthetic as anti-reference and updates `DESIGN.md` cleanly. Never embed loaded militaristic or hate symbols as decorative motifs.

## 4. Production Failure Modes (Veteran Field Notes)
- **The Unstyled Browser-Default Tell**: Shipping custom cards while leaving native `<select>`, scrollbars, blue focus outlines, and jittering proportional numbers in live metrics reveals an uncrafted template immediately.
- **Motion Soup & Backdrop-Filter Stutter**: Animating `width`/`height`/`top` or layering 6 overlapping `backdrop-filter: blur(24px)` surfaces tanks frame pacing on integrated GPUs. Animate `transform`, `opacity`, and `clip-path` only, with one authored focal motion moment per view.
- **Infinite Polish Loops**: Making 8 micro-tweaks without a batched inspection wastes tokens. Build completely -> inspect desktop + mobile together in 1 pass -> fix all issues in 1 batch -> confirm once and stop.

## 5. Verification Gates
- [ ] `PRODUCT.md`, `DESIGN.md`, and [reference/craft-floor.md](./reference/craft-floor.md) invariants verified.
- [ ] Batched desktop (`1440px`) + mobile (`375px`) visual check via `playwright-cli` / browser (max 2 rounds) with zero horizontal overflow and all states (hover, focus-visible, loading, empty, error) rendered cleanly.
- [ ] Typecheck and production build pass (`npx tsc --noEmit` and `npm run build`).

## 6. Workflow Hooks (`/grill-me`, `/learn`, `/boost`, `/automatic-choose-skills`)
- **`/grill-me`**: Before building a new surface, ask one clarifying question at a time (with a default): surface mode (Persuade vs Operate vs Read), visual world/polarity (daylight editorial vs low-glare studio), and hard brand/font constraints.
- **`/learn`**: Promote project-specific aesthetic decisions, banned slop patterns, and detector waivers into `DESIGN.md`, `.impeccable/config.json`, and `learning_proposal.md`.
- **`/boost`**: Escalate when choreographing complex View Transitions, custom WebGL/shader hero moments, or multi-direction visual prototypes.
- **`/automatic-choose-skills`**: Chain `frontend-shadcn-component-library` when `components.json` is active, `design-audit` for exhaustive 9-state/CWV pre-merge audits, `web-accessibility-wcag` for strict WCAG 2.2 AA/APG sign-off, `3d` for Three.js/WebGPU hero scenes, `image-generate` for custom art assets, and `playwright-cli` for live pixel verification.

## 7. Reference Playbook Index
- **Core Setup & Surface Modes**: [new-work.md](./reference/new-work.md) | [craft-floor.md](./reference/craft-floor.md) | [routing.md](./reference/routing.md) | [init.md](./reference/init.md) | [onboard.md](./reference/onboard.md) | [mode-operate.md](./reference/mode-operate.md) | [mode-persuade.md](./reference/mode-persuade.md) | [mode-read.md](./reference/mode-read.md)
- **Design Direction & Refinement**: [craft.md](./reference/craft.md) | [shape.md](./reference/shape.md) | [bolder.md](./reference/bolder.md) | [quieter.md](./reference/quieter.md) | [distill.md](./reference/distill.md) | [clarify.md](./reference/clarify.md) | [delight.md](./reference/delight.md) | [overdrive.md](./reference/overdrive.md) | [polish.md](./reference/polish.md) | [harden.md](./reference/harden.md)
- **Systems, Typography, Color, Layout & Motion**: [extract.md](./reference/extract.md) | [document.md](./reference/document.md) | [typeset.md](./reference/typeset.md) | [colorize.md](./reference/colorize.md) | [layout.md](./reference/layout.md) | [animate.md](./reference/animate.md) | [operate.md](./reference/operate.md) | [optimize.md](./reference/optimize.md) | [visualize.md](./reference/visualize.md) | [generate.md](./reference/generate.md)
- **Inspection, Hooks, Native & Adaptation**: [audit.md](./reference/audit.md) | [audit.native.md](./reference/audit.native.md) | [critique.md](./reference/critique.md) | [component-review.md](./reference/component-review.md) | [adapt.md](./reference/adapt.md) | [adapt.native.md](./reference/adapt.native.md) | [android.md](./reference/android.md) | [ios.md](./reference/ios.md) | [live.md](./reference/live.md) | [live-setup.md](./reference/live-setup.md) | [hooks.md](./reference/hooks.md) | [doctor.md](./reference/doctor.md) | [region-map.md](./reference/region-map.md)
- **Inline Role Fallbacks (No-Subagent Mode)**: [degraded/asset-producer.md](./reference/degraded/asset-producer.md) | [degraded/documenter.md](./reference/degraded/documenter.md) | [degraded/finish-reviewer.md](./reference/degraded/finish-reviewer.md) | [degraded/manual-edit-applier.md](./reference/degraded/manual-edit-applier.md)
