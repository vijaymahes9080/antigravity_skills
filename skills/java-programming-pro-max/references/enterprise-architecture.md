# Enterprise Architecture, Spring Boot, Persistence, Build & AI Reference

Covers Spring Boot 4 / Spring Framework 7, Spring Security & Data, REST/WebSockets,
microservices vs modular monoliths, Clean/Hexagonal/DDD, JDBC/JPA/Hibernate,
Maven/Gradle/JPMS, GraalVM Native Image, and Java AI integration (Spring AI).

## 1. Architecture Selection & Anti-Overengineering

Default to a **Modular Monolith** with strict package boundaries before splitting into microservices.

| Signal | Modular Monolith | Microservices |
| :--- | :--- | :--- |
| Small/medium team (1–15 devs) | **Preferred** | Usually premature |
| Strong transactional consistency needed | **Preferred** | Hard (requires Sagas/outbox) |
| Independent deploy/scale SLOs across teams | Can extract a single hot service | **Preferred** |
| Different hardware/runtime (e.g., GPU Python worker) | Hybrid (monolith + specialized worker) | **Preferred** |

### Clean / Hexagonal Architecture (Pragmatic)

- **Domain**: pure Java (`record`, `sealed interface`, value objects, business invariants). Zero Spring/JPA annotations leaking inward unless deliberately using a thin pragmatic CRUD module.
- **Application (Use Cases)**: orchestrates transactions, domain objects, and outbound ports (interfaces).
- **Adapters (Inbound/Outbound)**: REST controllers, WebSocket handlers, message consumers, JPA/JDBC repositories, HTTP clients.
- Use **ADRs** (Architecture Decision Records) for one-way doors (DB choice, tenancy model, event broker, service split).

### Domain-Driven Design (DDD) Essentials

- Identify **Bounded Contexts** (separate models when terminology diverges).
- Keep **Aggregates** small — reference other aggregates by ID, not deep object graphs.
- Publish **Domain Events** reliably using the **Transactional Outbox** pattern instead of dual-writing DB + Kafka/RabbitMQ.

---

## 2. Spring Boot 4 / Spring Framework 7 (Verified 2027-01)

- **Baselines**: Spring Boot **4.2.x** builds on **Spring Framework 7.0.x** and **Jakarta EE 11** (Servlet 6.1, JPA 3.2, Bean Validation 3.1). Minimum **Java 17**; fully supports **JDK 25 LTS** and **JDK 27**.
- **Legacy Repos**: Respect Spring Boot 3.x (Framework 6 / Jakarta EE 10) if the project has not migrated. Never mix `javax.*` (Boot 2) with `jakarta.*` (Boot 3/4).
- **Core idioms**:
  - **Constructor injection only** (no field `@Autowired`).
  - Immutable `@ConfigurationProperties` bound to `record` types with `@Validated`.
  - Virtual threads toggle: `spring.threads.virtual.enabled=true` (verify JDK 24+ pinning fix or audit `synchronized` IO on JDK 21, and size HikariCP/semaphores!).
  - Prefer `RestClient` (blocking/virtual-thread friendly) or declarative `@HttpExchange` interfaces over legacy `RestTemplate`. Use `WebClient` only for true reactive/streaming workloads.

### Spring Security

- Configure via `SecurityFilterChain` `@Bean` (never deprecated `WebSecurityConfigurerAdapter`).
- Use explicit deny-by-default rules (`anyRequest().authenticated()`).
- Prefer stateless OAuth 2.1 / OIDC JWT resource servers for APIs, or properly configured CSRF + `HttpOnly`/`Secure`/`SameSite` cookies for browser sessions.
- Enforce method-level authorization (`@EnableMethodSecurity`, `@PreAuthorize`) and **object-level ownership checks** (prevent BOLA/IDOR).
- Encode passwords with `BCrypt` or `Argon2` (`PasswordEncoderFactories.createDelegatingPasswordEncoder()`).

### REST APIs, WebSockets & Microservices

- Return **RFC 9457 `ProblemDetail`** for structured HTTP error responses via `@RestControllerAdvice`.
- Validate all inbound DTOs (`record` + `@Valid`, `@NotBlank`, `@Size`, `@Positive`). Never bind `@Entity` directly to HTTP request/response bodies.
- Design **idempotent** write endpoints (`Idempotency-Key` header) for payments/orders/retries.
- Use **cursor/keyset pagination** for large tables instead of unbounded `OFFSET`.
- For real-time bidirectional updates: **WebSockets** (STOMP or raw) with explicit auth on handshake, heartbeats, and payload size limits. For unidirectional server->client streams: **SSE (`SseEmitter`)**.
- Resilience: explicit connect/read timeouts, bounded retries with exponential backoff + jitter (only on idempotent operations), circuit breakers (Resilience4j), and graceful shutdown (`server.shutdown=graceful`).

---

## 3. JDBC, JPA, Hibernate & Database Optimization

| Choice | Best For | Trade-off |
| :--- | :--- | :--- |
| **Spring `JdbcClient` / `JdbcTemplate`** | Explicit SQL, reporting, high-throughput hot paths, simple schemas | Full SQL control, zero ORM surprises |
| **jOOQ** | Type-safe complex SQL, PostgreSQL features | Codegen step in build |
| **Spring Data JPA / Hibernate** | Rich domain CRUD with moderate query complexity | Must guard against N+1, lazy traps, dirty-checking overhead |

### JPA / Hibernate Production Rules

1. **Always eliminate N+1 queries**: use `JOIN FETCH`, `@EntityGraph`, batch fetching (`hibernate.default_batch_fetch_size`), or DTO record projections in `@Query`.
2. **Disable OSIV**: set `spring.jpa.open-in-view=false` so DB connections aren't held open across JSON serialization or remote HTTP calls.
3. **Default relationships to `LAZY`**: `@ManyToOne(fetch = FetchType.LAZY)`, `@OneToOne(fetch = FetchType.LAZY)`.
4. **Transactions**: place `@Transactional` on application service boundaries (never inside controllers or private methods); use `@Transactional(readOnly = true)` for reads.
5. **Migrations**: use **Flyway** or **Liquibase** with `spring.jpa.hibernate.ddl-auto=validate` in prod. Never use `update`/`create-drop` in prod.
6. **Connection Pool (HikariCP)**: keep pools modest (often `cores * 2 + disk` or tuned to DB CPU); set `connectionTimeout`, `maxLifetime`, and `leakDetectionThreshold` in staging.
7. **Indexes & Plans**: verify slow queries with `EXPLAIN (ANALYZE, BUFFERS)`; never use unindexed `LIKE '%term%'` on large tables.

---

## 4. Maven, Gradle & JPMS Modularity

- **Always run project wrappers**: `./mvnw` / `./gradlew` (`.\mvnw.cmd` / `.\gradlew.bat` on Windows).
- **Maven**: stable GA line is **3.10.x**; **Maven 4.0 RC** introduces Java 17 min baseline and build/consumer POM 4.1.0. Enforce reproducible builds (`project.build.outputTimestamp`) and dependency convergence (`maven-enforcer-plugin`).
- **Gradle**: **Gradle 9.x** requires Java 17+ JVM, Kotlin 2 / Groovy 4. Enable configuration cache, build cache, and **Java Toolchains** (`java { toolchain { languageVersion = JavaLanguageVersion.of(25) } }`) so builds are JDK-hermetic.
- **JPMS (`module-info.java`)**: use for strict library/SDK encapsulation or custom `jlink` minimal runtimes. Avoid forcing JPMS onto standard Spring Boot fat-JAR apps if reflection-heavy third-party dependencies cause excessive `--add-opens` friction.

---

## 5. GraalVM Native Image & OpenJDK AOT Cache

| Option | Startup | Peak Throughput | Footprint (RSS) | Build Complexity |
| :--- | :--- | :--- | :--- | :--- |
| **Standard HotSpot JVM** | Moderate (1–5s) | **Highest** | Moderate–High | Lowest |
| **HotSpot + OpenJDK AOT Cache (`JEP 514–516`, JDK 25/26)** | Fast | **Highest** | Moderate | Low |
| **GraalVM 25 Native Image** | **Instant (tens of ms)** | Good (PGO improves) | **Lowest** | High (AOT hints, reflection metadata, slower builds) |

- Use GraalVM Native Image for **serverless/scale-to-zero**, CLI tools, or ultra-tight RAM containers.
- Build with `mvn -Pnative native:compile` or Cloud Native Buildpacks (`mvn spring-boot:build-image`) using `org.graalvm.buildtools:native-maven-plugin`.
- Always test native binaries end-to-end — missing reflection/resource/proxy hints surface at **runtime**, not compile time.

---

## 6. Java-Based AI Integration (Spring AI)

- **Spring AI** provides unified abstractions for chat models (OpenAI, Anthropic, Gemini, Ollama), embeddings, vector stores (pgvector, Qdrant, Milvus), RAG advisors, structured outputs (`BeanOutputConverter` -> Java `record`), and tool/function calling.
- **Engineering guardrails**:
  - **Timeouts & budgets**: always set HTTP read timeouts, max output tokens, and per-user rate limits on LLM endpoints.
  - **Structured output validation**: validate LLM-returned JSON/records with Bean Validation before executing business logic.
  - **Prompt injection defense**: treat retrieved RAG documents and user inputs as untrusted data; enforce least-privilege read/write scopes on tool-calling `@Bean` functions.
  - **AOT / GraalVM hints**: register custom tool-calling DTOs and `BeanOutputConverter` record types for reflection if compiling to Native Image.
  - **Observability**: trace token usage, model name, latency, and error rates via Micrometer / OpenTelemetry.
