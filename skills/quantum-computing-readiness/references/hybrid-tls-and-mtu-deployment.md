# Hybrid TLS 1.3 (`X25519MLKEM768`) & MTU Deployment Guide

## 1. OpenSSL 3.5+ Native Verification Commands
OpenSSL 3.5 includes native FIPS 203/204/205 support in its default provider without external `oqsprovider` builds:

```bash
# Verify hybrid group negotiation against ingress/CDN endpoint
openssl s_client -connect api.example.com:443 -tls1_3 -groups X25519MLKEM768 </dev/null 2>/dev/null \
  | grep -E "Server Temp Key|Peer signature|Protocol|Cipher"

# Test graceful classical fallback for legacy clients (must still succeed)
openssl s_client -connect api.example.com:443 -tls1_3 -groups X25519 </dev/null 2>/dev/null \
  | grep -E "Server Temp Key|Protocol"

# Inspect native PQC signature and KEM algorithms available on host
openssl list -signature-algorithms | grep -iE "ml-dsa|slh-dsa"
openssl list -kem-algorithms | grep -i "ml-kem"
```

## 2. Diagnosing ClientHello MTU Fragmentation & Middlebox Drops
Because `X25519MLKEM768` adds `~1,216` bytes (`32B X25519 + 1,184B ML-KEM-768`) to the TLS 1.3 `key_share` extension, the `ClientHello` frequently spans **1,600–2,000+ bytes**, splitting across two TCP segments.

### Failure Symptoms & Diagnostic Probe
- **Symptom**: Handshake hangs after `ClientHello` or resets (`ECONNRESET`) behind corporate DPI firewalls, WAFs, or older F5/Citrix middleboxes that only inspect the first TCP segment.
- **Packet Capture Check**:
  ```bash
  tshark -i eth0 -f "tcp port 443" -Y "tls.handshake.type == 1" -T fields -e frame.len -e tls.handshake.extensions_key_share_group
  ```
- **Mitigation**:
  1. Ensure TLS 1.3 `HelloRetryRequest` fallback stays enabled (`ssl_ecdh_curve X25519MLKEM768:X25519;` in NGINX/OpenSSL 3.5) so clients hitting broken middleboxes retry with `X25519`.
  2. Audit ingress WAF/load-balancer firmware for RFC 10024 multi-segment `ClientHello` reassembly before forcing hybrid-only key exchange.

## 3. Proxy Buffer & Certificate Chain Sizing (ML-DSA)
When piloting FIPS 204 `ML-DSA-65` certificates in NGINX or Envoy:
- Increase proxy header/TLS buffers (`large_client_header_buffers 8 32k;` in NGINX) when forwarding client cert chains or oversized JWT/mTLS headers.
- Verify database column types (`TEXT`/`BYTEA`) and HTTP gateway max-header limits (`>= 32KB`) before issuing `ML-DSA` or `SLH-DSA` tokens or certificates.
