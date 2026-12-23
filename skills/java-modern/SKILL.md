---
name: java-modern
description: Master Java 21–25+ engineering with Virtual Threads (JEP 444/491), ScopedValue (JEP 506), StructuredTaskScope, records, sealed pattern matching, Generational ZGC, JFR profiling, and Spring Boot 3.4+/4.
---

# Modern JVM (Java 21–25+) & High-Throughput Backend Craft

Enabling virtual threads is a one-line boolean in Spring Boot, and crashing your downstream PostgreSQL cluster five minutes later is just as easy. Moving from platform thread pools to Project Loom removes the JVM thread ceiling, exposing every hidden lock, `ThreadLocal` buffer leak, and undersized HikariCP pool that thread scarcity used to throttle silently.

## 1. Boundary Scope & Activation
- **Activate For**: Java 21–25+ backend services, Maven/Gradle builds, Project Loom virtual threads, `ScopedValue`, `StructuredTaskScope`, records/sealed hierarchies, Spring Boot 3.4+/4, and JVM GC/JFR tuning.
- **Skip / Hand Off**: Legacy Java 8 monoliths locked against upgrades, Android/Flutter UI (`mobile-flutter-application-engineering`), or C++/firmware targets (`modern-cpp`, `embedded-firmware-c`).

## 2. Veteran Mental Model: Virtual Threads Are Free, Downstream Pools Are Not

Platform threads cost ~1MB of stack plus OS scheduling; virtual threads cost ~few hundred bytes. Never wrap virtual threads in fixed thread pools (`Executors.newFixedThreadPool`). Instead, let `Executors.newVirtualThreadPerTaskExecutor()` spawn per-request tasks freely—and place explicit **`Semaphore` backpressure gates** in front of scarce downstream sockets, JDBC pools, and rate-limited APIs so bursts queue cleanly instead of timing out inside HikariCP.

## 3. Production War Stories & Failure Modes
1. **Java 21 Carrier-Thread Pinning Outage**: Under Java 21 LTS, blocking on JDBC sockets or `Logback` inside a `synchronized` block pinned the virtual thread to its ForkJoinPool carrier thread, freezing unrelated requests. Java 24 (`JEP 491`) fixed monitor pinning—if stuck on Java 21, swap `synchronized` around I/O for `ReentrantLock` and audit JFR `jdk.VirtualThreadPinned`.
2. **`ThreadLocal` Heap Exhaustion at 100k Virtual Threads**: Caching 64KB formatters or mutable request buffers in `ThreadLocal` across 100,000 virtual threads silently consumes gigabytes of heap and leaks across pooled tasks. Migrate request/tenant context to **Java 25 `ScopedValue` (`JEP 506`)**, which is immutable and auto-scoped.
3. **Hardcoded `-Xmx` Ignoring Container Cgroups**: Setting static heap flags inside Kubernetes without reserving headroom for Metaspace, thread stacks, and Netty direct buffers triggers Linux OOMKills (`Exit 137`); use `-XX:MaxRAMPercentage=75.0`.
4. **Jackson Polymorphic Deserialization & XXE**: Enabling `activateDefaultTyping()` on untrusted JSON or leaving `DocumentBuilderFactory` external DTDs enabled remains a classic enterprise RCE vector.

## 4. 2026–2040 JVM Standards & Idioms
- **Data-Oriented Modeling**: Replace Lombok `@Data` boilerplate with native **`record`**, **`sealed interface`**, and exhaustive `switch` expressions with guarded patterns (`when`) and unnamed patterns (`_`).
- **Java 24–25+ Concurrency Stack**: Combine `JEP 491` unpinned monitors, `JEP 506` `ScopedValue`, and `StructuredTaskScope` for parallel fan-out with automatic sibling cancellation.
- **Telemetry & Collectors**: Run continuous JFR (`settings=profile`) in staging/prod, evaluate Generational ZGC (`-XX:+UseZGC`, default generational in Java 23+) for sub-millisecond p99.9 latency, and test Compact Object Headers (`-XX:+UseCompactObjectHeaders`) on Java 24/25 builds.

```java
public sealed interface DispatchOutcome permits Delivered, Retrying, DeadLettered {}
public record Delivered(String messageId, long latencyMs) implements DispatchOutcome {}
public record Retrying(String messageId, int attempt) implements DispatchOutcome {}
public record DeadLettered(String messageId, String reason) implements DispatchOutcome {}

public static int exitMetric(DispatchOutcome outcome) {
    return switch (outcome) {
        case Delivered(_, var ms) when ms > 1_000 -> 2;
        case Delivered(_, _) -> 0;
        case Retrying(_, var attempt) -> attempt;
        case DeadLettered(_, _) -> -1;
    };
}
```

## 5. Deep Reference Guides
- Java 21 vs Java 24 JEP 491 pinning, Java 25 JEP 506 `ScopedValue`, and `Semaphore` pool protection: [references/virtual-threads-and-scoped-values.md](references/virtual-threads-and-scoped-values.md)
- Sealed ADTs, Generational ZGC, Compact Object Headers, JFR triage, and Spring Boot security: [references/jvm-records-gc-and-spring.md](references/jvm-records-gc-and-spring.md)

## 6. Verification Gates & Commands
```bash
./mvnw test || ./gradlew test
java -XX:StartFlightRecording=filename=trace.jfr,settings=profile -Djdk.tracePinnedThreads=full -jar target/app.jar
```
- **Pass Criteria**: Zero test/compile failures, zero `jdk.VirtualThreadPinned` carrier stalls on Java 21 (or verify JDK 24+ JEP 491 runtime), and Jakarta Validation + constructor injection enforced on all Spring boundaries.

## 7. Antigravity Workflow Integration
- **Pre-Code `/grill-me`**: Confirm target JDK baseline (`21 LTS` vs `25 LTS`), blocking JDBC vs reactive drivers, GC latency SLOs (`G1` vs `ZGC`), and packaging (`JVM` vs `CRaC`/GraalVM Native) before scaffolding modules.
- **Post-Incident `/learn`**: Capture carrier-pinning stack traces, HikariCP pool-sizing ratios, or Jackson deserialization catches in `learning_proposal.md`.
- **Deep `/boost`**: Invoke `/boost` for JFR flamegraph diagnosis, subtle memory leaks in direct ByteBuffers, or complex `StructuredTaskScope` cancellation policies.
- **Cross-Domain `/automatic-choose-skills`**: Coordinate DB schema/query optimization with `database-postgresql-performance-optimization`, container layering with `docker-containerization`, and SLO alerting with `site-reliability-sre`.
