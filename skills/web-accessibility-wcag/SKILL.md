---
name: web-accessibility-wcag
description: Web accessibility audit and remediation conforming to WCAG 2.2 AA/AAA, WAI-ARIA role patterns, screen reader navigation, keyboard trap prevention, and automated axe-core testing.
---

# Master Web Accessibility (WCAG 2.2) & Inclusive Design

## 1. Intended Role & Domain
- **Primary Domain**: Web Engineering, Accessibility & Inclusive Design
- **Target Roles**: Accessibility Specialist, Frontend Developer, QA Engineer
- **Architectural Layer**: Layer 2 (Specialized Technical Skills)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: `"accessibility"`, `"wcag"`, `"a11y"`, `"screen reader audit"`, `"aria roles"`, `"keyboard navigation"`, `"color contrast audit"`, `"axe-core"`.
- **Contextual Inferences**: ADA / Section 508 / European Accessibility Act (EAA) compliance, pre-launch UI audits, or fixing keyboard/screen-reader bugs.
- **Explicit Exclusions**:
  - Headless backend services or CLI-only utilities.

## 3. Real-Time Execution & Research Workflow
1. **Inspect Existing A11y Tooling**:
   ```bash
   cat package.json 2>/dev/null | grep -E "(@axe-core|pa11y|lighthouse|jsx-a11y)" || echo "No a11y tooling configured"
   ```
2. **Enforce Semantic HTML & Landmarks**:
   - Replace clickable `<div>`s with native `<button>` or `<a>`; enforce one `<h1>` per page and logical heading hierarchy.
   - Rule 1 of ARIA: Never use ARIA when native HTML5 semantics already provide the behavior.
3. **Keyboard Navigation & Focus Management**:
   - Ensure all controls are reachable via `Tab` and activatable via `Enter`/`Space`.
   - Implement `Escape` dismissal, focus trapping inside modals (`role="dialog" aria-modal="true"`), and focus restoration on close.
4. **Perceptual Contrast & Form Associations**:
   - Text contrast >= 4.5:1 (>= 3.0:1 for large text and UI components).
   - Every `<input>` has a `<label for="...">` or `aria-label`; errors use `aria-invalid="true"` and `aria-describedby`.
5. **Automated `axe-core` + Playwright Gate**:
   ```typescript
   import { test, expect } from '@playwright/test';
   import AxeBuilder from '@axe-core/playwright';

   test('WCAG 2.2 AA compliance', async ({ page }) => {
     await page.goto('/');
     const results = await new AxeBuilder({ page })
       .withTags(['wcag2a', 'wcag2aa', 'wcag22aa'])
       .analyze();
     expect(results.violations).toEqual([]);
   });
   ```

## 4. Efficiency, Effectiveness & Creativity
- **POUR Matrix Output**: Categorize findings by Perceivable, Operable, Understandable, Robust with exact `file:line` patches.
- **Live Regions**: Use `aria-live="polite"` or `role="status"` for async toasts and dynamic status updates.
- **Live WCAG 2.2 Spec Lookup**: Use `search_web` when verifying edge-case WCAG 2.2 AA/AAA success criteria (e.g. 2.5.8 Target Size Minimum, 2.4.11 Focus Not Obscured) or WAI-ARIA Authoring Practices Guide (APG) keyboard patterns.

## 5. Verification Gates & Quality Standards
- Zero critical/serious `axe-core` violations on `wcag2a`, `wcag2aa`, `wcag22aa`.
- 100% keyboard-only navigation verified without focus traps.

## 6. Anti-Patterns & Edge Cases
- **Outline Suppression**: Never add `outline: none` without an immediate high-contrast `:focus-visible` replacement.
- **Missing Decorative Alt**: Purely decorative images must use `alt=""` (not omitted `alt`, which causes screen readers to read the filename).

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Accessibility Tree First**: Run `playwright-cli snapshot` early to inspect the exact semantic tree screen readers actually hear—visual polish means nothing if roles, names, or landmarks are broken.
- **Keyboard & Focus Sovereignty**: Every interactive flow works end-to-end with `Tab`/`Shift+Tab`/`Enter`/`Space`/`Escape`, visible `:focus-visible` rings, restored focus on modal close, and zero keyboard traps.
- **Inclusive Innovation**: Pair automated `axe-core` gates in CI with `prefers-reduced-motion`, `prefers-contrast`, ≥`4.5:1` contrast, and `44×44px` touch targets—accessible interfaces routinely convert better for *all* users.
