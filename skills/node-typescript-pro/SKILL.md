---
name: node-typescript-pro
description: Master Node.js 22/24+ LTS and TypeScript 5.8+ engineering, native type stripping (erasableSyntaxOnly), strict ESM (NodeNext), Zod boundary validation, AbortSignal cancellation, and Vitest/node:test verification.
---

# Node.js 22/24+ & Strict TypeScript Systems Craft

TypeScript gives teams false confidence when interfaces stop at compile time and `JSON.parse()` hands `any` straight into business logic. Across Node 22.18+ and Node 24 LTS, native type stripping removes the build-step tax—so any syntax that emits runtime artifacts (`enum`, namespaces, parameter properties) or any missing `.js` ESM extension breaks execution at boot instead of hiding behind transpilers.

## 1. Boundary Scope & Activation
- **Activate For**: Node.js 22/24+ backend APIs, workers, CLIs, TypeScript 5.x strict configs, native ESM packages, Zod/Valibot runtime contracts, stream pipelines, and Vitest or `node:test` suites.
- **Skip / Hand Off**: React/Next.js UI trees (`react-nextjs-pro`), MCP server protocol scaffolding (`mcp-server-developer`), or Python/JVM/C++ services.

## 2. Veteran Mental Model: Erasable Types at Build, Zero-Trust Schemas at I/O

Because TypeScript vanishes completely when executed by Node's Amaro type stripper (`node src/index.ts`), draw an iron wall at every external input—HTTP bodies, `process.env`, webhook JSON, queue messages. Parse `unknown` through a runtime schema into a discriminated union (`{ ok: true; data: T } | { ok: false; error: DomainError }`) so downstream core modules operate on compiler-guaranteed shapes without `try/catch` guesswork.

## 3. Production War Stories & Failure Modes
1. **Dual-Package Hazard (`ERR_REQUIRE_ESM` & Split Singletons)**: Importing a dependency via both CommonJS `require()` and ESM `import` instantiates two separate module graphs—breaking `instanceof` checks and duplicating database pools or `AsyncLocalStorage` contexts. Commit to `"type": "module"` and `NodeNext`.
2. **Orphan `fetch` Sockets Pinning Event Loops**: Unbounded outbound `fetch()` calls without `AbortSignal.any([reqSignal, AbortSignal.timeout(5000)])` outlive client disconnects and leak sockets during downstream brownouts.
3. **`enum` Crash Under Native Node Execution**: Executing `node server.ts` on Node 22/24 throws `ERR_UNSUPPORTED_TYPESCRIPT_SYNTAX` on `enum` or constructor parameter properties unless `erasableSyntaxOnly: true` enforces `as const` objects and `#private` fields.
4. **Stream `.pipe()` Descriptor Leaks**: Using legacy `src.pipe(gzip).pipe(res)` swallows mid-stream errors and leaves file descriptors open when clients abort mid-download; always use `stream/promises.pipeline()`.

## 4. 2026–2040 Node & TypeScript Standards
- **Zero-Emit Native Execution**: Pair Node 22.18+/24 LTS with `erasableSyntaxOnly: true`, `verbatimModuleSyntax: true`, `noUncheckedIndexedAccess: true`, and `noEmit: true` (or `rewriteRelativeImportExtensions: true` for library builds).
- **Lean Built-Ins Over Micro-Packages**: Reach for `node:crypto`, `node:test`, `node:fs/promises`, native `fetch`, and `AsyncLocalStorage` before installing unmaintained npm wrappers.
- **Supply-Chain Hardening**: Pin lockfiles (`npm ci --ignore-scripts` where feasible) and block high/critical advisories automatically.

```typescript
import { z } from 'zod';

export const Role = { Admin: 'admin', Member: 'member' } as const;
export type Role = (typeof Role)[keyof typeof Role];

export const InviteSchema = z.object({
  email: z.string().email(),
  role: z.enum([Role.Admin, Role.Member]).default(Role.Member),
});

export type InviteResult =
  | { ok: true; inviteId: string }
  | { ok: false; code: 'INVALID_INPUT' | 'UPSTREAM_TIMEOUT'; message: string };
```

## 5. Deep Reference Guides
- Node 22/24 native type stripping, banned non-erasable constructs, and `tsconfig.json` `NodeNext` setup: [references/native-ts-and-esm.md](references/native-ts-and-esm.md)
- Event-loop protection, `AbortSignal`, `stream/promises.pipeline()`, `AsyncLocalStorage`, and graceful shutdown: [references/event-loop-and-resilience.md](references/event-loop-and-resilience.md)

## 6. Verification Gates & Commands
```bash
npx tsc --noEmit
npx vitest run --coverage
npm audit --audit-level=high
```
- **Pass Criteria**: Zero `tsc --noEmit` diagnostics under `strict` + `erasableSyntaxOnly`, zero `any` or `@ts-ignore` escapes, 100% passing Vitest/`node:test` run, and clean high/critical audit status.

## 7. Antigravity Workflow Integration
- **Pre-Code `/grill-me`**: Confirm runtime mode (native Node 22/24 type stripping vs `tsc` emit for npm publishing), `"type": "module"` status, schema validator (Zod/Valibot), and shutdown SLOs before writing handlers.
- **Post-Incident `/learn`**: Document subtle ESM subpath `exports` bugs, ReDoS regex fixes, or libuv handle leaks in `learning_proposal.md` so future Node services inherit the guardrails.
- **Deep `/boost`**: Trigger `/boost` when hunting memory leaks across closure-captured streams, event-loop lag spikes, or cross-package TypeScript generic inference bottlenecks.
- **Cross-Domain `/automatic-choose-skills`**: Hand off Next.js App Router to `react-nextjs-pro`, MCP TypeScript servers to `mcp-server-developer`, and container hardening to `docker-containerization`.
