# Java Programming Pro Max

An independent, reusable, version-aware AI programming skill for **Java 17–27** (including **JDK 25 LTS** and **JDK 27**), **Spring Boot 4 / Spring Framework 7**, **JUnit 6**, **Maven 3.10/4**, **Gradle 9**, **GraalVM 25**, JVM internals, concurrency, security, testing, and production deployment.

## Structure

```text
java-programming-pro-max/
├── SKILL.md                              # Core instructions, modes, 11-step workflow
├── agents/
│   └── openai.yaml                       # Agent metadata & invocation policy
├── references/
│   ├── java-language.md                  # JDK 17–27, OOP/SOLID, DSA, Loom, CompletableFuture
│   ├── enterprise-architecture.md        # Spring Boot 4, DDD, JPA/JDBC, Maven/Gradle, GraalVM, Spring AI
│   ├── jvm-performance.md                # Bytecode, JIT, G1/ZGC/Shenandoah, JFR/JMC/JMH, low-RAM
│   ├── testing-security.md               # OWASP, Auth, CVE audits, JUnit 6, Mockito, Testcontainers
│   └── development-workflows.md          # CI/CD, Docker, OTel, debugging playbooks, mode checklists
└── scripts/
    ├── inspect_java_project.py           # Zero-dependency Java project/risk inspector
    └── validate_skill.py                 # Skill structure, frontmatter, and link validator
```

## Operating Modes

`LEARN` · `BUILD` · `ARCHITECT` · `DEBUG` · `OPTIMIZE` · `RESEARCH` · `REVIEW` · `TEST` · `INTERVIEW` · `DEPLOY`

## Validation

```bash
python scripts/validate_skill.py .
python scripts/inspect_java_project.py /path/to/java-project
```

## Installation

Copy the `java-programming-pro-max` directory into your agent's skills directory:
- **Antigravity (global)**: `~/.gemini/config/skills/java-programming-pro-max`
- **Antigravity (project-scoped)**: `.agents/skills/java-programming-pro-max`

## Primary Sources

- https://dev.java/
- https://openjdk.org/
- https://docs.oracle.com/en/java/
- https://spring.io/
- https://maven.apache.org/
- https://docs.gradle.org/
- https://junit.org/
