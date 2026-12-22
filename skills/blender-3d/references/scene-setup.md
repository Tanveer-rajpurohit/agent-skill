# Scene setup

Code lives in `../scripts/scene_skeleton.py`. Copy it, edit `build_scene()`. Derived from the reference `build_world.py`.

## Skeleton shape

```
args -> constants (metres) -> helpers -> materials (once) -> builders(col, mats) -> lights/camera -> save .blend -> export / render
```

- **Args.** `ARGS = sys.argv[sys.argv.index("--")+1:]`. First arg is a root dir, flags after (`--render`, `--preview`, `--glb`, `--views=a,b`). the reference script filters views with `name.startswith(w)` (`build_world.py:1015-1019`), cheap partial renders.
- **Reset.** `bpy.ops.wm.read_factory_settings(use_empty=True)` as the first call. With `--factory-startup` on the CLI you get clean prefs as well.
- **Constants first.** Layout numbers at top with a comment naming the web file that mirrors them (`src/world/layout.ts`). Change a number in one place.
- **Seed.** `random.seed(N)` once. Never use time or unseeded `random`.
- **Main guard.** `if "--no-main" not in sys.argv: main()` lets another script `exec` this file for its helpers (`build_interior.py:21-22`):

```python
src = (Path(__file__).parent / "build_world.py").read_text(encoding="utf-8")
exec(src[: src.rindex("\nmain()")])  # our own build script, reused for helpers
```

This is pragmatic for a one-person repo. For a bigger one, put helpers in `bl_helpers.py` and `sys.path.insert(0, str(Path(__file__).parent))`.

## Helper set worth keeping

| Helper | Purpose | Note |
|---|---|---|
| `collection(name)` / `link(obj, col)` | role grouping | `link` must unlink first; primitives go to the active collection |
| `select_only(obj)` + `apply_modifiers(obj)` | ops need an active, selected object | `bpy.ops` modifier_apply needs it |
| `soften(obj, width, segs, angle)` | bevel (angle limited) + weighted normal | do on real-scale objects; width in metres |
| `mesh_object(name, bm, col, mat)` | bmesh to object, frees bm | avoids ops and context |
| `lathe(name, profile, ...)` | revolve (r,z) profile | cans, bottles, columns, domes |
| `boolean_diff(target, cutters)` | EXACT difference with collection operand, then delete cutters | cutters left in scene bloat the export |
| `cyl_uv` / `cube_uv` | UVs by arc length or box | box projection streaks normals on curved walls |
| `place` / `instance` | normalise an imported asset to a target height/length, then copy | copies share mesh data |
| `empty(name, loc, col, **props)` | anchors with custom props | needs `export_extras=True` |
| `need(path)` | raise `SystemExit` on a missing asset | fail loudly |

## Prefer data API over ops

Ops (`bpy.ops.mesh.primitive_*`) depend on context and the active collection, and are slow in loops. Use them for primitives (reference does), then immediately `link()` and rename. For repeated geometry use `bmesh` + `mesh_object` (`annulus`, `prism_xz` in the reference code).

## Mesh generation patterns from the reference scripts

- **Extrude an outline** drawn in XZ along Y: `prism_xz` (`build_world.py:242`). Used for arch cutters and walls.
- **Annulus slab**: generate loops of 4 verts around Z (`annulus`), faces between neighbouring loops. Any ring floor, curb, band.
- **Wall with openings**: wall solid, cutter prisms in a temp collection, Boolean DIFFERENCE EXACT with `material_mode="TRANSFER"` so reveals take their own material.
- **Large Boolean cuts then bevel**: do the cut, then `soften`. For high segment counts skip the bevel and use `shade_smooth_by_angle` instead (`build_outside.py:59-61`), because bevel plus smooth streaked a 384-segment ring.

## Assets

- Fetch with a separate script (`fetch_assets.py`): Poly Haven JSON API `https://api.polyhaven.com/files/<id>`, set a `User-Agent`, skip existing files, `try/except` per asset so one rename does not stop the rest.
- Keep `blender/assets/{hdri,models,textures}` git-ignored if large. Reference set: one 5.4 MB HDRI, textures 0.1 to 3 MB each, models up to 13 MB (cliff).
- Import glTF: `bpy.ops.import_scene.gltf(filepath=...)`; diff `set(bpy.data.objects)` before and after to find the new ones (`import_asset`, `build_world.py:836`).
- Load images with `bpy.data.images.load(str(path), check_existing=True)`.

## Anchors and the web contract

Empties named `ANCHOR_k` with custom props survive GLB export as node `extras`. Document the contract in the script docstring: name, facing direction (reference: local -Y faces the visitor), size props. Axis note: Blender `(x,y,z)` becomes three.js `(x, z, -y)`.

## Preview vs final

Same script, flag switches `samples`, resolution, and optionally hides heavy props. Save the `.blend` every run so a human can open it.
