---
name: design-polish
description: Apply surgical, high-craft refinements to spacing, borders, alignment, hover states, and micro-interactions without unrelated rewrites. Use when a UI is mostly complete but lacks premium finish.
---

# Master Design Polish & Micro-Craft Refinement

## 1. Intended Role & Domain
- **Primary Domain**: Surgical UI Craft, Optical Alignment & Micro-Interaction Polish
- **Target Roles**: Design Engineer, Senior Frontend Engineer
- **Architectural Layer**: Component Styling & Micro-Interaction Layer

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: "polish UI", "refine spacing and borders", "add micro-interactions", "make it feel premium".
- **Contextual Inferences**: A functionally complete UI that feels slightly cramped, flat, or unrefined.
- **Explicit Exclusions**:
  - Greenfield scaffolding -> use `/design-init`.
  - Broad architectural redesign -> use `/frontend-craft-design-engineering`.
  - Codebase compliance auditing -> use `/design-audit`.

## 3. Real-Time Execution & Research Workflow

### Step 1 - Spacing Rhythm & Optical Alignment
- Snap arbitrary values (`13px`, `19px`) to a **4px/8px grid** (`12px`, `20px`).
- Optically center icons beside text (`translate-y-[-1px]` where font baselines sit low).
- Ensure outer container padding (`p-6`) exceeds inner element gaps (`gap-3`).

### Step 2 - Surface Depth & Subtle Borders
- Replace harsh solid borders with alpha channels: `border-black/8 dark:border-white/8`.
- Use layered shadows + crisp `1px` top inner highlight (`inset 0 1px 0 rgba(255,255,255,0.1)`).

### Step 3 - Tactile Micro-Interactions
```css
/* Snappy press feedback & hover lift */
button:active { transform: scale(0.98); }
.card { transition: transform 180ms cubic-bezier(0.16, 1, 0.3, 1), box-shadow 180ms ease; }
.card:hover { transform: translateY(-2px); }
```
- Respect `prefers-reduced-motion: reduce` on all transforms.

## 4. Efficiency, Effectiveness & Creativity
- **Zero Collateral Disruption**: Never rename props, callbacks, `data-testid`s, or alter `useState`/`useEffect` hooks during polish.
- **Consistent Timing**: Keep color/opacity transitions at `150ms ease-out` and transforms at `180ms`.

## 5. Verification Gates & Quality Standards
- **Diff Check**: `git diff --stat` confirms only style/class changes—zero logic or test-selector regressions.
- **Typecheck & Build**: `npx tsc --noEmit 2>$null; npm run build 2>$null` passes cleanly.
- **Focus & Hit-Target Check**: `:focus-visible` rings remain unobscured and clickable areas remain `>= 44x44px` on mobile. Use `search_web` if verifying modern CSS properties (e.g., `@starting-style`, `interpolate-size`).

## 6. Anti-Patterns & Edge Cases
- **Anti-Pattern — Animating Layout Properties**: Never transition `width`, `height`, `top`, or `left`; animate `transform` and `opacity` only.
- **Edge Case — Touch Devices**: Scope hover-lift effects with `@media (hover: hover)` so mobile taps don't get stuck in hover state.

## Master-Level Verification Gates
- **Optical Alignment Gate**: Verify icon-to-text baselines, consistent padding rhythms, and crisp 1px border/divider contrast.
- **Micro-Interaction Gate**: Confirm hover, active, focus-visible, and disabled states are implemented with `150ms–250ms` ease-out transitions.

## Anti-Patterns to Avoid
- **Scope Creep**: Refactoring underlying business logic or rewriting entire layouts when only surgical visual polish is requested.
