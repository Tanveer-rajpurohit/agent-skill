---
name: continuous-learning
description: Use when a non-trivial problem was just solved and the fix is reusable, when I correct the same mistake twice, or when asked to "remember this", "learn from this", or "/learn". Saves the insight as a short note or a new skill, only after I confirm.
---

# Continuous learning (on demand)

Ideas adapted from everything-claude-code (affaan-m, re-host WorldFlowAI/everything-claude-code). That repo has no licence file, so no text was copied; this is an original write-up.

No automatic session scraping: it costs tokens and saves noise. Capture deliberately.

## Worth saving
- Root cause and fix of a non-obvious error (library quirk, version-specific breakage, Windows path or shell issue).
- A correction I gave that applies beyond this task.
- A project convention discovered by reading code.
- A diagnostic sequence that cracked a hard bug.

## Not worth saving
Typos, one-off outages, anything already in `your global agent instructions file`, a skill, or the repo docs.

## Where it goes
| Kind | Destination |
|---|---|
| Project-specific convention | that repo's your global agent instructions file (ask first) |
| Durable project architecture fact | `memory` MCP entity for the project |
| Reusable technique, any project | `<skills-dir>/learned/<slug>/SKILL.md` |
| Small tip that extends an existing skill | a short section in that skill |

## Note format (learned skill)
```markdown
---
name: <slug>
description: Use when <trigger conditions, concrete error text or situation>.
---
# <title>  (learned <date>)
## Problem
## Fix
## Example
```
Under 50 lines, one pattern per file. Show me the draft and wait for a yes before writing.
