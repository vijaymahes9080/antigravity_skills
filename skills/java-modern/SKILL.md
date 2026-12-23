---
name: java-modern
description: Master Java 21+ and Java 25 modern features including Virtual Threads (Project Loom), Pattern Matching, Record patterns, Spring Boot 3.x, and high-throughput backend services.
---

# Master Modern Java (Java 21+) & Spring Boot Engineering

## 1. Intended Role & Domain
- **Primary Domain**: Software Development & Enterprise Backend Engineering
- **Target Roles**: Java Developer, Backend Architect, High-Throughput Systems Engineer
- **Architectural Layer**: Layer 2 (Specialized Technical Skills)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: "modern java", "java 21", "java 25", "virtual threads loom", "spring boot 3", "record patterns java", "pattern matching java".
- **Contextual Inferences**: Repositories with `pom.xml`, `build.gradle`, or `build.gradle.kts` targeting Java 17+.
- **Chained Predecessors**: `task-decomposition`, `repo-audit`.
- **Explicit Exclusions**:
  - Do NOT use for legacy Java 6/7/8 codebases with strict restrictions against upgrading language standards, or non-JVM languages.

## 3. Real-Time Execution & Research Workflow

### Step 1: Live JDK, Build Toolchain & CVE Inspection
- Verify JDK version, build configuration, and recent dependency changes non-destructively:
  ```bash
  java --version
  ./mvnw -v 2>/dev/null || gradle -v
  git log -n 3 --oneline -- pom.xml build.gradle*
  ```
- Use `search_web` to check Spring Boot 3.x / Java 21–25 release notes and CVE advisories (e.g., Jackson, Spring Security, Netty) before upgrading dependencies.

### Step 2: Domain Modeling with Records & Sealed Interfaces
- Replace boilerplate POJOs with immutable `record`s and finite domain hierarchies with `sealed interface` + exhaustive `switch` pattern matching:
  ```java
  public sealed interface OrderState permits Pending, Shipped, Cancelled {}
  public record Pending(String orderId, double amount) implements OrderState {}
  public record Shipped(String orderId, String trackingNumber) implements OrderState {}
  public record Cancelled(String orderId, String reason) implements OrderState {}

  public String processState(OrderState state) {
      return switch (state) {
          case Pending(var id, var amt) -> "Order " + id + " pending: $" + amt;
          case Shipped(var id, var tracking) -> "Order " + id + " shipped: " + tracking;
          case Cancelled(var id, var reason) -> "Order " + id + " cancelled: " + reason;
      };
  }
  ```

### Step 3: Virtual Threads & Structured Concurrency
- Enable Virtual Threads in Spring Boot 3.2+ (`spring.threads.virtual.enabled=true`) or via `Executors.newVirtualThreadPerTaskExecutor()`.
- Use `StructuredTaskScope` for parallel subtask coordination with automatic cancellation on failure.

## 4. Efficiency, Effectiveness & Creativity
- **Zero-Lombok Modernity**: Prefer native Java `record`s over Lombok `@Data`/`@Value` for immutable DTOs.
- **Pinning-Free Concurrency**: Replace `synchronized` blocks around blocking I/O with `ReentrantLock` to prevent carrier thread pinning.

## 5. Verification Gates & Quality Standards
- **Test & Build Gate**:
  ```bash
  ./mvnw test || ./gradlew test
  ```
- **Pinning Check**: Run with `-Djdk.tracePinnedThreads=full` in staging/tests to confirm zero carrier-thread pinning.
- **Security Gate**: Enforce Jakarta Validation (`@NotNull`, `@Size`) on DTOs and disable XXE on `DocumentBuilderFactory`.

## 6. Anti-Patterns & Edge Cases
- **Pooling Virtual Threads**: Wrapping virtual threads in `Executors.newFixedThreadPool()` defeats Project Loom's lightweight task-per-request model.
- **`synchronized` + Blocking I/O**: Causes carrier thread pinning in Java 21 (mitigated in Java 24+, but still avoid in Java 21 LTS).

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Modern Simplicity**: Leverage records, sealed interfaces, pattern matching, and Java 21+/25 Virtual Threads to write crisp, maintainable high-throughput code without reactive-callback gymnastics.
- **Memory & GC Hygiene**: Profile allocation rates, pin thread-locals safely with Scoped Values, keep connection pools bounded, and monitor p99 tail latency under real load.
- **Cloud-Native Packaging**: Tune container CPU/memory limits, health/readiness probes, and startup time (AOT/CRaC where justified).
