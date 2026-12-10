# Sources

Verify against the installed Blender version. Pages were consulted for names and behaviour; where WebFetch was blocked (docs.blender.org returned 403 to the author), details come from the owner's working scripts and release notes.

## Blender

| Topic | URL |
|---|---|
| Python API (pick version) | https://docs.blender.org/api/current/ and https://docs.blender.org/api/5.0/ |
| API change log per release | https://docs.blender.org/api/5.0/change_log.html |
| Command line args (`-b`, `-P`, `--factory-startup`) | https://docs.blender.org/manual/en/latest/advanced/command_line/arguments.html |
| Release notes (EEVEE rename, Python API) | https://developer.blender.org/docs/release_notes/5.0/eevee/ |
| Cycles render settings | https://docs.blender.org/manual/en/latest/render/cycles/render_settings/index.html |
| Colour management (AgX, Filmic, Standard) | https://docs.blender.org/manual/en/latest/render/color_management.html |
| Principled BSDF | https://docs.blender.org/manual/en/latest/render/shader_nodes/shader/principled.html |
| glTF 2.0 exporter | https://docs.blender.org/manual/en/latest/addons/import_export/scene_gltf2.html |
| Light objects | https://docs.blender.org/manual/en/latest/render/lights/light_object.html |
| Blender Studio | https://studio.blender.org |

## Assets and licences

- Poly Haven: https://polyhaven.com (HDRIs, textures, models). All CC0: commercial use, no attribution needed. Licence page: https://polyhaven.com/license
- API (used by owner): `https://api.polyhaven.com/files/<asset_id>` returns file URLs by type and resolution (`hdri`, `Diffuse`, `nor_gl`, `Rough`, `gltf`). Send a `User-Agent`. Assets list: `https://api.polyhaven.com/assets?t=hdris`.
- Other sources (check each licence before use): ambientCG (CC0), Blender Studio assets (CC0/CC-BY, read per file), Sketchfab (per model licence), Quixel/Fab (own licence).
- Record the source and licence next to each asset used in a client deliverable.

## glTF and web

- glTF spec and extensions: https://github.com/KhronosGroup/glTF
- three.js GLTFLoader, DRACOLoader, MeshoptDecoder: https://threejs.org/docs/
- glTF-Transform (inspect, optimise): https://gltf-transform.dev

## Owner's own files (examples to copy from)

- `D:\coding\claude\blender\scripts\build_world.py` (helpers, materials, export)
- `D:\coding\claude\blender\scripts\build_interior.py`, `build_outside.py` (reuse via exec, anchors)
- `D:\coding\claude\blender\scripts\fetch_assets.py` (Poly Haven fetch)
- `D:\coding\claude\scripts\bake_skies.py` (HDRI downscale for runtime)
