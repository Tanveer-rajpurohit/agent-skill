# SETUP: instructions for the AI agent doing the install

You are an AI agent (Antigravity / agy, Codex, or Claude Code) setting up this
configuration on your user's machine. Follow these steps in order. Do not skip
the questions and do not install anything before the user approves.

## 1. Check the tools

`python --version` (3.9+), `node --version` (for `npx`), `git --version`.
If one is missing, tell the user how to install it and stop.

## 2. Build the user's profile

Ask, in one message: name and role, what they build, experience level and how
they want explanations, and their default stack (backend, frontend, database,
package manager, cloud). Then write `profiles/me.md` from `profiles/TEMPLATE.md`
with no `{{placeholders}}` left, and show it to them.

`profiles/tanveer.md` is the author's profile. Never install it for someone else.

## 3. Choose the target

| `--agent` | Covers |
|---|---|
| `antigravity` | agy CLI, Antigravity IDE, Antigravity 2.0 |
| `codex` | Codex CLI and app |
| `claude` | Claude Code |
| `all` | all three |

## 4. Dry run, then ask

```bash
python install.py --agent <target> --profile profiles/me.md --astryx --dry-run
```

Tell the user: existing global instruction files (GEMINI.md, AGENTS.md,
CLAUDE.md) and same-named skills are **replaced**, with copies saved in
`~/.agent-skill-backup/<timestamp>/`. Existing MCP servers are left alone.
`--astryx` runs `npm install -g @astryxdesign/cli`; drop it if they say no.
Skills are downloaded from third-party GitHub repos and run with the agent's
permissions. Wait for a clear yes.

## 5. Stitch key (optional)

The key is the user's own, from stitch.withgoogle.com settings. Ask them to set
it in their terminal as `STITCH_API_KEY` instead of pasting it into the chat.
Without it, only the `stitch` MCP server is skipped.

## 6. Install

```bash
python install.py --agent <target> --profile profiles/me.md --astryx
```

It takes a few minutes. Read the Warnings block and fix or report each one.

## 7. Verify

- Antigravity: `agy mcp list`; `GEMINI.md` is under 24,000 bytes; in a new
  session ask "fix my navbar" and check the reply starts with "Skills loaded:".
- Codex: `~/.codex/AGENTS.md` exists, `~/.codex/config.toml` lists the servers.
- Claude Code: `claude mcp list`; the `frontend` skill appears in the skill list.

## 8. Tell the user what is left

- Fully restart every agent app.
- Replace the author's `github.com/Tanveer-rajpurohit/...` module paths in the
  `go-backend` skill with their own (offer to do it), and offer to remove
  skills for work they never do (for example `mediasoup-webrtc`).
- Optional: `gh auth login`, and a Figma login for the Figma features.
- Antigravity only: many enabled plugins can push skills out of its context
  budget. If skills are missing, check `agy plugin list` and offer to disable
  unused ones.

Report what you installed, what failed, and what you could not verify.
