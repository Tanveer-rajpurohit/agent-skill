"""Pack numbered PNG frames into one WebP sheet, plus a still and a preview.

python pack_frames.py <frames folder> <name> <output folder> [--size 512] [--cols 6] [--rest 0] [--ground "#9cc68c"]

Reads <name>_00.png, <name>_01.png ... Writes <name>.webp (the sheet), <name>-rest.webp
(the still shown before the script loads) and <name>-preview.jpg (six frames on the ground
colour, to look at before building the page). Needs Pillow.
"""
import argparse
import math
from pathlib import Path

from PIL import Image

p = argparse.ArgumentParser()
p.add_argument("frames", type=Path)
p.add_argument("name")
p.add_argument("out", type=Path)
p.add_argument("--size", type=int, default=512)
p.add_argument("--cols", type=int, default=6)
p.add_argument("--rest", type=int, default=0)
p.add_argument("--ground", default="#dddddd")
a = p.parse_args()

files = sorted(a.frames.glob(f"{a.name}_[0-9]*.png"))
if not files:
    raise SystemExit(f"no {a.name}_*.png in {a.frames}")
if not 0 <= a.rest < len(files):
    raise SystemExit(f"--rest must be between 0 and {len(files) - 1}")
a.out.mkdir(parents=True, exist_ok=True)
frames = []
for f in files:
    im = Image.open(f).convert("RGBA")
    frames.append(im.resize((a.size, round(a.size * im.height / im.width)), Image.LANCZOS))
w, h = frames[0].size
sheet = Image.new("RGBA", (w * a.cols, h * math.ceil(len(frames) / a.cols)))
for i, im in enumerate(frames):
    sheet.paste(im, (i % a.cols * w, i // a.cols * h))
if max(sheet.size) > 4096:
    print(f"warning: sheet is {sheet.width}x{sheet.height}; some phones struggle above 4096")
sheet.save(a.out / f"{a.name}.webp", quality=84)
frames[a.rest].save(a.out / f"{a.name}-rest.webp", quality=88)
pick = [round(i * (len(frames) - 1) / 5) for i in range(6)]
strip = Image.new("RGB", (w * 6, h), a.ground)
for k, i in enumerate(pick):
    strip.paste(frames[i], (k * w, 0), frames[i])
strip.thumbnail((1500, 1500))
strip.save(a.out / f"{a.name}-preview.jpg", quality=86)
kb = (a.out / f"{a.name}.webp").stat().st_size // 1024
print(f"{len(frames)} frames, {kb} KB, about {sheet.width * sheet.height * 4 // 1_000_000} MB in memory")
print(f'data-sheet="{a.name}.webp" data-cols="{a.cols}" data-frames="{len(frames)}" data-rest="{a.rest}"')
