---
name: engineering-ops
description: "Engineering team operations: incident response, production deploy checklists, tech-debt tracking, standups, documentation, PR code review playbooks, debugging triage, and system architecture notes."
---

# Engineering Ops

Operational engineering workflows from Anthropic's Engineering pack. Use for incident triage, deploy readiness checklists, tech-debt audits, standup digests, and documentation.

Note: For Go/Next.js coding, debugging, or unit tests, load dedicated stack skills first (`go-backend`, `systematic-debugging`, `testing`, `system-design`, `verification-loop`) and pair with these playbooks when running ops.

## Tool Connector Convention
Sub-skills may reference placeholder tool names such as `~~chat` or `~~project tracker`. Check `CONNECTORS.md` in this folder to map them to connected tools, or proceed standalone using local files and user inputs when no external connector is active.

## Modules (load on demand)

| Module | Load path | When to use |
|---|---|---|
| `architecture` | `references/architecture/SKILL.md` | Architecture tradeoff briefs and ADR framing |
| `code-review` | `references/code-review/SKILL.md` | Review focus across correctness, maintainability, and risk |
| `debug` | `references/debug/SKILL.md` | Issue isolation and reproduction steps |
| `deploy-checklist` | `references/deploy-checklist/SKILL.md` | Pre-release, rollout, monitoring, and rollback checks |
| `documentation` | `references/documentation/SKILL.md` | Runbooks, onboarding docs, and technical explainers |
| `incident-response` | `references/incident-response/SKILL.md` | Triage roles, timelines, mitigation, and blameless postmortems |
| `standup` | `references/standup/SKILL.md` | Summarizing commits, blockers, and next actions |
| `system-design` | `references/system-design/SKILL.md` | Service boundaries, scaling, and capacity estimation |
| `tech-debt` | `references/tech-debt/SKILL.md` | Cataloging, scoring, and scheduling structural paydown |
| `testing-strategy` | `references/testing-strategy/SKILL.md` | Pyramid coverage balance across unit, integration, and E2E tests |
