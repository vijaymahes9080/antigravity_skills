---
name: privacy-engineering
description: Privacy-by-design architecture, automated PII discovery and masking, differential privacy, synthetic data generation, GDPR/CCPA/DPDP regulatory compliance, cryptographic anonymization, and Privacy Impact Assessments (PIAs).
---

# Master Privacy & Data Protection Engineering

## 1. Intended Role & Domain
- **Primary Domain**: Cybersecurity, Privacy & Regulatory Governance
- **Target Roles**: Privacy Engineer, Data Protection Technical Lead, Security Architect
- **Architectural Layer**: Layer 2 (Specialized Technical Skills)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: `"privacy engineering"`, `"pii masking"`, `"gdpr compliance"`, `"ccpa"`, `"dpdp"`, `"differential privacy"`, `"synthetic data"`, `"privacy impact assessment"`, `"data anonymization"`, `"consent management"`.
- **Contextual Inferences**: Handling personal data (emails, SSNs, health/financial records), building DSAR/erasure pipelines, or scrubbing telemetry logs.
- **Chained Predecessors**: `appsec-owasp-audit`, `cybersecurity-sast-vulnerability-scan`, `database-postgresql-performance-optimization`.
- **Explicit Exclusions**:
  - Routine network firewall configuration without personal data context.
  - Pure frontend visual styling without data-collection forms.

## 3. Real-Time Execution & Research Workflow
1. **Live Regulatory Check & PII Discovery**:
   - Use `search_web` to verify current GDPR, CCPA/CPRA, or India DPDP enforcement guidance and retention requirements for the target jurisdiction.
   ```bash
   grep -rnE "(ssn|passport|email|phone|birthdate|credit_card)" . 2>/dev/null
   ```
   - Classify into Direct Identifiers (SSN, Email, Name), Quasi-Identifiers (ZIP, DOB, Gender), and Sensitive Attributes (Health, Biometric).
2. **Data Minimization & Cryptographic Pseudonymization**:
   - Eliminate unnecessary PII collection at ingestion. Replace direct identifiers with keyed HMACs or tokenized UUIDs; store keys separately from data tables.
3. **Logging & Telemetry Scrubbing**:
   - Redact PII before writing to stdout, log aggregators, or error trackers (Sentry).
4. **Automated DSAR & Erasure (Right to be Forgotten)**:
   - Implement cascading deletion/anonymization jobs satisfying the 30-day GDPR SLA.

```python
import re
from typing import Any

class PrivacyShield:
    PATTERNS = {
        "EMAIL": re.compile(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+"),
        "PHONE_US": re.compile(r"(?:\+?1[-. ]?)?\(?([0-9]{3})\)?[-. ]?([0-9]{3})[-. ]?([0-9]{4})"),
        "SSN": re.compile(r"\b\d{3}-\d{2}-\d{4}\b"),
        "CREDIT_CARD": re.compile(r"\b(?:\d{4}[- ]?){3}\d{4}\b"),
    }

    def redact_text(self, text: str) -> str:
        for pii_type, pattern in self.PATTERNS.items():
            text = pattern.sub(f"[REDACTED_{pii_type}]", text)
        return text

    def mask_record(self, record: dict[str, Any], sensitive_fields: list[str]) -> dict[str, Any]:
        sanitized = record.copy()
        for field in sensitive_fields:
            if val := sanitized.get(field):
                s = str(val)
                sanitized[field] = f"{s.split('@')[0][:2]}***@{s.split('@')[1]}" if "@" in s else (f"***{s[-4:]}" if len(s) >= 4 else "***")
        return sanitized
```

## 4. Efficiency, Effectiveness & Creativity
- **Synthetic Non-Prod Data**: Use `Faker` or `Presidio` + differential privacy (`Diffprivlib`) to generate realistic test datasets without ever copying production PII to staging.
- **Crypto-Shredding**: Encrypt each user's PII with a per-user Data Encryption Key (DEK); fulfilling a "Right to be Forgotten" request across immutable backups/event logs then requires only destroying that user's DEK.

## 5. Verification Gates & Quality Standards
- **Log Scrubbing Gate**: Assert `PrivacyShield().redact_text(sample_log)` leaves zero raw emails, SSNs, or card numbers.
- **DSAR Erasure Gate**: Verify cascading deletion removes or irreversibly anonymizes user records across primary DB, replicas, and backups/audit logs per policy.

## 6. Anti-Patterns & Edge Cases
- **Anti-Pattern**: Storing encryption keys in the same database table as encrypted PII.
- **Anti-Pattern**: Using reversible base64/MD5 without a secret salt as "anonymization" (vulnerable to rainbow-table reversal).
- **Edge Case**: Quasi-identifier linkage attacks—apply k-Anonymity or differential privacy noise to analytical exports.

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Data Minimization Is Ultimate Security**: The safest PII is data you never collected—enforce strict purpose limitation, TTL retention, and automated deletion pipelines by design.
- **Layered De-Identification**: Combine tokenization/masking in logs, k-anonymity/differential privacy for analytics, and strict tenant boundaries across AI/RAG stores.
- **Compliance as Code**: Build GDPR/CCPA/DPDP DSAR export/erasure flows early so audits become routine queries instead of fire drills.
