"""Fetch free, commercial-use assets (Poly Haven, ambientCG) and record credits.

Generalised from the owner's fetch_assets.py. Plain Python 3.10+, stdlib only; run outside Blender:

    python fetch_assets.py <assets_dir> \
        --hdri kloofendal_48d_partly_cloudy_puresky:2k \
        --texture white_plaster_rough_02:2k --texture marble_01 \
        --model horse_statue_01:2k \
        --ambientcg Bricks076C:2K-JPG

Layout (what the build scripts' textured() / import_asset() expect):
    <assets_dir>/hdri/<id>.hdr  (+ <id>_1k.hdr for runtime)
    <assets_dir>/textures/<id>_{diff,nor,rough}.jpg
    <assets_dir>/models/<id>/<id>_<res>.gltf (+ .bin and textures/)
    <assets_dir>/LICENSES.md   one row per asset: source, licence, author, URL

Existing files are skipped (cache). A missing or renamed asset is reported and skipped; the exit code
is 1 if anything failed so CI notices.
"""
from __future__ import annotations

import argparse
import io
import json
import sys
import urllib.request
import zipfile
from pathlib import Path

USER_AGENT = "blender-asset-fetch/1.0"  # Poly Haven asks API clients to send a unique User-Agent
TIMEOUT_S = 180
PH_API = "https://api.polyhaven.com"
ACG_API = "https://ambientcg.com/api/v2/full_json"
# Poly Haven file-map keys -> our suffixes. nor_gl is OpenGL (Y+), which Blender expects.
PH_TEX_MAPS = (("Diffuse", "diff"), ("nor_gl", "nor"), ("Rough", "rough"))


def get(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=TIMEOUT_S) as r:
        return r.read()


def get_json(url: str) -> dict:
    return json.loads(get(url))


def save(url: str, dest: Path, root: Path) -> None:
    if dest.exists():
        return
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_suffix(dest.suffix + ".part")
    tmp.write_bytes(get(url))
    tmp.replace(dest)  # atomic: an interrupted run never leaves a truncated file that looks cached
    print("saved", dest.relative_to(root))


def split_id(spec: str, default_res: str) -> tuple[str, str]:
    asset_id, _, res = spec.partition(":")
    return asset_id, res or default_res


class Credits:
    """LICENSES.md keyed by asset id, so reruns update rows instead of duplicating them."""

    HEADER = "| Asset | Type | Source | Licence | Author | URL |\n|---|---|---|---|---|---|\n"

    def __init__(self, path: Path) -> None:
        self.path = path
        self.rows: dict[str, str] = {}
        if path.exists():
            for line in path.read_text(encoding="utf-8").splitlines()[2:]:
                if line.startswith("| "):
                    self.rows[line.split("|")[1].strip()] = line

    def add(self, asset_id: str, kind: str, source: str, licence: str, author: str, url: str) -> None:
        self.rows[asset_id] = f"| {asset_id} | {kind} | {source} | {licence} | {author} | {url} |"

    def write(self) -> None:
        body = "\n".join(self.rows[k] for k in sorted(self.rows))
        self.path.write_text("# Asset credits\n\n" + self.HEADER + body + "\n", encoding="utf-8")


def ph_credit(credits: Credits, asset_id: str, kind: str) -> None:
    info = get_json(f"{PH_API}/info/{asset_id}")
    authors = ", ".join(info.get("authors", {}).keys()) or "unknown"
    credits.add(asset_id, kind, "Poly Haven", "CC0-1.0", authors, f"https://polyhaven.com/a/{asset_id}")


def ph_hdri(root: Path, asset_id: str, res: str, credits: Credits) -> None:
    files = get_json(f"{PH_API}/files/{asset_id}")["hdri"]
    save(files[res]["hdr"]["url"], root / "hdri" / f"{asset_id}.hdr", root)
    if res != "1k":
        save(files["1k"]["hdr"]["url"], root / "hdri" / f"{asset_id}_1k.hdr", root)
    ph_credit(credits, asset_id, "hdri")


def ph_texture(root: Path, asset_id: str, res: str, credits: Credits) -> None:
    files = get_json(f"{PH_API}/files/{asset_id}")
    for key, suffix in PH_TEX_MAPS:
        save(files[key][res]["jpg"]["url"], root / "textures" / f"{asset_id}_{suffix}.jpg", root)
    ph_credit(credits, asset_id, "texture")


def ph_model(root: Path, asset_id: str, res: str, credits: Credits) -> None:
    gltf = get_json(f"{PH_API}/files/{asset_id}")["gltf"][res]["gltf"]
    folder = root / "models" / asset_id
    save(gltf["url"], folder / Path(gltf["url"]).name, root)
    for rel, inc in gltf.get("include", {}).items():
        save(inc["url"], folder / rel, root)
    ph_credit(credits, asset_id, "model")


def acg_material(root: Path, asset_id: str, attribute: str, credits: Credits) -> None:
    """ambientCG zip -> the same _diff/_nor/_rough names as Poly Haven, so textured() works unchanged."""
    dest = {s: root / "textures" / f"{asset_id}_{s}.jpg" for s in ("diff", "nor", "rough")}
    if not all(p.exists() for p in dest.values()):
        data = get_json(f"{ACG_API}?id={asset_id}&include=downloadData")
        asset = data["foundAssets"][0]
        zips = asset["downloadFolders"]["default"]["downloadFiletypeCategories"]["zip"]["downloads"]
        link = next(d["downloadLink"] for d in zips if d["attribute"] == attribute)
        with zipfile.ZipFile(io.BytesIO(get(link))) as z:
            for name in z.namelist():
                # ambientCG names: <id>_<res>_Color / NormalGL / Roughness. NormalDX is DirectX (Y-), skip it.
                for tag, suffix in (("_Color.", "diff"), ("_NormalGL.", "nor"), ("_Roughness.", "rough")):
                    if tag in name and not dest[suffix].exists():
                        dest[suffix].parent.mkdir(parents=True, exist_ok=True)
                        dest[suffix].write_bytes(z.read(name))
                        print("saved", dest[suffix].relative_to(root))
    credits.add(asset_id, "texture", "ambientCG", "CC0-1.0", "Lennart Demes (ambientCG)",
                f"https://ambientcg.com/view?id={asset_id}")


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("assets_dir", type=Path)
    p.add_argument("--hdri", action="append", default=[], help="polyhaven id[:res], default 2k")
    p.add_argument("--texture", action="append", default=[], help="polyhaven id[:res], default 1k")
    p.add_argument("--model", action="append", default=[], help="polyhaven id[:res], default 1k")
    p.add_argument("--ambientcg", action="append", default=[], help="ambientCG id[:attr], default 2K-JPG")
    a = p.parse_args()

    root = a.assets_dir.resolve()
    root.mkdir(parents=True, exist_ok=True)
    credits = Credits(root / "LICENSES.md")
    jobs = ([(ph_hdri, *split_id(s, "2k")) for s in a.hdri]
            + [(ph_texture, *split_id(s, "1k")) for s in a.texture]
            + [(ph_model, *split_id(s, "1k")) for s in a.model]
            + [(acg_material, *split_id(s, "2K-JPG")) for s in a.ambientcg])
    failed = []
    for fn, asset_id, res in jobs:
        try:
            fn(root, asset_id, res, credits)
        except Exception as e:  # noqa: BLE001 - one bad id must not stop the rest; reported below
            print(f"skip {asset_id} ({fn.__name__}): {e!r}", file=sys.stderr)
            failed.append(asset_id)
    credits.write()
    if failed:
        print("failed:", ", ".join(failed), file=sys.stderr)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
