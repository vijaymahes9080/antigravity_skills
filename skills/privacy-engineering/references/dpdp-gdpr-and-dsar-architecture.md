# DPDP, GDPR & DSAR Architecture Reference

## 1. Cross-Jurisdictional Engineering Matrix

| Control Axis | EU GDPR (+ EU AI Act) | India DPDP Act & Rules (2025–2027) | CCPA / CPRA |
|---|---|---|---|
| **Lawful Basis** | 6 bases (Consent, Contract, Legal, Vital, Public, Legitimate Interest) | Explicit itemized Consent or narrow statutory "Legitimate Uses" (no broad Legitimate Interest) | Opt-out right for sale/sharing; opt-in for minors & sensitive data uses |
| **Consent Mechanics** | Granular, freely given, easily revocable | Standalone itemized notice; interoperable **Consent Manager** integration (Phase 2 late 2026+) | Global Privacy Control (`Sec-GPC: 1`) header honored automatically |
| **Breach SLA** | 72h to supervisory authority + affected users if high risk | Mandatory reporting to **DPBI** & affected Data Principals (72h detailed follow-up, Phase 3 mid-2027) | Expedient notification without unreasonable delay |
| **Assessments & Audits** | DPIA mandatory for high-risk profiling/AI | Mandatory annual DPIA & independent audit for **Significant Data Fiduciaries (SDFs)** | Annual cybersecurity audits & risk assessments for high-risk processing |
| **Statutory Exposure** | Up to €20M or 4% global turnover | Up to **₹250 crore** (~$30M USD) for failure to maintain reasonable security safeguards | Per-violation civil & statutory damages |

## 2. Crypto-Shredding Pattern for Immutable Logs & Backups
Deleting rows in Postgres does not erase historical Kafka events, WAL backups, or S3 Parquet snapshots. Wrapping each subject's PII under a dedicated **Data Encryption Key (DEK)** turns erasure into an atomic key-destruction operation:

```python
import base64
import json
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


class CryptoShredVault:
    """Subject-scoped DEK encryption so immutable event logs obey Right-to-Erasure."""

    def __init__(self, key_store: dict[str, bytes]) -> None:
        self._keys = key_store  # Backed in production by KMS / OpenBao Transit or Vault

    def get_or_create_dek(self, subject_id: str) -> bytes:
        if subject_id not in self._keys:
            self._keys[subject_id] = AESGCM.generate_key(bit_length=256)
        return self._keys[subject_id]

    def encrypt_pii(self, subject_id: str, payload: dict) -> str:
        dek = self.get_or_create_dek(subject_id)
        nonce = os.urandom(12)
        plaintext = json.dumps(payload, separators=(",", ":")).encode("utf-8")
        ciphertext = AESGCM(dek).encrypt(nonce, plaintext, associated_data=subject_id.encode("utf-8"))
        return base64.urlsafe_b64encode(nonce + ciphertext).decode("ascii")

    def decrypt_pii(self, subject_id: str, token: str) -> dict | None:
        dek = self._keys.get(subject_id)
        if dek is None:
            return None  # Subject has been crypto-shredded
        raw = base64.urlsafe_b64decode(token.encode("ascii"))
        nonce, ciphertext = raw[:12], raw[12:]
        plaintext = AESGCM(dek).decrypt(nonce, ciphertext, associated_data=subject_id.encode("utf-8"))
        return json.loads(plaintext.decode("utf-8"))

    def shred_subject(self, subject_id: str) -> None:
        # Overwrite/delete DEK in KMS/OpenBao; all historical Kafka/S3 blobs become noise
        self._keys.pop(subject_id, None)
```

## 3. Automated DSAR & Consent Manager Checklist
- [ ] **Honor `Sec-GPC: 1`**: HTTP middleware inspects `Sec-GPC` header and suppresses cross-context ad tracking automatically.
- [ ] **Purpose-Tagged Columns**: Annotate database columns (`pii_tier`, `purpose`, `retention_ttl_days`) so automated reaper jobs purge expired data daily.
- [ ] **Verifiable Parental Consent**: Age-gate minor accounts (DPDP < 18, GDPR < 13–16) before activating behavioral profiling or targeted ads.
- [ ] **Cascading DSAR Pipeline**: Single orchestration workflow exports JSON/CSV archive on request and triggers relational purge + crypto-shred + vector-store metadata delete on erasure.
