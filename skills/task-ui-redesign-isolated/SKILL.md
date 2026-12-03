---
name: task-ui-redesign-isolated
description: Redesign and elevate an existing user interface without modifying underlying business logic, state management, API contracts, or data flow. [Consolidated Master Skill: frontend-craft-design-engineering]
---

# Master Isolated UI Redesign Engineering

> [!NOTE]
> **Consolidated Master Workflow**: This skill is a specialized, logic-frozen execution mode of [frontend-craft-design-engineering](../frontend-craft-design-engineering/SKILL.md). All visual redesigns, aesthetic elevations, and layout modernizations are executed while strictly enforcing zero-collateral logic disruption.

## 1. Intended Role & Domain
- **Primary Domain**: Frontend Presentation Architecture & Visual Modernization
- **Target Roles**: Senior Design Engineer, UI Modernization Specialist
- **Architectural Layer**: Presentation / View Layer Only (Strict isolation from State, Domain, and Data layers)
- **Supported Invocations**: `/task-ui-redesign-isolated`, `/frontend-craft-design-engineering`

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: "redesign UI without changing logic", "elevate styling only", "modernize look and feel", "isolated UI refresh".
- **Contextual Inferences**: Legacy or functional React/Vue/Svelte/HTML interfaces that need aesthetic elevation while preserving fragile or complex state hooks and test suites.
- **Explicit Exclusions**:
  - Do **NOT** use if the user asks to add new API endpoints, refactor state management, or alter business rules -> use `/frontend-craft-design-engineering` or `/react-nextjs-pro`.
  - Do **NOT** use for micro-spacing tweaks on an already modern UI -> use `/design-polish`.

## 3. Real-Time Execution & Research Workflow

### Step 1 - Contract, Environment & Selector Lockdown
Before editing any JSX/TSX/HTML, probe the local stack and snapshot the component's public interface and test surface:
```bash
# Probe styling/test stack and ensure clean working tree
git status --short
rg -n "tailwindcss|styled-components|vitest|jest|playwright" package.json
# Audit props, hooks, and test selectors in target component(s)
rg -n "interface .*Props|type .*Props|useState|useEffect|useReducer|data-testid|aria-label" src/components/
```
- **Freeze**: All component props, event handlers (`onClick`, `onChange`, `onSubmit`), state hooks, and `data-testid` attributes.
- **Live Docs**: Use `search_web` if needed to verify modern CSS features (e.g., `@container` queries, `text-wrap: balance`, Tailwind v4 tokens) or browser support.

### Step 2 - Presentation-Only Refactoring
Apply aesthetic elevation strictly through CSS, Tailwind classes, layout wrappers, and semantic tokens:
- **Typography & Hierarchy**: Introduce clear modular scale, `text-wrap: balance` on headings, and `tabular-nums` on numeric columns.
- **Surface & Depth**: Replace flat boxes with subtle alpha borders (`border-black/8 dark:border-white/8`), layered shadows, and intentional whitespace.
- **Responsive Grid**: Upgrade rigid floats/tables to CSS Grid / Flexbox with `min-w-0` on flex children to prevent overflow.

### Step 3 - Diff & Logic Integrity Audit
Verify zero logic drift before concluding:
```bash
# Inspect diff to confirm no hooks, imports, or handlers were altered
git diff --stat
git diff -U3 src/components/ | rg "^[+-].*(useState|useEffect|onClick|onSubmit|fetch|axios)"
```

## 4. Efficiency, Effectiveness & Creativity
- **Token-First Elevation**: Define CSS custom properties (`--surface-card`, `--border-subtle`) at the container or root level first so dark/light mode parity updates automatically across all redesigned elements.
- **Wrapper-Preserving Layout**: Wrap existing logic-bound elements in new layout containers rather than rewriting the inner JSX tree, minimizing merge conflicts and hook breakage.
- **Progressive Enhancement**: Add CSS-only micro-interactions (`transition-transform duration-150 active:scale-[0.98]`) instead of introducing new JS animation state.

## 5. Verification Gates & Quality Standards
- **Test Suite Parity**: Existing unit/integration tests pass 100% without modifying test selectors:
  ```bash
  npm test -- --run
  ```
- **Typecheck & Build**: Zero TypeScript or bundler errors (`npx tsc --noEmit` / `npm run build`).
- **Visual & Accessibility Floor**: Contrast >= 4.5:1 (AA), visible `:focus-visible` rings, and zero horizontal overflow at `375px` and `1440px`.

## 6. Anti-Patterns & Edge Cases
- **Anti-Pattern — Opportunistic Hook Refactoring**: Never "clean up" a `useEffect` or rename a prop during an isolated UI redesign.
- **Anti-Pattern — Breaking `data-testid` / ARIA Roles**: Changing `<button>` to `<div>` or altering `role` breaks both accessibility and E2E locators.
- **Edge Case — Inline Style Overrides**: If legacy components pass `style={{ ... }}` props, merge or override via CSS specificity carefully without dropping dynamic runtime values.
