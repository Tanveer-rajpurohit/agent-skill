# Observability & Launch Playbook

## 1. Structured logging & attribution

Log JSON events, never prose string interpolation. Always attach a `request_id` at the boundary and stamp `entry_point` (`http`, `cron`, `worker`, `cli`) when multiple code paths invoke shared jobs so logs never require guesswork.

- **Go (`slog`)**:
  ```go
  slog.ErrorContext(ctx, "webhook_delivery_failed",
      slog.String("request_id", reqID),
      slog.String("entry_point", entryPoint),
      slog.String("provider", provider),
      slog.Int("attempt", attempt),
      slog.Any("err", err),
  )
  ```
- **TypeScript (`pino`)**: `logger.warn({ event: 'webhook_delivery_failed', requestId, entryPoint, provider, attempt, errCode }, 'webhook delivery failed')`
- **Redaction rule**: Allowlist safe fields; never log JWTs, API keys, passwords, cookies, or full request bodies / PII.

## 2. Metrics (RED / USE) & Cardinality

- **Request paths (RED)**: Rate, Errors, Duration histogram buckets (`[0.05, 0.1, 0.25, 0.5, 1, 2.5, 5]`) read at p50/p95/p99 (never rely on averages).
- **Resources (USE)**: Utilization, Saturation (queue depth / pool wait), Errors on DB pools, Redis, Kafka consumers, and workers.
- **Hard cardinality rule**: Labels must come from tiny, bounded enums (`route="/api/v1/tasks/:id"`, `status_class="5xx"`, `provider="stripe"`). **Never** put `user_id`, `request_id`, raw URLs, or error text in metric labels.

## 3. Pre-Launch Gate

- **Quality & Security**: Build/typecheck/lint/tests pass; no debug statements; `govulncheck` / `pnpm audit --prod` clean; boundary validation, authz (IDOR), CORS origins, rate limits, and security headers verified.
- **Database & Performance**: Forward/backward-compatible migrations (no destructive drop in same release as code reading old column); indexes verified via `EXPLAIN ANALYZE`; no N+1 queries on critical paths.
- **Operations**: Healthcheck responds; env vars configured; alerts wired to SLOs (error rate / p95 latency), not just CPU; rollback command tested.

## 4. Feature Flags & Staged Rollout

Lifecycle: `Deploy flag OFF -> Internal team -> Canary (5%) -> Gradual (25% -> 50% -> 100%) -> Remove dead flag within 2 weeks`. Never nest feature flags.

| Metric | Advance | Hold & investigate | Roll back immediately |
|---|---|---|---|
| **Error rate** | Within 10% of baseline | 10-100% above baseline | > 2x baseline |
| **p95 latency** | Within 20% of baseline | 20-50% above baseline | > 50% above baseline |
| **Client JS errors** | Zero new error classes | < 0.1% sessions | > 0.1% sessions |
