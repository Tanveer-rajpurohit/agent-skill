# Render and export

## Engine choice

| Need | Engine | Why |
|---|---|---|
| Product and packaging hero, archviz stills | Cycles | correct glossy reflections, GI, glass; deterministic; reference uses it |
| Fast previews, turntables, many variants | EEVEE | seconds per frame; screen-space limits on reflections |
| Headless on a machine with no GPU | Cycles CPU | EEVEE needs an OpenGL context; background mode may fail on some servers |

Engine ids: `"CYCLES"`; EEVEE is `"BLENDER_EEVEE_NEXT"` in 4.2 to 4.5 and `"BLENDER_EEVEE"` in 5.0+. Probe: `bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items.keys()`.

## Cycles settings (product/archviz)

```python
s = bpy.context.scene
s.render.engine = "CYCLES"
c = s.cycles
c.device = "GPU" if gpu_available else "CPU"
c.samples = 256                     # final; 32 preview
c.use_adaptive_sampling = True
c.adaptive_threshold = 0.01
c.use_denoising = True
c.denoiser = "OPENIMAGEDENOISE"     # works on CPU, good default
c.max_bounces = 8
c.caustics_reflective = c.caustics_refractive = False   # kills fireflies
c.sample_clamp_indirect = 10.0      # tame fireflies from small bright lights
```

GPU in background: enable devices via `bpy.context.preferences.addons["cycles"].preferences` (`compute_device_type = "CUDA"|"OPTIX"|"HIP"|"METAL"`, `get_devices()`, set `device.use = True`). With `--factory-startup` prefs are reset, so set it in the script. The reference used defaults (CPU path): 96 samples at 1600x900 for previews.

Fireflies: clamp indirect, widen small lights (bigger `size`), raise roughness floor, more samples, not higher exposure.

Preview recipe: 640 px, 32 samples, denoise on, `s.render.resolution_percentage = 50` also works. Judge composition and light, not noise.

## Colour management

```python
s.view_settings.view_transform = "AgX"     # filmic-like, handles bright highlights
s.view_settings.look = "None"              # look names differ per version, probe first
s.view_settings.exposure = 0.0
s.display_settings.display_device = "sRGB"
```

| Transform | Use |
|---|---|
| AgX | default in 4.x; photoreal, softer highlights; desaturates extreme colours. The reference used `AgX` + a Punchy look (4.x name `"AgX - Punchy"`; renamed in 5.0, probe `bpy.types.ColorManagedViewSettings.bl_rna.properties["look"].enum_items.keys()`) |
| Filmic | older default (3.x), still available in 4.x |
| Standard | exact brand colours, flat product on white, UI-style output |

Set image output: `s.render.image_settings.file_format = "PNG"`, `color_mode = "RGBA"` with `film_transparent`, `color_depth = "16"` for gradients, `compression = 15`.

## Output files

`s.render.filepath = str(path)` (absolute from a `Path`, no `//`), then `bpy.ops.render.render(write_still=True)`. Create the dir first. Animation: `animation=True`, `frame_start/end`, `file_format="FFMPEG"` or PNG sequence.

## glTF export for the web (three.js, R3F)

Reference exact call (`build_world.py:1065-1071`), keep as a base:

```python
bpy.ops.export_scene.gltf(
    filepath=str(OUT_GLB), export_format="GLB", export_apply=True, export_yup=True,
    export_image_format="WEBP", export_image_quality=80, export_extras=True,
    export_draco_mesh_compression_enable=True, export_draco_mesh_compression_level=6,
    export_draco_position_quantization=14, export_draco_normal_quantization=10,
    export_draco_texcoord_quantization=12, export_lights=False, export_cameras=False,
)
```

- `export_apply=True` bakes modifiers at export. `export_extras=True` carries empty custom props (anchors).
- `export_image_format="WEBP"` writes EXT_texture_webp; three.js loads it through `GLTFLoader` natively in modern browsers. Use `"AUTO"` (PNG/JPEG) if a target lacks WebP.
- Draco needs `DRACOLoader` with a decoder path in three.js (`setDecoderPath`); in R3F `useGLTF(url, true)` uses the CDN decoder by default. Meshopt (`export_meshopt_compression_enable`, newer Blender versions; probe the operator properties) decodes faster and also compresses animations/morphs; needs `MeshoptDecoder`. Draco shrinks mesh data most, meshopt decodes cheaper.
- Probe supported args: `bpy.ops.export_scene.gltf.get_rna_type().properties.keys()`.
- Only Principled BSDF maps to glTF PBR: base colour, metallic, roughness, normal, emission, occlusion (via a packed texture), plus extensions for coat, transmission, sheen. Procedural nodes, mix chains, and custom shaders are dropped or baked wrong. Bake or simplify.
- Y-up: export converts. Check anchor positions in three.js `(x, z, -y)`.
- Lights and cameras off for web; recreate them in three.js.

### Optimisation targets

| Item | Target |
|---|---|
| Triangles (unique meshes) | print before export (`triangle_count`); hero product 50k to 150k, full scenes under 1M for desktop, far less for mobile |
| Textures | 1k default, 2k hero only; roughness maps at 1k (reference downscales: `build_world.py:202-206`); normal 1k to 2k |
| File size | product GLB < 2 MB, scene GLB under about 10 MB; reference reports size after export |
| Draw calls | few materials (merge by role), instance repeated objects (shared mesh data exports once) |
| Hidden geometry | delete cutters, backfaces never seen, bevel segments beyond need |
| Texture count | pack ARM, drop unused channels |

Measure after: `gltf-transform inspect model.glb` (`npx @gltf-transform/cli`), and optionally `gltf-transform optimize in.glb out.glb --compress draco --texture-compress webp`. Do not double-compress a file Blender already Draco-compressed.

## HDRI for runtime

The reference bakes a 2k source down to 1024x512 RGBE with OpenCV `INTER_AREA` (`scripts/bake_skies.py`): keeps unclipped HDR, quarter of the pixels, serves as both lighting and sky. Load in three.js with `RGBELoader`.

## Baking (when GLB must carry lighting or procedurals)

```python
s.render.engine = "CYCLES"
img = bpy.data.images.new("bake_diffuse", 2048, 2048)
node = mat.node_tree.nodes.new("ShaderNodeTexImage")
node.image = img
mat.node_tree.nodes.active = node       # bake target must be the active image node
select_only(obj)
bpy.ops.object.bake(type="DIFFUSE", pass_filter={"COLOR"}, margin=8)
img.filepath_raw = str(path); img.file_format = "PNG"; img.save()
```

Needs a non-overlapping UV layout (`bpy.ops.uv.smart_project(angle_limit=math.radians(66), island_margin=0.003)` in edit mode, selected). Bake types: `DIFFUSE`, `ROUGHNESS`, `NORMAL`, `AO`, `COMBINED`. Baked AO/lighting goes in the occlusion or emissive/base slot; re-link the baked image to the BSDF before export so glTF sees it.

## Performance of the build itself

- Boolean EXACT on dense meshes is slow; cut once, then apply. Fewer segments on cutters.
- `bpy.ops` in loops is slow; use bmesh and data API for thousands of parts.
- Instances share mesh data: reference scatter of boulders, chairs, trees.
- `scene.cycles.use_denoising` and adaptive sampling cut final times by half or more.
- Print timings with `time.perf_counter()` around slow stages.
