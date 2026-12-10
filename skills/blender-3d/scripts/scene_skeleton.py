"""Reusable headless Blender scene skeleton, distilled from the owner's build_world.py.

Run (not executed by the skill author; check names against your installed Blender):
  blender -b --factory-startup -P scene_skeleton.py -- <out_dir> [--preview] [--render] [--glb]

Blender is Z-up; the glTF exporter converts to Y-up: (x, y, z) -> (x, z, -y).
Units: metres. Edit build_scene() and the MATERIALS/LAYOUT constants only.
"""
import math
import random
import sys
from pathlib import Path

import bmesh
import bpy
from mathutils import Vector

ARGS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
if not ARGS:
    raise SystemExit("usage: blender -b --factory-startup -P scene_skeleton.py -- <out_dir> [flags]")
OUT = Path(ARGS[0]).resolve()
PREVIEW, DO_RENDER, DO_GLB = "--preview" in ARGS, "--render" in ARGS, "--glb" in ARGS

SEED = 11
CAM_LOC, CAM_TARGET, CAM_LENS = (0.9, -1.4, 0.55), (0, 0, 0.12), 85  # metres, mm
random.seed(SEED)


# ---------------------------------------------------------------- helpers

def reset_scene() -> None:
    """Empty factory scene so reruns never stack objects."""
    bpy.ops.wm.read_factory_settings(use_empty=True)


def collection(name: str):
    col = bpy.data.collections.new(name)
    bpy.context.scene.collection.children.link(col)
    return col


def link(obj, col):
    """Move obj into col only (primitives land in the active collection)."""
    for c in obj.users_collection:
        c.objects.unlink(obj)
    col.objects.link(obj)
    return obj


def select_only(obj) -> None:
    for o in bpy.context.selected_objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)


def apply_modifiers(obj) -> None:
    select_only(obj)
    for mod in list(obj.modifiers):
        bpy.ops.object.modifier_apply(modifier=mod.name)


def smooth(obj) -> None:
    for p in obj.data.polygons:
        p.use_smooth = True


def soften(obj, width: float, segments: int = 3, angle_deg: float = 30.0) -> None:
    """Angle-limited bevel + weighted normals: rounded edges, flats stay flat."""
    bev = obj.modifiers.new("bevel", "BEVEL")
    bev.width, bev.segments = width, segments
    bev.limit_method, bev.angle_limit = "ANGLE", math.radians(angle_deg)
    bev.harden_normals = True
    obj.modifiers.new("wn", "WEIGHTED_NORMAL").keep_sharp = True
    apply_modifiers(obj)
    smooth(obj)


def mesh_object(name: str, bm, col, mat=None):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    obj = bpy.data.objects.new(name, me)
    col.objects.link(obj)
    if mat:
        me.materials.append(mat)
    return obj


def lathe(name: str, profile, col, mat, steps: int = 96):
    """Revolve an (r, z) profile around Z: cans, bottles, domes."""
    bm = bmesh.new()
    verts = [bm.verts.new((max(r, 1e-4), 0, z)) for r, z in profile]
    edges = [bm.edges.new((verts[i], verts[i + 1])) for i in range(len(verts) - 1)]
    bmesh.ops.spin(bm, geom=verts + edges, cent=(0, 0, 0), axis=(0, 0, 1),
                   angle=2 * math.pi, steps=steps, use_merge=True)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    obj = mesh_object(name, bm, col, mat)
    smooth(obj)
    return obj


def empty(name: str, loc, col, rz: float = 0.0, **props):
    """Anchor for the web; custom props travel with export_extras=True."""
    e = bpy.data.objects.new(name, None)
    e.location, e.rotation_euler = loc, (0, 0, math.radians(rz))
    for k, v in props.items():
        e[k] = v
    col.objects.link(e)
    return e


def flat(name: str, color, rough=0.5, metallic=0.0):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    b = mat.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = color
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metallic
    return mat


def need(path: Path) -> Path:
    if not path.exists():
        raise SystemExit(f"missing asset: {path}")
    return path


def look_at(obj, target) -> None:
    obj.rotation_euler = (Vector(target) - Vector(obj.location)).to_track_quat("-Z", "Y").to_euler()


# ---------------------------------------------------------------- lighting, camera, render

def studio_lights(col, target=(0, 0, 0.1)) -> None:
    """Key (softbox), fill (dim, opposite), rim (behind). Energies are watts for area lights."""
    for name, loc, energy, size in (("key", (1.2, -1.2, 1.1), 150, 0.9),
                                    ("fill", (-1.4, -0.9, 0.6), 40, 1.2),
                                    ("rim", (0.1, 1.4, 0.9), 120, 0.5)):
        ld = bpy.data.lights.new(name, "AREA")
        ld.energy, ld.size = energy, size
        lo = bpy.data.objects.new(name, ld)
        lo.location = loc
        col.objects.link(lo)
        look_at(lo, target)


def world_color(rgb=(0.9, 0.9, 0.9), strength=0.4, hdri: Path | None = None) -> None:
    scene = bpy.context.scene
    scene.world = bpy.data.worlds.new("world")
    scene.world.use_nodes = True
    nt = scene.world.node_tree
    bg = nt.nodes["Background"]
    if hdri:
        env = nt.nodes.new("ShaderNodeTexEnvironment")
        env.image = bpy.data.images.load(str(need(hdri)))
        nt.links.new(env.outputs["Color"], bg.inputs["Color"])
    else:
        bg.inputs["Color"].default_value = (*rgb, 1)
    bg.inputs["Strength"].default_value = strength


def setup_render(res=(1600, 1600)) -> None:
    s = bpy.context.scene
    s.render.engine = "CYCLES"
    s.cycles.samples = 32 if PREVIEW else 256
    s.cycles.use_denoising = True
    s.render.resolution_x, s.render.resolution_y = (640, 640) if PREVIEW else res
    s.render.film_transparent = False
    s.view_settings.view_transform = "AgX"  # "Standard" for flat brand colour fidelity


def make_camera(col):
    cam_data = bpy.data.cameras.new("cam")
    cam_data.lens = CAM_LENS
    cam = bpy.data.objects.new("cam", cam_data)
    col.objects.link(cam)
    cam.location = CAM_LOC
    look_at(cam, CAM_TARGET)
    bpy.context.scene.camera = cam
    return cam


def triangle_count() -> int:
    tris = 0
    for me in {o.data for o in bpy.data.objects if o.type == "MESH"}:
        me.calc_loop_triangles()
        tris += len(me.loop_triangles)
    return tris


def export_glb(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    bpy.ops.export_scene.gltf(
        filepath=str(path), export_format="GLB", export_apply=True, export_yup=True,
        export_image_format="WEBP", export_image_quality=80, export_extras=True,
        export_draco_mesh_compression_enable=True, export_draco_mesh_compression_level=6,
        export_draco_position_quantization=14, export_draco_normal_quantization=10,
        export_draco_texcoord_quantization=12, export_lights=False, export_cameras=False,
    )
    print(f"exported {path} {path.stat().st_size / 1e6:.2f} MB")


# ---------------------------------------------------------------- scene

def build_scene() -> None:
    """Placeholder: a bevelled box on a floor. Replace with real builders."""
    geo, rig = collection("geometry"), collection("rig")
    mat = flat("mat_box", (0.8, 0.1, 0.1, 1), rough=0.4)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0.1))
    box = link(bpy.context.active_object, geo)
    box.name = "box"
    box.scale = (0.14, 0.06, 0.2)
    bpy.ops.object.transform_apply(scale=True)
    soften(box, 0.003, 3)
    box.data.materials.append(mat)
    bpy.ops.mesh.primitive_plane_add(size=6, location=(0, 0, 0))
    link(bpy.context.active_object, geo).name = "floor"
    bpy.context.active_object.data.materials.append(flat("mat_floor", (0.9, 0.9, 0.9, 1), 0.8))
    world_color()
    studio_lights(rig)
    make_camera(rig)
    empty("ANCHOR_0", (0, 0, 0.2), geo, w=0.14, h=0.2)


def main() -> None:
    reset_scene()
    build_scene()
    setup_render()
    print(f"unique mesh triangles: {triangle_count():,}")
    OUT.mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT / "scene.blend"))
    if DO_GLB:
        export_glb(OUT / "scene.glb")
    if DO_RENDER or PREVIEW:
        bpy.context.scene.render.filepath = str(OUT / ("preview.png" if PREVIEW else "final.png"))
        bpy.ops.render.render(write_still=True)


if "--no-main" not in sys.argv:
    main()
