# Differential Privacy & PII Scrubbing Patterns

## 1. Defense-in-Depth Telemetry & Log Redaction
Never rely on engineers remembering not to `logger.info(user)`. Enforce redaction both in application structured logging and inside the **OpenTelemetry Collector** pipeline before exporting to observability backends.

```python
import hashlib
import hmac
import re
from typing import Any


class PrivacyShield:
    PATTERNS = {
        "EMAIL": re.compile(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+"),
        "PHONE_INTL": re.compile(r"(?:\+?\d{1,3}[-. ]?)?\(?\d{3}\)?[-. ]?\d{3}[-. ]?\d{4}"),
        "SSN": re.compile(r"\b\d{3}-\d{2}-\d{4}\b"),
        "CARD": re.compile(r"\b(?:\d{4}[- ]?){3}\d{4}\b"),
    }

    def __init__(self, hmac_secret: bytes) -> None:
        self._secret = hmac_secret

    def redact_text(self, text: str) -> str:
        for label, regex in self.PATTERNS.items():
            text = regex.sub(f"[REDACTED_{label}]", text)
        return text

    def pseudonymize(self, identifier: str) -> str:
        # Keyed HMAC prevents rainbow-table reversal (unlike raw SHA-256 or MD5)
        return hmac.new(self._secret, identifier.encode("utf-8"), hashlib.sha256).hexdigest()[:24]

    def mask_record(self, record: dict[str, Any], fields: list[str]) -> dict[str, Any]:
        out = dict(record)
        for field in fields:
            val = out.get(field)
            if val is None:
                continue
            s = str(val)
            if "@" in s:
                local, domain = s.split("@", 1)
                out[field] = f"{local[:2]}***@{domain}"
            else:
                out[field] = f"***{s[-4:]}" if len(s) >= 4 else "***"
        return out
```

### OpenTelemetry GenAI & Collector Guardrail
- Keep `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT=false` in production so raw user prompts and completions never land in centralized trace stores.
- Configure OTel `transform` / `redaction` processors at the collector tier to drop or hash `http.request.header.authorization`, `cookie`, and PII query parameters.

## 2. Differential Privacy (DP) vs $k$-Anonymity
$k$-anonymity groups quasi-identifiers into equivalence classes of size $\ge k$, but remains vulnerable to homogeneity and background-knowledge linkage attacks unless paired with $l$-diversity—and still degrades under high-dimensional sparse data.

**$(\epsilon, \delta)$-Differential Privacy** bounds how much a single individual's presence changes any output distribution:
- **Sensitivity ($\Delta f$)**: Maximum change in query result when one user is added or removed (must enforce **user-level contribution clipping**, e.g., capping max events per user before summing).
- **Privacy Loss ($\epsilon$)**: Typical production telemetry aggregates use $\epsilon \in [0.5, 2.0]$ per reporting window with strict **privacy budget accounting** (basic or Rényi DP composition) so analysts cannot average away noise via 1,000 repeated queries.
- **Synthetic Data Validation**: When training generative synthetic tabular data, enforce **DP-SGD** or run Distance-to-Closest-Record (DCR) and Membership Inference Attack (MIA) checks so synthetic rows never memorize real outlier individuals.
