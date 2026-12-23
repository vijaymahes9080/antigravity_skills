# Delta Debugging, `git bisect` & OpenTelemetry RCA Playbook

## 1. Automated `git bisect` in $O(\log N)$ Steps
Never manually read 80 commits when a regression has a known good baseline:

```bash
# Start binary search between HEAD (broken) and known-good tag/SHA
git bisect start HEAD v2.14.0

# Run a single deterministic test automatically across every midpoint
git bisect run pytest tests/test_checkout.py -k "test_tax_rounding"

# Inspect the exact culprit commit, then ALWAYS reset cleanly
git bisect reset
```
*Tip*: If the repo needs a build step per midpoint, wrap `npm run build && npm test -- -t "..."` in a one-line script returning exit code `0` (good), `1` (bad), or `125` (skip unbuildable commit).

---

## 2. Stochastic Delta Debugging (`ddmin`) for Flaky Concurrency
Standard `ddmin` halves an input or event set assuming failures are deterministic. Concurrency bugs fail probabilistically ($p < 1$).

### Reduction Protocol
1. **Define Failure Oracle**: A predicate matching an anomalous status, invariant violation, or OpenTelemetry span error/latency threshold.
2. **Statistical Trial Budget**: Evaluate each candidate subset over $N$ trials (e.g., $N = 20$–$50$ parallel runs). A subset counts as "reproducing" if failure frequency meets threshold (or occurs $\ge 1$ time).
3. **Shrink Event / Request Vector**:
   - Start with 100 recorded concurrent requests or queue events from the failing trace window.
   - Binary-split into halves `[A, B]`. Keep the smallest subset that still triggers the race across $N$ trials.
   - Repeat down to the minimal 2–3 concurrent calls (e.g., `POST /cancel` + `POST /capture` arriving on the same `order_id`), which then translates directly into a deterministic barrier-synchronized unit test (`threading.Barrier` / `Promise.all`).

---

## 3. OpenTelemetry Trace & Context Correlation Checklist
When a microservice or async worker fails intermittently downstream:
1. **Check Context Propagation Gaps**: Verify `traceparent` headers and `AsyncLocalStorage` (Node) / `contextvars` (Python) survive `setTimeout`, thread-pool executors, and queue consumers.
2. **Diff Healthy vs. Broken Trace Trees**:
   - Compare span counts, parent-child ordering, and lock-wait attributes (`db.system`, `pool.wait_ms`) between a normal `200` trace and a failing `500` trace.
   - Look for **inverted span ordering** (child callback completing *before* parent transaction commits) or **orphaned root spans** indicating dropped trace context.

---

## 4. Stress-Testing Concurrency Fixes
A race fix verified once proves nothing. Prove stability under contention:

```bash
# Go: built-in race detector across 100 shuffled runs
go test -race -count=100 -run TestConcurrentLedger ./internal/ledger

# Python: repeat test 50 times (via pytest-repeat)
pytest tests/test_worker.py -k "test_double_claim" --count=50 -x

# Node/Vitest: stress concurrent promise interleaving
npx vitest run tests/queue.test.ts --sequence.shuffle
```
