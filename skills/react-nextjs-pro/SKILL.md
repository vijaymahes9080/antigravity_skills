---
name: react-nextjs-pro
description: Modern React 19 and Next.js 15 App Router architecture, React Server Components (RSC), Server Actions, TanStack Query, optimistic UI updates, streaming SSR, and edge performance.
---

# Master React 19 & Next.js 15 Engineering

## 1. Intended Role & Domain
- **Primary Domain**: Web Engineering & Full-Stack React Architecture
- **Target Roles**: Frontend Developer, React Engineer, Full-Stack Web Engineer
- **Architectural Layer**: Layer 2 (Specialized Technical Skills)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: `"react"`, `"next.js"`, `"nextjs 15"`, `"react server components"`, `"rsc"`, `"server actions"`, `"tanstack query"`, `"app router"`.
- **Contextual Inferences**: Repositories with `next.config.*`, `app/` or `src/app/` directory, React 18/19 dependencies.
- **Chained Predecessors**: `task-decomposition`, `design-systems-engineer`.
- **Explicit Exclusions**:
  - Mobile Flutter or native Swift/Kotlin applications.
  - Legacy jQuery or AngularJS 1.x without React.

## 3. Real-Time Execution & Research Workflow
1. **Live Docs, CVE & App Router Inspection**:
   - Use `search_web` to verify latest Next.js 15 / React 19 breaking changes (e.g., async `cookies()`/`headers()`/`params`) and check for framework CVEs.
   ```bash
   node -e "const p=require('./package.json'); console.log({next:p.dependencies?.next, react:p.dependencies?.react})"
   npm audit --audit-level=high
   ```
2. **Server vs. Client Boundary Decomposition**:
   - Keep data fetching, database queries, and secret-dependent logic in Server Components (`async` components) with `import 'server-only'` in data-access modules.
   - Restrict `'use client'` to leaf interactive components (`useState`, `useEffect`, event handlers).
3. **Server Actions & Mutations**:
   - Validate all `FormData`/payloads with Zod inside `'use server'` actions, authenticate the session first, mutate, and call `revalidatePath()` or `revalidateTag()`.
4. **Streaming & Optimistic UI**:
   - Wrap slow async fetches in `<Suspense fallback={<Skeleton />}>` and avoid request waterfalls by starting promises in parallel (`Promise.all()`).
   - Use React 19 `useOptimistic` for instant mutation feedback.

```tsx
import { Suspense } from 'react';
import { revalidatePath } from 'next/cache';
import { z } from 'zod';

const UpdateSchema = z.object({ name: z.string().min(1).max(80) });

export async function updateItemAction(formData: FormData) {
  'use server';
  const parsed = UpdateSchema.safeParse({ name: formData.get('name') });
  if (!parsed.success) return { success: false, error: 'Invalid input' };
  await db.item.update({ where: { id: 1 }, data: { name: parsed.data.name } });
  revalidatePath('/dashboard');
  return { success: true };
}

export default async function DashboardPage() {
  const dataPromise = db.item.findMany();
  return (
    <main className="p-8">
      <h1 className="text-2xl font-bold">Dashboard</h1>
      <Suspense fallback={<div className="animate-pulse h-32 bg-gray-200 rounded" />}>
        <ItemList dataPromise={dataPromise} />
      </Suspense>
    </main>
  );
}
```

## 4. Efficiency, Effectiveness & Creativity
- **Zero-Waterfall Streaming**: Pass unawaited promises from Server Components into `<Suspense>`-wrapped children (`use(dataPromise)` in React 19) so the shell renders immediately.
- **Metadata & Edge SEO**: Export `generateMetadata()` for dynamic OpenGraph and canonical tags.
- **Route-Group Isolation**: Use `(marketing)` vs `(app)` route groups to keep heavy dashboard layouts and auth providers out of public landing-page bundles.

## 5. Verification Gates & Quality Standards
- **Type-Check & Production Build Gate**:
  ```bash
  npx tsc --noEmit && npm run build
  ```
  Verify zero hydration warnings, zero client-bundle leaks of server-only modules, and clean `next build` output.

## 6. Anti-Patterns & Edge Cases
- **Anti-Pattern**: Importing database clients or non-`NEXT_PUBLIC_` env vars into `'use client'` components.
- **Edge Case**: `Hydration failed` mismatch—never render `Date.now()`, `Math.random()`, or `window.innerWidth` during the initial SSR pass; defer to `useEffect` or pass deterministic props from the server.

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Server-First Mental Model**: Push data fetching, secrets, and heavy dependencies to React Server Components; keep `'use client'` islands small and interactive.
- **Predictable State & Streaming**: Use Suspense boundaries for progressive streaming, server actions with strict input validation/authz, and optimistic updates with clean rollback.
- **Core Web Vitals Discipline**: Budget JS bundles ruthlessly, prioritize LCP media, eliminate CLS with reserved dimensions, and guard against unnecessary client waterfalls.
