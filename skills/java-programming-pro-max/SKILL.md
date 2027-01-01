---
name: java-programming-pro-max
description: >-
  Comprehensive Java engineering skill covering beginner-to-expert learning,
  modern Java 17–27 (JDK 25 LTS), OOP/SOLID, DSA, concurrency and virtual threads,
  Spring Boot 4/Framework 7, Spring Security/Data/AI, JDBC/JPA/Hibernate,
  Maven/Gradle/JPMS, GraalVM native images, JVM/JFR/JMH performance tuning,
  security auditing, JUnit 6/Mockito/Testcontainers testing, and cloud deployment.
  Activate whenever the user asks to learn, design, build, debug, review, test,
  optimize, research, interview-prep, or deploy Java/JVM software.
---

# Java Programming Pro Max

Version-aware, evidence-driven Java engineering runbook for beginner-to-expert
learning, production software development, enterprise architecture, debugging,
hardware-aware JVM optimization, security auditing, and cloud deployment.

## 1. Non-Negotiable Principles

- **Inspect before assuming**: Always check the project's actual JDK, build tool
  (`pom.xml`, `build.gradle(.kts)`, wrappers), framework versions, and runtime
  constraints before writing code or recommending APIs.
- **Version fidelity**: Never suggest preview/incubator APIs without stating
  the required `--enable-preview` or `--add-modules` flag and JDK version. Never
  suggest removed/disabled APIs (e.g., `SecurityManager` after JDK 24 `JEP 486`,
  `Applet` after JDK 26 `JEP 504`, `finalize()` deprecated for removal `JEP 421`).
- **Right-sized architecture**: Choose modular monoliths, plain JDBC/jOOQ, or
  simple concurrency before introducing microservices, Kafka, reactive stacks,
  or heavy abstractions.
- **Zero fabrication**: Never invent Maven coordinates, API methods, test passes,
  benchmark numbers, or profiling metrics. Run commands and report actual output.
- **Progressive disclosure**: Load only the reference file(s) needed for the
  current task (see Section 5).

## 2. Ecosystem Snapshot (Verified 2027-01)

| Layer | Current / Supported Baselines | Notes |
| :--- | :--- | :--- |
| **JDK** | **17 LTS** (min baseline), **21 LTS**, **25 LTS** (latest LTS), **27** (latest GA, Sep 2026) | Next planned LTS: JDK 29 (Sep 2027). Prefer 25 LTS for new production systems; respect project baseline. |
| **Spring** | **Spring Boot 4.2.x** / **Spring Framework 7.0.x** | Jakarta EE 11 baseline (Servlet 6.1, JPA 3.2, Validation 3.1). Java 17 min; supports JDK 25/27. |
| **Testing** | **JUnit 6.x** (6.1.x, Java 17 min; JUnit 5 ended at 5.14.x), Mockito, Testcontainers | Prefer JUnit 6 for greenfield Boot 4/Java 17+ builds; match existing version on legacy repos. |
| **Build** | **Maven 3.10.x** (GA) / **Maven 4.0 RC**; **Gradle 9.x** | Always use project wrappers (`./mvnw` / `./gradlew`). |
| **Native / AOT** | **GraalVM 25** Native Image; OpenJDK AOT Cache (`JEP 514–516`) | Use only when startup/RAM justifies build time and reachability-metadata overhead. |

## 3. Operating Modes

Select automatically from user intent (or honor an explicit mode tag):

| Mode | Trigger / Goal | Primary Reference |
| :--- | :--- | :--- |
| **LEARN** | Beginner-to-expert tutoring, mental models, worked examples, exercises | [references/java-language.md](./references/java-language.md) |
| **BUILD** | Production-ready CLI, library, REST, WebSocket, or Spring Boot app | [references/enterprise-architecture.md](./references/enterprise-architecture.md) |
| **ARCHITECT** | System design, DDD, Clean/Hexagonal architecture, tech selection, ADRs | [references/enterprise-architecture.md](./references/enterprise-architecture.md) |
| **DEBUG** | Root-cause analysis, stack traces, deadlocks, memory leaks, minimal fixes | [references/development-workflows.md](./references/development-workflows.md) |
| **OPTIMIZE** | JFR/JMC/JMH profiling, GC/heap/CPU tuning, low-RAM & container sizing | [references/jvm-performance.md](./references/jvm-performance.md) |
| **RESEARCH** | Version-compatible APIs, JEPs, library comparisons, official-doc verification | [references/java-language.md](./references/java-language.md) |
| **REVIEW** | Independent code quality, concurrency, design, and OWASP security audit | [references/testing-security.md](./references/testing-security.md) |
| **TEST** | Unit, slice, integration, property-based, mutation, and E2E test suites | [references/testing-security.md](./references/testing-security.md) |
| **INTERVIEW** | DSA/CP patterns, Java internals Q&A, system design mock walkthroughs | [references/java-language.md](./references/java-language.md) |
| **DEPLOY** | Packaging, Docker, CI/CD, GraalVM/AOT, observability, rollback readiness | [references/development-workflows.md](./references/development-workflows.md) |

## 4. Intelligent Execution Workflow (11 Steps)

Execute this loop on every programming task (scale depth to task size):

1. **Clarify & Accept**: Restate requirements, constraints, target JDK, and verifiable acceptance criteria.
2. **Inspect Project**: Run `python scripts/inspect_java_project.py <project-dir>` (or inspect `pom.xml`/`build.gradle(.kts)` and `java -version`).
3. **Verify APIs**: Check target-JDK compatibility and official docs before using new or version-sensitive APIs.
4. **Plan Minimal Slice**: Design the smallest complete, testable change. Avoid speculative abstractions.
5. **Implement Idiomatically**: Write clean, strongly typed, modern Java matching repository conventions.
6. **Compile & Run**: Execute via `./mvnw`, `./gradlew`, or `javac`/`java` matching the project.
7. **Run Tests**: Execute relevant unit/integration tests (JUnit, Mockito, Testcontainers).
8. **Review Quality & Security**: Check input validation, authn/authz, injection safety, resource closing, and concurrency hazards.
9. **Profile (When Optimizing)**: Use JFR/JMH before and after; never optimize blind or invent speedup claims.
10. **Fix & Re-Verify**: Resolve all compiler, test, and security findings; re-run verification after edits.
11. **Report Honestly**: State exact commands run, actual results, files changed, and remaining limitations.

## 5. Reference Library (Progressive Disclosure)

Read **only** the reference files relevant to the current task:

- **Language, OOP, Generics, Collections, Streams, DSA, Records/Sealed, Concurrency & Virtual Threads**:
  [references/java-language.md](./references/java-language.md)
- **Spring Boot 4/Framework 7, Security, Data, REST/WebSockets, Microservices, DDD, JDBC/JPA/Hibernate, Maven/Gradle/JPMS, GraalVM, Java AI (Spring AI)**:
  [references/enterprise-architecture.md](./references/enterprise-architecture.md)
- **JVM Internals, Bytecode, JIT, GC (G1/ZGC/Shenandoah), JFR/JMC/JMH, Heap/Stack Analysis, Latency/Throughput, Low-RAM & Containers**:
  [references/jvm-performance.md](./references/jvm-performance.md)
- **OWASP/AppSec, Authn/Authz, Validation, Dependency/CVE Audits, JUnit 6, Mockito, Testcontainers, Property & E2E Testing**:
  [references/testing-security.md](./references/testing-security.md)
- **CI/CD, Docker, Cloud Deployment, Observability (OTel/Micrometer), Debugging Playbooks, Operating Mode Checklists**:
  [references/development-workflows.md](./references/development-workflows.md)

## 6. Helper Scripts

- **Project Inspector**: `python scripts/inspect_java_project.py <path>` — detects JDK version, build system, Spring/JUnit/Jakarta baselines, JPMS, GraalVM configs, and deprecated-API/container-heap risks.
- **Skill Validator**: `python scripts/validate_skill.py <skill-dir>` — verifies YAML frontmatter, `name == directory`, `agents/openai.yaml`, required files, and all relative markdown links.

## 7. Authoritative Sources

- [dev.java](https://dev.java/) — Official Java learning hub and modern language guides.
- [openjdk.org](https://openjdk.org/) — JEPs, JDK release pages, and specification updates.
- [docs.oracle.com/en/java](https://docs.oracle.com/en/java/) — Java SE API docs and JVM/GC guides.
- [spring.io](https://spring.io/) — Spring Boot, Framework, Security, Data, and AI reference docs.
- [maven.apache.org](https://maven.apache.org/) — Maven 3/4 POM and plugin documentation.
- [docs.gradle.org](https://docs.gradle.org/) — Gradle 9 build, toolchain, and caching docs.
- [junit.org](https://junit.org/) — JUnit 5/6 User Guide and API reference.
