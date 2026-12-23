---
name: node-typescript-pro
description: Modern Node.js 22+ and TypeScript 5+ full-stack and backend engineering, native ESM modules, strict type-safety, Vitest unit testing, and high-performance async workflows.
---

# Master Node.js & TypeScript Engineering

## 1. Intended Role & Domain
- **Primary Domain**: Software Development & Backend/Full-Stack Engineering
- **Target Roles**: Node.js Developer, TypeScript Engineer, Full-Stack Developer
- **Architectural Layer**: Layer 2 (Specialized Technical Skills)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: `"node.js"`, `"typescript"`, `"modern node"`, `"vitest"`, `"fastify"`, `"express typescript"`, `"strict typescript"`.
- **Contextual Inferences**: Repositories containing `package.json`, `tsconfig.json`, or `.ts`/`.mts` source files.
- **Chained Predecessors**: `task-decomposition`, `repo-audit`.
- **Explicit Exclusions**:
  - Python, Go, Java, or non-JS/TS backend projects.
  - Pure browser HTML/CSS tasks with no Node.js runtime.

## 3. Real-Time Execution & Research Workflow
1. **Live Docs, CVE & Runtime/Config Inspection**:
   - Use `search_web` to verify latest Node.js LTS APIs, TypeScript 5.x compiler flags, or npm package CVEs before adding dependencies.
   ```bash
   node -v && npm -v && npx tsc --version
   npm audit --audit-level=high
   ```
   - Verify `"type": "module"` in `package.json` and `"strict": true`, `"target": "ES2022"`, `"moduleResolution": "NodeNext"` in `tsconfig.json`.
2. **Schema & Contract Definition**:
   - Define runtime-validated domain schemas with Zod (`z.infer<typeof Schema>`) so types and validation never drift.
3. **Async I/O & Built-in Modules**:
   - Use `node:` prefixes (`node:fs/promises`, `node:path`, `node:crypto`, `node:stream`), native `fetch`, and `AbortController` for cancellable async operations.
4. **Controller / Service / Repository Layering**:
   - Keep HTTP handlers thin; validate input at the boundary, delegate to typed services, and return structured errors.

```typescript
import { z } from 'zod';
import { type Request, type Response } from 'express';

export const UserCreateSchema = z.object({
  username: z.string().min(3).max(30),
  email: z.string().email(),
  role: z.enum(['admin', 'user', 'guest']).default('user'),
});

export type UserCreateInput = z.infer<typeof UserCreateSchema>;

export async function createUserHandler(req: Request, res: Response): Promise<void> {
  const parsed = UserCreateSchema.safeParse(req.body);
  if (!parsed.success) {
    res.status(400).json({ error: 'Validation failed', details: parsed.error.format() });
    return;
  }
  const user = await userService.create(parsed.data);
  res.status(201).json(user);
}
```

## 4. Efficiency, Effectiveness & Creativity
- **Zero-`any` Discipline**: Use `unknown` with Zod or type guards instead of `any` or `@ts-ignore`.
- **Native Test Runner / Vitest**: Use `vitest run` for fast parallel unit/integration tests with built-in TypeScript support.
- **Discriminated Unions for Domain Results**: Model service outcomes as `{ ok: true; data: T } | { ok: false; error: AppError }` instead of throwing untyped exceptions across async boundaries.

## 5. Verification Gates & Quality Standards
- **Type-Check Gate**:
  ```bash
  npx tsc --noEmit
  ```
- **Test & Lint Gate**:
  ```bash
  npx vitest run --coverage
  ```
  All type checks and unit tests must pass with zero `any` leaks.

## 6. Anti-Patterns & Edge Cases
- **Anti-Pattern**: Downgrading `tsconfig.json` `strict` mode to silence compiler errors.
- **Anti-Pattern**: Unbounded regexes on untrusted input (ReDoS) or recursive object merges without `Object.hasOwn()` (Prototype Pollution).
- **Edge Case**: `ERR_REQUIRE_ESM` under `NodeNext`—ensure relative ESM imports use `.js` extensions in TypeScript source.

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Types at Compile Time, Schemas at Runtime**: Pair strict TypeScript (`strict`, `noUncheckedIndexedAccess`) with runtime validators (Zod/Valibot) at every API, env, and queue boundary.
- **Event-Loop & Memory Discipline**: Use native ESM, bounded concurrency, AbortSignals for cancellation, streaming for large payloads, and clean shutdown handlers.
- **Zero Dependency Bloat**: Prefer modern built-in Node APIs (`fetch`, `node:test`, `crypto`, `util`) before pulling fragile micro-packages.
