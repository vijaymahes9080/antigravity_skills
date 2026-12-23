# Server Actions, Auth Boundaries & Client Mutation Flows

## 1. The Public-Endpoint Reality of `'use server'`

Every exported `'use server'` function compiles into a publicly reachable HTTP `POST` endpoint. Next.js's Origin/Host check and encrypted action IDs prevent casual CSRF, **not** unauthorized direct invocation via `curl` or modified client payloads.

### Mandatory 4-Step Server Action Guardrail
```ts
'use server';

import { revalidateTag } from 'next/cache';
import { z } from 'zod';
import { getSession } from '@/lib/auth';
import { db } from '@/lib/db';

const RenameProjectSchema = z.object({
  projectId: z.string().uuid(),
  title: z.string().trim().min(2).max(80),
});

export type ActionResult = { ok: true } | { ok: false; error: string };

export async function renameProjectAction(_prev: ActionResult | null, formData: FormData): Promise<ActionResult> {
  // 1. Authenticate caller inside the action (never trust middleware alone)
  const session = await getSession();
  if (!session?.userId) {
    return { ok: false, error: 'Unauthorized' };
  }

  // 2. Validate untrusted FormData/arguments with Zod
  const parsed = RenameProjectSchema.safeParse({
    projectId: formData.get('projectId'),
    title: formData.get('title'),
  });
  if (!parsed.success) {
    return { ok: false, error: 'Invalid project details' };
  }

  // 3. Enforce resource ownership / RBAC (IDOR defense)
  const updated = await db.project.updateMany({
    where: { id: parsed.data.projectId, ownerId: session.userId },
    data: { title: parsed.data.title },
  });
  if (updated.count === 0) {
    return { ok: false, error: 'Project not found or forbidden' };
  }

  // 4. Invalidate tagged caches and return safe DTO
  revalidateTag(`project:${parsed.data.projectId}`);
  return { ok: true };
}
```

## 2. Data Access Layer (DAL) & Secret Isolation

- Add `import 'server-only';` at the top of every DB, secret, or internal service module so accidental imports into `'use client'` files fail at build time.
- **Never Rely Solely on `middleware.ts` for Auth**: Middleware runs at routing edge and can be bypassed in misconfigured rewrites/internal forwards. Enforce session + RBAC inside every DAL query and Server Action.
- **DTO Projection Over Raw ORM Models**: Map DB rows to minimal public DTOs before returning from Server Components or Server Actions—never pass raw ORM entities (which may contain `passwordHash`, `apiToken`, or internal flags) across the RSC Flight boundary.

## 3. React 19 `useActionState` & `useOptimistic`

- Pair Server Actions returning structured `{ ok, error }` results with `useActionState(renameProjectAction, null)` for zero-boilerplate pending flags and accessible inline validation errors.
- Use `useOptimistic` for instant perceived responsiveness on toggles/comments; because optimistic state automatically reconciles when the transition finishes, avoid manual rollback flags.
