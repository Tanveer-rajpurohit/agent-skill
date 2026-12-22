# Packaging mockups

Goal: a photoreal render of a box, can, or pouch with the client's label art, replacing a flat SVG mockup. All geometry from script, label from a PNG, deterministic and re-runnable. Not run by the skill author; test the preview first.

## Common setup

1. Artwork: PNG, sRGB, at least 2x the on-screen pixel size (a can label: 2048 px high). Keep the dieline aspect equal to the surface it wraps. Bleed in the file is cropped by UV, not by the texture.
2. Scene: `scene_skeleton.py` (studio lights, 85 to 120 mm camera, floor plane or shadow catcher).
3. One material per role: `mat_label` (image), `mat_body`, `mat_cap`. Label is its own slot so its UVs and material swap cleanly.
4. Colour management: use `Standard` view transform (or AgX with `Look = None`) when brand colours must stay faithful. AgX desaturates saturated brand colours; check with a swatch.

## Label material (shared)

```python
def label_material(name, png_path, rough=0.35, metallic=0.0, coat=0.0, bump=None):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    b = nt.nodes["Principled BSDF"]
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = bpy.data.images.load(str(png_path), check_existing=True)
    tex.image.colorspace_settings.name = "sRGB"
    tex.extension = "CLIP"                 # no wrap-around smear at the edges
    nt.links.new(tex.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metallic
    b.inputs["Coat Weight"].default_value = coat       # gloss varnish
    return mat
```

PNG with alpha (die-cut label on a clear body): link `tex.outputs["Alpha"]` to `b.inputs["Alpha"]`, Cycles honours Alpha directly. For EEVEE in 4.2+ check `mat.surface_render_method` ("DITHERED" or "BLENDED"); older versions used `blend_method`.

Foil or metallic ink: use a second mask PNG (white where foil) into `Metallic` via Non-Color image, roughness low there.

## Box (carton)

Use bmesh with per-face UVs so each face gets a known region of the dieline, or the simpler version: one label atlas where the front panel is the whole PNG.

```python
def carton(name, w, d, h, col, mat_body, mat_front, bevel=0.0015):
    """w (x), d (y), h (z) in metres. Front face (-Y) takes mat_front, UV 0..1 covers it fully."""
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, h / 2))
    o = link(bpy.context.active_object, col)
    o.name = name
    o.scale = (w, d, h)
    bpy.ops.object.transform_apply(scale=True)
    o.data.materials.append(mat_body)     # slot 0
    o.data.materials.append(mat_front)    # slot 1
    for p in o.data.polygons:
        if p.normal.y < -0.9:
            p.material_index = 1
    # Default cube UVs map every face to the full 0..1 square, so the front panel shows the PNG once.
    soften(o, bevel, 3, 40.0)             # apply after material_index so the bevel keeps slots
    return o
```

Check: default `primitive_cube_add` UVs are 0..1 per face, but orientation can flip (text mirrored or rotated). Verify in the preview and fix with a Mapping node rotation (`ShaderNodeMapping` Rotation Z = 90 deg steps) or `scale.x = -1` on the mapping, never by editing the art. For a full wrap (all six faces from one dieline), set UVs explicitly with `me.uv_layers.new()` and write `uv[li].uv` per loop, like the reference `cyl_uv` does.

Photoreal cues for cartons: bevel 1 to 2 mm, paper roughness 0.45 to 0.6 with a faint paper-grain normal, a hint of gloss varnish via `Coat Weight 0.2` and `Coat Roughness 0.1` for gloss stock, slight thickness gap at flaps.

## Can (aluminium, 330 ml)

Standard 330 ml: diameter 0.066 m, body height about 0.115 m, total 0.122 m. Use `lathe()` for the profile including the neck taper and rim; give the label band its own faces so it gets its own slot.

```python
def can(col, mat_body, mat_label, mat_metal, steps=128):
    r, h = 0.033, 0.115
    z0, z1 = 0.012, 0.100                       # label band
    profile = [(0.0, 0.0), (0.026, 0.0), (0.028, 0.004), (r, 0.012), (r, z0), (r, z1),
               (r, 0.103), (0.029, 0.112), (0.027, 0.117), (0.0265, 0.120), (0.025, 0.119)]
    can_obj = lathe("can", profile, col, mat_body, steps)
    can_obj.data.materials.append(mat_label)    # slot 1
    can_obj.data.materials.append(mat_metal)    # slot 2 (rim, bottom)
    for p in can_obj.data.polygons:
        zc = p.center.z
        radial = abs(p.normal.z) < 0.2
        if radial and z0 <= zc <= z1:
            p.material_index = 1
        elif zc > 0.108 or zc < 0.006:
            p.material_index = 2
    return can_obj
```

Label UVs: `bmesh.ops.spin` gives no UVs. Assign cylindrical UVs on the label faces: `u = angle / (2*pi)`, `v = (z - z0) / (z1 - z0)` per loop (see `cyl_uv` in `build_world.py:115-137`; swap its arc-length U for angle fraction). Fix the seam: put it at the back (angle = pi) so it is out of view, and compute `u` with `atan2` shifted by `-pi/2`. Check that the PNG width : height equals `2*pi*r : (z1-z0)` = 0.207 : 0.088, or the art will stretch.

Look: body `Metallic 1`, roughness 0.25, base `(0.85, 0.86, 0.88)`; printed label over it with `Metallic 0.0 to 0.4`, roughness 0.3, coat 0.3. Add a tab/rim ring torus on top for the pull tab. Condensation: scatter small spheres with `Transmission` plus a bump, only on hero shots.

## Pouch (stand-up)

Pillow shape from a subdivided plane inflated by a displacement mask.

```python
def pouch(col, mat_label, w=0.14, h=0.22, depth=0.045, res=64):
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=res, y_subdivisions=res, size=1)
    o = link(bpy.context.active_object, col)
    o.name = "pouch"
    o.rotation_euler = (math.radians(90), 0, 0)   # stand upright, faces -Y
    o.scale = (w, h, 1)
    o.location = (0, 0, h / 2)
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    me = o.data
    for v in me.vertices:
        # Plane coords after the rotation: x in +-w/2, z in +-h/2. Normalise to -1..1.
        nx, nz = v.co.x / (w / 2), (v.co.z - 0) / (h / 2)
        bulge = max(0.0, 1 - nx * nx) ** 0.6 * max(0.0, 1 - nz * nz) ** 0.5
        v.co.y = -depth * bulge
    # Seals: flat crimped top and bottom strips are where bulge falls to 0 already.
    me.materials.append(mat_label)
    for p in me.polygons:
        p.use_smooth = True
    s = o.modifiers.new("solid", "SOLIDIFY")
    s.thickness = 0.0006
    return o
```

The grid's own UVs are 0..1 across the face, so the PNG maps flat to the front, which matches a printed pouch (the film inflates, the print stretches slightly). Add: wrinkles via a Noise-driven `Displace` modifier with strength 0.0015 near the seals, crimp lines with a ridged normal map, `Coat Weight 0.6` for gloss film or roughness 0.55 for matte, a zipper strip and tear notch as small extruded meshes. Subdivision adds fidelity: `res` 96 is cheap.

## Photoreal checklist (versus flat mockups)

1. Real-world dimensions and a 85 to 135 mm lens at f/5.6.
2. Studio HDRI for reflections plus a key softbox and one rim strip light.
3. Contact shadow: floor plane with a soft shadow, or shadow catcher on a transparent background.
4. Bevels on every edge, roughness variation, a hint of grain on paper.
5. Cycles, 256 samples, OpenImageDenoise, `Standard` or low-contrast AgX, 2k to 4k final.
6. Group shots: instance the same object with seeded jitter in rotation (0 to 12 deg) and position.

## Output for the web

- PNG with transparency (`film_transparent`, `image_settings.color_mode = "RGBA"`), then convert to WebP/AVIF (quality 80) at 1x and 2x.
- Or export the GLB (`render-export.md`) for a rotatable viewer, label texture 2048 px WebP.
- Keep the label PNG and the script in the repo so the mockup regenerates when art changes: one command, same camera.
