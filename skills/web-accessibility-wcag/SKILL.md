---
name: web-accessibility-wcag
description: Web accessibility audit and remediation conforming to WCAG 2.2 AA/AAA, European Accessibility Act (EAA), WAI-ARIA APG keyboard patterns, native dialog/inert focus management, APCA perceptual sanity checks, and automated axe-core + Playwright verification.
---

# Master Web Accessibility (WCAG 2.2) & Inclusive Design

## 1. Role, Mental Model & Scope
- **Domain**: Web Accessibility Engineering, Legal Conformance (WCAG 2.2 AA / ADA / EAA) & Assistive-Tech Ergonomics
- **Veteran Mental Model — Accessibility Tree First (The Blindfold Protocol)**: Never judge a component by its rendered pixels first. Inspect the **Accessibility Tree** (`playwright-cli snapshot` or browser DevTools Accessibility pane) and complete the entire user flow using **keyboard only** (`Tab`, `Shift+Tab`, `Enter`, `Space`, `Arrow*`, `Escape`) before touching CSS polish.
- **Explicit Exclusions**:
  - Headless backend APIs or non-UI CLI utilities.
  - Broad visual polish / design-system token architecture without an a11y scope -> pair with `frontend-craft-design-engineering` or `design-audit`.

## 2. Diagnostic Probe & Baseline Check
Check installed automated runners and lint rules first:
```powershell
Get-Content package.json -ErrorAction SilentlyContinue | Select-String -Pattern "(@axe-core|pa11y|lighthouse|eslint-plugin-jsx-a11y)"
```
Automated scanners catch only ~30–40% of real barriers (missing alt text, contrast, orphaned labels). The remaining ~60–70%—focus restoration, live-region timing, keyboard traps, and logical reading order—require manual keyboard + Accessibility Tree verification.

## 3. Core Remediation Workflow

1. **Enforce Native Semantics Before ARIA (Rule #1 of ARIA)**:
   - Use `<button>`, `<a href>`, `<dialog>`, `<label>`, `<fieldset>/<legend>`, and landmark elements (`<header>`, `<nav>`, `<main>`, `<footer>`) before reaching for `role="..."` + `tabindex`.
   - Maintain a single `<h1>` per view and sequential heading levels (`h1 -> h2 -> h3`) so screen-reader rotor navigation works.
2. **Enforce WCAG 2.2 AA High-Failure Criteria**:
   - **Contrast (1.4.3 / 1.4.11)**: `>= 4.5:1` normal text, `>= 3.0:1` large text (`>= 18pt` / `14pt` bold) and UI component borders/focus rings. Treat APCA as a secondary perceptual sanity check—never drop WCAG 2.x ratios for legal compliance.
   - **Focus Not Obscured (2.4.11) & Appearance (2.4.13)**: Set `scroll-padding-top` on `html` so sticky headers never cover focused inputs; ensure `:focus-visible` outlines have `>= 2px` thickness and `>= 3:1` contrast.
   - **Target Size Minimum (2.5.8) & Dragging Alternatives (2.5.7)**: Enforce `>= 24 × 24 CSS px` minimum (`44 × 44px` recommended for touch) and provide click alternatives for drag-and-drop.
   - **Accessible Auth (3.3.8)**: Never block `paste` on password/OTP fields; support password manager `autocomplete` tokens and passkey/magic-link alternatives over cognitive puzzle CAPTCHAs. See [wcag22-criteria-and-apca.md](./references/wcag22-criteria-and-apca.md).
3. **Focus Sovereignty, `inert`, & Live Regions**:
   - Prefer native `<dialog>.showModal()` or apply the HTML `inert` attribute to background siblings during custom overlays, and restore focus to the opener on close.
   - Pre-mount `aria-live="polite"` / `role="status"` regions before updating text so NVDA/VoiceOver reliably announce async updates. Detailed patterns: [aria-widgets-and-focus.md](./references/aria-widgets-and-focus.md).
4. **Forced Colors & Reduced Motion**:
   - Support `@media (prefers-reduced-motion: reduce)` and `@media (forced-colors: active)` (`currentColor` SVGs, `transparent` borders instead of `border: none`).

## 4. Production Failure Modes (Veteran Field Notes)
- **The Dynamic Toast Silence Bug**: Mounting `<div role="status">Saved!</div>` only *after* an API call resolves fails across several screen readers because the live region was not observed prior to mutation. Keep a persistent visually-hidden live-region container mounted at app root and update its text content.
- **The `aria-hidden` Focus Trap**: Putting `aria-hidden="true"` on a background wrapper while leaving `<button>` elements tabbable inside it creates phantom silent tab stops. Use the native `inert` attribute instead—it removes subtrees from both the accessibility tree and keyboard tab order atomically.
- **Placeholder-as-Label Amnesia**: Relying on `placeholder="Email"` fails contrast (`1.4.3`), vanishes the moment the user starts typing (cognitive load), and loses accessible name consistency. Always pair inputs with a real `<label for="...">` and `aria-describedby` for error text.

## 5. Verification Gates (`axe-core` + Playwright + Manual Matrix)
```typescript
import { test, expect } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';

test('WCAG 2.2 AA compliance across states', async ({ page }) => {
  await page.goto('/');
  const results = await new AxeBuilder({ page })
    .withTags(['wcag2a', 'wcag2aa', 'wcag21aa', 'wcag22aa'])
    .analyze();
  expect(results.violations).toEqual([]);
});
```
Gate criteria before sign-off:
- Zero `critical`/`serious` `axe-core` violations across default, modal-open, and validation-error states.
- 100% keyboard walkthrough verified (`Tab`/`Shift+Tab`/`Escape`/`Arrow*`) with visible `:focus-visible` ring at every stop and verified focus restoration on overlay close.
- Output remediation findings grouped by **POUR** (*Perceivable, Operable, Understandable, Robust*) with exact `file:line` diffs.

## 6. Workflow Hooks (`/grill-me`, `/learn`, `/boost`, `/automatic-choose-skills`)
- **`/grill-me`**: Clarify target legal bar first (WCAG 2.2 AA vs AAA, Section 508, EAA), whether complex custom widgets (combobox, data grid, drag-and-drop) exist, and which assistive tech matrix (NVDA/Chrome, VoiceOver/Safari) is in scope.
- **`/learn`**: Capture tricky ARIA state-machine fixes (e.g., `inert` over `aria-hidden`, pre-mounted `aria-live` containers, `scroll-padding-top` for sticky headers) into project rules and `learning_proposal.md`.
- **`/boost`**: Escalate when debugging subtle screen-reader virtual-cursor desyncs, nested roving-tabindex data grids, or canvas/WebGL accessible fallback DOM mirrors.
- **`/automatic-choose-skills`**: Chain `playwright-cli` for live Accessibility Tree `snapshot` audits, `testing-playwright-browser-automation` to bake `@axe-core/playwright` gates into CI, `design-audit` for full-screen visual/CWV review, and `3d` for WebGL canvas fallback labeling.

## 7. Reference Library
- [WCAG 2.2 Criteria & APCA Nuances](./references/wcag22-criteria-and-apca.md) — SC 2.4.11, 2.4.13, 2.5.7, 2.5.8, 3.3.7, 3.3.8, and legal WCAG 2.x vs APCA rules.
- [WAI-ARIA Widgets, `inert` & Live Regions](./references/aria-widgets-and-focus.md) — Native `<dialog>`, focus restoration, live-region pre-mounting, APG keyboard contracts, and `forced-colors`.
