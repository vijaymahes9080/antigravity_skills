# Testing, Security & Verification Reference

Covers OWASP/AppSec hardening, authentication/authorization, input validation,
dependency/CVE analysis, JUnit 6/5, Mockito, Testcontainers, property-based
testing, and end-to-end verification.

## 1. Security Engineering & OWASP Hardening

### Top Java / Spring Security Risks & Defenses

| Vulnerability | Vulnerable Pattern | Safe Modern Pattern |
| :--- | :--- | :--- |
| **SQL Injection** | `"SELECT * FROM users WHERE name = '" + name + "'"` | Parameterized queries (`JdbcClient`, JPA `:param`, jOOQ) |
| **BOLA / IDOR** | `repo.findById(id)` without owner/tenant check | Scope query by `principal.tenantId()` / `@PreAuthorize` |
| **Jackson Deserialization RCE** | `ObjectMapper.enableDefaultTyping()` on untrusted JSON | Default typed binding; never polymorphic typing on untrusted input |
| **XXE (XML External Entity)** | Default `DocumentBuilderFactory` / `SAXParserFactory` | Disable `disallow-doctype-decl`, external entities, DTD loading |
| **SSRF** | Fetching user-supplied URLs via `HttpClient` / `RestClient` | Allowlist schemes (`https`), hosts, resolve & block private/metadata IPs |
| **Path Traversal** | `Path.of(base, userInput)` unchecked | `target = base.resolve(userInput).normalize()`; verify `target.startsWith(base)` |
| **Command Injection** | `Runtime.exec("sh -c " + userInput)` | `ProcessBuilder` with discrete argument array, strict allowlist |
| **Weak Crypto / Secrets** | MD5/SHA-1 for passwords, hardcoded JWT keys, `java.util.Random` | `Argon2`/`BCrypt`, `SecureRandom`, env/Vault secrets, TLS 1.3 (JDK 27 `JEP 527` post-quantum hybrid key exchange) |
| **Log Injection / Secret Leak** | Logging raw passwords, tokens, PII, or unsanitized CRLF | Structured JSON logging, mask sensitive fields; JDK 27 `JEP 536` JFR redaction |

### Input Validation & Boundary Hygiene

- Validate every external boundary (HTTP DTOs, Kafka/SQS payloads, CLI args, file uploads) with Jakarta Bean Validation (`@NotNull`, `@NotBlank`, `@Size`, `@Pattern`, `@Email`, `@Positive`).
- Enforce request body size limits, multipart upload limits, and strict `Content-Type` checks.
- Return RFC 9457 `ProblemDetail` without exposing internal stack traces, SQL errors, or class names to clients.
- Use `SecurityFilterChain` with deny-by-default rules and explicit CORS allowlists (never `*` with `allowCredentials(true)`).

### Dependency & Supply-Chain Security

- Audit CVEs continuously with:
  - **Maven**: `org.owasp:dependency-check-maven`, `osv-scanner`, or GitHub Dependabot/CodeQL.
  - **Gradle**: `org.owasp.dependencycheck` or `osv-scanner` against `gradle.lockfile`.
- Pin dependency versions via Spring Boot BOM / Gradle version catalogs (`libs.versions.toml`).
- Verify reproducible builds and generate SBOMs (CycloneDX Maven/Gradle plugin) for production artifacts.
- Remove unused starters/transitives promptly; fewer jars = smaller attack surface.

---

## 2. Testing Strategy Pyramid

| Layer | Tooling | Speed | What It Verifies |
| :--- | :--- | :--- | :--- |
| **Unit** | **JUnit 6** (or 5.14.x on legacy), **AssertJ**, **Mockito** | ms | Pure domain logic, edge cases, invariants, error paths |
| **Property-Based** | **jqwik** (JUnit Platform engine) | ms–s | Algebraic invariants, parsers, serialization round-trips, boundary fuzzing |
| **Slice** | `@WebMvcTest`, `@DataJpaTest`, `@JsonTest` | s | HTTP serialization/validation/security filters, JPA queries & mappings |
| **Integration** | `@SpringBootTest` + **Testcontainers** | s–min | Real PostgreSQL/Redis/Kafka containers, Flyway migrations, transactions |
| **Contract / E2E** | `MockMvc` / `RestTestClient` / Playwright / REST Assured | s–min | Full user flows, OpenAPI schema conformance, GraalVM native smoke tests |

---

## 3. JUnit 6 & Modern Testing Idioms (Verified 2027-01)

- **JUnit 6.x** (latest stable **6.1.3**) unifies module version numbers across JUnit Platform/Jupiter/Vintage and requires **Java 17+**. (JUnit 5 concluded at 5.14.x.)
- **Naming**: describe behavior, not implementation — e.g., `rejectsNegativePaymentAmount()`.
- **Structure**: Arrange -> Act -> Assert (keep one clear assertion focus per test).
- **Parameterized tests**: use `@ParameterizedTest` with `@ValueSource`, `@CsvSource`, or `@MethodSource` for boundary tables (empty, null, max, negative, unicode).
- **AssertJ**: prefer `assertThat(actual).isEqualTo(expected)` and `assertThatThrownBy(...).isInstanceOf(...)` over raw boolean assertions.

```java
@ParameterizedTest
@ValueSource(longs = {0, -1, Long.MIN_VALUE})
void rejectsNonPositiveAmount(long amountCents) {
    assertThatThrownBy(() -> new Approved("tx-1", amountCents))
        .isInstanceOf(IllegalArgumentException.class)
        .hasMessageContaining("positive");
}
```

### Mockito Discipline

- **Mock boundaries, not value objects**: never mock `record`s, entities, or pure domain helpers.
- Avoid over-mocking that merely echoes the implementation ("tautological tests").
- Prefer `ArgumentCaptor` or fake in-memory repositories when testing complex multi-step state changes.
- Verify no unintended side effects with `verifyNoMoreInteractions(...)` selectively, only when contractually required.

### Testcontainers Best Practices

- Test against the **exact production database/broker major version** (e.g., `postgres:17-alpine`), never H2 as a substitute for PostgreSQL JSONB/locking/migration behavior.
- Use `@ServiceConnection` (Spring Boot) to wire container JDBC URLs cleanly without manual `@DynamicPropertySource` boilerplate.
- Keep container lifecycle reusable within a test suite (`@Testcontainers` + singleton base class or static fields) to avoid paying startup cost per test class.
- Use **Awaitility** instead of `Thread.sleep(...)` for async assertions.

---

## 4. Concurrency & Negative Security Tests

- Test multi-threaded components under contention using `CountDownLatch` + `ExecutorService` + `CompletableFuture.allOf` to trigger race windows deterministically.
- Always write **negative security tests** alongside happy paths:
  - Unauthenticated -> `401 Unauthorized`
  - Wrong role / wrong tenant (BOLA) -> `403 Forbidden` or `404 Not Found`
  - Oversized / malformed JSON / invalid enum -> `400 Bad Request` with `ProblemDetail`
  - Duplicate `Idempotency-Key` -> safe replay, no double charge
