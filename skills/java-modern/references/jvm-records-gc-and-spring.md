# Modern Java ADTs, Generational ZGC, JFR & Spring Boot Hardening

## 1. Algebraic Data Types Without Lombok

Replace mutable POJOs and Lombok `@Data` annotations on domain/DTO models with Java 21+ **`record`**, **`sealed interface`**, and **exhaustive `switch` pattern matching** (including unnamed patterns `_` finalized in Java 22):

```java
public sealed interface PaymentEvent permits Authorized, Settled, Failed {}
public record Authorized(String txId, long cents) implements PaymentEvent {}
public record Settled(String txId, long cents, String rail) implements PaymentEvent {}
public record Failed(String txId, String code, boolean retryable) implements PaymentEvent {}

public String route(PaymentEvent event) {
    return switch (event) {
        case Authorized(var id, var cents) when cents > 100_000 -> "high-value:" + id;
        case Authorized(var id, _) -> "standard:" + id;
        case Settled(var id, _, var rail) -> "settled:" + id + ":" + rail;
        case Failed(var id, var code, true) -> "retry:" + id + ":" + code;
        case Failed(var id, var code, false) -> "dlq:" + id + ":" + code;
    };
}
```
- Adding a fourth `permits` subtype causes a compile-time error at every unhandled `switch`—zero silent `default:` bugs.

## 2. GC Selection, Compact Object Headers & JFR Telemetry

| Collector / Flag | Sweet Spot | Trade-Off |
| :--- | :--- | :--- |
| **G1GC (Default)** | Balanced throughput & sub-20ms pauses for 2–32GB heaps | Occasional mixed-GC humongous allocation spikes |
| **Generational ZGC (`-XX:+UseZGC -XX:+ZGenerational`, default ZGC mode in Java 23+)** | Sub-millisecond p99.9 pause targets on large heaps or bursty virtual-thread allocations | Slightly higher CPU/memory overhead (~5–10%) vs G1 |
| **Compact Object Headers (`-XX:+UseCompactObjectHeaders`, JEP 450/519)** | Cuts object header size from 12–16 bytes to 8 bytes, shrinking heap footprint 10–20% on pointer-dense workloads | Verify on target JDK 24/25 build under load tests |

### Always-On Production Diagnostics
- Enable continuous Flight Recorder (`-XX:StartFlightRecording=disk=true,maxsize=256m,settings=profile`) and inspect `jdk.VirtualThreadPinned`, `jdk.ObjectAllocationOutsideTLAB`, and `jdk.CPULoad` before guessing bottlenecks.
- Size container heaps with `-XX:MaxRAMPercentage=75.0` rather than hardcoded `-Xmx` so cgroup memory limits stay aligned with native off-heap/Metaspace overhead.

## 3. Spring Boot 3.4+ / 4 Production Guardrails

- **Constructor Injection Only**: Avoid field `@Autowired`; immutable `final` dependencies catch cycles at startup and simplify pure unit tests.
- **Boundary Validation & Safe XML/JSON**: Enforce Jakarta Validation (`@Valid`, `@NotBlank`, `@Positive`) on incoming record DTOs, disable Jackson polymorphic default typing (`activateDefaultTyping`) on untrusted JSON, and configure `DocumentBuilderFactory` against XXE.
- **Actuator Hygiene**: Expose `/actuator/health/liveness` and `/actuator/health/readiness` only on management ports or behind auth; never leak `/actuator/env` or `/actuator/heapdump` publicly.
