---
name: react-nextjs-pro
description: Architect React 19 and Next.js 15/16 App Router systems with explicit 'use cache', Partial Prerendering (PPR), hardened Server Actions, Suspense streaming, and Core Web Vitals discipline.
---

# React 19 & Next.js 15/16 Full-Stack Architecture

Half the production Next.js incidents I have debugged stem from one mental blind spot: developers assume `'use server'` marks a private helper instead of compiling a **public HTTP POST endpoint**, or they import one convenience barrel file inside a `'use client'` component and ship 400KB of server utilities to mobile browsers.

## 1. Boundary Scope & Activation
- **Activate For**: React 19 apps, Next.js 15/16 App Router architectures, React Server Components (RSC), `'use cache'` + `cacheTag` invalidation, Partial Prerendering (PPR), Server Actions, and TanStack Query hydration.
- **Skip / Hand Off**: Visual design tokens & aesthetic craft (`frontend-craft-design-engineering`), shadcn registry assembly (`frontend-shadcn-component-library`), WCAG remediation (`web-accessibility-wcag`), or live browser verification (`playwright-cli`).

## 2. Veteran Mental Model: Flight Boundary Economics

Every file in an App Router project sits on one side of the **RSC Flight serialization boundary**:
1. **Server Side (`async` RSC + `import 'server-only'`)**: Holds secrets, DB clients, heavy formatters, and direct cache tags; projects minimal safe DTOs downward.
2. **Client Leaves (`'use client'`)**: Only interactive state, browser APIs, `useActionState`, and `useOptimistic`—never raw ORM entities or barrel re-exports.
3. **Static Shell vs. Streaming Holes**: Serve cacheable chrome immediately via PPR, wrapping request-scoped (`cookies()`, `headers()`) components in `<Suspense>` so personalization never blocks First Byte.

## 3. Production War Stories & Failure Modes
1. **Unauthenticated `'use server'` IDOR**: Relying solely on `middleware.ts` or UI visibility lets anyone hit a Server Action directly with `curl` and mutate another tenant's record. Every Server Action must re-authenticate the session, parse with Zod, and verify resource ownership in the query.
2. **`'use cache'` + `cookies()` Explosion**: Next.js 15/16 removed implicit `fetch` caching; placing `cookies()` or `headers()` inside a `'use cache'` scope throws because cached output cannot depend directly on per-request ambient state. Read request context outside and pass deterministic primitives (`orgId`, `locale`) in as arguments.
3. **Hydration Tree Destruction**: Rendering `new Date().toLocaleTimeString()` or checking `window.innerWidth` during the initial client pass triggers React hydration mismatches and flashes fallback trees. Defer client-only measurements to `useEffect` / `useSyncExternalStore` or pass server-formatted props.
4. **Sequential Async Waterfalls**: Awaiting three independent queries linearly inside a top-level `Page` stalls streaming; start promises concurrently (`Promise.all`) or stream child promises via React 19 `use(promise)` inside `<Suspense>`.
5. **Static Export (`output: 'export'`) Deployment Traps**: Deploying Next.js to static hosts like GitHub Pages silently breaks runtime Server Actions, Route Handlers, and default `next/image` optimization. Gate static builds behind `images: { unoptimized: true }`, configurable `basePath`/`trailingSlash`, `export const dynamic = 'force-static'` on `sitemap.ts`/`robots.ts`, and progressive client-side adapters for forms and dynamic dates.

## 4. 2026–2040 React & Next.js Standards
- **Explicit Caching**: Adopt `'use cache'` + `cacheLife(...)` + `cacheTag(...)` (Next.js 15/16 Cache Components) paired with targeted `revalidateTag()` in mutations.
- **Async Request APIs**: Always `await cookies()`, `await headers()`, `await params`, and `await searchParams` in Next.js 15+.
- **React 19 Primitives**: Use `useActionState` for progressive form mutations, `useOptimistic` for instant feedback, React `cache()` for per-request deduplication, and clean pure components ready for React Compiler auto-memoization.

```tsx
import { Suspense } from 'react';
import { cacheLife, cacheTag } from 'next/cache';

async function getTenantMetrics(orgId: string) {
  'use cache';
  cacheLife('minutes');
  cacheTag(`metrics:${orgId}`);
  return db.metrics.findFirst({ where: { orgId }, select: { activeUsers: true } });
}

export default async function OverviewPage({ params }: { params: Promise<{ orgId: string }> }) {
  const { orgId } = await params;
  const metricsPromise = getTenantMetrics(orgId);
  return (
    <Suspense fallback={<div className="h-24 animate-pulse rounded bg-muted" />}>
      <MetricsCard metricsPromise={metricsPromise} />
    </Suspense>
  );
}
```

## 5. Deep Reference Guides
- Explicit `'use cache'` boundaries, Partial Prerendering (PPR), and waterfall elimination: [references/rsc-caching-and-ppr.md](references/rsc-caching-and-ppr.md)
- Hardened 4-step Server Actions, `server-only` DAL isolation, and React 19 mutation hooks: [references/server-actions-and-security.md](references/server-actions-and-security.md)

## 6. Verification Gates & Commands
```bash
npx tsc --noEmit
npm run build
npm audit --audit-level=high
```
- **Pass Criteria**: Zero TypeScript errors, clean `next build` route table (verify unintended dynamic routes haven't disabled static/PPR shells), zero `server-only` import violations, and zero hydration warnings in browser smoke checks.

## 7. Antigravity Workflow Integration
- **Pre-Code `/grill-me`**: Nail down caching strategy (`'use cache'` vs dynamic `<Suspense>`), auth/RBAC enforcement in DAL vs Server Actions, and bundle boundaries before generating routes.
- **Post-Incident `/learn`**: Record tricky hydration mismatches, stale `revalidateTag` keys, or client-bundle bloat discoveries in `learning_proposal.md`.
- **Deep `/boost`**: Escalate to `/boost` when untangling multi-layout streaming stalls, React 19 concurrent transition race conditions, or complex RSC serialization errors.
- **Cross-Domain `/automatic-choose-skills`**: Delegate visual polish to `frontend-craft-design-engineering`, shadcn UI to `frontend-shadcn-component-library`, live E2E/CWV inspection to `playwright-cli`, and a11y audits to `web-accessibility-wcag`.
