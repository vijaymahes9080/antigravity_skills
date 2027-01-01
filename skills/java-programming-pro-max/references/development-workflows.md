# Development Workflows, Deployment, Observability & Debugging Reference

Covers CI/CD, Docker, cloud deployment, observability (OpenTelemetry & Micrometer),
root-cause debugging playbooks, and checklists for all 10 operating modes.

## 1. CI/CD Pipelines (Maven & Gradle)

- Always execute wrappers (`./mvnw`, `./gradlew`) in CI for reproducible tool versions.
- Run fast-fail stages in order:
  1. **Compile + Format/Lint** (Spotless / Checkstyle / Error Prone)
  2. **Unit & Slice Tests** (parallelized)
  3. **Integration Tests** (Testcontainers with Docker-in-Docker or remote daemon)
  4. **Security & Supply Chain** (OSV-Scanner / Dependency-Check, SBOM generation)
  5. **Package / Container Build** (layered JAR, Jib, Buildpacks, or GraalVM native)
  6. **Smoke Test** (boot artifact, hit `/actuator/health/readiness`)
- Cache `~/.m2/repository` or `~/.gradle/caches` keyed on wrapper + lockfile hashes.

## 2. Production Dockerfiles (Multi-Stage, Layered, Rootless)

- Use **multi-stage builds**: full JDK builder stage -> slim JRE runtime stage (e.g., Eclipse Temurin `jre-alpine` or distroless `java21`/`java25`).
- Run as a **non-root user** (`USER 10001:10001`).
- Extract Spring Boot layers (`java -Djarmode=tools -jar app.jar extract --layers --destination extracted`) so dependency layers stay cached across code-only deploys.
- Use exec-form `ENTRYPOINT ["java", ...]` so PID 1 receives `SIGTERM` cleanly for graceful shutdown (`server.shutdown=graceful`).
- Size heap with `-XX:MaxRAMPercentage=65.0` (never hardcode `-Xmx` ignoring container cgroups).
- Enable health checks mapped to Kubernetes liveness/readiness probes:
  - Readiness: `/actuator/health/readiness`
  - Liveness: `/actuator/health/liveness` (do **not** couple liveness to external DB outages!).

## 3. Observability, Logging & Production Troubleshooting

- **Structured JSON logging**: SLF4J + Logback JSON encoder (or Spring Boot built-in structured logging) with `traceId`, `spanId`, `service`, `version`, and request context (propagated via MDC / `ScopedValue`).
- **Metrics & Tracing**: Micrometer + **OpenTelemetry** OTLP exporter for RED metrics (Rate, Errors, Duration), JVM GC/heap/thread metrics, HikariCP active/pending connections, and distributed traces.
- **Actuator hardening**: expose only `health`, `info`, `prometheus` (or `metrics`) on a separate internal management port; never expose `env`, `heapdump`, or `beans` publicly.
- **Log levels**: avoid `DEBUG`/`TRACE` string formatting in hot paths; guard expensive log argument construction or use fluent SLF4J (`log.atDebug().addKeyValue(...).log(...)`).

## 4. Root-Cause Debugging Playbook

1. **Reproduce deterministically**: capture exact JDK version, args, input payload, stack trace, and environment.
2. **Isolate the layer**:
   - Compile/classpath -> check `java -version`, `./mvnw dependency:tree` / `./gradlew dependencies`.
   - Null/Logic -> inspect innermost *Caused by:* frame first, not the top wrapper exception.
   - Deadlock / Hang -> `jcmd <PID> Thread.print` (or `Thread.dump_to_file -format=json` on JDK 21+ for virtual threads).
   - OOM / Leak -> check whether heap (`java.lang.OutOfMemoryError: Java heap space`), Metaspace, direct buffer, or OS OOMKill (`Exit 137`); inspect `GC.class_histogram` or `.hprof`.
   - Performance / Tail Latency -> capture 60s JFR profile (`settings=profile`) and inspect flamegraph + GC pauses + lock contention.
3. **Make the smallest surgical fix**: avoid broad refactors mixed with bug fixes.
4. **Lock with a regression test**: write a test that fails before the fix and passes after.
5. **Document findings**: record root cause, fix, verification command/output, and any follow-up risks.

## 5. Operating Mode Checklists

| Mode | Required Output / Gate |
| :--- | :--- |
| **LEARN** | Clear mental model, progressive code examples (beginner -> idiomatic), common pitfalls, 2–3 practice exercises |
| **BUILD** | Requirements, inspected JDK/build, minimal complete code, compiled & executed, tests run & passing |
| **ARCHITECT** | Context, constraints, right-sized option comparison (monolith vs microservice), data flow/boundaries, ADR & risks |
| **DEBUG** | Repro steps, root cause (*why*, not symptom), minimal patch, regression test, actual verification output |
| **OPTIMIZE** | Baseline metric (JFR/JMH), bottleneck hypothesis, single-variable change, before/after table, no fabricated stats |
| **RESEARCH** | Version-checked answer grounded in official docs (`dev.java`, `openjdk.org`, `spring.io`, etc.) with citations |
| **REVIEW** | Prioritized findings (P0–P3): correctness, concurrency, security/OWASP, performance, maintainability |
| **TEST** | Unit + edge/property + integration tests (JUnit/Mockito/Testcontainers), negative security paths, real test run |
| **INTERVIEW** | Problem clarification, brute-force -> optimal approach, time/space complexity, clean Java solution, follow-up Q&A |
| **DEPLOY** | Reproducible build, hardened Dockerfile, env config, graceful shutdown, health probes, CI/CD & rollback plan |
