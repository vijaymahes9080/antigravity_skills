# SLO Burn-Rate Matrix, Resilience Math & Blameless Postmortems

## 1. Google SRE Multi-Window Burn-Rate Defaults (99.9% 30d SLO)
| Severity | Budget Consumed | Long Window | Short Window | Burn Rate | Action |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Page (Fast)** | 2% in 1h | `1h` | `5m` | `14.4×` | Immediate human page |
| **Page (Medium)** | 5% in 6h | `6h` | `30m` | `6×` | Immediate human page |
| **Ticket (Slow)** | 10% in 3d | `3d` | `6h` | `1×`–`3×` | Next business day ticket |

## 2. Retry & Backoff Rules
- Retry **only idempotent** operations and **only transient** status codes (`429`, `502`, `503`, `504`).
- Cap retries at 1–2 layers (never multiply across gateway + mesh + client + SDK).
- Always add full jitter (`random(0, min(cap, base * 2^attempt))`) and respect `Retry-After`.

## 3. Blameless Postmortem Skeleton
1. **Impact Summary**: User-facing symptoms, duration, error budget burned.
2. **Timeline (UTC)**: Detection → triage → mitigation → resolution (exact timestamps).
3. **Contributing Factors**: Systems/process conditions (never "human error").
4. **What Worked / Got Lucky**: Safeguards worth keeping + fragile rescues to harden.
5. **Action Items**: Owner + priority + linked automated detector/test preventing recurrence.
