# Free real assets

Rule: use only assets whose licence allows commercial use. Record source, licence, author and URL for every asset in `<assets_dir>/LICENSES.md` (the fetch script writes it). Prefer CC0; CC-BY is fine with credit; anything NC, ND, "editorial" or "personal use" is out.

## How the owner's fetch works (`D:\coding\claude\blender\scripts\fetch_assets.py`)

| Step | Evidence |
|---|---|
| Output root from `sys.argv[1]` (called with `<repo>/blender/assets`) | `fetch_assets.py:9` |
| Fixed `User-Agent` header on every request, 180 s timeout | `:10`, `:16-18` |
| Asset lists as dicts `{id: res}`; HDRI as `(id, res)` | `:12-14` |
| Skip-if-exists cache per file | `:20-25`, models `:31-32` (any `.bin` present) |
| `GET https://api.polyhaven.com/files/<id>` returns a file map by type and resolution | `:27-28` |
| Models: `files["gltf"][res]["gltf"]` gives `url` plus `include` (bin, textures) saved at their relative paths under `models/<id>/` | `:30-36` |
| Textures: keys `Diffuse`, `nor_gl`, `Rough` at `[res]["jpg"]["url"]`, saved as `textures/<id>_{diff,nor,rough}.jpg` | `:38-46` |
| A renamed or missing texture is printed and skipped | `:39-44` |
| HDRI: `files["hdri"][res]["hdr"]["url"]` saved as `hdri/<id>.hdr`, plus a `_1k.hdr` for runtime | `:48-51` |
| Licence handling: docstring only (Poly Haven is CC0, no attribution); no credits file | `:1-5` |

Consumers: `build_world.py:199` loads `textures/<tex>_<suffix>.jpg`; `:838` globs `models/<id>/<id>_<res>.gltf`; `:29` the HDRI path.

## Reusable script: `scripts/fetch_assets.py`

Stdlib only, runs with plain Python (not inside Blender). Same layout as above, plus:

- Args: `--hdri id[:res]`, `--texture id[:res]`, `--model id[:res]`, `--ambientcg id[:attr]` (each repeatable).
- Atomic writes via `.part` then rename, so an interrupted download is never mistaken for cache.
- `LICENSES.md` table, one row per asset id, rewritten on each run; Poly Haven authors from `/info/<id>`.
- ambientCG zips unpacked to the same `_diff/_nor/_rough` names, so `textured()` works unchanged. Takes `NormalGL`, never `NormalDX` (Blender is OpenGL, Y+).
- Exit code 1 if any asset failed.

```
python scripts/fetch_assets.py blender/assets --hdri kloofendal_48d_partly_cloudy_puresky:2k \
  --texture white_plaster_rough_02:2k --texture marble_01 --model horse_statue_01:2k
```

Not run by the skill author: response shapes were taken from the owner's working script (Poly Haven) and from ambientCG docs (verify `foundAssets[0].downloadFolders.default.downloadFiletypeCategories.zip.downloads[].attribute/downloadLink` on first use).

## Sources

| Source | What | Licence | Commercial | Credit | Programmatic access |
|---|---|---|---|---|---|
| Poly Haven | HDRIs, PBR textures, glTF models | CC0 | Yes | Not required for assets. Apps built on the live API must show "Powered by Poly Haven" | `api.polyhaven.com`: `/assets?t=hdris\|textures\|models`, `/info/<id>`, `/files/<id>`. Send a unique User-Agent |
| ambientCG | PBR materials, HDRIs, some models | CC0 | Yes | Not required | `ambientcg.com/api/v2/full_json?id=<id>&include=downloadData`, v3 `/assets`. Single-maintainer, may be less stable |
| Kenney | Low-poly game kits (GLB/FBX/OBJ) | CC0 | Yes | Not required | No API: download zips from kenney.nl/assets |
| Quaternius | Low-poly rigged/animated packs | CC0 | Yes | Not required | No API: zips from quaternius.com (also on itch.io) |
| Smithsonian 3D | Scanned museum objects (glTF/GLB/OBJ) | CC0 subset only | Yes for CC0 items | Not required | Filter to CC0 at 3d.si.edu/cc0. Items marked "Usage conditions apply" are out |
| NASA 3D Resources | Spacecraft, planets, terrain | Generally not copyrighted (US gov) | Yes, with limits | Credit "NASA" | GitHub nasa/NASA-3D-Resources. Do not use NASA logos/insignia or imply endorsement |
| Sketchfab | Downloadable models under CC licences | Per model: CC0, CC-BY, CC-BY-SA OK; CC-BY-NC/ND not | Per licence | Required unless CC0: author name + model link + licence | Download API needs a user OAuth token (`Authorization: Bearer`), `GET /v3/models/<uid>/download`. Filter search by licence |
| BlenderKit | Models, materials, HDRIs in a Blender add-on | Per asset: CC0 or BlenderKit Royalty Free | Yes (RF allows commercial use in projects; not redistribution of the raw asset) | Not required for RF/CC0, record it anyway | Add-on with account login. Avoid in headless pipelines; download manually and record the licence |

Practical notes:

- CC0 waives copyright only. Trademarks, logos, recognisable people and branded products in a scan may still need permission (Smithsonian says so explicitly).
- CC-BY-SA makes derived assets share-alike. Fine for a render, awkward for a GLB you ship inside a closed product: prefer CC0/CC-BY for web exports.
- A GLB that embeds a CC-BY model is redistribution: put credits in the site (footer or `/credits`), not only in the repo.
- Never commit API tokens (Sketchfab, BlenderKit). Read them from an env var.

## Credits file format

```
| Asset | Type | Source | Licence | Author | URL |
|---|---|---|---|---|---|
| marble_01 | texture | Poly Haven | CC0-1.0 | Rob Tuytel | https://polyhaven.com/a/marble_01 |
```

Add manual rows for anything fetched by hand (Kenney, Sketchfab) in the same table.

## Cited

- Poly Haven licence: https://polyhaven.com/license ; API repo and terms: https://github.com/Poly-Haven/Public-API ; docs: https://api.polyhaven.com/api-docs/swagger.json
- ambientCG licence: https://docs.ambientcg.com/license/ ; API: https://docs.ambientcg.com/api/
- Kenney: https://kenney.nl/support (CC0 statement), https://kenney.nl/assets
- Quaternius: https://quaternius.com (CC0 on every pack page)
- Smithsonian CC0 3D: https://3d.si.edu/cc0 ; FAQ: https://dashboard.si.edu/openaccess/faq
- NASA 3D: https://github.com/nasa/NASA-3D-Resources ; media guidelines: https://www.nasa.gov/nasa-brand-center/images-and-media/
- Sketchfab Download API guidelines: https://sketchfab.com/developers/download-api/guidelines ; API agreement: https://sketchfab.com/developers/terms ; crediting: https://help.sketchfab.com/en/articles/16152215-crediting-users-for-3d-model-downloads
- BlenderKit licences: https://www.blenderkit.com/docs/licenses/

Kenney, Quaternius, NASA and BlenderKit rows are from those pages' published terms and were not re-fetched in this session; reconfirm before client delivery.
