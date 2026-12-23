# AI-Slop, Concurrency & Migration Review Field Guide

## 1. High-Frequency AI-Slop Signatures in 2026+ PRs

| Slop Signature | Why It Breaks Production | Concrete Review Replacement |
| :--- | :--- | :--- |
| **Silent Fallback Swallowing** (`catch { return []; }`) | Masks DB outages or auth errors as "no data" in UI; destroys incident telemetry | Propagate typed error or rethrow after structured log + metric increment |
| **Type Cast Escapes** (`payload as unknown as User`) | Bypasses compile-time schema drift checks; causes runtime `undefined` crashes | Parse untrusted boundary data with Zod / Pydantic / Valibot |
| **Mirror-State `useEffect`** | Causes extra render pass, stale state flicker, and race conditions | Derive values directly during render (`const fullName = ...`) |
| **Unbounded `Promise.all(items.map(...))`** | Fires 10,000 concurrent DB/API calls at once, exhausting sockets and triggering 429s | Cap concurrency with `p-limit` / semaphore (`concurrency: 10`) |
| **Tautological Mock Tests** | Asserts `mockRepo.save` was called with mock input; passes even when SQL is broken | Test against real in-memory/testcontainer DB or assert actual domain state change |

---

## 2. Database Migration & Lock-Safety Traps
Review every SQL/Prisma/Alembic/Flyway migration as a `Blocker` risk until proven safe:
1. **AccessExclusiveLock Stalls**: `ALTER TABLE orders ADD COLUMN ... DEFAULT ...` (in older engines or volatile defaults) or `CREATE INDEX` without `CONCURRENTLY` blocks all reads and writes while scanning millions of rows.
   - **Fix**: Set `SET lock_timeout = '2s';` at the top of migrations and use `CREATE INDEX CONCURRENTLY` (outside a transaction block).
2. **Non-Null Without Backfill**: Adding `NOT NULL` directly fails on existing rows or locks the table.
   - **Fix**: Add nullable -> backfill in batches -> add `CHECK (... IS NOT NULL) NOT VALID` -> `VALIDATE CONSTRAINT` -> promote to `NOT NULL`.
3. **Destructive Column Drops**: Dropping or renaming a column in the same PR as code removal crashes running N-1 pods during rolling deployment.
   - **Fix**: Expand-and-contract across two deploys (stop reading/writing in Release 1; drop column in Release 2).

---

## 3. Concurrency & Non-Atomic Check-Then-Act
Watch closely for check-then-act sequences separated across an `await` or network boundary:
```typescript
// BLOCKER: Race condition (two parallel requests both read balance >= amount)
const acct = await db.accounts.findUnique({ where: { id } });
if (acct.balance < amount) throw new InsufficientFunds();
await db.accounts.update({ where: { id }, data: { balance: acct.balance - amount } });

// FIX: Atomic conditional update inside DB engine
const updated = await db.$executeRaw`
  UPDATE accounts SET balance = balance - ${amount}
  WHERE id = ${id} AND balance >= ${amount}
`;
if (updated === 0) throw new InsufficientFunds();
```

---

## 4. Promoting Repeated Review Comments to Semgrep (`/learn`)
Whenever you catch a bug pattern twice in PR reviews, codify it so reviewers never check it manually again:

```yaml
# .semgrep/no-unbounded-fetch.yml
rules:
  - id: require-fetch-timeout-signal
    languages: [typescript, javascript]
    severity: ERROR
    message: "External fetch() must pass AbortSignal.timeout(...) to prevent hung workers."
    patterns:
      - pattern: fetch($URL)
      - pattern-not: fetch($URL, { ..., signal: ... })
```
Run in CI: `semgrep --config .semgrep/ --error`.
