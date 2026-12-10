#!/usr/bin/env python3
"""WCAG contrast checker.

Usage:
  python3 contrast.py "#0F2A1D" "#E9F1EA"          # one pair
  python3 contrast.py --pairs "#fff:#1E7A3C" "#14181C:#F4F7F8"   # many fg:bg pairs

Thresholds: body text >= 4.5, large text (>=24px or >=19px bold) >= 3.0,
UI components and focus rings >= 3.0.
"""
import sys

def lin(c):
    c /= 255
    return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4

def lum(h):
    h = h.lstrip("#")
    if len(h) == 3:
        h = "".join(ch * 2 for ch in h)
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)

def ratio(a, b):
    la, lb = lum(a), lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)

def verdict(r):
    if r >= 7: return "AAA body"
    if r >= 4.5: return "AA body"
    if r >= 3: return "large text / UI only"
    return "FAIL"

def main(argv):
    if not argv:
        print(__doc__); return 1
    if argv[0] == "--pairs":
        pairs = [p.split(":") for p in argv[1:]]
    else:
        pairs = [argv[:2]]
    for fg, bg in pairs:
        r = ratio(fg, bg)
        print(f"{fg} on {bg}: {r:.2f}  {verdict(r)}")
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
