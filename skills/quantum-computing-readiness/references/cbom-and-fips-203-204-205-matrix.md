# CycloneDX CBOM Discovery & NIST FIPS 203 / 204 / 205 Matrix

## 1. NIST Finalized PQC Standards & Payload Sizes

| Standard | Algorithm Family | Security / Parameter Sets | Public Key (Bytes) | Ciphertext / Sig (Bytes) | Primary Use Case |
|---|---|---|---|---|---|
| **FIPS 203** | **ML-KEM** (Kyber) | `ML-KEM-512` / `768` / `1024` | 800 / **1,184** / 1,568 | 768 / **1,088** / 1,568 | Key encapsulation & hybrid TLS (`X25519MLKEM768`) |
| **FIPS 204** | **ML-DSA** (Dilithium) | `ML-DSA-44` / `65` / `87` | 1,312 / **1,952** / 2,592 | 2,420 / **3,309** / 4,627 | General digital signatures, PKI certs, API tokens |
| **FIPS 205** | **SLH-DSA** (SPHINCS+) | 128s/f, 192s/f, 256s/f | 32 – 64 | **7,856 – 49,856** | Conservative hash-only fallback; firmware/root CA signing |

### CNSA 2.0 Alignment Notes
- **Symmetric & Hashing**: AES-256 and SHA-384 / SHA-512 / SHA-3-384 remain quantum-resilient; eliminate AES-128 and SHA-1/SHA-256 where CNSA 2.0 mandates 192/256-bit post-quantum security margins.
- **Commercial vs CNSA 2.0**: Commercial TLS standardizes on `X25519MLKEM768` and `ML-DSA-65`; CNSA 2.0 specifies `ML-KEM-1024` and `ML-DSA-87` (plus LMS/XMSS/SLH-DSA for long-lived firmware/software signing).

## 2. Automated CBOM Generation Workflow
Treat a **Cryptographic Bill of Materials (CBOM)** as a continuous CI artifact alongside your SBOM:
```bash
# Generate CycloneDX v1.6+ BOM including crypto assets via cdxgen / cbomkit
npx @cyclonedx/cdxgen -t python -o cbom.json .
# Or scan certs/keys/binaries directly for RSA/ECC usage
openssl x509 -in cert.pem -noout -text | grep -E "Public Key Algorithm|Signature Algorithm"
```
Every CBOM record must capture: `(algorithm, key_size_or_param, asset_type [tls|jwt|db_envelope|firmware], secrecy_horizon_years, owner_service)`.

## 3. Crypto-Agility Envelope Pattern (Python)
Decouple callers from raw key lengths and OIDs so migrating algorithms never breaks serialization or DB columns:

```python
from dataclasses import dataclass
from typing import Protocol
import hashlib
import hmac
import os


class KeyEncapsulationSuite(Protocol):
    suite_id: str
    def encapsulate(self, peer_public_key: bytes) -> tuple[bytes, bytes]: ...


@dataclass(frozen=True)
class HybridX25519MLKEM768Envelope:
    """Versioned crypto-agile envelope binding classical + PQC shared secrets via HKDF-style domain separation."""
    suite_id: str = "HYBRID-X25519-MLKEM768-V1"

    def combine_shared_secrets(self, classical_ss: bytes, pqc_ss: bytes, context: bytes) -> bytes:
        if len(classical_ss) < 32 or len(pqc_ss) < 32:
            raise ValueError("Shared secret material below 256-bit entropy floor")
        # Domain-separated combiner: breaks only if BOTH classical and PQC primitives fail
        prk = hmac.new(b"pqc-hybrid-combiner-v1", classical_ss + pqc_ss, hashlib.sha384).digest()
        return hmac.new(prk, self.suite_id.encode("ascii") + context, hashlib.sha384).digest()[:32]

    @staticmethod
    def serialize_payload(suite_id: str, ciphertext: bytes) -> dict[str, str]:
        return {"alg": suite_id, "ct_hex": ciphertext.hex()}
```
