# Runtime Hardening, PID-1 Signal Hygiene & Compose Patterns

## 1. PID-1 Signal & Zombie Reaping Contract
Inside a Linux container, `PID 1` receives special kernel semantics: unhandled signals (`SIGTERM`/`SIGINT`) are ignored by default unless the process installs a handler, and orphaned grandchild processes become zombies unless `PID 1` calls `wait()`.

| Scenario | Recommended Pattern | Why |
|---|---|---|
| Single Go/Rust/Node HTTP server | Exec-form `ENTRYPOINT ["/app/server"]` (or `CMD ["dist/index.js"]`) | Process runs directly as `PID 1`, receives `SIGTERM` immediately, drains keep-alive sockets |
| Python/App spawning subprocesses (`ffmpeg`, `playwright`, workers) | Install `tini` (`ENTRYPOINT ["/usr/bin/tini", "--"]`) or run `docker run --init` | Reaps zombie grandchildren and forwards `SIGTERM` cleanly to process group |
| **Forbidden** | `CMD npm start` or `CMD python app.py` (shell string) | Spawns `/bin/sh -c` which swallows `SIGTERM`, causing 30s `SIGKILL` outages on deploy |

### Graceful `SIGTERM` Verification Test
```bash
# Container MUST exit within 2 seconds with code 0 or 143 (never wait 10s+ for SIGKILL)
time docker stop -t 10 verify-c
```

## 2. Read-Only Root Filesystem & Capability Dropping
Force immutability at runtime so even an RCE cannot write webshells or drop binaries on disk:
```bash
docker run --rm \
  --read-only \
  --tmpfs /tmp:rw,noexec,nosuid,size=64m \
  --cap-drop ALL \
  --security-opt no-new-privileges:true \
  --user 65532:65532 \
  app:verify
```

## 3. Production `docker-compose.yml` Healthcheck Template
```yaml
services:
  db:
    image: postgres:16-alpine
    restart: unless-stopped
    environment:
      POSTGRES_DB: ${POSTGRES_DB:-app}
      POSTGRES_USER: ${POSTGRES_USER:-app}
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD:?Set POSTGRES_PASSWORD in .env}
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U ${POSTGRES_USER:-app}"]
      interval: 5s
      timeout: 3s
      retries: 10
    volumes:
      - pgdata:/var/lib/postgresql/data

  api:
    build:
      context: .
    restart: unless-stopped
    read_only: true
    tmpfs:
      - /tmp:rw,noexec,nosuid,size=64m
    cap_drop: [ALL]
    security_opt:
      - no-new-privileges:true
    depends_on:
      db:
        condition: service_healthy
    ports:
      - "3000:3000"
    stop_grace_period: 15s

volumes:
  pgdata:
```
