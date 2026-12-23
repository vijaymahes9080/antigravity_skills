---
name: quantum-computing-readiness
description: Post-Quantum Cryptography (PQC) migration, NIST PQC standards (FIPS 203 ML-KEM/Kyber, FIPS 204 ML-DSA/Dilithium, FIPS 205 SLH-DSA/SPHINCS+), cryptographic inventory scanning, hybrid classical-quantum TLS, and harvest-now-decrypt-later defense.
---

# Master Post-Quantum Cryptography (PQC) Engineering

## 1. Intended Role & Domain
- **Primary Domain**: Cybersecurity, Cryptography & Infrastructure Security
- **Target Roles**: PQC Specialist, Cryptographic Security Architect, Infrastructure Security Engineer
- **Architectural Layer**: Layer 2 (Specialized Technical Skills)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: `"post-quantum cryptography"`, `"pqc migration"`, `"fips 203"`, `"fips 204"`, `"fips 205"`, `"ml-kem"`, `"kyber"`, `"ml-dsa"`, `"dilithium"`, `"sphincs+"`, `"hybrid tls"`, `"harvest now decrypt later"`, `"quantum resistance"`.
- **Contextual Inferences**: Upgrading RSA/ECC before Shor's algorithm risk, building Cryptographic Bills of Materials (CBOM), or configuring hybrid key exchange.
- **Chained Predecessors**: `appsec-owasp-audit`, `cybersecurity-sast-vulnerability-scan`, `cloud-security-hardening`.
- **Explicit Exclusions**:
  - Routine frontend styling or simple CRUD database queries without cryptographic scope.

## 3. Real-Time Execution & Research Workflow
1. **Live Standards Check & Cryptographic Inventory (CBOM) Scan**:
   - Use `search_web` to verify current NIST PQC standard updates (FIPS 203/204/205), CNSA 2.0 timelines, and OpenSSL/BoringSSL/Go hybrid TLS support.
   ```bash
   openssl version
   grep -rnE "(RSA|ECDSA|ECDH|secp256k1|crypto/tls|OpenSSL)" . 2>/dev/null
   ```
   - Catalog all RSA (`< 3072-bit`), ECC (`secp256r1`, `secp256k1`), and DH/ECDH usages.
2. **HNDL Threat Prioritization**:
   - Prioritize data with secrecy lifespans `> 5–10 years` (health, financial, government telemetry) against Harvest-Now-Decrypt-Later (HNDL) attacks.
3. **Hybrid Key Encapsulation (FIPS 203 ML-KEM)**:
   - Deploy hybrid TLS 1.3 (`X25519MLKEM768`) via OpenSSL 3.3+ (`liboqs`), BoringSSL, or Go 1.24+ so security holds if either classical or PQC has a flaw.
4. **Digital Signature Migration (FIPS 204 ML-DSA / FIPS 205 SLH-DSA)**:
   - Abstract signing/verification behind crypto-agile interfaces to swap RSA/ECDSA for ML-DSA without rewriting business logic.

```python
import os, hashlib

class QuantumSafeKEM:
    """Crypto-agility wrapper illustrating hybrid X25519 + FIPS 203 (ML-KEM-768)."""
    def __init__(self, algorithm: str = "ML-KEM-768"):
        self.algorithm = algorithm
        self.classical = "X25519"

    def generate_hybrid_keypair(self) -> dict[str, bytes]:
        c_priv, q_priv = os.urandom(32), os.urandom(64)
        c_pub = hashlib.sha256(b"classical:" + c_priv).digest()
        q_pub = hashlib.sha3_256(b"pqc_ml_kem_768:" + q_priv).digest()
        return {"public_key": c_pub + q_pub, "private_key": c_priv + q_priv}
```

## 4. Efficiency, Effectiveness & Creativity
- **Crypto-Agility Abstraction**: Centralize algorithm selection in config/interfaces so rotating from RSA→Hybrid→Pure PQC is a configuration change, not a codebase rewrite.
- **Edge-Termination First**: Enable hybrid `X25519MLKEM768` at ingress/CDN/load-balancers first to immediately neutralize Harvest-Now-Decrypt-Later (HNDL) traffic capture while internal services migrate.

## 5. Verification Gates & Quality Standards
- **TLS & CBOM Gate**: Verify hybrid group negotiation (`openssl s_client -groups X25519MLKEM768`) and confirm zero uninventoried legacy RSA/ECC keys remain in high-retention pipelines.

## 6. Anti-Patterns & Edge Cases
- **Anti-Pattern**: Deploying pure PQC without classical hybrid fallback during early transition (exposes systems to novel PQC implementation bugs).
- **Edge Case**: Larger PQC key/signature sizes (ML-DSA signatures are ~2.4KB+)—verify MTU, HTTP header limits, and certificate chain buffers.

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Crypto-Agility First**: Decouple algorithms behind clean abstractions and maintain a live cryptographic inventory (keys, certs, TLS, long-lived archives)—migration speed beats guessing exact Q-Day dates.
- **Defend Harvest-Now-Decrypt-Later**: Prioritize hybrid classical + NIST PQC (`FIPS 203 ML-KEM`, `FIPS 204 ML-DSA`, `FIPS 205 SLH-DSA`) on high-sensitivity, long-retention data paths.
- **Honest Risk Triage**: Focus effort on asymmetric public-key rotation and certificate/MTU compatibility rather than premature symmetric-key panic.
