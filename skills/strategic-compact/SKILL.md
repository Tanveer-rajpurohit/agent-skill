---
name: strategic-compact
description: Use when a session is long, context is filling up, switching phases (research to build, build to debug), or when asked "should I compact", "write a handoff", or "save state". Picks a good moment for /compact and writes a handoff note so nothing important is lost.
---

# Strategic compact

Ideas adapted from everything-claude-code (affaan-m, re-host WorldFlowAI/everything-claude-code). That repo has no licence file, so no text was copied; this is an original write-up.

Auto-compaction fires at an arbitrary point and can drop the plan mid-task. Compacting at a boundary keeps what matters.

## Good moments
- Research done, plan agreed, before writing code.
- A milestone finished and verified.
- A debugging session closed (the fix is in; the dead ends are noise now).
- Switching to an unrelated task (better: a fresh session).

## Bad moments
- Mid-implementation of a multi-file change.
- While holding error output you still need.

## Handoff note
Before suggesting /compact, write `<appDataDir>/brain/<conversation-id>/scratch/handoff-<YYYY-MM-DD>-<topic>.md` (or `.agents/handoffs/<YYYY-MM-DD>-<topic>.md`):

```markdown
# Handoff: <topic>  (<date>, <repo>, branch <b>)
## Goal
## Done (with file:line)
## Decisions and why
## Open / next steps
## Gotchas found
```
Keep it under 40 lines. Then tell me: "Good point to /compact; handoff at <path>". Pass a focus hint, e.g. `/compact keep the plan and the open steps`.
