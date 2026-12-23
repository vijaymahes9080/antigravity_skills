---
name: quantum-computing-readiness
description: Post-Quantum Cryptography (PQC) migration, NIST FIPS 203 (ML-KEM), FIPS 204 (ML-DSA), and FIPS 205 (SLH-DSA), OpenSSL 3.5+ hybrid TLS (X25519MLKEM768), CycloneDX CBOM discovery, CNSA 2.0 alignment, and Harvest-Now-Decrypt-Later (HNDL) defense.
---

# Post-Quantum Cryptography (PQC) & Crypto-Agility Engineering

Quantum readiness is a systems-compatibility and lifecycle-engineering problem years before fault-tolerant quantum hardware arrives. Encrypted traffic recorded today with long secrecy horizons is already vulnerable to **Harvest-Now-Decrypt-Later (HNDL)**, and naive PQC rollouts break real networks through oversized TLS ClientHello packets, header buffer overflows, and hardcoded cipher assumptions.

## 1. Activation Scope & Cross-Skill Routing
- **Activate when**: Building Cryptographic Bills of Materials (CBOM), enabling hybrid TLS 1.3 (`X25519MLKEM768`), migrating RSA/ECDSA signing to **FIPS 204 ML-DSA** or **FIPS 205 SLH-DSA**, designing crypto-agile wrappers, or aligning roadmaps with **CNSA 2.0** / NIST PQC timelines.
- **Route via `/automatic-choose-skills`**:
  - Broader API auth/JWT/session verification -> `appsec-owasp-audit`
  - KMS CMK rotation & OpenBao/Vault secret brokering -> `cloud-security-hardening`
  - PII retention lifespans & crypto-shredding -> `privacy-engineering`
  - TLS termination inside Docker/ingress proxies -> `docker-containerization`
- **Exclude**: General CRUD UI work, routine non-cryptographic SQL tuning, or symmetric-cipher panic (AES-256 / SHA-384 remain quantum-resilient against Grover's quadratic speedup).

## 2. Production War Stories & Failure Modes
- **ClientHello Exceeding 1460-Byte TCP MSS Drops Legacy Middleboxes**: Enabling `X25519MLKEM768` adds a 1,184-byte ML-KEM-768 public key share inside the TLS 1.3 `ClientHello`, pushing the packet past a single 1,500-byte Ethernet MTU. Enterprises deploying hybrid TLS behind legacy DPI firewalls and misconfigured load balancers saw silent handshake timeouts (`ERR_CONNECTION_RESET`) on ~1.8% of B2B traffic. Always test MTU-fragmented `ClientHello` paths and maintain graceful classical TLS 1.3 fallback (`X25519`) during edge rollout.
- **mTLS Certificate Chain Blowup in Envoy/NGINX**: Swapping ECDSA P-256 certificates (~64B signature) for **ML-DSA-65** (~3,309B signature + ~1,952B public key) balloons a 3-cert mTLS chain past 16KB—tripping default proxy header buffers (`large_client_header_buffers`) and kernel socket limits. Benchmark handshake latency, cert chain size, and proxy buffer limits *before* rotating service-mesh CAs.
- **Premature Pure-PQC Deployment Without Hybrid Fallback**: Shipping standalone non-hybrid PQC before multi-year real-world cryptanalysis exposes systems to side-channel or mathematical implementation bugs. Pair classical + PQC (`X25519MLKEM768`) for key exchange so confidentiality holds if *either* primitive survives.

## 3. Core Mental Model: Mosca Secrecy-Horizon Triage & Crypto-Agility
Apply Mosca's inequality ($x + y > z$) to rank every cryptographic asset instead of boiling the ocean:
- $x$ = required data secrecy lifespan (years), $y$ = migration execution time (years), $z$ = time until cryptographically relevant quantum computers threaten RSA/ECC.
- **Priority 1 (Immediate)**: Long-retention confidential transit (`x >= 5–10` years: healthcare, defense, M&A, financial ledgers) -> deploy hybrid `X25519MLKEM768` at ingress/CDN/API gateways first.
- **Priority 2 (Near-Term)**: Root CAs, firmware/artifact signing, and long-lived code-signing roots (migrate to **ML-DSA** / **SLH-DSA** per CNSA 2.0) where root keys outlive product generations.
- **Crypto-Agility Abstraction**: Never hardcode `RSA-2048` or `ECDSA-P256` inside business logic, database schemas, or fixed-width token columns (`VARCHAR(128)` breaks on 3KB ML-DSA signatures). Bind every algorithm choice to versioned policy metadata.

## 4. Real-Time Execution & Migration Workflow

### Step 1: Probe OpenSSL/Runtime PQC Capability & Generate CBOM
Check native OpenSSL 3.5+ / Go 1.24+ / BoringSSL support and inventory all asymmetric primitives:
```bash
openssl version
openssl list -kem-algorithms 2>/dev/null | grep -i mlkem || true
rg -n "(RSA|ECDSA|ECDH|secp256r1|secp256k1|RS256|ES256|pkcs1v15)" src/ infra/
```
Verify current NIST FIPS 203/204/205 parameter guidance, OpenSSL/library release notes, and CNSA 2.0 deadlines via `search_web`. Produce a **CycloneDX v1.6+ CBOM** as detailed in [CBOM Discovery & FIPS 203/204/205 Matrix](references/cbom-and-fips-203-204-205-matrix.md).

### Step 2: Neutralize HNDL at Edge & Service-Mesh Ingress
Enable hybrid `X25519MLKEM768` (RFC 10024, OpenSSL 3.5 default TLS 1.3 group) on load balancers, CDNs, and reverse proxies first, validating MTU & handshake behavior with [Hybrid TLS & MTU Deployment Guide](references/hybrid-tls-and-mtu-deployment.md).

### Step 3: Refactor Signatures & Schemas for Crypto-Agility
Abstract signing/verification behind a versioned `CryptoSuite` interface (`alg_id`, `key_version`, variable-length `BYTEA`/`TEXT` signature storage) so rotating `Ed25519` -> `ML-DSA-65` or conservative stateless hash-based `SLH-DSA` (FIPS 205) requires zero schema migrations.

## 5. Deep Reference Guides
- [CBOM Discovery & FIPS 203/204/205 Matrix](references/cbom-and-fips-203-204-205-matrix.md) — NIST FIPS 203/204/205 key & signature byte sizes, CNSA 2.0 alignment, CycloneDX CBOM inventory workflow, and crypto-agility abstraction code.
- [Hybrid TLS & MTU Deployment Guide](references/hybrid-tls-and-mtu-deployment.md) — OpenSSL 3.5+ `X25519MLKEM768` CLI probes, NGINX/Envoy proxy buffer tuning, and middlebox ClientHello fragmentation diagnostics.

## 6. Antigravity Workflow Hooks (`/grill-me`, `/learn`, `/boost`)
- **`/grill-me` (Pre-Migration Interrogation)**: Ask one question at a time with a recommended default: (1) secrecy horizon (`> 5 yr` HNDL priority paths vs ephemeral sessions)? (2) compliance driver (commercial NIST alignment vs CNSA 2.0 ML-KEM-1024 / ML-DSA-87 / SLH-DSA)? (3) TLS stack (OpenSSL 3.5+ / BoringSSL / Go 1.24+ native vs legacy HSM/FIPS 140-3 constraints)? (4) database/JWT payload constraints (`BYTEA` vs fixed-size column limits)?
- **`/boost` (Deep Cryptographic Escalation)**: Trigger `/boost` when designing hybrid key-combiner KDFs, transitioning root PKI hierarchies without breaking pinned mobile clients, or sizing embedded/constrained firmware code-signing verification budgets (`SLH-DSA` vs `ML-DSA`).
- **`/learn` (Post-Rollout Incident Capture)**: Whenever a hybrid handshake fails on a partner firewall, an HSM rejects an oversized OID, or a DB column truncates a PQC signature, log the exact middlebox/buffer constraint and regression probe into your CI smoke suite.

## 7. Verification Gates & 2026–2040 Invariants
- **Verification Gate**:
  1. `openssl s_client -connect host:443 -groups X25519MLKEM768` negotiates `Server Temp Key: X25519MLKEM768` cleanly without packet drops.
  2. Live CycloneDX CBOM lists 100% of RSA, ECC, DH, and symmetric primitives with owner, location, and target migration tier.
  3. Storage schemas and HTTP/JWT headers pass load tests with `ML-DSA-65` (~3.3KB) and `SLH-DSA` payloads without truncation.
- **2026–2040 Invariants**: Native **OpenSSL 3.5+** and standard-library hybrid `X25519MLKEM768` make HNDL transit defense a configuration baseline; **CBOMs** sit beside SBOMs in CI; **crypto-agile** interfaces with variable-length key/signature envelopes ensure seamless future algorithm swaps.
