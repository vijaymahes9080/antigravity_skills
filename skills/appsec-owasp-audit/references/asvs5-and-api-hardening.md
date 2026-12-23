# OWASP ASVS 5.0 & API Security Hardening Reference

## 1. OWASP ASVS 5.0 Verification Matrix (Selected High-Impact Controls)
OWASP ASVS 5.0 (May 2025) reorganizes verification into 17 chapters across **Level 1** (opportunistic baseline), **Level 2** (standard apps handling sensitive data), and **Level 3** (critical infrastructure/high-assurance).

| Domain | ASVS 5.0 Focus | L1 Baseline | L2 / L3 Hardening Invariant |
|---|---|---|---|
| **Authentication & OAuth/OIDC** | Passkeys, MFA, OAuth2 PKCE, self-contained tokens | Rate-limited login, Argon2id/bcrypt, no default creds | Phishing-resistant MFA (WebAuthn/FIDO2), PKCE `S256`, exact `redirect_uri` match, sender-constrained tokens (DPoP) |
| **Session Management** | Cookie flags, rotation, idle/absolute timeouts | `__Host-` cookie, `HttpOnly`, `Secure`, `SameSite` | Rotate session ID on privilege elevation; bind refresh tokens with reuse detection & family revocation |
| **Access Control (BOLA/BOPLA)** | Default-deny, tenant & object ownership | Server-side role checks on every route | Data-layer ownership predicates (`tenant_id` from verified auth context), explicit DTO allowlists (no mass assignment) |
| **Validation & Injection** | Parameterized queries, schema allowlists | Strict schema validation (Zod/Pydantic), parameterized SQL | Type-safe query builders/ORMs; OS command execution via argv arrays only; `DOMPurify` + nonce CSP for HTML |
| **SSRF & File Handling** | Outbound URL/file-path boundary checks | Block private/link-local IPs (`169.254.169.254`) | Route outbound fetches through dedicated egress proxy; DNS rebinding check at socket connect; `realpath` + `commonpath` |
| **Cryptography** | AEAD ciphers, timing-safe comparisons | TLS 1.2+/1.3 only, CSPRNG (`secrets`/`crypto.randomBytes`) | AES-256-GCM / ChaCha20-Poly1305, KMS envelope encryption, hybrid PQC readiness (`X25519MLKEM768`) |

## 2. SSRF & DNS-Rebinding Safe Fetch Pattern (Python)
Naive URL string checks fail against DNS rebinding (`evil.tld` resolves to `1.2.3.4` during validation, then `169.254.169.254` during `requests.get`) or IPv6-mapped IPv4 (`::ffff:127.0.0.1`).

```python
import ipaddress
import socket
from urllib.parse import urlparse
import httpx

def assert_public_ip(host: str, port: int) -> list[str]:
    infos = socket.getaddrinfo(host, port, type=socket.SOCK_STREAM)
    validated_ips: list[str] = []
    for _, _, _, _, sockaddr in infos:
        ip = ipaddress.ip_address(sockaddr[0])
        if isinstance(ip, ipaddress.IPv6Address) and ip.ipv4_mapped:
            ip = ip.ipv4_mapped
        if (
            ip.is_private
            or ip.is_loopback
            or ip.is_link_local
            or ip.is_multicast
            or ip.is_reserved
            or ip.is_unspecified
        ):
            raise ValueError(f"Blocked non-public destination IP: {ip}")
        validated_ips.append(str(ip))
    return validated_ips

def safe_fetch(url: str) -> bytes:
    parsed = urlparse(url)
    if parsed.scheme not in {"https"} or not parsed.hostname:
        raise ValueError("Only HTTPS URLs with explicit hostname are permitted")
    port = parsed.port or 443
    assert_public_ip(parsed.hostname, port)
    # Disable automatic redirects so 302 -> http://169.254.169.254 cannot bypass validation
    with httpx.Client(follow_redirects=False, timeout=5.0) as client:
        resp = client.get(url)
        resp.raise_for_status()
        return resp.content
```

## 3. Negative Security Test Pattern (BOLA + BOPLA)
Every resolved API security finding must have a regression test proving rejection:

```python
def test_bola_and_bopla_rejected(client, tenant_a_token, tenant_b_invoice_id):
    # BOLA (API1): Tenant A cannot read or mutate Tenant B's invoice
    res_read = client.get(
        f"/api/v1/invoices/{tenant_b_invoice_id}",
        headers={"Authorization": f"Bearer {tenant_a_token}"},
    )
    assert res_read.status_code in (403, 404)

    # BOPLA / Mass Assignment (API3): Client cannot inject privileged fields
    res_patch = client.patch(
        "/api/v1/profile",
        json={"display_name": "Alice", "role": "superadmin", "tenant_id": "other-tenant"},
        headers={"Authorization": f"Bearer {tenant_a_token}"},
    )
    assert res_patch.status_code in (200, 400, 422)
    profile = client.get("/api/v1/profile", headers={"Authorization": f"Bearer {tenant_a_token}"}).json()
    assert profile["role"] != "superadmin"
```

## 4. JWT & OAuth2 Hardening Checklist
- **Pin `algorithms=["EdDSA"]` or `["RS256"]`** explicitly on `jwt.decode()`; never read `alg` from the unverified header.
- **Enforce `iss`, `aud`, `exp`, `nbf`** with strict clock-skew tolerance (`<= 30s`).
- **Reject `none` and `jku`/`x5u` remote header fetching** unless explicitly pinned to an internal allowlisted JWKS URL.
- **OAuth2 Authorization Code Flow**: Require `PKCE` (`code_challenge_method=S256`), exact string match on `redirect_uri`, and single-use cryptographic `state` bound to the user's browser session.
