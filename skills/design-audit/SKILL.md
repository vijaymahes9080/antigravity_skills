---
name: design-audit
description: Exhaustive UI code audit covering WCAG accessibility, responsive resilience, state completeness, Web Interface Guidelines (Vercel), performance (CLS/LCP/INP), and component consistency. Use when auditing existing screens, preparing a release, or reviewing UI code against best practices.
---

# Master Design Audit & Compliance Verification

## 1. Intended Role & Domain
- **Primary Domain**: Frontend Quality Assurance, Accessibility & UI Systems Compliance
- **Target Roles**: Staff Frontend Engineer, Design Systems Lead, Accessibility Specialist
- **Architectural Layer**: Layer 2 (Specialized Technical Skills)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: `"review my UI"`, `"check accessibility"`, `"audit design"`, `"review UX"`, `"check against best practices"`.
- **Contextual Inferences**: Pre-release UI code review, PR audit for frontend components, or diagnosing layout/a11y/performance regressions.
- **Explicit Exclusions**:
  - Aesthetic/stylistic critique -> use `/design-critique`
  - Live browser DOM inspection -> use `/design-live`
  - Holistic pre-merge sign-off -> use `/design-review`
  - Surgical micro-interaction polish -> use `/design-polish`

## 3. Real-Time Execution & Research Workflow
1. **Live Environment & Guidelines Probe**:
   - Inspect `package.json`, `tailwind.config.*`, and `design-system.md` to detect framework (Next.js/Vite/Astro), UI library, and token setup.
   - Fetch latest Web Interface Guidelines when online (or via `search_web` for `"vercel web interface guidelines"`):
     ```bash
     curl -sL https://raw.githubusercontent.com/vercel-labs/web-interface-guidelines/main/command.md | head -n 40
     ```
2. **Accessibility (WCAG 2.2 AA/AAA)**:
   - Contrast: >=4.5:1 normal text, >=3.0:1 large text (>=18pt or >=14pt bold) and UI components.
   - Semantics: Enforce `<main>`, `<nav>`, `<header>`, `<button>` (no clickable `<div>` without `role="button"`, `tabindex="0"`, and keydown).
   - Focus & Touch: Visible `:focus-visible` ring (never bare `outline: none`); minimum 44x44px touch targets.
2. **Responsive Resilience**:
   - Test across 320px, 480px, 768px, 1024px, 1440px+. Zero horizontal scroll at 320px; guard text with `min-w-0`, `overflow-wrap: break-word`, or `truncate`.
3. **Interactive State Completeness**:
   - Verify all 9 states exist: Default, Hover, Active/Pressed, Focus-Visible, Disabled (`aria-disabled="true"`), Loading/Skeleton, Empty, Error, Success.
4. **Web Interface Guidelines**:
   - Fetch latest rules when online:
     ```bash
     curl -sL https://raw.githubusercontent.com/vercel-labs/web-interface-guidelines/main/command.md | head -n 40
     ```
5. **Core Web Vitals (LCP / CLS / INP)**:
   - Hero images: `fetchpriority="high"`, `loading="eager"`, explicit `width`/`height` or `aspect-ratio`.
   - Fonts: `font-display: swap`. Long handlers: yield via `startTransition` or `requestAnimationFrame`.
6. **Design Token Consistency**:
   - Flag hardcoded hex colors, magic-number spacing, and non-semantic dark-mode overrides against `design-system.md` or `tokens.css`.

## 4. Efficiency, Effectiveness & Creativity
- **Prioritized Severity Table**: Always output findings as `Critical` (blocks merge), `Warning` (fix in sprint), `Polish` (refinement) with exact `file:line` and copy-pasteable fixes.
- **Parallel Static Checks**: Run `axe-core` / `eslint-plugin-jsx-a11y` alongside manual state-matrix inspection.

## 5. Verification Gates & Quality Standards
- Automated lint/a11y check:
  ```bash
  npx eslint . --ext .tsx,.jsx --rule 'jsx-a11y/alt-text: error'
  ```
- Every `Critical` finding includes a concrete code remediation block.
- All 6 audit dimensions (A11y, Responsive, States, Guidelines, CWV, Tokens) are explicitly accounted for.

## 6. Anti-Patterns & Edge Cases
- **Div-Soup Clickables**: `<div onClick={...}>` breaks keyboard navigation and screen readers.
- **Missing Empty/Error States**: Auditing only the happy path leaves production tables broken on 0-row or 500-error responses.
- **Offline Guideline Failure**: If `vercel-labs/web-interface-guidelines` is unreachable, do not block—run local checks and note offline status.

## Consolidated Capabilities (Master UI Audit & QA)
This Master skill unifies:
- **Ergonomic & Visual Critique**: Visual hierarchy, spacing rhythm, cognitive load, and anti-pattern detection (`design-critique`).
- **Live DOM & Responsive Inspection**: Zero-console-error checks, computed style inspection, and `375px`/`1440px` viewport verification (`design-live`).
- **Worst-Case Edge-Case Stress Testing**: 1-char names, 80-char unbreakable strings, zero-item states, `99,999+` counts, RTL/non-Latin text, and overflow/truncation gates (`frontend-ui-edge-case-testing`).
- **Pre-Merge & Guidelines Gate**: WCAG 2.2 AA/AAA, Web Interface Guidelines, and design-system token compliance (`design-review`, `design-test`, `frontend-web-interface-guidelines`).

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Ruthless User-Eye Critique**: Audit hierarchy, contrast, spacing rhythm, responsive resilience, keyboard navigation, and completeness of *every* state (loading, empty, error, disabled, overflow).
- **Actionable Severity Ranking**: Separate P0 usability/a11y blockers from P2 polish—attach exact file/line fixes rather than vague aesthetic opinions.
- **Verify After Fix**: Re-capture rendered views (desktop + mobile) to prove regressions didn't sneak in.
