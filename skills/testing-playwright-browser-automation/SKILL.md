---
name: testing-playwright-browser-automation
description: Deterministic end-to-end (E2E) browser test suites and CI automation with Playwright (@playwright/test & Python pytest-playwright): Page Object Models (POM), role-first locators, HAR network mocking (routeFromHAR), worker-isolated auth, CI test sharding with blob reports, visual regression, and WebDriver BiDi compatibility.
---

# Playwright E2E Suites, HAR Mocking & CI Sharding

## 1. Role, Scope & Handoff from `playwright-cli`
- **Domain**: Permanent Zero-Token CI Regression Suites, POM Architecture, Deterministic Network Stubbing & Cross-Browser Verification
- **Crisp Lifecycle Boundary vs. `playwright-cli`**:
  - **Start in `playwright-cli`** when exploring live dev servers interactively, debugging UI flows from the shell, inspecting disk-based YAML accessibility snapshots (4–10× fewer tokens), or running `generate-locator` on unfamiliar DOMs.
  - **Graduate to `testing-playwright-browser-automation`** when compiling verified journeys into permanent, zero-LLM-token `.spec.ts` / `test_*.py` regression gates with Page Object Models, `routeFromHAR` fixtures, visual baselines, and CI `--shard` matrices.
- **Other `/automatic-choose-skills` Handoffs**:
  - Pure logic, component-only, or property-based unit tests -> `testing-unit-test-generation`.
  - Deep WCAG 2.2 AA/AAA `axe-core` & keyboard-trap remediation -> `web-accessibility-wcag`.
  - WebGL/WebGPU canvas rendering checks -> `3d`; JS heap leaks & LCP profiling -> `memory-leak-debugging` / `debug-optimize-lcp`.

## 2. Pre-Suite Interrogation (`/grill-me`)
Lock down E2E architecture constraints one question at a time before scaffolding specs:
1. **Network & Backend Isolation**: *"Should external/backend APIs run against a seeded local server, deterministic `routeFromHAR` snapshots, or selective `page.route()` fault injection?"*
2. **Auth & Worker Isolation**: *"Can parallel workers share a seeded role `storageState`, or does each worker need its own ephemeral tenant/user to avoid state collisions?"*
3. **Browser & Visual Matrix**: *"Which engines run per PR vs. nightly (Chromium only vs. Chromium + Firefox/WebKit BiDi), and are screenshot baselines gated on Linux Docker parity?"*

## 3. Diagnostic Workflow & Live Probe
1. **Probe Local Playwright Setup**:
   ```powershell
   npx playwright --version 2>$null; node -v; git status --short
   Get-ChildItem -Depth 2 -Include "playwright.config.*","*.spec.ts" -ErrorAction SilentlyContinue | Select-Object FullName
   ```
   Check `search_web` for current Playwright release notes (`merge-reports`, `routeFromHAR`, or WebDriver BiDi flags) when upgrading major versions.
2. **Author Accessible Role-First POMs**:
   Encapsulate locators (`getByRole`, `getByLabel`, `getByText` scoped cleanly) inside Page Object classes—ban raw nth-child CSS/XPath chains.
3. **Eliminate Timing Flakiness**:
   Use web-first auto-retrying assertions (`await expect(toast).toBeVisible()`) and wait on explicit network/UI state transitions. **Zero `waitForTimeout()` calls.**
4. **Isolate Network & Scale CI**:
   Mock slow or third-party endpoints via `page.routeFromHAR()`, enable `trace: 'on-first-retry'`, and shard suites horizontally with `--shard=x/y` + `reporter: 'blob'`.

## 4. Veteran Failure Modes & 2026–2040 Invariants
- **Cross-Worker State Collision**: Tests that all log in as `admin@test.local` and mutate the same profile row fail randomly when `fullyParallel: true` scales across 8 CI workers. Partition test data per `testInfo.parallelIndex` or unique UUID prefixes.
- **OS Font-Rendering Screenshot Drift**: Generating visual baselines on macOS/Windows and asserting `toHaveScreenshot()` on Ubuntu CI runners fails on sub-pixel font anti-aliasing. Always generate and verify pixel baselines inside the **pinned Linux Playwright Docker container**.
- **HAR Secret Leakage & Stale Fixtures**: Recording HARs with live `Authorization` headers or production PII leaks secrets into git; scrub auth headers and mark `update: false` in CI.
- **Flakiness Denial (`retries: 5`)**: Cranking retries up hides race conditions (React hydration mismatch, sticky header overlay, unawaited mutations) until production users hit them. Treat every flaky spec as a P0 defect—capture its trace zip and root-cause it.
- **WebDriver BiDi Future-Proofing**: Rely on Playwright's standard `page.route` and locator APIs rather than Chromium-only CDP hacks whenever possible so suites transition cleanly to W3C WebDriver BiDi across browsers.

## 5. Escalation & Capture (`/boost`, `/learn`)
- **Escalate via `/boost`**: Invoke `/boost` for stubborn hydration timing races, multi-tab/popup OAuth flows, Shadow DOM / nested iframe traversal, or intermittent CI-only trace failures.
- **Capture via `/learn`**: Whenever a CI trace reveals a recurring UI race (e.g., animation intercepting clicks or stale SSR ref), encode the guard directly into the shared POM fixture and log the pattern in `learning_proposal.md`.

## 6. Reference Library & Verification Gate
- [pom-and-har-patterns.md](./references/pom-and-har-patterns.md) — Production Page Object Model + Playwright fixture injection, worker-isolated auth `storageState`, `routeFromHAR` + fault-injection stubs, and overlay/hydration guards.
- [ci-sharding-traces-and-bidi.md](./references/ci-sharding-traces-and-bidi.md) — GitHub Actions `--shard=x/y` + `blob` reporter + `merge-reports`, trace inspection, Docker-pinned `toHaveScreenshot`, Python `pytest-playwright` pattern, and WebDriver BiDi notes.

**Verification Gate**:
```bash
npx playwright test --project=chromium --reporter=list
```
Zero `waitForTimeout` calls (`rg -n "waitForTimeout" tests/` returns empty), role/label locators throughout, `trace: 'on-first-retry'` configured, and 100% deterministic pass across parallel workers.
