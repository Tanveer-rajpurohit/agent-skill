"""agy PreInvocation hook: route each new user message to the skills it needs.

Gemini does not reliably load skills on its own. Before the model runs, this
matches the latest user input against keyword rules and injects a system
message naming the exact SKILL.md files to read. It fires once per new user
message (state kept per conversation), so tool-loop invocations stay quiet.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
import tempfile
from pathlib import Path

# Skills are installed next to GEMINI.md by install.py; resolve per machine.
SKILLS = (Path.home() / ".gemini" / "skills").as_posix()
STATE_DIR = Path(tempfile.gettempdir()) / "agy-skill-router"

# (skill label, path, regex over the lowercased prompt)
RULES: list[tuple[str, str, str]] = [
    ("frontend", f"{SKILLS}/frontend/SKILL.md",
     r"\b(ui|ux|frontend|front-end|component|page|layout|navbar|nav bar|header|footer|hero|modal|dialog|"
     r"form|button|card|dashboard|landing|marketing site|portfolio|css|tailwind|style|styling|design|"
     r"redesign|responsive|mobile|dark mode|theme|token|typography|font|colou?r|spacing|animation|"
     r"animate|a11y|accessib|figma|tsx|jsx|next\.?js|react|vue|svelte|html|polish|de-?slop|looks?)\b"),
    ("shadcn", f"{SKILLS}/shadcn/SKILL.md", r"\bshadcn|components\.json\b"),
    ("astryx", f"{SKILLS}/astryx/SKILL.md", r"\bastryx\b"),
    ("gsap", f"{SKILLS}/gsap/SKILL.md", r"\b(gsap|scrolltrigger|timeline|parallax|usegsap|splittext|scroll animation)\b"),
    ("go-backend", f"{SKILLS}/go-backend/SKILL.md",
     r"\b(golang|go (code|service|handler|api|backend)|chi router|sqlc|pgx|goroutine|errgroup|asynq|grpc)\b|\.go\b"),
    ("mediasoup-webrtc", f"{SKILLS}/mediasoup-webrtc/SKILL.md", r"\b(webrtc|mediasoup|sfu|ice|dtls|rtp|video call)\b"),
    ("system-design", f"{SKILLS}/system-design/SKILL.md",
     r"\b(system design|scale|scaling|architecture for|cap theorem|sharding|caching strategy|message queue|kafka|which db|database choice)\b"),
    ("testing", f"{SKILLS}/testing/SKILL.md", r"\b(test|tests|testing|unit test|vitest|jest|mock|coverage|table-driven)\b"),
    ("spec-review", f"{SKILLS}/spec-review/SKILL.md", r"\b(review (my |the |this )?(branch|pr|diff|changes)|review since|code review)\b"),
    ("improve-codebase-architecture", f"{SKILLS}/improve-codebase-architecture/SKILL.md",
     r"\b(refactor|restructure|decouple|deep modules?|architecture review|clean up the codebase)\b"),
    ("grill-me", f"{SKILLS}/grill-me/SKILL.md", r"\b(grill me|challenge (my|this) (plan|design)|question my plan)\b"),
    ("humanizer", f"{SKILLS}/humanizer/SKILL.md", r"\b(humani[sz]e|sounds? like ai|ai-sounding|make (this|it) sound human)\b"),
    ("caveman", f"{SKILLS}/caveman/SKILL.md", r"\b(caveman|less tokens|be brief)\b"),
    ("anatomy", f"{SKILLS}/anatomy/SKILL.md", r"\b(isometric|explainer figure|how does .* work diagram|technical illustration)\b"),
    ("hairline", f"{SKILLS}/hairline-create/SKILL.md", r"\bhairline\b"),
    ("design-direction", f"{SKILLS}/design-direction/SKILL.md",
     r"\b(design\.md|design direction|design brief|brand|branding|positioning|copy voice|look and feel|visual direction|logo|packaging|moodboard)\b"),
    ("motion", f"{SKILLS}/motion/SKILL.md",
     r"\b(motion|animat\w*|transitions?|micro-?interactions?|easing|spring|scroll (feel|story\w*)|lenis|view transitions?|drag|inertia)\b"),
    ("shaders", f"{SKILLS}/shaders/SKILL.md",
     r"\b(shaders?|glsl|wgsl|webgl|webgpu|three\.?js|r3f|react three fiber|halftone|dither\w*|ascii effect|cursor trail|postprocessing)\b"),
    ("blender-3d", f"{SKILLS}/blender-3d/SKILL.md", r"\b(blender|bpy|glb|gltf|hdri|3d (model|scene|render|mockup))\b"),
    ("postgres-best-practices", f"{SKILLS}/postgres-best-practices/SKILL.md",
     r"\b(postgres\w*|sql (schema|query|migration)|migrations?|explain analyze|pgvector|rls|row level security|slow query)\b"),
    ("product-engineering", f"{SKILLS}/product-engineering/SKILL.md",
     r"\b(mvp|vertical slice|feature spec|api contract|telemetry|feature flag|launch checklist|scope (a|the|this) feature)\b"),
    ("product-management", f"{SKILLS}/product-management/SKILL.md",
     r"\b(prd|roadmap|sprint plan\w*|user research|brainstorm\w*|product discovery|stakeholder update|metrics review)\b"),
    ("market-research", f"{SKILLS}/market-research/SKILL.md",
     r"\b(market (research|size|sizing|landscape)|competitors?|competitive|peer comps|sector overview)\b"),
    ("marketing", f"{SKILLS}/marketing/SKILL.md",
     r"\b(marketing (copy|plan|campaign)|campaign|email (sequence|flow)|seo|launch copy|brand voice)\b"),
    ("productivity", f"{SKILLS}/productivity/SKILL.md", r"\b(tasks\.md|daily check-?in|weekly check-?in|task (list|dashboard))\b"),
    ("engineering-ops", f"{SKILLS}/engineering-ops/SKILL.md",
     r"\b(incident|postmortem|deploy checklist|tech debt|standup|runbook|on-?call)\b"),
    ("systematic-debugging", f"{SKILLS}/systematic-debugging/SKILL.md",
     r"\b(bug|debug\w*|crash\w*|stack trace|not working|broken|failing|race condition|unexpected behaviou?r)\b"),
    ("security-checklist", f"{SKILLS}/security-checklist/SKILL.md",
     r"\b(security|owasp|vulnerab\w*|secrets?|injection|xss|csrf|ssrf|idor|authz|authoriz\w*)\b"),
    ("verification-loop", f"{SKILLS}/verification-loop/SKILL.md",
     r"\b(verify (everything|the build|it)|before (i )?(commit|merge|push)|ready to (ship|merge)|pre-?commit)\b"),
    ("strategic-compact", f"{SKILLS}/strategic-compact/SKILL.md", r"\b(compact|handoff|save state)\b"),
    ("continuous-learning", f"{SKILLS}/continuous-learning/SKILL.md", r"(/learn\b|\bremember this\b|\blearn from this\b)"),
]


def main() -> None:
    try:
        payload = json.load(sys.stdin)
    except json.JSONDecodeError:
        print("{}")
        return

    user_input = (payload.get("lastUserInput") or "").strip()
    conversation_id = payload.get("conversationId") or "unknown"
    if not user_input:
        print("{}")
        return

    # Fire once per new user message, not on every tool-loop invocation.
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    state_file = STATE_DIR / f"{conversation_id}.txt"
    digest = hashlib.sha256(user_input.encode("utf-8")).hexdigest()
    try:
        if state_file.read_text(encoding="utf-8") == digest:
            print("{}")
            return
    except OSError:
        pass
    state_file.write_text(digest, encoding="utf-8")

    text = user_input.lower()
    matches = [(label, path) for label, path, pattern in RULES if re.search(pattern, text)]

    if matches:
        lines = "\n".join(f"- {label}: {path}" for label, path in matches)
        message = (
            "SKILL GATE (automatic): this request matches these skills. Before planning, "
            "answering, or editing, read each SKILL.md below with your file-read tool, then "
            "only the sub-files it points to for this task. Start your reply with "
            f"'Skills loaded: ...'. Skip one only if, after reading the request again, it "
            f"clearly does not apply.\n{lines}"
        )
    else:
        message = (
            "SKILL GATE (automatic): no skill matched by keyword. Check the Step 0 table in "
            "GEMINI.md by meaning; if a skill fits, read its SKILL.md first. Start your reply "
            "with 'Skills loaded: ...' (or 'none matched')."
        )

    print(json.dumps({"injectSteps": [{"systemMessage": {"systemMessage": message}}]}))


if __name__ == "__main__":
    main()
