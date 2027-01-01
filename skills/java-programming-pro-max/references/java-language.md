# Java Language, Design, DSA & Concurrency Reference

Covers Java fundamentals through advanced language features (JDK 17–27),
OOP/SOLID, generics, collections/streams, data structures & algorithms,
records/sealed pattern matching, virtual threads, and asynchronous programming.

## 1. JDK Feature & Compatibility Matrix (Verified 2027-01)

| Release | Status | Key Finalized Features | Notable Previews / Incubators |
| :--- | :--- | :--- | :--- |
| **JDK 17** | LTS (Sep 2021) | `record`, `sealed` classes, pattern matching for `instanceof`, text blocks, `switch` expressions | Minimum baseline for Spring Boot 4 / Framework 7 / JUnit 6 / Gradle 9 / Maven 4 |
| **JDK 21** | LTS (Sep 2023) | Virtual Threads (`JEP 444`), Record Patterns (`JEP 440`), Pattern Matching for `switch` (`JEP 441`), Sequenced Collections (`JEP 431`) | String Templates (withdrawn in JDK 23), Structured Concurrency |
| **JDK 24** | Non-LTS (Mar 2025) | Synchronize Virtual Threads without Pinning (`JEP 491`), Security Manager permanently disabled (`JEP 486`), Class-File API, Stream Gatherers (`JEP 485`) | Scoped Values, Structured Concurrency |
| **JDK 25** | **Latest LTS** (Sep 2025) | Scoped Values (`JEP 506`), Flexible Constructor Bodies (`JEP 513`), Module Import Declarations (`JEP 511`), Compact Source Files & Instance Main (`JEP 512`), KDF API (`JEP 510`), Compact Object Headers (`JEP 519`), AOT CLI/Profiling (`JEP 514–515`), Generational Shenandoah (`JEP 521`), JFR Cooperative Sampling & Method Timing (`JEP 518/520`) | PEM Encodings (`JEP 470`), Stable Values (`JEP 502`), Structured Concurrency 5th (`JEP 505`), Primitive Types in Patterns 3rd (`JEP 507`), Vector API 10th (`JEP 508`) |
| **JDK 26** | Non-LTS (Mar 2026) | Prepare `final` to mean `final` (`JEP 500`), Remove Applet API (`JEP 504`), AOT Object Caching w/ any GC (`JEP 516`), HTTP/3 in HttpClient (`JEP 517`), G1 GC throughput (`JEP 522`) | Structured Concurrency 6th (`JEP 525`), Lazy Constants 2nd (`JEP 526`), Primitive Patterns 4th (`JEP 530`), PEM 2nd (`JEP 524`), Vector API 11th (`JEP 529`) |
| **JDK 27** | **Latest GA** (Sep 2026) | G1 default GC in all environments (`JEP 523`), Post-Quantum Hybrid Key Exchange for TLS 1.3 (`JEP 527`), Compact Object Headers by default (`JEP 534`), JFR In-Process Data Redaction (`JEP 536`) | Lazy Constants 3rd (`JEP 531`), Primitive Patterns 5th (`JEP 532`), Structured Concurrency 7th (`JEP 533`), Vector API 12th (`JEP 537`), PEM 3rd (`JEP 538`) |

### Deprecated, Disabled, or Removed APIs (Avoid)

- `SecurityManager` / `System.setSecurityManager()` — permanently disabled in JDK 24 (`JEP 486`).
- `java.applet` / `javax.swing.JApplet` — removed in JDK 26 (`JEP 504`).
- `Object.finalize()` — deprecated for removal (`JEP 421`); use `try-with-resources` (`AutoCloseable`) or `java.lang.ref.Cleaner`.
- `Thread.stop()` / `suspend()` / `resume()` — unsafe and deprecated/removed; use cooperative interruption (`interrupt()` + checking `Thread.currentThread().isInterrupted()`).
- Raw mutative reflection on `final` fields — emits warnings in JDK 26 (`JEP 500`).
- Legacy `java.util.Date` / `Calendar` / `SimpleDateFormat` (not thread-safe) — use `java.time.*` (`Instant`, `LocalDate`, `ZonedDateTime`, `Duration`).
- String Templates (`STR."..."`) — withdrawn in JDK 23; do **not** generate code using them.

---

## 2. Fundamentals & Advanced Core Java

- **Memory model basics**: primitives live on stack/inline in objects; object references point to heap objects. `==` compares identity (for references); `.equals()` compares logical equality (always override `hashCode()` alongside `equals()`, or use `record`).
- **Immutability first**: default fields to `private final`, return defensive copies or `List.copyOf()`/`Map.copyOf()`/`Set.copyOf()`, and use `Optional` only for return types (never fields or method parameters).
- **Exceptions**: use unchecked exceptions for programming bugs and domain failures where callers cannot recover locally; use checked exceptions (or sealed result types!) when callers must handle expected alternate outcomes. Never swallow exceptions (`catch (Exception e) {}`). Always wrap causes (`throw new DomainException("ctx", e)`).
- **Resource management**: every `Closeable`/`AutoCloseable` (streams, JDBC connections, HTTP bodies, sockets) must be inside `try-with-resources`.

## 3. OOP, SOLID, Generics & Design Patterns

- **Composition over inheritance**: inherit only for true Liskov-substitutable *is-a* hierarchies.
- **SOLID pragmatically**:
  - **SRP**: one cohesive reason to change (don't shatter a 40-line class into 6 interfaces).
  - **OCP**: extend via strategy/sealed subtypes rather than fragile `if-else` chains.
  - **LSP**: subtypes must honor preconditions, postconditions, and invariants.
  - **ISP**: small, role-focused interfaces.
  - **DIP**: depend on abstractions at module/IO boundaries (DB, HTTP, clock, queue).
- **Generics & PECS** (*Producer `extends`, Consumer `super`*):
  - Read from `List<? extends T>` (producer).
  - Write to `List<? super T>` (consumer).
  - Never use raw types (`List` instead of `List<String>`).
  - Remember type erasure: use `Class<T>` tokens when runtime type info is needed.
- **Modern Design Patterns**:
  - **Strategy / Visitor** -> often replaced by `sealed interface` + exhaustive `switch` pattern matching.
  - **Builder** -> useful for 5+ optional parameters; avoid for simple 2-field records.
  - **Factory / Static factory** (`of`, `from`, `parse`) -> clearer names, caching, subtype returns.
  - **Decorator / Adapter** -> wrap IO/third-party clients cleanly without leaking vendor types into domain code.

## 4. Records, Sealed Classes & Pattern Matching (Data-Oriented Programming)

```java
public sealed interface PaymentResult permits Approved, Declined, Pending {}
public record Approved(String txId, long amountCents) implements PaymentResult {
    public Approved {
        if (amountCents <= 0) throw new IllegalArgumentException("amount must be positive");
    }
}
public record Declined(String reasonCode) implements PaymentResult {}
public record Pending(String txId, int retryAfterSeconds) implements PaymentResult {}

public static String summarize(PaymentResult result) {
    return switch (result) {
        case Approved(var tx, var amt) when amt >= 100_000 -> "High-value approved: " + tx;
        case Approved(var tx, _) -> "Approved: " + tx;
        case Declined(var code) -> "Declined (" + code + ")";
        case Pending(_, var sec) -> "Retry in " + sec + "s";
    };
}
```

- Exhaustive `switch` without `default` turns missing variants into **compile-time errors**.
- Use `_` (unnamed pattern/variable, finalized JDK 22) to signal intentionally ignored bindings.
- JDK 25+ `JEP 513` allows argument validation **before** `super(...)` / `this(...)`.

## 5. Collections, Streams & Functional Programming

| Need | Preferred Implementation | Complexity / Note |
| :--- | :--- | :--- |
| Indexed dynamic array | `ArrayList` | O(1) amortized append, cache-friendly |
| Stack / Queue / Deque | `ArrayDeque` | Faster than legacy `Stack` / `LinkedList` |
| Key-value lookup | `HashMap` / `LinkedHashMap` | O(1) avg; `LinkedHashMap` preserves insertion order |
| Sorted map / range queries | `TreeMap` | O(log n), supports `floorKey`/`subMap` |
| Priority queue / Top-K | `PriorityQueue` | O(log n) push/poll |
| Concurrent map | `ConcurrentHashMap` | Lock-striped/CAS; never lock inside `computeIfAbsent` on slow IO |
| Immutable snapshot | `List.of`, `Set.of`, `Map.of` / `copyOf` | Rejects `null` keys/values |

- **Streams discipline**: prefer clear pipelines over nested mutable state. Do not use `parallelStream()` inside web request handlers (shares the common `ForkJoinPool`!). Use Stream Gatherers (final JDK 24 `JEP 485`) for sliding windows, batching, or custom stateful intermediate ops.
- **Avoid boxing in hot paths**: prefer `IntStream`, `LongStream`, `DoubleStream`, or primitive arrays.

## 6. Data Structures, Algorithms & Competitive Programming

- **Fast I/O**: avoid `Scanner` for large inputs (`N > 10^5`). Use `BufferedReader` + `StringTokenizer` (or a custom byte-buffer reader) and `StringBuilder` / `BufferedWriter` for output.
- **Recursion depth**: Java's default stack can overflow on deep DFS (`N ~ 10^5`). Convert to explicit `ArrayDeque` iteration when depth can exceed ~5,000–10,000.
- **Integer overflow**: always check `(int)` vs `long` (`10^9 * 10^9` overflows `int`). Use `Math.addExact` / `Math.multiplyExact` when overflow is a bug.
- **Sorting trap**: `Arrays.sort(int[])` uses dual-pivot quicksort (O(n²) worst-case on adversarial inputs in CP); shuffle or use `Arrays.sort(Integer[])` (TimSort) / `List.sort()` when worst-case O(n log n) is required.
- **Pattern checklist**: Two Pointers / Sliding Window, Prefix Sum + HashMap, Monotonic Stack/Deque, Binary Search on Answer, Union-Find (path compression + rank), Dijkstra (`PriorityQueue`), Topological Sort (Kahn's), DP (bottom-up tabular with rolling arrays), Trie, Fenwick/Segment Tree.

## 7. Multithreading, Concurrency & Virtual Threads

### Choose the Right Tool

| Workload | Recommended Mechanism | Why |
| :--- | :--- | :--- |
| High-concurrency blocking IO (HTTP, DB, RPC) | **Virtual Threads** (`Executors.newVirtualThreadPerTaskExecutor()`) | Cheap (~hundreds of bytes), unmount on blocking IO |
| CPU-bound parallelism | **Bounded platform pool** (`Runtime.getRuntime().availableProcessors()`) or `ForkJoinPool` | Virtual threads cannot speed up CPU saturation |
| Fan-out with sibling cancellation | `StructuredTaskScope` *(preview through JDK 27 `JEP 533` — requires `--enable-preview`)* | Enforces lexical lifetime and clean cancellation |
| Request/tenant context propagation | `ScopedValue` (final JDK 25 `JEP 506`) | Immutable, bounded lifetime, avoids `ThreadLocal` leaks |
| Limiting concurrent downstream calls | `Semaphore` | Protects HikariCP pools & rate-limited APIs from virtual-thread bursts |
| Non-blocking composition | `CompletableFuture` (with explicit `Executor`) | Explicit pipeline stages, timeouts (`orTimeout`) |

### Critical Virtual-Thread Rules

1. **Never pool virtual threads** in `Executors.newFixedThreadPool(...)`.
2. **Audit pinning on JDK 21**: in JDK 21, blocking inside `synchronized` pins the carrier thread. **JDK 24+ (`JEP 491`)** fixes monitor pinning. On JDK 21, replace `synchronized` around IO with `ReentrantLock` and monitor `jdk.VirtualThreadPinned` via JFR.
3. **Protect scarce downstream resources**: wrap DB/API calls with a `Semaphore` so 50,000 virtual threads don't stampede a 20-connection pool.
4. **Java Memory Model (JMM)**: establish *happens-before* via `volatile`, `synchronized`, `Lock`, `Atomic*`, or `final` fields. Never rely on unsynchronized double-checked locking.

## 8. `CompletableFuture` & Async Programming

- Always pass an explicit `Executor` to `*Async` methods so blocking work doesn't starve `ForkJoinPool.commonPool()`.
- Always attach timeouts (`.orTimeout(duration, unit)` or `.completeOnTimeout(...)`).
- Handle errors explicitly with `.exceptionally(...)` or `.handle(...)` — unobserved exceptions are silently swallowed until `.join()`/`.get()`.
- Never call `.join()` or `.get()` inside a reactive/event-loop thread (e.g., Netty/WebFlux).
- If blocking IO is acceptable and you run JDK 21/25+, prefer **virtual threads** over deeply nested `CompletableFuture` chains for readability and simpler stack traces.
