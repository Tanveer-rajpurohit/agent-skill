# Lighting and camera

Reference rig (`build_world.py:968-1025`): Cycles, AgX, HDRI world strength 1.15, one sun (energy 4.5, angle 1.2 deg, warm `(1.0,0.92,0.8)`), camera by `(loc, target, lens)`. Interiors: area lights as fills (`build_interior.py:386-394`, energy 900 to 1800 W, size 3 to 10 m).

## Units to remember

- Sun: `energy` is W/m2 irradiance. Clear day about 3 to 5 with AgX, tune by eye.
- Point/Spot/Area: `energy` in watts. Area size is the softness knob. Rough start for product on a tabletop at 1.2 m: key 150 W, size 0.9 m.
- World `Background Strength` scales HDRI; 1.0 is as captured.

## Studio three-point (product shots)

```python
def area(name, loc, energy, size, target, col, color=(1, 1, 1)):
    ld = bpy.data.lights.new(name, "AREA")
    ld.energy, ld.size, ld.color = energy, size, color
    lo = bpy.data.objects.new(name, ld)
    lo.location = loc
    col.objects.link(lo)
    lo.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    return lo
```

| Light | Position (subject at origin, camera on -Y) | Power ratio | Role |
|---|---|---|---|
| Key | 45 deg to the side, 40 deg up, large softbox | 1.0 | shape and highlight |
| Fill | opposite side, low, bigger or dimmer | 0.2 to 0.35 | open shadows |
| Rim | behind, high, narrow | 0.8 | edge separation, silhouette on dark bg |

Large soft source = soft gradient on glossy surfaces. Small source = hard sparkle. For cans and bottles use tall thin strip lights (`ld.shape="RECTANGLE"`, `size=0.15`, `size_y=1.2`) to get a clean vertical specular streak.

Light visible in reflections is part of the look: place softboxes where you want highlights. Hide from camera if unwanted: `lo.visible_camera = False` (Cycles ray visibility).

## HDRI

```python
nt = world.node_tree
env = nt.nodes.new("ShaderNodeTexEnvironment")
env.image = bpy.data.images.load(str(hdri))
nt.links.new(env.outputs["Color"], nt.nodes["Background"].inputs["Color"])
```

- Rotate with Mapping node (`ShaderNodeMapping`, Z rotation) fed by `ShaderNodeTexCoord` Generated.
- Studio HDRIs (Poly Haven category "studio") give reflections for glossy packs with no light work. Pair with one key area light for direction.
- Sun in sky HDRI is clipped on 1k and small; add a real `SUN` lamp aligned to it for crisp shadows (reference does).
- Background for isolated product: `scene.render.film_transparent = True` (PNG RGBA), but the HDRI still lights and reflects.
- Shadow catcher on a floor plane: `floor.is_shadow_catcher = True` (Cycles) and transparent film, to composite shadows on web backgrounds.
- Backdrop sweep: plane with bevelled curve (or a floor plus wall with a bevel of 0.3 m) in plain material.

## Archviz interiors

- Sun plus HDRI through openings; add large area fills inside standing in for bounce (reference does, 900 to 1800 W). Hide fills from camera if they sit in view.
- Exposure: `scene.view_settings.exposure`. Prefer light changes first.
- Many small emissive lamps: mesh emission (strength 8 in `build_interior.py:349-350`) plus a real area light for the actual illumination, since emission alone is noisy.
- Keep enough light-path bounces: `scene.cycles.max_bounces = 8` default 12 is fine; lower for speed, check indirect corners.

## Camera

```python
cam_data = bpy.data.cameras.new("cam")
cam_data.lens = 85            # mm, sensor 36 mm default
cam = bpy.data.objects.new("cam", cam_data)
col.objects.link(cam)
bpy.context.scene.camera = cam
cam.location = loc
cam.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
```

| Subject | Lens | Notes |
|---|---|---|
| Packaging hero, can, bottle | 70 to 135 mm | compressed perspective, flatter, premium |
| Product tabletop wide | 50 to 70 mm | |
| Archviz exterior | 24 to 35 mm | reference uses 22 to 30 |
| Archviz interior | 14 to 20 mm | reference 16 to 18; verticals converge, use `cam_data.shift_y` to keep verticals straight |
| Aerial | 30 mm | |

- Keep verticals straight: level camera (rotation X = 90 deg looking horizontal) and use `shift_y` for framing.
- Depth of field: `cam_data.dof.use_dof = True`, `dof.focus_object = subject` (or `focus_distance`), `dof.aperture_fstop = 2.8 to 5.6`. Product hero: f/4 to f/8 so the label stays sharp. Keep the label plane parallel to the sensor.
- Resolution: `scene.render.resolution_x/y`, `resolution_percentage = 100`. Common: 1600x1600 square, 2400x1350 16:9.
- Multiple views in one run: loop a dict of `(loc, target, lens)`, set `scene.render.filepath`, `bpy.ops.render.render(write_still=True)` (reference `render_views`).
- Web fly-through: export cameras as empty pairs `CAM_nn` / `LOOK_nn` with a `t` prop and rebuild in three.js (reference `build_interior.py:301-319`).

## Composition quick rules

Rule of thirds for lifestyle; centred for hero packshots. Leave negative space where UI text will sit (check the design file). Slight 3/4 angle on boxes (15 to 30 deg yaw, 10 to 20 deg elevation) reads as 3D.
