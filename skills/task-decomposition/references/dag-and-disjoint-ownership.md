# DAG Scheduling & Disjoint File Ownership Reference

## 1. Stage Specification & Ownership Matrix Template
Use this exact tabular contract whenever decomposing multi-file or multi-agent work:

| Stage | Parallel Lane | Depends On | Owned Write Scope (Disjoint) | Deliverable | Executable Exit Gate |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **S0** | Sequential | — | `src/contracts/billing.ts`, `migrations/004_*.sql` | Frozen types & additive DDL | `npx tsc --noEmit` |
| **S1** | Lane A | `S0` | `src/billing/domain/**`, `tests/billing/*.test.ts` | Pure pricing & ledger domain logic | `npx vitest run tests/billing` |
| **S2** | Lane B | `S0` | `src/adapters/stripe/**`, `tests/stripe/*.test.ts` | Idempotent payment webhook adapter | `npx vitest run tests/stripe` |
| **S3** | Join Gate | `S1`, `S2` | `src/api/checkout.ts`, `tests/integration/checkout.test.ts` | Wired vertical slice + E2E check | `npx vitest run` |

**Rule**: Notice `S1` and `S2` execute in parallel because their write sets (`src/billing/domain/**` vs. `src/adapters/stripe/**`) have **zero intersection**, while both read the frozen `S0` contract.

---

## 2. Mermaid Execution DAG Pattern
```mermaid
flowchart LR
  S0["S0: Contracts & Additive Schema"] --> S1["S1: Domain Logic (Lane A)"]
  S0 --> S2["S2: External Adapter (Lane B)"]
  S1 --> S3["S3: API Wiring & Integration Gate"]
  S2 --> S3
```

---

## 3. Breaking Cyclic Dependencies Before Execution
If Module `A` imports Module `B` and `B` imports `A`, parallel decomposition will deadlock:
1. **Extract Shared Contract (`S0`)**: Move shared types/events/interfaces into a zero-dependency `contracts/` or `ports.py` file.
2. **Invert Control**: Have both `A` and `B` depend inward on the contract; bind concrete implementations only in the final composition root (`S3`).

---

## 4. Stage Exit Readiness Checklist
- [ ] Can `S_i` be committed and reverted independently without leaving broken imports?
- [ ] Does `S_i` stay under ~300–500 net lines changed so review remains sharp?
- [ ] Are shared config/barrel files (`index.ts`, `pyproject.toml`, `routes.ts`) either frozen in `S0` or assigned exclusively to the `Join` stage?
- [ ] Does the exit gate actually execute the new code path rather than just running lint?
