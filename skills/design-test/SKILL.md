---
name: design-test
description: Execute automated visual, interaction, and behavioral tests across user journeys. Use when verifying critical UI flows, responsive layouts, or regression prevention.
---

# Master Design Testing & UI Interaction Verification

## 1. Intended Role & Domain
- **Primary Domain**: UI Component Testing, Visual State Coverage & Interaction Verification
- **Target Roles**: Design Engineer, Frontend QA Engineer
- **Architectural Layer**: Component & View Interaction Layer

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: "test UI states", "write component tests", "verify keyboard navigation", "test responsive layout".
- **Contextual Inferences**: Verifying loading, empty, error, disabled, and focus-visible states of UI components.
- **Explicit Exclusions**:
  - Full-stack E2E backend integration or scraping -> use `/testing-playwright-browser-automation`.
  - Static accessibility/code audit -> use `/design-audit`.
  - Pathological data stress-testing -> use `/frontend-ui-edge-case-testing`.

## 3. Real-Time Execution & Research Workflow

### Step 1 - Component State Matrix Verification
Ensure every interactive component has tests covering:
- **Default & Hover**: Mounts with expected tokens and responds to pointer events.
- **Focus-Visible & Keyboard**: `Tab` / `Shift+Tab` traversal, `Enter`/`Space` activation, `Escape` dismissal.
- **Disabled**: `disabled` attribute, `aria-disabled="true"`, and click suppression.
- **Loading & Error**: Skeleton/spinner dimensions and `aria-invalid="true"` + visible error message.

### Step 2 - Responsive & Modal Focus-Trap Tests
```typescript
test('navigation collapses to menu button below 768px', async ({ page }) => {
  await page.setViewportSize({ width: 375, height: 667 });
  await page.goto('/dashboard');
  await expect(page.getByRole('button', { name: /open navigation menu/i })).toBeVisible();
  await expect(page.getByRole('navigation')).toBeHidden();
});
```

### Step 3 - Execute Test Runner & Live Docs Check
```bash
# Run component/unit tests (Vitest, Jest, or Playwright CT)
npx vitest run 2>$null; npx playwright test 2>$null
git status --short
```
- **Live Docs**: Use `search_web` to verify latest Playwright/Vitest/Testing Library locator APIs or `axe-core` rule configurations.

## 4. Efficiency, Effectiveness & Creativity
- **Role-Based Locators**: Always query by `getByRole`, `getByLabelText`, or `getByText`—never brittle CSS class selectors.
- **State-Driven Assertions**: Assert ARIA attributes (`aria-expanded`, `aria-selected`) alongside visual visibility.

## 5. Verification Gates & Quality Standards
- **100% Pass Rate**: All component and interaction tests pass after final edits.
- **Keyboard Parity**: Every mouse-clickable flow is verified via keyboard-only navigation.

## 6. Anti-Patterns & Edge Cases
- **Anti-Pattern — Snapshot-Only Testing**: Large HTML snapshots break on minor CSS tweaks and miss behavioral regressions; assert semantic roles and states instead.
- **Edge Case — Portal/Modal Focus Return**: Always verify focus returns to the triggering button when a modal/dialog closes.
