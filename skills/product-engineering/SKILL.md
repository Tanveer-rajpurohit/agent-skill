---
name: product-engineering
description: >
  End-to-end product engineering workflow: turn ambiguous ideas into tight
  vertical-slice specs, API/schema contracts, failure/authz boundaries,
  structured observability (logs, RED/USE metrics, tracing), feature flags, and
  safe production launch checklists. Use when scoping an MVP or new feature,
  designing API/module boundaries, adding telemetry, or preparing a launch. Not
  for single-line bug fixes or CSS-only UI tweaks.
---

# Product Engineering

Bridge product intent to production durability using spec-driven engineering (Plan -> Spec -> Vertical Slices -> Boundary Contracts -> Verify). Think in user outcomes, thin vertical slices, explicit boundary contracts, observable telemetry, and reversible launches.

## Delivery pipeline context
For new products or non-trivial launches, sequence the workflow deliberately so specs and taste stay unified before heavy UI coding starts:
`market-research` (tam/competitive sizing) -> `product-management` (PRD, user outcomes, prioritization) -> `product-engineering` (spec, capability map, contracts, telemetry) -> `design-direction` (positioning, `DESIGN.md`, tokens) -> `motion` + `gsap` + `frontend` (living UI implementation) -> `verification-loop` (types, tests, slop scan, security check).

## When to skip
Single-file bug fixes, unambiguous typos, or isolated styling edits. Use `systematic-debugging` for bugs, `grill-me` to challenge architecture, `frontend` for UI build.

---

## Phase 0: Spec-Driven Outcome & Scope Check

Before designing tables, components, or application code, lock the spec:
1. **Problem, metric & explicit non-goals**: Who benefits, what measurable behavior changes (activation, latency, reliability), and what is **explicitly deferred to V2** so scope creep never silently lands in V1.
2. **Surface assumptions immediately**: List 3-5 working assumptions (auth model, Postgres/Redis stack, sync vs async, browser targets, UI `DESIGN.md` readiness) so ambiguity is resolved before building.
3. **Spec-first checkpoint**: For multi-file features, capture requirements, architecture/file structure, boundary types, and verification steps in `references/spec-template.md` (`spec.md` or `tasks/`) before coding. Keep specs concise and living: update them as constraints clarify.
4. **Capability map (only if >1 independent subsystem)**: If a single request spans separate capabilities (e.g. `identity`, `billing`, `notifications`), lay out an acyclic dependency table (`module | responsibility | depends on`) and build order before specifying each module.

---

## Phase 1: Vertical Slice Planning

Never slice horizontally (`all DB -> all API -> all UI`). Slice **vertically** so each step delivers one working, testable user path (migration + API handler/validation + UI state + test + telemetry).

- **Task sizing**: Target XS/S/M (`1-5` files). Split any L/XL task (`5+` files or two subsystems) before coding.
- **Dependency order**: Schema & migrations -> contract & server handler -> client integration & states -> tests & verification checkpoint.
- **Template**: Use `references/spec-template.md` when creating a written spec (`spec/` or `tasks/`).

---

## Phase 2: Boundary Contracts & Failure Paths

Apply contract-first discipline across REST, GraphQL, RPC, and Go/TS boundaries:
1. **Contract first**: Define request/response schemas (`zod`, `sqlc`, OpenAPI, or protobuf) and TS/Go types before handlers.
2. **Consistent error semantics**: One error envelope across the API (`{ error: { code, message, details? } }`) with accurate HTTP status (`400/401/403/404/409/422/500`). Never return stack traces or DB error strings to clients.
3. **Validate at boundaries, trust inside**: Validate all user payloads, query params, env vars, and **third-party API responses** (treat external API payloads as untrusted data). Do not re-validate trusted internal structs.
4. **Object-level authz & safety**: Scope queries to the caller (`WHERE id = $1 AND owner_id = $2`), enforce rate limits on auth/cost endpoints, use atomic transactions or idempotency keys for state/money mutations, and bound query/payload sizes.
5. **Additive evolution (Hyrum's Law)**: Add optional fields rather than breaking or renaming live fields; assume every observable field, error code, and ordering behavior has a caller depending on it.

---

## Phase 3: Observability & Reversible Launch

Telemetry and rollout readiness ship in the same PR as the feature (`references/observability-launch.md`):
1. **Questions first**: Write 2-4 questions an on-call engineer will ask when this breaks (`"Why did job X fail?"`, `"Which hop slowed down?"`), and emit only signals that answer them.
2. **Structured logs (`slog` / `pino`)**: Stable `event` names + `request_id` + `entry_point` (`http` / `worker` / `cron` / `cli`). Never log secrets, tokens, passwords, or raw PII bodies.
3. **RED metrics & bounded cardinality**: Instrument Rate, Errors, and Duration histograms (p50/p95/p99) using bounded labels only (`route`, `status_class`, `provider`; **never** `user_id`, `request_id`, or raw URLs).
4. **Feature flags & rollback**: Gate risky changes behind a reversible flag (`deploy OFF -> internal -> 5% -> 25% -> 100% -> delete flag`), ensure backward-compatible DB migrations (`expand -> migrate -> contract`), and pass `verification-loop` before declaring ready.

---

## References (load on demand)

| Need | Read |
|---|---|
| Spec format, capability map, vertical slice task breakdown | `references/spec-template.md` |
| Structured logging, RED/USE cardinality, feature flags, canary rollout thresholds | `references/observability-launch.md` |
