#!/usr/bin/env python3
"""Greppable AI-slop detectors for web source files.

Usage: python slop_scan.py <dir> [<dir> ...]
Prints file:line:pattern:snippet. Exit code 1 if anything was found.
A hit is a candidate, not a verdict: confirm it in context. Ids match
references/slop-rules.md. .ts/.js files get the font and spacing checks only.
Extra tells adapted from Anthropic frontend-design guidance and unslop by
Damir Sokolovsky (https://github.com/heydamir/unslop, CC BY 4.0).
"""
from __future__ import annotations

import re
import sys
from collections.abc import Callable
from pathlib import Path

EXTS = {".tsx", ".jsx", ".css", ".html", ".md", ".mdx", ".vue", ".svelte"}
SKIP_DIRS = {"node_modules", ".next", "dist", "build", ".git", "coverage", ".turbo", "out"}
CONFIG_EXTS = {".ts", ".js", ".mjs"}
CONFIG_IDS = {"10", "19"}
MAX_BYTES = 1_000_000

EMOJI = "[☀-➿\U0001f300-\U0001faff]"

# Fonts reached for by habit. Matches next/font calls and imports, CSS, Tailwind
# config, Google Fonts URLs and fontsource packages.
DEFAULT_FONT = re.compile(
    r"""(?<![\w-])(?:Space[ _+]Grotesk|Instrument[ _+]Serif|Playfair[ _+]Display)\b
      | (?<![\w-])Inter(?:_Tight)?\s*\(
      | import\s*\{[^}]*\bInter(?:_Tight)?\b[^}]*\}\s*from\s*['"]next/font
      | ['"]Inter(?:[ ]Tight|[ ]Variable)?['"]
      | font-family:[^;]*(?<![\w-])Inter\b
      | family=Inter\b
      | @fontsource(?:-variable)?/(?:inter|space-grotesk|instrument-serif|playfair-display)\b""",
    re.X)

# Tailwind arbitrary spacing: p, mt, gap-x, space-y, inset-x, top ... Widths and heights are
# sizes, not spacing, so they are left alone.
TW_SPACING = re.compile(
    r"(?<![\w])-?(?:scroll-)?(?:[pm][trblxyse]?|gap(?:-[xy])?|space-[xy]|inset(?:-[xy])?|"
    r"top|right|bottom|left|start|end)-\[(-?\d*\.?\d+)(px|rem)\]")
CSS_SPACING = re.compile(
    r"\b(?:padding|margin|gap|rowGap|columnGap|row-gap|column-gap)(?:-?[a-zA-Z]+)*:\s*['\"]?([^;'\"}]+)")
LENGTH = re.compile(r"(?<![\w.#])(\d*\.?\d+)(px|rem)\b")


def off_scale(line: str) -> bool:
    """True when a spacing value is not a multiple of 4px. 1px and 2px nudges pass."""
    lengths = TW_SPACING.findall(line)
    for value in CSS_SPACING.findall(line):
        lengths += LENGTH.findall(value)
    for number, unit in lengths:
        px = abs(float(number)) * (16 if unit == "rem" else 1)
        if px > 2 and px % 4:
            return True
    return False


DETECTORS: list[tuple[str, str, Callable[[str], object]]] = [
    ("1", "purple/blue gradient", re.compile(r"(from|via|to)-(purple|violet|indigo|fuchsia)-\d+").search),
    ("2", "gradient text", re.compile(r"bg-clip-text|text-transparent|background-clip:\s*text").search),
    ("5", "emoji (check headings)", re.compile(EMOJI).search),
    ("6", "left-border accent card", re.compile(r"border-l-[2-8]\b|border-left:\s*[3-9]px").search),
    ("7", "glassmorphism", re.compile(r"backdrop-blur|backdrop-filter").search),
    ("10", "default font", DEFAULT_FONT.search),
    ("12/S1", "italic or em accent word", re.compile(r"<em>|\bitalic\b|font-style:\s*italic").search),
    ("13/S7", "em dash or spaced double hyphen", re.compile("\u2014| -- ").search),
    ("14", "buzzword", re.compile(
        r"seamless|elevate|supercharge|unleash|revolutioni[sz]e|cutting[- ]edge|"
        r"effortless|world[- ]class|harness the power", re.I).search),
    ("15/S4", "scroll reveal", re.compile(r"whileInView|data-aos|animate-in fade-in|opacity-0.*translate-y").search),
    ("16", "cursor glow or particles", re.compile(r"cursor-glow|mousemove.*(glow|trail)|particles", re.I).search),
    ("17/S11", "hover opacity/scale or transition all", re.compile(
        r"hover:opacity-|hover:scale-|transition-all|transition:\s*all").search),
    ("19", "spacing off the 4px scale", off_scale),
    ("S2", "tracked uppercase label", re.compile(r"tracking-(wide|wider|widest)|letter-spacing:\s*0?\.[1-9]").search),
    ("S3", "numbered marker", re.compile(r">\s*0[1-9]\s*<").search),
    ("S8", "arrow glyph in link", re.compile(r"(→|&rarr;|->)\s*<").search),
    ("S10", "heading weight 800/900", re.compile(r"font-(extrabold|black)|font-weight:\s*[89]00").search),
    ("S12", "animate-pulse", re.compile(r"animate-pulse").search),
    ("S13", "glow shadow", re.compile(r"shadow-\[0_0_|box-shadow:\s*0 0 \d{2,}px").search),
    ("S14", "greeting headline", re.compile(r"welcome back", re.I).search),
    ("S15", "fake data", re.compile(r"lorem ipsum|john doe|jane doe|\bacme\b|your headline", re.I).search),
    ("S16", "unsourced social proof", re.compile(r"trusted by [\d,]+\+?|join [\d,]+\+?", re.I).search),
    ("S20", "native <select> (themed control if the UI is styled)", re.compile(r"<select\b").search),
    ("D1", "cream ground or terracotta accent (Claude default)", re.compile(
        r"#(FAF9F5|F9F7F2|FAF7F2|F5F0E8|F4F1EA|D97757|CC785C)\b", re.I).search),
]


def iter_files(roots: list[Path]):
    for root in roots:
        if root.is_file():
            yield root
            continue
        for path in root.rglob("*"):
            if any(part in SKIP_DIRS for part in path.parts):
                continue
            if path.is_file() and path.suffix.lower() in EXTS | CONFIG_EXTS:
                yield path


def scan(path: Path) -> int:
    try:
        if path.stat().st_size > MAX_BYTES:
            return 0
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError as err:
        print(f"{path}:0:error:{err}", file=sys.stderr)
        return 0
    hits = 0
    config_only = path.suffix.lower() in CONFIG_EXTS
    for lineno, line in enumerate(text.splitlines(), start=1):
        for pid, name, matches in DETECTORS:
            if config_only and pid not in CONFIG_IDS:
                continue
            if matches(line):
                snippet = line.strip()[:100]
                print(f"{path}:{lineno}:{pid} {name}:{snippet}")
                hits += 1
    if path.suffix.lower() in {".tsx", ".jsx", ".html", ".vue", ".svelte"}:
        pill_count = len(re.findall(r"\brounded-full\b", text))
        if pill_count >= 5:
            print(f"{path}:1:S21 many pills:{pill_count} rounded-full classes")
            hits += 1
    if path.name in {"globals.css", "index.css"} and len(text.splitlines()) > 15:
        if "::selection" not in text or "scrollbar" not in text:
            print(f"{path}:1:S20 browser chrome:no ::selection or scrollbar styling")
            hits += 1
    return hits


def main(argv: list[str]) -> int:
    sys.stdout.reconfigure(errors="replace")  # emoji hits on a cp1252 console
    if len(argv) < 2:
        print(__doc__)
        return 2
    roots = [Path(a) for a in argv[1:]]
    missing = [r for r in roots if not r.exists()]
    if missing:
        print(f"not found: {missing[0]}", file=sys.stderr)
        return 2
    total = sum(scan(p) for p in iter_files(roots))
    print(f"-- {total} candidate hit(s). Confirm each in context.", file=sys.stderr)
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
