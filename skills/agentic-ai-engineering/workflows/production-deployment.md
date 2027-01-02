# Production Deployment Workflow

1. **Architecture & Dependencies**: Keep modular typed Python/FastAPI/AsyncIO services (or appropriate runtime stack); add Postgres/Redis/queues/workers *only* when durability or async scale requires them.
2. **Security Hardening**: Least-privilege IAM, tool allowlists, secret manager/env injection (never hardcoded), input/output validation, rate limits, tenant/session isolation, sandboxing for generated code.
3. **Reliability Engineering**: Idempotency keys, bounded retries with jitter, circuit breakers, timeouts, health/readiness probes, graceful shutdown, and DB migrations.
4. **Observability**: OpenTelemetry traces (`goal_id`, `agent_id`, `tool`, `latency_ms`, `tokens`, `status`), structured redacted logs, budget/error-rate alerts.
5. **CI/CD & Eval Gates**: Run deterministic unit/integration/security tests and regression benchmarks on every PR before staged rollout.
6. **Rollback & Incident Playbook**: Pin immutable versions, document safe rollback steps, and maintain HITL kill switches for autonomous workflows.
