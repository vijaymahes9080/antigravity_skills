---
name: design-audit
description: Exhaustive UI code audit covering WCAG 2.2 accessibility, responsive resilience, 9-state completeness, Tailwind v4/CSS tokens, Core Web Vitals (LCP/CLS/INP), and Web Interface Guidelines. Use when auditing existing screens, reviewing frontend PRs, or diagnosing layout, contrast, and interaction regressions before release.
---

# Master Design Audit & Compliance Verification

## 1. Role, Mental Model & Scope
- **Domain**: Frontend Quality Assurance, Design Systems Compliance & Rendering Diagnostics
- **Veteran Mental Model — The 9-State × 5-Viewport Stress Matrix**: Happy-path `1440px` screenshots hide 80% of production UI bugs. Audit every screen by crossing **9 interactive states** (Default, Hover, Active, Focus-Visible, Disabled, Loading, Empty, Error, Boundary Overflow) against **5 viewport classes** (`320px`, `480px`, `768px`, `1024px`, `1440px+`) and ranking findings by **Pixel-Budget Triage** (`P0 Merge-Blocker`, `P1 Sprint Fix`, `P2 Optical Polish`).
- **Explicit Exclusions**:
  - Building or restyling UI from scratch -> route via `/automatic-choose-skills` to `frontend-craft-design-engineering` or `frontend-shadcn-component-library`.
  - Deep screen-reader / WCAG 2.2 legal conformance remediation -> pair with `web-accessibility-wcag`.
  - Live headless browser DOM snapshots and visual captures -> pair with `playwright-cli`.

## 2. Diagnostic Probe & Live Guidelines Check
Inspect the project stack, token architecture, and live guidelines before reading components line by line:

```powershell
# Probe framework, Tailwind v3 vs v4 (@theme), and existing a11y/lint packages
Get-Content package.json -ErrorAction SilentlyContinue | Select-String -Pattern '"(next|react|vite|tailwindcss|@axe-core|eslint-plugin-jsx-a11y)"'
Get-ChildItem -Recurse -Include "DESIGN.md","design-system.md","tokens.css","globals.css" -Depth 3 -ErrorAction SilentlyContinue | Select-Object -ExpandProperty FullName
```

When online, fetch current Vercel Web Interface Guidelines (or query `search_web` for `"vercel web interface guidelines"` if curl is blocked; never stall an offline audit):
```powershell
curl.exe -sL https://raw.githubusercontent.com/vercel-labs/web-interface-guidelines/main/command.md | Select-Object -First 40
```

## 3. Six-Dimension Audit Protocol

1. **Accessibility & Keyboard Sovereignty (WCAG 2.2 AA)**:
   - Contrast: `>= 4.5:1` normal text, `>= 3.0:1` large text (`>= 18pt` or `>= 14pt` bold) and UI boundaries/icons.
   - Semantics: Native `<button>`, `<a>`, `<main>`, `<nav>`, and `<dialog>`/`popover`; zero `<div onClick>` without keyboard parity.
   - WCAG 2.2 Traps: Check **2.4.11 Focus Not Obscured** (sticky headers/toast banners hiding focused items) and **2.5.8 Target Size** (`>= 24×24px` minimum, `44×44px` touch target recommended).
2. **Responsive & Overflow Resilience**:
   - Zero horizontal scroll at `320px`. Verify flex children have `min-w-0` before `truncate`, long hashes/URLs use `overflow-wrap: anywhere`, and full-screen shells use `100dvh` instead of `100vh` (preventing iOS toolbar clipping).
   - Prefer `@container` queries over viewport media queries for reusable cards placed across different column widths.
3. **9-State & Boundary Completeness**:
   - Stress-test 1-char names, 80-char unbreakable strings, `0`-row empty tables, `99,999+` counters, `tabular-nums` alignment, and RTL/localized text expansion (+35% string length). See [state-and-token-audit.md](./references/state-and-token-audit.md).
4. **Core Web Vitals & Main-Thread Health**:
   - **LCP (`<= 2.5s`)**: Hero `<img>` carries `fetchpriority="high"` and `loading="eager"`; never lazy-load above-the-fold media.
   - **CLS (`<= 0.1`)**: Explicit `width`/`height` or `aspect-ratio`, `scrollbar-gutter: stable`, and `@font-face` metric overrides (`size-adjust`, `ascent-override`) so webfont swaps never reflow lines.
   - **INP (`<= 200ms`)**: Break up >50ms hydration/filter loops via `startTransition` or `scheduler.yield()`, and eliminate forced synchronous layouts inside scroll handlers. Deep mechanics: [cwv-and-layout-traps.md](./references/cwv-and-layout-traps.md).
5. **Design Token & Styling Discipline (2026+ CSS Baseline)**:
   - Flag raw hex values, magic spacing (`p-[13px]`), manual `z-[9999]` wars (replace with native top-layer `<dialog>` / `popover` / CSS Anchor Positioning), and `overflow: hidden` ancestors silently breaking `position: sticky` or clipping `:focus-visible` rings (use `overflow: clip`).
6. **Edge & Hydration Safety**:
   - Flag unpinned `new Date().toLocaleString()` calls in SSR components (hydration mismatch risk) and missing `prefers-reduced-motion` fallbacks on CSS `@starting-style` / View Transitions.

## 4. Production Failure Modes (Veteran Field Notes)
- **The Silent Sticky-Kill (`overflow: hidden` wrapper)**: Teams wrap a page shell in `overflow-x: hidden` to mask a mobile overflow bug, unknowingly breaking every `position: sticky` table header and clipping focus outlines across the app. Fix the overflowing child with `min-w-0`, or switch the wrapper to `overflow-x: clip`.
- **The `100ms` Font-Swap CLS Trap**: Adding `font-display: swap` cures invisible text (FOIT) but can trigger a `0.18` CLS spike on headlines if Inter/Geist replaces Arial at a different x-height. Always pair with fallback font metric overrides or `next/font`.
- **Color-Only Error & Trend States**: Turning an input border red without an error icon + `aria-describedby` message fails ~8% of male users with red-green CVD and fails screen readers completely.

## 5. Verification Gates & Output Format
Run static and browser checks before signing off:
```powershell
npx eslint . --ext .tsx,.jsx --rule "jsx-a11y/alt-text: error"
npx tsc --noEmit
```
Deliver findings in a **Severity Triage Table** (`P0` Merge-Blocker | `P1` Sprint Fix | `P2` Polish) citing exact `file:line`, impacted state/viewport, and a drop-in code patch—never vague aesthetic opinions.

## 6. Workflow Hooks (`/grill-me`, `/learn`, `/boost`, `/automatic-choose-skills`)
- **`/grill-me`**: Before auditing a complex app, ask one targeted question at a time (with a default): target compliance tier (WCAG 2.2 AA vs AAA?), supported minimum viewport (`320px` vs `375px`), and whether a `DESIGN.md` / Tailwind `@theme` token sheet is the source of truth.
- **`/learn`**: Record recurring repo-specific UI regressions (e.g., missing `min-w-0` on flex cards, unpinned SSR date formatters, `overflow-hidden` breaking sticky toolbars) into project lint rules or `learning_proposal.md`.
- **`/boost`**: Escalate when diagnosing elusive INP main-thread stalls, stacked CSS transform/portal z-index collisions, or cross-browser Safari/Chromium View Transition glitches.
- **`/automatic-choose-skills`**: Chain `playwright-cli` for live `320px`/`1440px` DOM/screenshot inspection, `web-accessibility-wcag` for deep ARIA/APG remediation, `frontend-shadcn-component-library` when `components.json` exists, and `frontend-craft-design-engineering` when findings require structural redesign rather than surgical fixes.

## 7. Reference Library
- [Core Web Vitals & Modern Layout Traps](./references/cwv-and-layout-traps.md) — CLS font-metric fixes, INP yielding, `100dvh`, `overflow: clip`, `@container`, and top-layer overlays.
- [Interactive State & Design Token Audit](./references/state-and-token-audit.md) — 9-state stress matrix, flex `min-w-0` rules, `tabular-nums`, and dark-mode parity checks.
