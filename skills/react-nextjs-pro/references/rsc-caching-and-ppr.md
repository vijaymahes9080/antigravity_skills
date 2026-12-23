# Next.js 15/16 Explicit Caching (`'use cache'`), PPR & Streaming

## 1. Explicit Cache Components (`'use cache'`)

Next.js 15/16 replaced implicit `fetch` caching with opt-in caching via the `'use cache'` directive (enabled with `cacheComponents: true` in `next.config.ts`).

### Hard Rules for `'use cache'`
1. **No Dynamic Request APIs Inside**: Calling `cookies()`, `headers()`, or reading `searchParams` directly inside a `'use cache'` scope throws a runtime/build error. Read request-scoped inputs **outside** and pass deterministic primitives (`tenantId`, `locale`, `userId`) as arguments.
2. **All Arguments Become Cache Keys**: Never pass unserializable objects, DB clients, or high-entropy timestamps into a cached function—every distinct argument tuple creates a separate cache entry.
3. **Tag and Bound Every Cache Entry**:
   ```tsx
   import { cacheLife, cacheTag } from 'next/cache';

   export async function getCatalogSummary(orgId: string) {
     'use cache';
     cacheLife('minutes');
     cacheTag(`catalog:${orgId}`);
     return db.product.findMany({ where: { orgId }, select: { id: true, name: true, priceCents: true } });
   }
   ```
   Invalidate cleanly on mutation with `revalidateTag(\`catalog:${orgId}\`)`.

## 2. Partial Prerendering (PPR) & Waterfall Elimination

- **Static Shell + Dynamic Holes**: Keep outer layouts and navigation cacheable so CDN/edge serves the shell immediately, while wrapping user-specific widgets (`<UserBadge />`, `<CartCount />`) in `<Suspense fallback={<Skeleton />}>`.
- **Parallel Data Initiation**: Kick off independent fetches simultaneously (`const userPromise = getUser(); const statsPromise = getStats();`) or pass promises directly to child components consuming them with React 19 `use(promise)` inside `<Suspense>`.
- **Deduplicate Per-Request Lookups**: Wrap auth/session or `getCurrentOrg()` calls in React's `cache()` so multiple Server Components in the same render pass hit the DB only once.

## 3. React 19 Client Ergonomics & Bundle Hygiene

- **Keep `'use client'` at the Leaves**: Never wrap an entire page layout in `'use client'` just for a theme toggle or modal; pass Server Components as `children` slots into thin client wrappers.
- **Avoid Barrel Re-Exports (`index.ts`)**: Deep icon/component barrels defeat tree-shaking and inflate RSC/client chunks; import leaf modules or configure `optimizePackageImports` in `next.config.ts`.
- **Hydration Determinism**: Never branch on `typeof window !== 'undefined'`, `Date.now()`, or `Math.random()` during initial render. Pass server-computed timestamps/locales or render client-only widgets inside `useEffect` / `useSyncExternalStore`.
