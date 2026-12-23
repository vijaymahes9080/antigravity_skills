# Agent-to-E2E Graduation Pipeline

Never burn LLM tokens re-running identical browser regression flows through an agent. Graduate them once into deterministic, zero-token code:

## 4-Stage Pipeline
1. **Explore & Verify (`playwright-cli`)**:
   - Open target URL (`playwright-cli open http://localhost:3000`).
   - Walk the user journey step-by-step using `snapshot` → ref actions.
   - Verify expected end state via snapshot diff and `screenshot`.
2. **Harvest Durable Locators**:
   - Run `playwright-cli generate-locator <ref>` for every interacted element.
   - Prefer `getByRole`, `getByLabel`, `getByPlaceholder`, or `getByTestId` over CSS/XPath chains.
3. **Compile into Page Object Model (`.spec.ts`)**:
   - Hand off to `testing-playwright-browser-automation`.
   - Wrap selectors in a POM class and replace external flaky APIs with `page.route()` deterministic mocks or recorded HARs.
   - Use web-first auto-waiting assertions (`await expect(locator).toBeVisible()`)—zero `waitForTimeout()`.
4. **Lock Into CI (Zero Tokens Forever)**:
   - Run `npx playwright test --project=chromium --reporter=list` in GitHub Actions with `trace: 'on-first-retry'`.
   - Inspect failures via `gh run view --log-failed` or trace viewer.
