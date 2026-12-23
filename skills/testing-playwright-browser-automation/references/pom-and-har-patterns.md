# POM Fixtures, Worker Auth Isolation & HAR Mocking

## 1. Fixture-Injected Page Object Model (Playwright Best Practice)
Bind Page Objects via `test.extend` rather than instantiating `new LoginPage(page)` inside every test body:

```typescript
// tests/e2e/pages/dashboard.page.ts
import { type Page, type Locator, expect } from '@playwright/test';

export class DashboardPage {
  readonly heading: Locator;
  readonly createBtn: Locator;
  readonly statusAlert: Locator;

  constructor(private readonly page: Page) {
    this.heading = page.getByRole('heading', { name: /projects/i });
    this.createBtn = page.getByRole('button', { name: /new project/i });
    this.statusAlert = page.getByRole('status');
  }

  async goto() {
    await this.page.goto('/dashboard');
    await expect(this.heading).toBeVisible();
  }

  async createProject(name: string) {
    await this.createBtn.click();
    await this.page.getByLabel(/project name/i).fill(name);
    await this.page.getByRole('button', { name: /^create$/i }).click();
    await expect(this.statusAlert).toContainText(name);
  }
}
```

```typescript
// tests/e2e/fixtures.ts
import { test as base } from '@playwright/test';
import { DashboardPage } from './pages/dashboard.page';

export const test = base.extend<{ dashboardPage: DashboardPage }>({
  dashboardPage: async ({ page }, use) => {
    await use(new DashboardPage(page));
  },
});
export { expect } from '@playwright/test';
```

---

## 2. Worker-Isolated Auth (`storageState`) Without State Races
Never reuse one mutable user across parallel workers if tests edit account settings or delete records:

```typescript
// tests/e2e/fixtures.ts (worker-scoped auth setup)
export const test = base.extend<object, { workerStorageState: string }>({
  workerStorageState: [async ({ browser }, use, workerInfo) => {
    const id = workerInfo.parallelIndex;
    const statePath = `.auth/worker-${id}.json`;
    const context = await browser.newContext();
    const page = await context.newPage();

    await page.goto('/login');
    await page.getByLabel('Email').fill(`e2e-worker-${id}@example.test`);
    await page.getByLabel('Password').fill(process.env.E2E_TEST_PASSWORD!);
    await page.getByRole('button', { name: 'Sign in' }).click();
    await page.waitForURL('**/dashboard');

    await context.storageState({ path: statePath });
    await context.close();
    await use(statePath);
  }, { scope: 'worker' }],

  storageState: ({ workerStorageState }, use) => use(workerStorageState),
});
```
*(Add `.auth/` to `.gitignore` so session cookies never enter git.)*

---

## 3. Deterministic HAR Recording & Fault Injection
Replay recorded API traffic offline in <5s, while overriding specific routes to test error banners:

```typescript
test.beforeEach(async ({ page }) => {
  // Replay recorded JSON payloads deterministically; never auto-update in CI
  await page.routeFromHAR('./tests/e2e/hars/projects.har', {
    url: '**/api/v1/**',
    update: false,
  });
});

test('shows retry banner when backend returns 503', async ({ page, dashboardPage }) => {
  // Route registered AFTER routeFromHAR takes precedence for targeted fault injection
  await page.route('**/api/v1/projects', (route) =>
    route.fulfill({ status: 503, contentType: 'application/problem+json', body: '{"title":"Unavailable"}' }),
  );
  await dashboardPage.goto();
  await expect(page.getByRole('alert')).toContainText(/unavailable/i);
});
```
