# Node.js 22/24 Native Type Stripping, `erasableSyntaxOnly` & ESM

## 1. Zero-Build Execution Rules (Node 22.18+ & Node 24 LTS)

Node.js executes `.ts` files natively via type stripping (`node src/server.ts`) without `ts-node` or `tsx` by replacing erasable type annotations with whitespace. However, Node performs **zero static type checking** at runtime—`tsc --noEmit` in CI remains mandatory.

### Syntax Banned Under `erasableSyntaxOnly: true` (TypeScript 5.8+)
Any construct that emits runtime JavaScript crashes Node's native stripper. Replace them cleanly:

| Banned Construct | Modern Erasable Replacement |
| :--- | :--- |
| `enum Role { Admin = 'ADMIN' }` | `export const Role = { Admin: 'ADMIN' } as const; export type Role = (typeof Role)[keyof typeof Role];` |
| `constructor(private readonly db: Db)` | Explicit private field `#db: Db; constructor(db: Db) { this.#db = db; }` |
| `namespace Utils { ... }` | Standard ESM module exports (`export function ...`) |
| `import Foo = require('./foo')` | Standard ESM `import` / `import type` |

## 2. Reference `tsconfig.json` for Native Node ESM

```json
{
  "compilerOptions": {
    "target": "ES2024",
    "module": "NodeNext",
    "moduleResolution": "NodeNext",
    "strict": true,
    "noUncheckedIndexedAccess": true,
    "exactOptionalPropertyTypes": true,
    "erasableSyntaxOnly": true,
    "verbatimModuleSyntax": true,
    "rewriteRelativeImportExtensions": true,
    "noEmit": true
  }
}
```
- **Why `noUncheckedIndexedAccess: true`**: Indexing `arr[0]` or `record[key]` returns `T | undefined`, preventing silent runtime `TypeError: Cannot read properties of undefined` crashes.
- **Why `verbatimModuleSyntax: true`**: Forces `import type { User } from './types.js'` so Node's type stripper removes type-only imports without leaving broken runtime ESM imports.

## 3. Dual-Package & ESM Resolution Traps

- Always set `"type": "module"` in `package.json` and use explicit `node:` specifiers (`node:fs/promises`, `node:crypto`, `node:test`).
- **Dual-Package Hazard**: Avoid importing the same library via both `require()` and `import` in mixed monorepos; CJS and ESM load separate module instances, duplicating singletons (DB pools, `AsyncLocalStorage` instances, `instanceof` checks).
- **Subpath Exports (`exports`)**: For publishable packages, expose explicit `"exports"` maps with `"types"` before `"default"` in `package.json` rather than leaking internal `src/` paths.
