# Pitfalls

## Version drift (check installed Blender)

| Area | Drift | Handle |
|---|---|---|
| Principled BSDF sockets | 4.0 renamed (`Transmission` to `Transmission Weight`, `Clearcoat` to `Coat Weight`, `Emission` to `Emission Color`, `Specular` to `Specular IOR Level`) | list `bsdf.inputs` names |
| EEVEE engine id | `BLENDER_EEVEE_NEXT` (4.2 to 4.5), `BLENDER_EEVEE` (5.0+), older `BLENDER_EEVEE` legacy | probe enum items |
| EEVEE material settings | `blend_method`, `shadow_method` replaced by `surface_render_method` (4.2) | `hasattr` checks |
| Colour looks | AgX look names changed in 5.0 | probe enum |
| glTF exporter options | Draco, WEBP stable; meshopt and others added in later releases | `bpy.ops.export_scene.gltf.get_rna_type().properties.keys()` |
| `use_nodes` | deprecated in 5.x, still needed on older | keep `True`, wrap in `try` only if it errors |
| Shade smooth | `bpy.ops.object.shade_smooth_by_angle` exists from 4.1, replaces auto smooth | reference uses it (`build_outside.py:61`) |
| Mesh auto smooth | removed in 4.1 (`me.use_auto_smooth` gone) | use weighted normal / smooth by angle |

Generic probe:

```python
print(bpy.app.version_string)
print(bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items.keys())
```

Also look up the API for the installed version at docs.blender.org/api/<version>/. Context7 or the release notes at developer.blender.org/docs/release_notes/ for the changes.

## Headless gotchas

- `blender -b -P script.py -- args`: the `--` is required; args before it go to Blender. Order matters: put `--factory-startup` before `-P`.
- `bpy.ops` operators check context: mode (`mode_set` needs an active object), area (some need a 3D view and fail in background). Fix with `select_only`, `bpy.context.temp_override(...)`, or use the data API/bmesh instead.
- `bpy.ops.object.mode_set` on a hidden or unlinked object raises. Link first, then select.
- `bpy.context.active_object` after a `primitive_*_add` is the new object; capture it right away.
- After changing transforms and reading `matrix_world` or `bound_box`, call `bpy.context.view_layer.update()` (reference does in `place`).
- A script error does not set a non-zero exit code in every case: wrap `main()` in try/except that prints traceback and `sys.exit(1)`, or check expected output files exist.
- Scripts run once per process; global state does not persist, but `.blend` saved from a previous run does. Do not open the old `.blend` and build on top: reset instead.
- Rendering on a headless server needs a CPU fallback; EEVEE may need a virtual display.
- Windows: use `Path` and forward-slash-safe strings; the Blender binary is often not on PATH.

## Modelling and shading

- Box-projected UVs on curved walls stretch normal maps into streaks; unroll by arc length (reference `cyl_uv`).
- Bevel plus smooth shading over hundreds of segments streaks: use smooth by angle and skip the bevel (`build_outside.py:31-63`).
- Boolean cutters left in the scene export as geometry. Delete and remove their collection.
- Normals inverted on custom bmesh: `bmesh.ops.recalc_face_normals` after building; flip intentionally inside-out shells.
- Roughness maps at 2k are heavy and invisible: downscale (reference saved about 1 MB per GLB).
- Scanned textures carry colour casts and dirt: keep relief, replace albedo with a flat colour (reference plaster).
- `obj.copy()` shares mesh data; `obj.copy()` plus `data.copy()` does not. Share for instances, copy only if you edit one.
- Join with `bpy.ops.object.join()` uses the first object as target, so rename that one.
- Transform apply before bevel or UV, otherwise bevel widths scale with object scale.
- Large texture density mismatch between neighbouring objects shows seams: set UV scale per surface in metres.

## Lighting and rendering

- Black or noisy interiors: add area fills, raise bounces, or add portals. Emission alone does not light well in Cycles.
- Overexposed HDRI sun: AgX handles highlights; lower world strength before lowering sun.
- Flat product look: no reflections to catch. Add softboxes or a studio HDRI.
- Washed or dull brand colour: AgX; use `Standard` for faithful colour.
- Fireflies: clamp indirect, bigger lights, caustics off.
- A preview that takes minutes: too many samples or resolution. Cap them in the preview flag.

## Export

- Custom node groups, procedurals, and Mix Shader chains do not survive glTF. Bake.
- Alpha: set `mat.blend_method` or the right render method and glTF alpha mode will follow; check in three.js.
- Scale: Blender metres equals glTF metres. Keep real scale, then scale at the three.js node, as the reference scripts do with WORLD_SCALE.
- Anchors lost: `export_extras=True` required; names are kept as node names.
- Draco without a loader set up in the app: black or failed load. Confirm `DRACOLoader` path.
- Do not commit generated GLBs without checking size; commit scripts, not caches.

## Lessons that worked

1. Everything in one script run from a clean scene; re-run is the edit loop.
2. Constants mirrored with the web layout file, one comment each.
3. Anchors as empties with props; web builds portals, cards, cameras from them.
4. Render a few named views with `--views=` while iterating.
5. Replace heavy or unseen assets (court props were never in view and were removed for speed, `fetch_assets.py:12`).
6. Print triangle count and GLB size every export.
