---
name: productivity
description: Task capture (`TASKS.md`), workspace memory persistence, session kickoff setup, HTML task dashboard, and structured daily/weekly work check-ins.
---

# Productivity

Maintains persistent workspace tasks (`TASKS.md`), local working memory, and status updates across long projects.

Optional companion across multi-day builds or solo project execution.

## Tool Connector Convention
Sub-skills may reference placeholder tool names such as `~~chat` or `~~project tracker`. Check `CONNECTORS.md` in this folder to map them to connected tools, or proceed standalone using local files and user inputs when no external connector is active.

## Modules (load on demand)

| Module | Load path | When to use |
|---|---|---|
| `memory-management` | `references/memory-management/SKILL.md` | Structured project memory across sessions |
| `start` | `references/start/SKILL.md` | First-run setup for workspace task tracking and memory |
| `task-management` | `references/task-management/SKILL.md` | Capturing, triaging, and closing tasks in `TASKS.md` (with `references/dashboard.html`) |
| `update` | `references/update/SKILL.md` | Refreshing status, completed work, and waiting-on items |
| `dashboard` | `references/dashboard.html` | Interactive local HTML viewer synced to `TASKS.md` |
