# Agent Skill: one setup for Antigravity, Codex and Claude Code

A global base prompt, skills, MCP servers and (for Antigravity) a skill-router
hook, installed by one script.

## Quick start

Paste a prompt from [PROMPTS.md](PROMPTS.md) into your agent. It follows
[SETUP.md](SETUP.md) and does the rest.

By hand:

```bash
git clone https://github.com/Tanveer-rajpurohit/agent-skill
cd agent-skill
cp profiles/TEMPLATE.md profiles/me.md   # fill it in
python install.py --agent antigravity --profile profiles/me.md --astryx --dry-run
python install.py --agent antigravity --profile profiles/me.md --astryx
```

`--agent` takes `antigravity`, `codex`, `claude` or `all`. Replaced files are
backed up to `~/.agent-skill-backup/`.

## What you get

- **Base prompt** per agent, with the top of your profile in it. Anything below
  `<!-- reference -->` in the profile (taste, past work, local code paths) is
  installed beside the prompt and read only when needed.
- **Skills in this repo:** frontend, gsap, go-backend, mediasoup-webrtc,
  system-design, testing, spec-review, improve-codebase-architecture, grill-me,
  humanizer.
- **Skills fetched from upstream:** anatomy, hairline, shadcn, HyperFrames,
  Remotion, and Astryx (with `--astryx`).
- **MCP servers:** context7, chrome-devtools, feralui, memory, and stitch (needs
  your own key).
- **Antigravity hook:** names the matching skills on every message, because
  Gemini does not load them reliably on its own.

## Layout

```text
install.py   the installer
base/        base prompts (claude, codex, antigravity)
skills/      vendored skills
hooks/       Antigravity skill router
profiles/    TEMPLATE.md (yours) and tanveer.md (the author's)
licenses/    upstream licence texts
```

Tested on Windows 11. macOS and Linux are not tested yet.

## Credits

The skills build on work by [impeccable](https://github.com/pbakaus/impeccable)
(Apache-2.0), [Emil Kowalski](https://github.com/emilkowalski/skills),
[taste-skill](https://github.com/Leonxlnx/taste-skill),
[Vercel Web Interface Guidelines](https://github.com/vercel-labs/web-interface-guidelines),
[Elaya Design](https://github.com/elayadesign/ai-design-skills),
[Matt Pocock](https://github.com/mattpocock/skills),
[humanizer](https://github.com/blader/humanizer) and
[GSAP skills](https://github.com/greensock/gsap-skills). Their licences are in
`licenses/`. Remotion needs a paid company licence for companies of 4+ people.
