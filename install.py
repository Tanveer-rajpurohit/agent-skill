#!/usr/bin/env python3
"""Install this agent setup (base prompt, skills, MCP servers, hooks) globally.

    python install.py --agent antigravity --profile profiles/me.md
    python install.py --agent claude codex --profile profiles/me.md --stitch-key KEY
    python install.py --agent all --profile profiles/me.md --dry-run

Targets:
  antigravity  agy CLI, Antigravity IDE and Antigravity 2.0 (all read ~/.gemini)
  codex        Codex CLI / app (~/.codex)
  claude       Claude Code (~/.claude + user-scope MCP)

Every file or skill folder that gets replaced is first copied to
~/.agent-skill-backup/<timestamp>/, so a run can be undone by copying back.
Needs Python 3.9+, Node.js (npx) for third-party skills and stdio MCP servers.
"""
from __future__ import annotations

import argparse
import filecmp
import json
import os
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime
from pathlib import Path

REPO = Path(__file__).resolve().parent
HOME = Path.home()
GEMINI_HOME = HOME / ".gemini"
IS_WINDOWS = os.name == "nt"
GEMINI_RULES_CAP_BYTES = 24_000  # Antigravity truncates each rule file past this

# Skills that live upstream; pulled fresh on every install instead of vendored.
UPSTREAM_SKILLS: dict[str, list[str]] = {
    "wheresryan22/anatomy": ["anatomy"],
    "lucasmarkes/hairline": ["hairline-create", "hairline-adopt"],
    "shadcn-ui/ui": ["shadcn"],
}

ALL_AGENTS = ("antigravity", "codex", "claude")


class Installer:
    def __init__(self, dry_run: bool) -> None:
        self.dry_run = dry_run
        self.backup_root = HOME / ".agent-skill-backup" / datetime.now().strftime("%Y%m%d-%H%M%S")
        self.done: list[str] = []
        self.warnings: list[str] = []

    # ---- filesystem helpers -------------------------------------------------

    def _backup(self, path: Path) -> None:
        try:
            rel = path.relative_to(HOME)
        except ValueError:
            rel = Path(path.name)
        dest = self.backup_root / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        if path.is_dir() and not path.is_symlink():
            shutil.copytree(path, dest, dirs_exist_ok=True)
        else:
            shutil.copy2(path, dest)

    def write_text(self, dest: Path, text: str) -> None:
        if dest.exists() and dest.read_text(encoding="utf-8", errors="replace") == text:
            return
        if self.dry_run:
            self.done.append(f"[dry-run] write {dest}")
            return
        if dest.exists():
            self._backup(dest)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(text, encoding="utf-8", newline="\n")
        self.done.append(f"wrote {dest}")

    def write_json(self, dest: Path, data: dict) -> None:
        self.write_text(dest, json.dumps(data, indent=2) + "\n")

    def replace_dir(self, src: Path, dest: Path) -> None:
        if self.dry_run:
            return  # install_skills reports the per-target summary
        target = link_target(dest)
        if target is not None:
            if dest.name == "astryx":
                return  # the Astryx CLI owns this link and keeps it up to date
            # Remove only the link, never what it points to; remember where it pointed.
            note = self.backup_root / "removed-links.txt"
            note.parent.mkdir(parents=True, exist_ok=True)
            with note.open("a", encoding="utf-8") as fh:
                print(f"{dest} -> {target}", file=fh)
            try:
                dest.unlink()
            except OSError:
                os.rmdir(dest)  # junction
        elif dest.is_dir():
            if same_tree(src, dest):
                return  # unchanged: no copy, no backup
            self._backup(dest)
            shutil.rmtree(dest)
        elif dest.exists():
            self._backup(dest)
            dest.unlink()
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(src, dest)

    def run(self, cmd: list[str], cwd: Path | None = None, timeout: int = 600,
            label: str | None = None) -> bool:
        shown = label or " ".join(cmd)
        if self.dry_run:
            self.done.append(f"[dry-run] run {shown}")
            return True
        try:
            proc = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True,
                                  encoding="utf-8", errors="replace", timeout=timeout)
        except (OSError, subprocess.TimeoutExpired) as exc:
            self.warnings.append(f"command failed: {shown} ({type(exc).__name__})")
            return False
        if proc.returncode != 0:
            tail = (proc.stderr or proc.stdout).strip().splitlines()[-3:]
            self.warnings.append(f"command failed: {shown}: {' | '.join(tail)}")
            return False
        return True


def link_target(path: Path) -> str | None:
    """Target of a symlink or Windows junction, or None for a real file or folder."""
    try:
        return os.readlink(path)
    except (OSError, ValueError):
        return None


def same_tree(a: Path, b: Path) -> bool:
    """True when two folders hold the same files with the same bytes."""
    def files(root: Path) -> list[Path]:
        return sorted(p.relative_to(root) for p in root.rglob("*") if p.is_file())

    names = files(a)
    return names == files(b) and all(filecmp.cmp(a / n, b / n, shallow=False) for n in names)


# ---- templates ----------------------------------------------------------------

PROFILE_MARKER = "<!-- reference -->"


class Profile:
    """The part above the marker goes into every base prompt. The whole file is also
    installed next to it, so agents can read the longer reference part on demand."""

    def __init__(self, path: Path, text: str) -> None:
        self.name = path.name
        self.text = text
        prompt, marker, _ = text.partition(PROFILE_MARKER)
        self.prompt = prompt.strip()
        self.has_reference = bool(marker)

    def for_prompt(self, home: str) -> str:
        if not self.has_reference:
            return self.prompt
        return (f"{self.prompt}\n\nMy design taste, past work and reference code paths are in\n"
                f"`{home}/profiles/{self.name}`. Read it for UI direction, motion, shader or Blender\n"
                "work. It is evidence of taste, not a spec to copy.")

    def install(self, inst: Installer, home: Path) -> None:
        if self.has_reference:
            inst.write_text(home / "profiles" / self.name, self.text)


def render(template: Path, profile: str) -> str:
    text = template.read_text(encoding="utf-8")
    text = text.replace("{{PROFILE}}", profile.strip())
    return text.replace("{{GEMINI_HOME}}", GEMINI_HOME.as_posix())


def load_profile(path: Path) -> Profile:
    text = path.read_text(encoding="utf-8")
    profile = Profile(path, text)
    if "{{" in profile.prompt:
        sys.exit(f"{path} still has {{{{placeholders}}}}. Fill them in (or let your agent "
                 "interview you, see SETUP.md), then run again.")
    return profile


# ---- skills ---------------------------------------------------------------------

def stage_skills(inst: Installer, skip_upstream: bool, with_astryx: bool) -> Path:
    """Collect every skill into one folder so each agent gets an identical copy."""
    stage = Path(tempfile.mkdtemp(prefix="agent-skill-"))
    skills = stage / "skills"
    shutil.copytree(REPO / "skills", skills)

    npx = shutil.which("npx")
    if not skip_upstream:
        if not npx:
            inst.warnings.append("npx not found: third-party skills skipped (install Node.js, rerun)")
        else:
            work = stage / "upstream"
            work.mkdir()
            for repo, names in UPSTREAM_SKILLS.items():
                print(f"  fetching {repo} ...", flush=True)
                cmd = [npx, "-y", "skills", "add", repo, "-y", "--copy", "-a", "claude-code", "-s", *names]
                inst.run(cmd, cwd=work)
            fetched = work / ".claude" / "skills"
            if fetched.is_dir():
                for item in fetched.iterdir():
                    shutil.copytree(item, skills / item.name, dirs_exist_ok=True)

    if with_astryx:
        npm = shutil.which("npm")
        if npm and inst.run([npm, "install", "-g", "@astryxdesign/cli"]):
            astryx = shutil.which("astryx")
            if astryx:
                inst.run([astryx, "init", "--user"])  # writes ~/.agents/skills/astryx
        else:
            inst.warnings.append("Astryx CLI not installed (npm missing or install failed)")
    astryx_skill = HOME / ".agents" / "skills" / "astryx"
    if astryx_skill.is_dir():
        shutil.copytree(astryx_skill, skills / "astryx", dirs_exist_ok=True)
    elif not inst.dry_run:
        inst.warnings.append("astryx skill not found: rerun with --astryx to install it")

    return skills


def install_skills(inst: Installer, staged: Path, targets: list[Path]) -> None:
    names = sorted(p.name for p in staged.iterdir() if p.is_dir())
    for target in targets:
        for name in names:
            inst.replace_dir(staged / name, target / name)
        inst.done.append(f"{len(names)} skills -> {target}")


# ---- MCP servers ------------------------------------------------------------------

def mcp_servers(memory_file: Path, stitch_key: str | None) -> dict[str, dict]:
    def npx_cmd(package: str) -> tuple[str, list[str]]:
        if IS_WINDOWS:  # stdio servers need a real executable on Windows, not npx.cmd
            return "cmd", ["/c", "npx", "-y", package]
        return "npx", ["-y", package]

    servers: dict[str, dict] = {
        "context7": {"type": "http", "url": "https://mcp.context7.com/mcp"},
        "feralui": {"type": "http", "url": "https://feralui.dev/mcp"},
    }
    cmd, args = npx_cmd("chrome-devtools-mcp@latest")
    servers["chrome-devtools"] = {"type": "stdio", "command": cmd, "args": args}
    cmd, args = npx_cmd("@modelcontextprotocol/server-memory")
    servers["memory"] = {"type": "stdio", "command": cmd, "args": args,
                         "env": {"MEMORY_FILE_PATH": memory_file.as_posix()}}
    if stitch_key:
        servers["stitch"] = {"type": "http", "url": "https://stitch.googleapis.com/mcp",
                             "headers": {"X-Goog-Api-Key": stitch_key}}
    return servers


def antigravity_mcp_entry(spec: dict) -> dict:
    if spec["type"] == "http":
        entry: dict = {"serverUrl": spec["url"], "disabled": False}
        if "headers" in spec:
            entry["headers"] = spec["headers"]
        return entry
    entry = {"command": spec["command"], "args": spec["args"], "disabled": False}
    if "env" in spec:
        entry["env"] = spec["env"]
    return entry


def toml_str(value: str) -> str:
    return json.dumps(value)  # JSON string escaping is valid TOML basic-string escaping


def codex_mcp_block(name: str, spec: dict) -> str:
    lines = [f"[mcp_servers.{name}]"]
    if spec["type"] == "http":
        lines.append(f"url = {toml_str(spec['url'])}")
        if "headers" in spec:
            pairs = ", ".join(f"{toml_str(k)} = {toml_str(v)}" for k, v in spec["headers"].items())
            lines.append(f"http_headers = {{ {pairs} }}")
    else:
        lines.append(f"command = {toml_str(spec['command'])}")
        lines.append("args = [" + ", ".join(toml_str(a) for a in spec["args"]) + "]")
        if "env" in spec:
            lines.append("")
            lines.append(f"[mcp_servers.{name}.env]")
            lines.extend(f"{k} = {toml_str(v)}" for k, v in spec["env"].items())
    return "\n".join(lines) + "\n"


# ---- per-agent installs -------------------------------------------------------------

def install_antigravity(inst: Installer, profile: Profile, staged: Path | None,
                        servers: dict[str, dict] | None) -> None:
    gemini_md = render(REPO / "base/antigravity/GEMINI.md", profile.for_prompt("~/.gemini"))
    profile.install(inst, GEMINI_HOME)
    size = len(gemini_md.encode("utf-8"))
    if size > GEMINI_RULES_CAP_BYTES:
        inst.warnings.append(f"GEMINI.md is {size} bytes, over Antigravity's {GEMINI_RULES_CAP_BYTES}-byte "
                             "cap; the end will be cut off. Shorten your profile.")
    agents_stub = (REPO / "base/antigravity/AGENTS.md").read_text(encoding="utf-8")

    # The CLI, the IDE and Antigravity 2.0 read rules from these folders.
    for folder in (GEMINI_HOME, GEMINI_HOME / "antigravity", GEMINI_HOME / "antigravity-cli"):
        inst.write_text(folder / "GEMINI.md", gemini_md)
        inst.write_text(folder / "AGENTS.md", agents_stub)
    inst.write_text(GEMINI_HOME / "reference-library.md",
                    (REPO / "base/antigravity/reference-library.md").read_text(encoding="utf-8"))

    if staged:
        install_skills(inst, staged, [GEMINI_HOME / "skills", GEMINI_HOME / "antigravity" / "skills",
                                      GEMINI_HOME / "antigravity-cli" / "skills"])

    config = GEMINI_HOME / "config"
    skills_json = config / "skills.json"
    data = json.loads(skills_json.read_text(encoding="utf-8")) if skills_json.exists() else {}
    entries = data.setdefault("entries", [])
    skills_path = (GEMINI_HOME / "skills").as_posix()
    if not any(e.get("path") == skills_path for e in entries):
        entries.append({"path": skills_path})
    inst.write_json(skills_json, data)

    # Gemini does not load skills reliably on its own; this hook names them per message.
    router = config / "hooks" / "skill_router.py"
    inst.write_text(router, (REPO / "hooks/antigravity/skill_router.py").read_text(encoding="utf-8"))
    name = "python" if IS_WINDOWS else "python3"
    found = shutil.which(name)
    # The WindowsApps "python" is a Store stub, not an interpreter.
    python = name if found and "WindowsApps" not in found else Path(sys.executable).as_posix()
    quote = (lambda s: f'"{s}"' if " " in s else s)
    hooks_json = config / "hooks.json"
    hooks = json.loads(hooks_json.read_text(encoding="utf-8")) if hooks_json.exists() else {}
    hooks["skill-router"] = {"PreInvocation": [{
        "type": "command", "command": f"{quote(python)} {quote(router.as_posix())}", "timeout": 10,
    }]}
    inst.write_json(hooks_json, hooks)

    if servers:
        for path in (config / "mcp_config.json", GEMINI_HOME / "antigravity" / "mcp_config.json",
                     GEMINI_HOME / "antigravity-cli" / "mcp_config.json",
                     GEMINI_HOME / "antigravity-ide" / "mcp_config.json"):
            current = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
            block = current.setdefault("mcpServers", {})
            for name, spec in servers.items():
                block.setdefault(name, antigravity_mcp_entry(spec))  # keep existing config
            inst.write_json(path, current)


def install_codex(inst: Installer, profile: Profile, staged: Path | None,
                  servers: dict[str, dict] | None) -> None:
    codex = HOME / ".codex"
    inst.write_text(codex / "AGENTS.md", render(REPO / "base/codex/AGENTS.md", profile.for_prompt("~/.codex")))
    profile.install(inst, codex)
    if staged:
        install_skills(inst, staged, [codex / "skills"])
    if servers:
        config = codex / "config.toml"
        text = config.read_text(encoding="utf-8") if config.exists() else ""
        added = []
        for name, spec in servers.items():
            if f"[mcp_servers.{name}]" in text:
                continue  # never rewrite a server the user already configured
            text = text.rstrip("\n") + ("\n\n" if text.strip() else "") + codex_mcp_block(name, spec)
            added.append(name)
        if added:
            try:
                import tomllib  # 3.11+
                tomllib.loads(text)
            except ModuleNotFoundError:
                pass
            except Exception as exc:  # noqa: BLE001 - surface any parse error, do not write
                inst.warnings.append(f"config.toml would be invalid ({exc}); MCP not written for Codex")
                return
            inst.write_text(config, text)
        skipped = [n for n in servers if n not in added]
        if skipped:
            inst.warnings.append(f"Codex already had MCP servers {skipped}; left them unchanged")


def install_claude(inst: Installer, profile: Profile, staged: Path | None,
                   servers: dict[str, dict] | None) -> None:
    claude_home = HOME / ".claude"
    inst.write_text(claude_home / "CLAUDE.md", render(REPO / "base/claude/CLAUDE.md", profile.for_prompt("~/.claude")))
    profile.install(inst, claude_home)
    if staged:
        install_skills(inst, staged, [claude_home / "skills"])
    if servers:
        claude = shutil.which("claude")
        if not claude:
            inst.warnings.append("claude CLI not on PATH: MCP servers not added for Claude Code")
            return
        config_dir = os.environ.get("CLAUDE_CONFIG_DIR")
        config = (Path(config_dir) if config_dir else HOME) / ".claude.json"
        existing = json.loads(config.read_text(encoding="utf-8")).get("mcpServers", {}) if config.exists() else {}
        skipped = [name for name in servers if name in existing]
        if skipped:
            inst.warnings.append(f"Claude Code already had MCP servers {skipped}; left them unchanged")
        for name, spec in servers.items():
            if name in existing:
                continue
            # A failure is reported without the command line, so the Stitch key is not printed.
            if inst.run([claude, "mcp", "add-json", "--scope", "user", name, json.dumps(spec)],
                        label=f"claude mcp add {name}"):
                inst.done.append(f"claude mcp: {name}")


# ---- main ---------------------------------------------------------------------------

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--agent", nargs="+", required=True, choices=[*ALL_AGENTS, "all"])
    parser.add_argument("--profile", type=Path, required=True,
                        help="markdown file for section 1 'Who you are working with'")
    parser.add_argument("--stitch-key", default=os.environ.get("STITCH_API_KEY"),
                        help="Google Stitch API key (or env STITCH_API_KEY); stitch MCP skipped without it")
    parser.add_argument("--memory-file", type=Path, default=HOME / ".agent-memory" / "memory-graph.json",
                        help="knowledge-graph file shared by every agent's memory MCP")
    parser.add_argument("--astryx", action="store_true", help="also npm install -g @astryxdesign/cli")
    parser.add_argument("--skip-upstream", action="store_true", help="skip third-party skills (offline)")
    parser.add_argument("--skip-skills", action="store_true")
    parser.add_argument("--skip-mcp", action="store_true")
    parser.add_argument("--dry-run", action="store_true", help="show what would change, write nothing")
    args = parser.parse_args()

    if sys.version_info < (3, 9):
        sys.exit("Python 3.9+ required")
    agents = list(ALL_AGENTS) if "all" in args.agent else list(dict.fromkeys(args.agent))
    profile = load_profile(args.profile)
    inst = Installer(args.dry_run)

    staged = None
    if not args.skip_skills:
        print("Staging skills ...", flush=True)
        staged = stage_skills(inst, args.skip_upstream, args.astryx)
    servers = None if args.skip_mcp else mcp_servers(args.memory_file, args.stitch_key)
    if servers is not None and not args.dry_run:
        args.memory_file.parent.mkdir(parents=True, exist_ok=True)

    installers = {"antigravity": install_antigravity, "codex": install_codex, "claude": install_claude}
    for agent in agents:
        print(f"Installing for {agent} ...", flush=True)
        installers[agent](inst, profile, staged, servers)

    if staged:
        shutil.rmtree(staged.parent, ignore_errors=True)

    print("\n== Done ==")
    for line in inst.done:
        print(f"  {line}")
    if servers is not None and "stitch" not in servers:
        inst.warnings.append("stitch MCP skipped: pass --stitch-key (key from stitch.withgoogle.com settings)")
    if inst.warnings:
        print("\n== Warnings ==")
        for line in inst.warnings:
            print(f"  ! {line}")
    if inst.backup_root.exists():
        print(f"\nBackups of replaced files: {inst.backup_root}")
    print("\nNext: fully restart each agent app (agy, Antigravity IDE / 2.0, Codex, Claude Code).")


if __name__ == "__main__":
    main()
