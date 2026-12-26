---
name: blender-3d
description: "Use when working with Blender or bpy: building a 3D scene or model from Python in headless mode (blender -b -P), product and packaging mockups (box, can, pouch with a PNG label), photoreal renders, archviz interiors and exteriors, lighting/HDRI/camera setup, Poly Haven assets, glTF/GLB export for three.js and React Three Fiber, or rendered object animations for landing page heroes and cards. Also for replacing flat SVG mockups with rendered ones."
---

# blender-3d

Build Blender scenes as small, re-runnable Python scripts driven from the CLI, never by clicking. Written from a real production pipeline plus Blender manual/API guidance. File and line citations (`build_world.py`, `build_interior.py`, `build_outside.py`, `fetch_assets.py`, `bake_skies.py`) point to that pipeline's **reference scripts**. They are not bundled; if the user's profile file gives their path, open them, otherwise the described value is enough. Palettes, lighting and camera values are starting points to judge by eye.

## Version assumption

Reference scripts target Blender 4.x (Principled BSDF 4.0+ socket names, `AgX`, Draco and WEBP glTF export). **API details move between releases. Check against the installed version before relying on any name**: run `blender --version`, then probe enums at runtime (see `references/pitfalls.md`). Known drift: the EEVEE engine id is `BLENDER_EEVEE_NEXT` in 4.2 to 4.5 and `BLENDER_EEVEE` in 5.0+; AgX look names changed in 5.0. Prefer Cycles for anything that must be deterministic across versions.

## Workflow

1. **Brief.** Output kind (still render, GLB for web, both), camera framing and aspect, real-world size in metres, palette/brand colours, licence limits on assets. Ask only what changes the work.
2. **Script plan.** List the pieces: materials, geometry builders, lights, camera, output. One builder function per object. Decide anchors the web will need (empties named `ANCHOR_k`).
3. **Build in small script files.** Start from `scripts/scene_skeleton.py`. Split into `fetch_assets.py` (downloads), `build_<thing>.py` (geometry plus export), optional `render_<thing>.py`. Reuse helpers by copying the skeleton, or `exec` a shared file (reference does this in `build_interior.py:21-22`, `build_outside.py:17-18`, with a `--no-main` guard).
4. **Preview.** Run at low res and few samples (`--preview`: 640 px, 32 samples, denoise on). Look at the PNG. Do not judge from the first noisy frame.
5. **Refine.** Change one thing per iteration (lights, then materials, then camera). Keep the preview args identical so frames compare.
6. **Final.** Full res, 256+ samples (or adaptive), then optimise and export GLB if the web needs it. Report triangle count, file sizes, and what was not verified.

Run form (from the reference scripts, all use `--factory-startup` so user prefs and add-ons never change results):

```
blender -b --factory-startup -P blender/scripts/build_x.py -- <repo_root> [--render] [--views=a,b]
```

Args after `--` are parsed from `sys.argv` (`build_world.py:23-25`). Blender's own flag parser ignores them.

## Conventions taken from the reference scripts

| Convention | Evidence |
|---|---|
| Docstring header with run command, scene concept, axis note, anchor list | `build_world.py:1-12`, `build_interior.py:1-16` |
| `ROOT` passed as arg, all paths derived via `Path`; no absolute paths | `build_world.py:24-29` |
| Layout constants in metres at the top, mirrored in a TS `layout.ts`, comment says so | `build_world.py:31-51` |
| `random.seed(11)` for scatter so reruns are identical | `build_world.py:53` |
| `reset_scene()` = `read_factory_settings(use_empty=True)` first, so reruns never stack | `build_world.py:58` |
| Collections `architecture`, `props`, `interior`; helper `link()` unlinks from old collections first | `build_world.py:62-72`, `1032` |
| Helpers: `soften` (angle-limited bevel + weighted normal, then apply), `cyl_uv`, `cube_uv`, `lathe`, `annulus`, `boolean_diff` (collection cutters, EXACT, then delete cutters), `place`/`instance` | `build_world.py:93-165`, `352-362`, `846-879` |
| Materials built once in `main()`, passed to builders as arguments; PBR from Poly Haven jpgs, `flat_color` option keeps relief but fixes albedo | `build_world.py:189-224`, `1035-1048` |
| Non-colour maps set `Non-Color`; oversize roughness downscaled to 1k | `build_world.py:197-206` |
| Anchors are empties with custom props (`w`, `h`, `angle`, `t`), exported with `export_extras=True`, consumed by three.js | `build_outside.py:80-87`, `build_interior.py:49-56` |
| Instances share mesh data (`obj.copy()` not `.copy()` of data), so GLB stores the mesh once; delete source objects after | `build_world.py:868-879`, `944-947` |
| Print unique-mesh triangle count before export | `build_world.py:1058-1062` |
| Export GLB with Draco + WEBP, no lights/cameras; also save the `.blend` | `build_world.py:1065-1073` |
| Optional `--render`: Cycles 96 samples + denoise, AgX, HDRI world plus one sun, named camera views as `(loc, target, lens)` and `to_track_quat("-Z","Y")` | `build_world.py:968-1025` |
| Fill area lights as stand-ins for glow that the web renders live | `build_interior.py:386-394` |
| Assets: CC0 only (Poly Haven), fetched via its JSON API with a User-Agent, skip-if-exists, skip on error; generalised in `scripts/fetch_assets.py` (args, ambientCG, `LICENSES.md`) | `fetch_assets.py:16-51` |
| Heavy HDRIs baked down (2k to 1024x512 RGBE) for runtime use | `scripts/bake_skies.py` |
| Axis: Blender Z-up to glTF Y-up, `(x,y,z)` becomes `(x,z,-y)`; state this in the docstring | `build_world.py:11-12` |

## Hard rules

1. **Idempotent and re-runnable.** Start from a clean scene, derive everything from constants, seed all randomness. Running twice gives the same file.
2. **Metres, real scale.** Scene unit scale 1.0. Model objects at real size (a can is 0.122 m tall); bevels and lens depend on it.
3. **Names carry meaning.** `snake_case` for geometry, `UPPER_CASE` for anchors the web reads, `mat_` prefix optional but consistent. Never leave `Cube.001`.
4. **Collections.** Group by role. Keep cutters and helper objects out of export, delete them after use.
5. **No absolute paths** in scripts or saved .blend (use `//`-relative or `Path` from a root arg). No secrets.
6. **Apply transforms** (`transform_apply`) and modifiers before export. Check normals and UVs on anything with an image texture.
7. **Fail loudly.** Check that asset files exist; raise `SystemExit` with the missing path. Do not silently fall back.
8. **Never launch a long render without a preview pass first.** Cap samples and resolution until the frame looks right.
9. **Licences.** Only assets whose licence allows commercial use (CC0 first, CC-BY with credit; never NC, ND or editorial). Every asset gets a row (source, licence, author, URL) in `<assets>/LICENSES.md`; `scripts/fetch_assets.py` writes it, add hand-downloaded ones yourself. Tokens (Sketchfab, BlenderKit) come from env vars, never code.
10. **Start archviz from a recipe.** Interiors and exteriors begin from the reference proven setup in `references/recipes-interior-exterior.md`, then change one thing at a time.
11. **Verify what you ran.** If Blender was not run, say so. Do not claim a render looks right unseen.

## Route to references

| Need | Read |
|---|---|
| An object that changes on hover, load or scroll on a web page (frame sequence) | `../motion/references/object-animation.md` (code in `../motion/scripts/`) |
| Script skeleton, helper functions, args, asset loading, scene reset | `references/scene-setup.md` (code in `scripts/scene_skeleton.py`) |
| Studio and 3-point light, HDRI, softbox, camera, DoF, composition | `references/lighting-camera.md` |
| Principled BSDF 4.x, textures, bevels, roughness variation, imperfections | `references/materials.md` |
| Box, can, pouch with a label from a PNG, photoreal look, replace flat SVG mockups | `references/packaging-mockups.md` |
| Cycles vs EEVEE, denoise, colour management, glTF export, Draco/meshopt, texture sizes, baking | `references/render-export.md` |
| Version drift, operator context errors, headless gotchas, reference lessons | `references/pitfalls.md` |
| Archviz interior or exterior: structure, lighting, materials, camera, render (worked recipes with file:line) | `references/recipes-interior-exterior.md` |
| Free real assets: Poly Haven, ambientCG, Kenney, Quaternius, Smithsonian, NASA, Sketchfab, BlenderKit; licences, APIs, credits file | `references/free-assets.md` (code in `scripts/fetch_assets.py`) |
| Blender manual/API links | `references/sources.md` |

## Done checklist

- Script runs headless from a clean start with one command; second run gives the same result.
- Preview PNG viewed; final render or GLB produced; sizes reported.
- GLB: triangle count, texture sizes, compression noted; anchors verified by name.
- Anything not run or not seen is stated plainly.
