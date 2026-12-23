# Agent-to-E2E Graduation Pipeline & Hygiene

Never burn LLM tokens re-running identical browser regression flows through an agent. Graduate them once into deterministic, zero-token code.

## 1. 4-Stage Graduation Pipeline
1. **Explore & Verify (`playwright-cli`)**:
   - Open target URL (`playwright-cli open http://localhost:3000`).
   - Walk the user journey step-by-step using `snapshot` -> ref actions across the agreed viewport matrix (`1440x900` desktop + `390x844` mobile).
   - Verify expected end state via YAML snapshot diff and `screenshot`.
2. **Harvest Durable Locators**:
   - Run `playwright-cli generate-locator <ref>` for every interacted element.
   - Prefer `getByRole`, `getByLabel`, `getByPlaceholder`, or `getByTestId` over brittle CSS/XPath chains.
   - Record any React 19 hydration traps or async settle boundaries discovered during exploration directly into Page Object helper methods (e.g., `await expect(submitBtn).toBeEnabled()`).
3. **Compile into Page Object Model (`.spec.ts`)**:
   - Hand off to `testing-playwright-browser-automation`.
   - Wrap selectors in a POM class (`LoginPage`, `CheckoutFlow`) and replace flaky external APIs with deterministic `page.route()` mocks or recorded HAR replays (`page.routeFromHAR(...)`).
   - Use web-first auto-waiting assertions (`await expect(locator).toBeVisible()`)—zero `waitForTimeout()`.
4. **Lock Into CI (Zero Tokens Forever)**:
   - Run `npx playwright test --project=chromium --reporter=list` in GitHub Actions with `trace: 'on-first-retry'`.
   - Inspect failures via `gh run view --log-failed` or trace viewer.

## 2. Deterministic `page.route()` & HAR Graduation Patterns
When graduating an interactive CLI exploration that depends on live backend responses or third-party AI/payment APIs:
- **Record Once, Replay Deterministically**: Capture network fixtures during clean CLI runs (`routeFromHAR('tests/fixtures/api.har', { update: false, notFound: 'abort' })`) so unmocked external calls fail loudly instead of flaking in CI.
- **Normalize Volatile Fields**: Strip or pin dynamic timestamps, nonces, and UUIDs inside `page.route()` interceptors so snapshot assertions and visual diffs stay reproducible across runs.
- **Preserve Real Error Paths**: Graduate at least one negative `page.route('**/api/**', r => r.fulfill({ status: 503, body: '...' }))` test alongside the happy path so error boundaries are proven in CI.

## 3. `storageState` Secret-Scrubbing Hygiene
Browser sessions accumulate live Bearer JWTs, CSRF tokens, session cookies, and `localStorage` PII:
1. **Ephemeral Auth Paths**: Store test `storageState` JSON exclusively under gitignored `.auth/` or `.playwright/` paths (`playwright/.auth/*.json` in `.gitignore`).
2. **Pre-Commit Scrubbing**: Before saving any shared fixture or HAR archive into Git, strip `Authorization`, `Cookie`, `Set-Cookie`, `x-api-key`, and email/phone fields via a small sanitizer pass (`sed`/Python JSON scrub).
3. **Role-Isolated Sessions**: Use distinct named CLI sessions (`--session admin`, `--session viewer`, `--session anon`) rather than reusing one profile across RBAC tests so stale privilege cookies never mask authorization bugs.
