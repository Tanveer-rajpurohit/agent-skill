# Product & Feature Spec Template

Use only when starting a multi-file feature or new product without an existing spec. Keep it crisp; delete unused sections.

## 1. Capability Map (multi-subsystem initiatives only)

```markdown
# Capability Map: [Initiative Name]

| Module ID | Responsibility | Depends on |
|---|---|---|
| identity | Accounts, sessions, RBAC | none |
| billing | Plans, checkout, webhooks | identity |
| notifications | Email & webhook fan-out | identity |

Build order: identity -> billing, notifications
```

Rules: stable kebab-case IDs, strictly acyclic dependencies (if two modules depend on each other, merge them), contracts owned by the provider module.

---

## 2. Feature Spec Template (`spec/SPEC-<slug>.md`)

```markdown
# Spec: [Feature Name]

## 1. Outcome & Non-Goals
- **User problem**: [concrete workflow pain]
- **Success metric**: [measurable signal: completion rate, p95 latency, error drop]
- **Out of scope (V2)**: [explicitly deferred items and why]

## 2. Assumptions
1. [Auth / storage / sync-vs-async / platform assumptions]

## 3. Data & API Contract
- **Migration / Schema**: [new tables/columns, indexes, backward compatibility]
- **Endpoints / Actions**: [method, path, input validation schema, authz rule, error codes]
- **Idempotency / Concurrency**: [keys, row locks, retries, rate limits]

## 4. UI & Edge States
- **Primary flow**: [happy path]
- **Required states**: loading skeleton, empty CTA, inline error + recovery, offline/timeout, permission denied

## 5. Telemetry & Verification
- **Events / Logs**: [structured event names, fields, RED metrics]
- **Tests**: [unit, real-DB integration, handler, E2E critical path]
- **Rollout**: [feature flag name, rollback steps]
```

---

## 3. Vertical Slice Task Format (`tasks/todo.md`)

Break specs into XS/S/M slices (`1-5` files each), ordered bottom-up along the dependency graph:

```markdown
## Slice [N]: [User-visible capability, e.g. "Create and list project invites"]
- **Scope**: [migration + sqlc/API + UI form/list + integration test]
- **Acceptance**:
  - [ ] Valid payload returns 201 and persists scoped to `org_id`
  - [ ] Unauthorized/cross-tenant caller gets 403/404
  - [ ] UI renders inline error on 422 without losing form state
- **Verify**: `[targeted test command]` + `[typecheck/build]`
```
