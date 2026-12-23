# Mutation Testing, Stateful Fakes & Tautology Elimination

## 1. Why 95% Coverage Can Still Equal 0% Confidence
Line coverage measures **execution**, not **assertion**. If a test calls `calculate_tax(100)` and only asserts `assert res is not None`, deleting the entire tax rate formula and returning `0` still passes CI with 100% coverage.

Mutation testing breaks your source code systematically (`>=` -> `>`, `+` -> `-`, `return x` -> `return None`) and checks whether your tests actually fail (**kill the mutant**).

---

## 2. Running Mutation Checks (Targeted by Critical Module)
Never run full-repo mutation across 100k lines in one shot—target high-risk domain modules (billing, authz, parsers, state machines):

### TypeScript / JS (`StrykerJS`)
```bash
# Run Stryker incrementally on modified domain files
npx stryker run --mutate "src/billing/**/*.ts,!src/billing/**/*.test.ts" --incremental
```
Inspect surviving mutants in `reports/mutation/mutation.html` and add boundary assertions for every non-equivalent survivor.

### Python (`mutmut`)
```bash
# Mutate targeted module only
mutmut run --paths-to-mutate=src/billing/pricing.py
mutmut results
mutmut show <survived_id>
```

---

## 3. Fakes vs. Tautological Mocks

| Test Double | Best Use | Classic Failure Mode |
| :--- | :--- | :--- |
| **In-Memory Fake** (e.g., `InMemoryOrderRepo` backed by a `dict`/`Map`) | Repositories, queues, key-value stores | Diverging slightly from real DB uniqueness constraints—mirror unique checks in the fake |
| **Contract Stub** | External HTTP APIs returning fixed error/rate-limit codes (`429`, `503`) | Returning unrealistic minimal JSON missing required fields |
| **Call-Spy (`vi.fn` / `Mock`)** | Verifying side-effect dispatch (e.g., email/audit event emitted once) | Asserting internal helper call order instead of observable outcome |

### Refactoring a Tautological Mock
```python
# ANTI-PATTERN: Tautological (passes even if service skips saving or mutates wrong field)
def test_create_user_bad(mocker):
    repo = mocker.Mock()
    repo.save.return_value = User(id="1", email="a@b.com")
    svc = UserService(repo)
    assert svc.create("a@b.com").email == "a@b.com"

# VETERAN PATTERN: Stateful fake verifies persistence, normalization, and duplicate rejection
def test_create_user_persists_normalized_and_rejects_duplicate():
    repo = InMemoryUserRepo()
    svc = UserService(repo)
    created = svc.create("  ADA@Example.com ")
    assert repo.find_by_email("ada@example.com") == created
    with pytest.raises(DuplicateEmailError):
        svc.create("ada@example.com")
```
