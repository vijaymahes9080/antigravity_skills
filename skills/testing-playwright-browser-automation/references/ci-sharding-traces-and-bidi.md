# CI Sharding, Blob Reports, Visual Baselines & BiDi

## 1. Playwright Config for Local + Sharded CI
```typescript
// playwright.config.ts
import { defineConfig, devices } from '@playwright/test';

export default defineConfig({
  testDir: './tests/e2e',
  fullyParallel: true,
  forbidOnly: !!process.env.CI,
  retries: process.env.CI ? 1 : 0, // Keep low; investigate every retry via trace
  reporter: process.env.CI ? 'blob' : [['html', { open: 'never' }]],
  use: {
    baseURL: process.env.BASE_URL ?? 'http://127.0.0.1:3000',
    trace: 'on-first-retry',
    screenshot: 'only-on-failure',
    video: 'retain-on-failure',
  },
  projects: [
    { name: 'chromium', use: { ...devices['Desktop Chrome'] } },
    { name: 'firefox', use: { ...devices['Desktop Firefox'] } },
  ],
});
```

### Merging Sharded Blob Reports in GitHub Actions
Run N parallel jobs with `npx playwright test --shard=${{ matrix.shardIndex }}/${{ matrix.shardTotal }}`, upload each `blob-report/` artifact, then merge into one unified HTML + trace dashboard:
```bash
npx playwright merge-reports --reporter html ./all-blob-reports
```

---

## 2. Debugging Failures via Trace Zip (Zero Guesswork)
When CI fails, download the trace archive or inspect failed run logs (`gh run view --log-failed`) and open the time-traveling DOM/network timeline:
```bash
npx playwright show-trace test-results/checkout-fails-chromium/trace.zip
```
Always inspect **Actionability logs** ("waiting for element to be stable / obscured by backdrop") instead of adding `waitForTimeout`.

---

## 3. Visual Regression Hygiene
- Pin visual snapshot generation to the exact Linux Playwright container matching CI (`mcr.microsoft.com/playwright:v1.52.0-noble` or project version).
- Mask dynamic timestamps/avatars so harmless clock ticks do not fail pixel diffs:
  ```typescript
  await expect(page.getByRole('main')).toHaveScreenshot('dashboard.png', {
    mask: [page.getByTestId('live-clock')],
    maxDiffPixelRatio: 0.01,
  });
  ```

---

## 4. Python `pytest-playwright` Quick Pattern & WebDriver BiDi
For Python codebases (e.g., FastAPI/Django full-stack repos), use `pytest-playwright` rather than raw ad-hoc scripts:
```python
from playwright.sync_api import Page, expect

def test_creates_item(page: Page, live_server_url: str) -> None:
    page.goto(live_server_url)
    page.get_by_label("Item title").fill("Widget Alpha")
    page.get_by_role("button", name="Add").click()
    expect(page.get_by_role("listitem")).to_contain_text("Widget Alpha")
```
- **WebDriver BiDi Readiness**: Playwright uses WebDriver BiDi for modern cross-browser instrumentation (notably Firefox). Stick to standard `page.route()`, `page.on('console')`, and web-first `expect(locator)` assertions rather than Chromium-only CDP sessions (`client.send(...)`) unless specifically testing Chrome DevTools internals.
