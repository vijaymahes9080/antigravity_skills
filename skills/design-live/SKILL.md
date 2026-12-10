---
name: design-live
description: Inspect and refine running applications using real-time browser tooling, live DOM inspection, and visual feedback. Use when fine-tuning an active development server or debugging visual quirks.
---

# Master Design Live & Real-Time Browser Refinement

## 1. Intended Role & Domain
- **Primary Domain**: Real-Time Browser UI Debugging & Live Visual Refinement
- **Target Roles**: Design Engineer, Frontend Engineer
- **Architectural Layer**: Running Browser DOM, Computed Styles & Hot-Reload Loop

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: "inspect live app", "debug visual bug in browser", "check localhost UI", "fix layout shift live".
- **Contextual Inferences**: An active local dev server (`localhost:3000`, `5173`, `8080`) is running and exhibiting z-index, overflow, clipping, or responsive bugs.
- **Explicit Exclusions**:
  - Static code compliance without a running server -> use `/design-audit`.
  - Automated headless E2E test suites -> use `/testing-playwright-browser-automation`.
  - Aesthetic evaluation of static mockups -> use `/design-critique`.

## 3. Real-Time Execution & Research Workflow

### Step 1 - Dev Server Health & Route Verification
Confirm the local server is alive and check recent changes before launching browser tooling:
```powershell
# Quick check that the target port is listening
Test-NetConnection -ComputerName localhost -Port 3000 | Select-Object TcpTestSucceeded
git status --short
```
- **Live Docs**: Use `search_web` if encountering framework-specific SSR hydration errors or browser CSS engine quirks.

### Step 2 - Browser Inspection & Console Audit
- Launch `browser_subagent` (or Playwright/DevTools) to navigate to the target route.
- Inspect **Console** for 404s, hydration mismatches, or runtime errors.
- Capture screenshots at **Mobile (`375x667`)** and **Desktop (`1440x900`)** viewports.

### Step 3 - Visual Defect Isolation & Hot-Reload Fix
- **Z-Index / Stacking Context**: Check parent containers for unintended `overflow: hidden`, `transform`, or `isolation: isolate` trapping fixed/sticky elements.
- **Flex/Grid Blowout**: Add `min-w-0` to flex children or `minmax(0, 1fr)` to grid tracks when long text/tables overflow.
- **Apply & Verify**: Edit source CSS/TSX, wait for HMR hot-reload, and re-capture screenshot to confirm the fix.

## 4. Efficiency, Effectiveness & Creativity
- **Viewport Bisection**: Test `375px` and `1440px` first—90% of responsive bugs surface at the extremes.
- **Honest Tooling Fallback**: If browser subagent tooling is unavailable or the dev server is offline, state clearly what was verified statically and what requires live runtime validation.

## 5. Verification Gates & Quality Standards
- **Zero Console Errors**: No uncaught exceptions or failed asset requests on the target route.
- **Zero Horizontal Overflow**: `document.documentElement.scrollWidth <= window.innerWidth` at both `375px` and `1440px`.
- **Visual Confirmation**: Post-fix screenshot confirms the layout/stacking defect is resolved.

## 6. Anti-Patterns & Edge Cases
- **Anti-Pattern — Blind `z-index: 99999`**: Always diagnose the stacking context root rather than escalating `z-index` values.
- **Edge Case — SSR Hydration Mismatch**: If layout flickers on load, check for `window`/`localStorage` reads during initial render.

## Master-Level Verification Gates
- **Zero-Console-Error Gate**: Confirm no runtime errors, hydration mismatches, or failed network requests in the live browser console.
- **Responsive & Interactive Gate**: Verify layout stability (CLS), focus states, and interactive transitions across mobile (`375px`) and desktop (`1440px`) viewports.

## Anti-Patterns to Avoid
- **Blind CSS Edits**: Guessing layout fixes without inspecting computed styles and bounding boxes in the live DOM.
