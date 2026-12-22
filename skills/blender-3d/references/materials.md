# Materials

Blender 4.x Principled BSDF socket names (reference code uses them: `Transmission Weight` `build_world.py:995`, `Coat Weight` `build_interior.py:343`). Pre-4.0 names (`Transmission`, `Clearcoat`, `Emission`) fail with KeyError. Verify: `print([i.name for i in bsdf.inputs])`.

| 4.x socket | Use |
|---|---|
| `Base Color`, `Metallic`, `Roughness`, `IOR` | core |
| `Specular IOR Level` | reflectance strength (replaces Specular) |
| `Coat Weight`, `Coat Roughness` | lacquer/varnish, polished stone (reference: floor 0.6, marble 0.8, coat roughness 0.05 to 0.08) |
| `Transmission Weight` | glass, water (reference water: 0.88, rough 0.03, IOR 1.33) |
| `Emission Color`, `Emission Strength` | glow (reference lamp: 8.0) |
| `Sheen Weight` | cloth, velvet |
| `Subsurface Weight` | wax, skin |
| `Alpha` | cutouts |

```python
def flat(name, color, rough=0.5, metallic=0.0):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    b = mat.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = color     # RGBA, linear
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metallic
    return mat
```

In 5.0 new materials may not enable nodes by default; keep `use_nodes = True` (deprecated but harmless there, check your version).

## Image textures

```python
def img_node(nt, path, non_color):
    n = nt.nodes.new("ShaderNodeTexImage")
    n.image = bpy.data.images.load(str(path), check_existing=True)
    if non_color:
        n.image.colorspace_settings.name = "Non-Color"   # normal, roughness, ARM, masks
    return n
```

- Colour maps (diffuse/albedo/label art): sRGB. Everything else: Non-Color.
- Normal map: image (Non-Color) into `ShaderNodeNormalMap` into BSDF Normal. Use `nor_gl` maps from Poly Haven (OpenGL, Blender and glTF both want this).
- Poly Haven `arm` = AO, Roughness, Metallic in RGB: separate with `ShaderNodeSeparateColor` for R/G/B if used.
- Tint a texture: `ShaderNodeMix` data_type RGBA, blend MULTIPLY (reference `textured()`), keeps scan detail but shifts colour.
- Drop albedo, keep relief: set `Base Color` flat and keep normal + roughness maps. The reference does this to keep plaster clean white (`flat_color=` arg). Scans often look dirty.
- Large surfaces: avoid visible tiling: vary UV scale per object, use a bigger texture size parameter, or mix two scales via noise-driven mask.

## Realism checklist

1. **Bevel every hard edge.** Real edges catch light. Radius 0.5 to 2 mm on products, 2 to 12 cm on architecture. Reference `soften()`: angle-limited bevel, `harden_normals`, then Weighted Normal with `keep_sharp`.
2. **Roughness is never uniform.** Multiply a noise or smudge texture into Roughness (range 0.25 to 0.45 on glossy plastic). Fingerprint/scratch maps in a low-strength Mix.
3. **Real-world scale.** Textures scale with object scale; check noise scale and bump distances in metres.
4. **Avoid pure white and pure black albedo.** Use 0.85 to 0.92 for white paper/plaster (reference 0.92, 0.9, 0.87) and 0.02 to 0.05 for black.
5. **Metals**: `Metallic = 1`, roughness 0.2 to 0.45 brushed, base colour is the reflectance tint (gold `(1.0, 0.72, 0.28)`, reference). Metals need something to reflect: HDRI or softboxes.
6. **Dielectric glossy (plastic, lacquer)**: Metallic 0, IOR 1.45 to 1.5, Roughness 0.1 to 0.3, or add Coat.
7. **Bump from geometry**: small stitching, seams, creases modelled or normal-mapped read better than flat.
8. **Backface and normals**: if surfaces look black or inverted, recalc normals (`bmesh.ops.recalc_face_normals`) and flip inside-facing shells (reference flips the dome soffit faces).
9. **Material slots by role**: separate slot for label vs body vs cap so each can be swapped or edited (also exports as distinct glTF materials).

## Glass and liquid

Glass: `Transmission Weight 1`, Roughness 0 to 0.05, IOR 1.45; model thickness (solidify 2 to 3 mm) for refraction. Water: IOR 1.33. In Cycles enable enough transmission bounces (`scene.cycles.transmission_bounces` 12 default). For web export, transmission maps to `KHR_materials_transmission`; heavy in three.js, often fake with alpha instead.

## Procedural bits

Noise to roughness: `ShaderNodeTexNoise` (Scale 40 to 200, Detail 8) into `ShaderNodeMapRange` (To Min 0.25, To Max 0.5) into Roughness. Edge wear: `ShaderNodeBevel` plus geometry Pointiness, Cycles only. Procedurals do not export to glTF; bake them if the GLB needs them (`render-export.md`).

## Cleanup

Remove unused materials before export: `for m in list(bpy.data.materials): if m.users == 0: bpy.data.materials.remove(m)`. Name materials by role (`plaster_white`, `indigo_tile`, as the reference scripts do).
