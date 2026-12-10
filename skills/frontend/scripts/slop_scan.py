#!/usr/bin/env python3
"""Greppable AI-slop detectors for tsx/jsx/css/html/md files.

Usage: python slop_scan.py <dir> [<dir> ...]
Prints file:line:pattern:snippet. Exit code 1 if anything was found.
Detectors are candidates, confirm in context. See references/slop-scan.md.
Extra tells adapted from Anthropic frontend-design guidance and unslop by
Damir Sokolovsky (https://github.com/heydamir/unslop, CC BY 4.0).
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

EXTS = {".tsx", ".jsx", ".css", ".html", ".md", ".mdx", ".vue", ".svelte"}
SKIP_DIRS = {"node_modules", ".next", "dist", "build", ".git", "coverage", ".turbo", "out"}
MAX_BYTES = 1_000_000

EMOJI = "[☀-➿\U0001f300-\U0001faff]"

DETECTORS: list[tuple[str, str, re.Pattern[str]]] = [
    ("1", "purple/blue gradient", re.compile(r"(from|via|to)-(purple|violet|indigo|fuchsia)-\d+")),
    ("2", "gradient text", re.compile(r"bg-clip-text|text-transparent|background-clip:\s*text")),
    ("5", "emoji (check headings)", re.compile(EMOJI)),
    ("6", "left-border accent card", re.compile(r"border-l-[2-8]\b|border-left:\s*[3-9]px")),
    ("7", "glassmorphism", re.compile(r"backdrop-blur|backdrop-filter")),
    ("10", "banned or default font", re.compile(r"Space Grotesk|Instrument Serif|font-family:\s*['\"]?Inter\b")),
    ("12/S1", "italic or em accent word", re.compile(r"<em>|\bitalic\b|font-style:\s*italic")),
    ("13/S7", "em dash or spaced double hyphen", re.compile("\u2014| -- ")),
    ("14", "buzzword", re.compile(
        r"seamless|elevate|supercharge|unleash|revolutioni[sz]e|cutting[- ]edge|"
        r"effortless|world[- ]class|harness the power", re.I)),
    ("15/S4", "scroll reveal", re.compile(r"whileInView|data-aos|animate-in fade-in|opacity-0.*translate-y")),
    ("16", "cursor glow or particles", re.compile(r"cursor-glow|mousemove.*(glow|trail)|particles", re.I)),
    ("17/S11", "hover opacity/scale or transition all", re.compile(
        r"hover:opacity-|hover:scale-|transition-all|transition:\s*all")),
    ("19", "off-scale arbitrary spacing", re.compile(
        r"\b(p|px|py|m|mx|my|gap|top|left|w|h)-\[\d*[1235789]px\]")),
    ("S2", "tracked uppercase label", re.compile(r"tracking-(wide|wider|widest)|letter-spacing:\s*0?\.[1-9]")),
    ("S3", "numbered marker", re.compile(r">\s*0[1-9]\s*<")),
    ("S8", "arrow glyph in link", re.compile(r"(→|&rarr;|->)\s*<")),
    ("S10", "heading weight 800/900", re.compile(r"font-(extrabold|black)|font-weight:\s*[89]00")),
    ("S12", "animate-pulse", re.compile(r"animate-pulse")),
    ("S13", "glow shadow", re.compile(r"shadow-\[0_0_|box-shadow:\s*0 0 \d{2,}px")),
    ("S14", "greeting headline", re.compile(r"welcome back", re.I)),
    ("S15", "fake data", re.compile(r"lorem ipsum|john doe|jane doe|\bacme\b|your headline", re.I)),
    ("S16", "unsourced social proof", re.compile(r"trusted by [\d,]+\+?|join [\d,]+\+?", re.I)),
    ("S20a", "native <select> in styled UI (prefer themed dropdown)", re.compile(r"<select\b")),
]


def iter_files(roots: list[Path]):
    for root in roots:
        if root.is_file():
            yield root
            continue
        for path in root.rglob("*"):
            if any(part in SKIP_DIRS for part in path.parts):
                continue
            if path.is_file() and path.suffix.lower() in EXTS:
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
    for lineno, line in enumerate(text.splitlines(), start=1):
        for pid, name, rx in DETECTORS:
            if rx.search(line):
                snippet = line.strip()[:100]
                print(f"{path}:{lineno}:{pid} {name}:{snippet}")
                hits += 1
    if path.suffix.lower() in {".tsx", ".jsx", ".html", ".vue", ".svelte"}:
        pill_count = len(re.findall(r"\brounded-full\b", text))
        if pill_count >= 5:
            print(f"{path}:1:S20 pill-itis candidate:{pill_count} rounded-full classes (limit pills to primary CTAs)")
            hits += 1
    if path.name in {"globals.css", "index.css"} and len(text.splitlines()) > 15:
        if "::selection" not in text or "scrollbar" not in text:
            print(f"{path}:1:S20 browser chrome:missing ::selection or custom scrollbar theme rule")
            hits += 1
    return hits


def main(argv: list[str]) -> int:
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
