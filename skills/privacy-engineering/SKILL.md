---
name: privacy-engineering
description: Privacy-by-design architecture, automated PII discovery and redaction, differential privacy, synthetic data, GDPR/CCPA/India DPDP Act & Rules compliance, crypto-shredding, and Privacy Impact Assessments (PIAs/DPIAs).
---

# Privacy Engineering, PETs & Regulatory Compliance-as-Code

Policy PDFs never stopped a data breach or a DSAR erasure failure. Real privacy engineering replaces trust with architecture: minimize ingestion at the edge, crypto-shred immutable logs via per-subject Data Encryption Keys, scrub telemetry before persistence, and enforce mathematical privacy budgets on analytics and AI training data.

## 1. Activation Boundaries & Sibling Routing
- **Use when**: Designing PII schemas, building GDPR/CCPA/DPDP DSAR & Right-to-Erasure pipelines, configuring OTel/log PII scrubbers, applying differential privacy or synthetic data, or authoring technical DPIAs/PIAs.
- **Hand off via `/automatic-choose-skills`**:
  - Auth/BOLA/LLM prompt-injection security controls -> `appsec-owasp-audit`
  - KMS key rotation & cloud bucket isolation -> `cloud-security-hardening`
  - PostgreSQL schema indexing & row-level partitioning -> `database-postgresql-performance-optimization`
  - Quantum-resistant encryption for long-lived personal archives -> `quantum-computing-readiness`
- **Exclude**: Network firewall or CSS changes carrying zero personal data, consent, or telemetry scope.

## 2. Production War Stories & Failure Modes
- **The 3-Quasi-Identifier Re-Identification**: A mobility platform dropped `name` and `email` from exported trip analytics, calling the dataset "anonymous." An external researcher joined `(5-digit ZIP, birth year, gender)` with public voter rolls—uniquely identifying 63% of riders and exposing medical clinic visits. Stripping direct identifiers is pseudonymization, not anonymization; apply $k$-anonymity ($k \ge 10$ with $l$-diversity) or $(\epsilon, \delta)$-differential privacy before export.
- **Right-to-Erasure Broken by Immutable Event Logs**: Deleting a user row in Postgres failed GDPR Article 17 audits because 14 months of Kafka topics, S3 Parquet lakehouse snapshots, and RAG vector embeddings still held raw emails and addresses. Solve immutability with **Crypto-Shredding**: encrypt personal fields per `subject_id` using a dedicated DEK stored in a key vault; erasing the subject destroys their DEK, rendering all historical replicas and immutable backups cryptographically unrecoverable.
- **AI Semantic Cache & Telemetry Leakage**: An internal OpenTelemetry collector exported `http.request.body` and LLM prompts verbatim into Elasticsearch, leaking customer SSNs and medical histories to every engineer with Kibana read access. Always strip PII inside the ingestion pipeline (`transform` processor) and require explicit opt-in before capturing GenAI prompt content.
- **Static-Site `public/` Unlinked Asset Leaks**: Removing links to a resume PDF, personal photo, or certificate folder from UI components does not stop Vite or Next.js from copying everything inside `public/` into `dist/`/`out/` and publishing it on GitHub Pages. Audit `public/`, compiled output, Open Graph images, JSON-LD, favicons, and repository handles together before every anonymous or privacy-safe deploy.

## 3. Core Mental Model: Privacy Budget & Erasure Boundary
Design every personal-data pipeline around three enforceable invariants:
1. **Minimize & Segregate at Ingestion**: Split **Identity Vault** (direct identifiers + consent state) from **Behavioral/Analytical Store** (pseudonymous `subject_token`), linked only via a keyed HMAC or vault lookup.
2. **Crypto-Shred Immutable Streams**: Never write plaintext PII to append-only logs, backups, or vector stores without wrapping it under a subject-scoped DEK with automated TTL/revocation.
3. **Budget Every Analytical Query**: Track cumulative $(\epsilon, \delta)$ privacy loss across repeated analytical queries or synthetic model training runs so composition attacks cannot reconstruct individuals.

## 4. Real-Time Execution & Compliance Workflow

### Step 1: Jurisdiction Discovery & Schema Classification
Check current regulatory timelines via `search_web` (e.g., **India DPDP Rules 2025–2027** Consent Manager onboarding & 72h DPBI breach notices, **GDPR**, **CCPA/CPRA**, **EU AI Act** training-data transparency) and scan repositories for unindexed personal fields:
```bash
rg -n -i "(ssn|aadhaar|pan_number|passport|date_of_birth|phone_number|home_address|biometric)" src/ db/
```
Classify fields into **Direct Identifiers**, **Quasi-Identifiers** (ZIP, DOB, IP, device fingerprint), and **Sensitive Attributes** (health, financial, minor status).

### Step 2: Automated Telemetry & Log Redaction
Run deterministic PII scrubbing at the application boundary and inside OpenTelemetry collectors before logs or traces leave the host. See [Differential Privacy & PII Scrubbing Patterns](references/differential-privacy-and-pii-scrubbing.md).

### Step 3: Crypto-Shredding, Consent Managers & DSAR Pipelines
Implement itemized consent receipts, automated DSAR export (`<= 30 days` GDPR SLA), verifiable parental consent gates for minors (DPDP), and per-subject DEK destruction documented in [DPDP, GDPR & DSAR Architecture](references/dpdp-gdpr-and-dsar-architecture.md).

### Step 4: Non-Production Data Isolation
Ban raw production database dumps in staging/CI. Generate synthetic datasets (`Faker` + schema constraints) or differentially private aggregates (`diffprivlib` / `OpenDP`) for QA and ML prototyping.

## 5. Deep Reference Guides
- [DPDP, GDPR & DSAR Architecture](references/dpdp-gdpr-and-dsar-architecture.md) — Cross-jurisdiction engineering matrix (GDPR vs CCPA vs India DPDP Rules 2025–2027), Consent Manager webhook contract, Crypto-Shredding KMS design, and DPIA checklist.
- [Differential Privacy & PII Scrubbing Patterns](references/differential-privacy-and-pii-scrubbing.md) — Python + Presidio/OTel collector redaction pipelines, $(\epsilon, \delta)$-differential privacy budget composition, and synthetic data memorization checks.

## 6. Antigravity Workflow Hooks (`/grill-me`, `/learn`, `/boost`)
- **`/grill-me` (Pre-Architecture Interrogation)**: Ask one question at a time with a recommended default: (1) primary jurisdictions & classification (GDPR/CCPA vs India DPDP Significant Data Fiduciary)? (2) erasure strategy across immutable logs/backups (per-subject Crypto-Shredding DEK vs tombstoned Iceberg/Parquet rewrite)? (3) analytics model (strict $(\epsilon, \delta)$-DP budget vs aggregated $k$-anonymized cohorts)? (4) RAG/AI retention rule (zero-retention inference vs consented tenant-isolated index)?
- **`/boost` (Deep Privacy Escalation)**: Trigger `/boost` when designing multi-region data-residency routing (DPDP Section 16 cross-border restrictions), calculating tight privacy-budget composition across ML epochs, or eliminating linkage vectors in graph/location datasets.
- **`/learn` (Post-Audit Rule Capture)**: Whenever a field slips into logs, error trackers, or analytics unmasked, promote the schema linter check or OTel redaction rule into CI so schema migrations cannot introduce unannotated PII columns.

## 7. Verification Gates & 2026–2040 Invariants
- **Verification Gate**:
  1. Log/OTel scrubber test suite asserts zero raw emails, phone numbers, government IDs, or payment tokens survive redaction.
  2. DSAR integration test verifies subject deletion destroys the subject DEK and renders historical Kafka/S3/DB payloads undecryptable.
  3. Staging/CI seed verification confirms zero production PII rows exist outside prod enclaves.
  4. Static/public-site privacy check asserts zero unapproved personal files, names, emails, phone numbers, IDs, or institution strings remain in `public/`, metadata/JSON-LD, or compiled output (`dist/`/`out/`).
- **2026–2040 Invariants**: Privacy shifts from reactive legal paperwork to **programmable PETs**—per-subject crypto-shredding, schema-annotated PII registries, verifiable Consent Manager APIs, and differential privacy budgets enforced directly in query engines and AI training pipelines.
