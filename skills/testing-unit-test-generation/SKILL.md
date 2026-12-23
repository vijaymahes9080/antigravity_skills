---
name: testing-unit-test-generation
description: Behavior-driven unit test engineering across Python (pytest + Hypothesis + mutmut), TypeScript/JS (Vitest/Jest + fast-check + Stryker), Go, and Java. Eliminates tautological mocks, injects deterministic time/RNG/IO doubles, and verifies test strength via property-based and mutation testing.
---

# Unit Test Engineering, Property-Based & Mutation Testing

## 1. Role, Scope & Handoffs
- **Domain**: Isolated Unit Verification, Test Doubles (Fakes vs. Mocks), Property-Based Testing (PBT) & Mutation Auditing
- **Use This Skill For**: Writing fast, deterministic unit/component tests, refactoring brittle mock-heavy suites, building parameterized boundary matrices, adding `Hypothesis`/`fast-check` invariants, and auditing test rigor with `mutmut` or **Stryker**.
- **Explicit Exclusions & `/automatic-choose-skills` Handoffs**:
  - Live interactive browser exploration & locator discovery -> `playwright-cli`.
  - Permanent multi-page E2E browser suites, HAR mocks & CI sharding -> `testing-playwright-browser-automation`.
  - Isolating an active stack trace or regression before writing tests -> `root-cause-debugging`.
  - Reviewing broader PR logic/security outside test design -> `software-code-review-quality`.

## 2. Test Design Interrogation (`/grill-me`)
Before generating test files, clarify constraints one question at a time:
1. **Risk Surface**: *"Which invariants would cause financial loss, data corruption, or auth bypass if broken—so we apply property-based + mutation testing there first?"*
2. **Test Double Boundary**: *"Should external persistence/APIs use an in-memory fake, a local SQLite/testcontainer instance, or a typed contract stub?"*
3. **Runner & CI Budget**: *"What runner is active (`pytest`, `vitest`, `jest`, `go test`, `junit5`), and must the suite stay strictly offline under <5s?"*

## 3. Diagnostic Workflow & Live Probe
1. **Probe Runner, Config & Coverage Baseline**:
   ```powershell
   Get-ChildItem -Depth 1 -Include "package.json","pyproject.toml","pytest.ini","vitest.config.*","go.mod","pom.xml" -ErrorAction SilentlyContinue | Select-Object Name
   ```
   Check `search_web` if encountering unfamiliar runner flags (e.g., Vitest workspace configs, Stryker incremental mode, or Hypothesis database settings).
2. **Audit Existing Tests Before Adding More**:
   Identify the code's observable public contract (inputs -> outputs, state mutations, domain errors). Refuse to test private helper internals.
3. **Design Layered Assertions**:
   - **Table-Driven Boundaries**: Empty/null, zero/negative, `MAX_SAFE_INTEGER`, Unicode/RTL, duplicate keys, timezone/DST edges.
   - **Deterministic Doubles**: Inject `Clock`, `Rng`, and boundary repositories—never monkeypatch `time.sleep` or hit live networks.
   - **Property-Based Invariants (`Hypothesis` / `fast-check`)**: Round-trip serialization, idempotency (`f(f(x)) == f(x)`), conservation laws, monotonicity.
4. **Audit Test Strength via Mutation Testing (`mutmut` / `Stryker`)**:
   Line coverage lies—100% covered lines with weak assertions (`assert result is not None`) let bugs walk right past CI. Kill surviving mutants on critical modules.

## 4. Veteran Failure Modes & 2026–2040 Invariants
- **Green-CI Tautological Mocks**: Mocking the database query *and* the domain validator, then asserting `expect(mockSave).toHaveBeenCalled()`, proves nothing except that your mock returns what you told it to return. **Mock only at true I/O boundaries; prefer stateful in-memory fakes over call-count spies.**
- **Fragile Implementation Mirroring**: Tests coupled to exact private method calls or exact HTML class names shatter during harmless refactors. Assert observable outputs, state transitions, and accessible ARIA roles.
- **Non-Deterministic Flakes**: Unseeded `Math.random()`, `datetime.now()`, filesystem temp collisions, or unawaited microtasks produce tests that pass locally and flake at midnight UTC on CI. Freeze clocks and inject deterministic seeds.
- **LLM-Generated Happy-Path Padding**: Auto-generated `test_foo_success` blocks that assert `is not None` inflate coverage metrics while missing boundary off-by-ones. Replace weak smoke assertions with exact domain invariants and mutation checks.

## 5. Escalation & Capture (`/boost`, `/learn`)
- **Escalate via `/boost`**: Trigger `/boost` when authoring stateful model-based property tests (e.g., `Hypothesis` `RuleBasedStateMachine` / `fast-check` model commands) or hunting why equivalent/non-equivalent mutants survive in complex state machines.
- **Capture via `/learn`**: Whenever a production bug slips past existing unit tests, encode the missed boundary class (e.g., NaN floats, empty pagination cursors, prototype keys `__proto__`) into `learning_proposal.md` and project test helpers.

## 6. Reference Library & Verification Gate
- [framework-patterns.md](./references/framework-patterns.md) — Production patterns for `pytest` (fixtures, `parametrize`, `Hypothesis`), **Vitest** / React Testing Library + `fast-check`, Go `-race` table tests, and JUnit 5.
- [mutation-and-pbt-guide.md](./references/mutation-and-pbt-guide.md) — `mutmut` & **Stryker** commands, killing surviving mutants, stateful fakes vs. brittle mocks, and deterministic clock/RNG injection.

**Verification Gate**:
- Targeted suite passes deterministically (`pytest <file> -v` / `npx vitest run <file>` / `go test -race ./...`) across repeated runs with zero skipped/relaxed assertions and zero live network or shared-filesystem side effects.
