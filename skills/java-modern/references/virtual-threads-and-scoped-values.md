# Virtual Threads, Carrier Pinning & Java 25 `ScopedValue`

## 1. The Carrier-Pinning Evolution (Java 21 vs Java 24+ JEP 491)

| Runtime | `synchronized` Around Blocking I/O | Impact | Mitigation |
| :--- | :--- | :--- | :--- |
| **Java 21 LTS** | Pins the virtual thread to its OS carrier thread | Exhausts the ForkJoinPool carrier pool (`Runtime.getRuntime().availableProcessors()`) under concurrent DB/HTTP waits, stalling unrelated requests | Replace `synchronized` blocks guarding I/O with `ReentrantLock`; trace with JFR `jdk.VirtualThreadPinned` or `-Djdk.tracePinnedThreads=full` |
| **Java 24+ / 25 LTS (JEP 491)** | Virtual threads unmount cleanly from monitors on park/wait | Eliminates monitor-induced carrier starvation in JDBC drivers, logging frameworks, and legacy libraries | Still monitor JFR `jdk.VirtualThreadPinned` for native JNI calls, class initialization locks, and buffered file I/O |

## 2. Downstream Backpressure & Anti-Pooling Rules

- **Never Pool Virtual Threads**: Calling `Executors.newFixedThreadPool(...)` with virtual threads defeats task-per-request cheapness and leaks thread expectations. Use `Executors.newVirtualThreadPerTaskExecutor()` or Spring Boot's `spring.threads.virtual.enabled=true`.
- **Gate Downstream Saturation with `Semaphore`**: Virtual threads let 50,000 requests enter concurrently; your Postgres/HikariCP pool (e.g., `maximum-pool-size=30`) or partner API cannot. Bound concurrent access to scarce external resources with a `Semaphore` + timeout rather than relying on thread-pool queueing.

## 3. Replacing `ThreadLocal` with Java 25 `ScopedValue` (JEP 506)

`ThreadLocal` breaks at virtual-thread scale: mutable maps per thread leak across pooled tasks or bloat heap memory across hundreds of thousands of concurrent virtual threads. Java 25 finalized **`ScopedValue`** (JEP 506):

```java
import java.util.concurrent.StructuredTaskScope;

public final class RequestContext {
    public static final ScopedValue<String> TENANT_ID = ScopedValue.newInstance();
}

public OrderSummary handleOrder(String tenantId, String orderId) throws Exception {
    return ScopedValue.where(RequestContext.TENANT_ID, tenantId).call(() -> {
        try (var scope = StructuredTaskScope.open()) {
            var orderTask = scope.fork(() -> loadOrder(orderId));
            var limitsTask = scope.fork(() -> loadTenantLimits());
            scope.join();
            return combine(orderTask.get(), limitsTask.get());
        }
    });
}
```
- **Why `ScopedValue` wins**: Immutable binding, automatic cleanup when `.call()`/`where(...).run(...)` exits, O(1) inheritance into `StructuredTaskScope` child virtual threads without copying mutable maps.
- **Note**: In finalized JEP 506, `ScopedValue.orElse(null)` is disallowed—use `isBound()` or `orElseThrow()` / `Optional`.
