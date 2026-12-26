"""Three worked examples of one object changing state, rendered as a transparent frame sequence.

blender -b --factory-startup -P object_states.py -- <absolute output folder> <tech|design|motion> <size> <samples> <frames> [frame,frame]

Study how each `steps` function takes t from 0 to 1, then build the subject's own object.
The output folder must be an absolute path. Tested on Blender 5.3 with an OptiX card.
Preview three frames first (size 400, 32 samples, frames 24, "0,12,23")."""
import bpy, sys, math, random
from mathutils import Vector, Matrix, Euler
out, kind, size, spp, N, *rest = sys.argv[sys.argv.index("--")+1:]
size, spp, N = int(size), int(spp), int(N); only = [int(x) for x in rest[0].split(",")] if rest else range(N)
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; S.render.engine = "CYCLES"
pr = bpy.context.preferences.addons["cycles"].preferences; pr.compute_device_type = "OPTIX"; pr.get_devices()
for d in pr.devices: d.use = d.type == "OPTIX"
S.cycles.device = "GPU"; S.cycles.samples = spp; S.cycles.use_denoising = True; S.cycles.max_bounces = 14; S.cycles.transmission_bounces = 12
S.render.film_transparent = True; S.cycles.film_transparent_glass = True
S.render.resolution_x = S.render.resolution_y = size; S.render.image_settings.color_mode = "RGBA"
S.view_settings.view_transform = "Standard"
random.seed(7)
def lin(h): return tuple(((int(h[i:i+2], 16)/255+.055)/1.055)**2.4 if int(h[i:i+2], 16) > 10 else int(h[i:i+2], 16)/3294 for i in (1, 3, 5))+(1,)
def mat(c, rough=.3, trans=0, metal=0, ior=1.45, coat=0):
    m = bpy.data.materials.new("m"); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"].inputs
    b["Base Color"].default_value = lin(c); b["Roughness"].default_value = rough; b["Transmission Weight"].default_value = trans; b["Metallic"].default_value = metal; b["IOR"].default_value = ior; b["Coat Weight"].default_value = coat
    return m
def marble(a, b_, scale=3):
    m = mat(a, .25, coat=.5); nt = m.node_tree; n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = scale; n.inputs["Detail"].default_value = 8; n.inputs["Distortion"].default_value = 1.6
    r = nt.nodes.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].color = lin(b_); r.color_ramp.elements[1].color = lin(a); r.color_ramp.elements[0].position = .36; r.color_ramp.elements[1].position = .5
    nt.links.new(n.outputs[0], r.inputs[0]); nt.links.new(r.outputs[0], nt.nodes["Principled BSDF"].inputs["Base Color"]); return m
D = 26  # grid per face
def blob(m):
    """Cube that can turn into a sphere: shape(n) with n=2 a ball, n=16 a soft box."""
    v = []; f = []
    for ax in range(3):
        for sg in (-1, 1):
            o = len(v)
            for i in range(D+1):
                for j in range(D+1):
                    a, b = math.tan((i/D*2-1)*math.pi/4), math.tan((j/D*2-1)*math.pi/4); p = [0, 0, 0]; p[ax] = sg; p[(ax+1) % 3] = a; p[(ax+2) % 3] = b; v.append(p)
            for i in range(D):
                for j in range(D):
                    q = [o+i*(D+1)+j, o+(i+1)*(D+1)+j, o+(i+1)*(D+1)+j+1, o+i*(D+1)+j+1]; f.append(q if sg > 0 else q[::-1])
    me = bpy.data.meshes.new("blob"); me.from_pydata(v, [], f); me.materials.append(m); me.shade_smooth(); ob = bpy.data.objects.new("blob", me); S.collection.objects.link(ob); ob["base"] = 0
    raw = [tuple(p) for p in v]
    def shape(n, r):
        co = []
        for p in raw:
            k = r/(sum(abs(c)**n for c in p)**(1/n)); co += [c*k for c in p]
        me.vertices.foreach_set("co", co); me.update()
    return ob, shape
def ease(t): return t*t*(3-2*t)
def lerp(a, b, t): return a+(b-a)*t
root = bpy.data.objects.new("root", None); S.collection.objects.link(root)
steps = []
if kind == "tech":
    g, gs = blob(mat("#f2fdff", .02, 1, ior=1.12)); g.parent = root; gs(40, 1.0)
    e = mat("#dff7fc", .15)
    for a in range(3):      # thin bright edges so the box reads
        for s1 in (-1, 1):
            for s2 in (-1, 1):
                bpy.ops.mesh.primitive_cylinder_add(radius=.008, depth=1.96, vertices=12); c = bpy.context.object; c.data.materials.append(e); c.parent = root
                c.rotation_euler = ((0, 0, 0), (math.pi/2, 0, 0), (0, math.pi/2, 0))[a]; c.location = ((s1*.985, s2*.985, 0), (s1*.985, 0, s2*.985), (0, s1*.985, s2*.985))[a]
    ms = [mat("#ffffff", .3), mat("#ffffff", .3), mat("#e6f6fb", .3), mat("#3f93b8", .25), mat("#1f6f96", .2), mat("#bfeaf5", .05, .8)]
    for i in range(27):
        o, sh = blob(ms[random.randrange(6)]); h = random.choice((.16, .2, .24)); o.parent = root
        end = Vector(((i % 3)-1, (i//3 % 3)-1, (i//9)-1))*.5
        st = Vector([random.uniform(-.72, .72) for _ in range(3)]); st.z = st.z*.8-.12
        def go(t, o=o, sh=sh, h=h, st=st, end=end, d=random.random()*.35):
            k = ease(min(1, max(0, (t-d*.6)/(1-.35*.6)))); sh(18, lerp(h, .235, k)); o.location = st.lerp(end, k)
        steps.append(go)
if kind == "design":
    P = [mat("#f4d9e4", .35, coat=.4), mat("#c79be8", .3, coat=.5), mat("#ead7f7", .3), mat("#3a1c52", .18, coat=1), mat("#f7c9b4", .35), mat("#8d5fd3", .25, coat=.6)]; ink = mat("#4a1f63", .12, coat=1); pearl = mat("#ffd9ea", .12, coat=1)
    layer = {s: bpy.data.objects.new("l", None) for s in (-1, 1)}
    for l in layer.values(): S.collection.objects.link(l); l.parent = root
    for i in range(8):
        x, y, z = (i & 1)*2-1, (i >> 1 & 1)*2-1, (i >> 2 & 1)*2-1
        o, sh = blob(P[(i*3+(z > 0)) % 6]); sh(22, .492); o.parent = layer[z]; o.location = (x*.5, y*.5, z*.5)
        cut = []
        for ax, sg in ((0, x), (1, y)):   # a round or square pocket with a ball or ring sitting in it
            if (i+ax) % 3 == 2: continue
            c, cs = blob(ink); r = .3; cs(2 if (i+ax) % 2 else 9, r); loc = [x*.5, y*.5, z*.5]; loc[ax] += sg*.49; c.location = loc; c.parent = layer[z]; c.scale[ax] = .55; c.hide_render = True
            b = o.modifiers.new("b", "BOOLEAN"); b.object = c; b.operation = "DIFFERENCE"; b.solver = "EXACT"
            if hasattr(b, "material_mode"): b.material_mode = "TRANSFER"
            q, qs = blob(pearl if i % 2 else P[1]); q.parent = layer[z]; ax_=ax; base = Vector(loc)
            def go(t, q=q, qs=qs, base=base, ax=ax, sg=sg, sq=(i+ax) % 2):
                k = ease(t); qs(lerp(2 if sq else 7, 7 if sq else 2, k), .17); p = base.copy(); p[ax] += sg*lerp(-.03, .1, math.sin(math.pi*min(1, k))) ; q.location = p; q.rotation_euler[ax] = k*math.pi/2
            steps.append(go)
    def turn(t):
        layer[1].rotation_euler.z = ease(t)*math.pi/2; layer[-1].rotation_euler.z = -ease(max(0, (t-.15)/.85))*math.pi/2
    steps.append(turn)
if kind == "motion":
    P = [mat("#1f7a22", .04, .85, ior=1.35), marble("#e9ead9", "#7d8a5c"), mat("#e9d6bd", .5), mat("#2f9a2a", .15, coat=1), mat("#175c1c", .1, coat=1), mat("#f1f2ea", .4), marble("#3f9d35", "#0f4a16", 2.2), mat("#9fd98f", .05, .8, ior=1.3)]
    for i in range(8):
        x, y, z = (i & 1)*2-1, (i >> 1 & 1)*2-1, (i >> 2 & 1)*2-1; o, sh = blob(P[i]); o.parent = root; d = random.random()*.3; jit = Vector([random.uniform(-.06, .06) for _ in range(3)])
        def go(t, o=o, sh=sh, x=x, y=y, z=z, d=d, jit=jit):
            k = ease(min(1, max(0, (t-d)/.7))); sh(2+20*(1-k)**2.2, lerp(.492, .56, k)); o.location = Vector((x, y, z))*lerp(.5, .535, k)+jit*k; o.rotation_euler = (k*.5*x, k*.5*y, k*.6*z)
        steps.append(go)
root.rotation_euler = (0, 0, math.radians(38))
def area(loc, e, sz, c=(1, 1, 1)):
    d = bpy.data.lights.new("a", "AREA"); d.energy = e; d.size = sz; d.color = c; o = bpy.data.objects.new("a", d); o.location = loc; o.rotation_euler = (-Vector(loc)).to_track_quat("-Z", "Y").to_euler(); S.collection.objects.link(o)
area((-3.5, -3, 4.5), 250, 2.5); area((4, -2, 1.5), 105, 1.6); area((1, 4, 3), 170, 2)
tint = {"tech": "#a9e6f2", "design": "#e6cdf4", "motion": "#cfe8c2"}[kind]
w = bpy.data.worlds.new("w"); S.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = lin(tint); w.node_tree.nodes["Background"].inputs[1].default_value = .62
c = bpy.data.cameras.new("c"); c.lens = 85; cam = bpy.data.objects.new("c", c); S.collection.objects.link(cam); S.camera = cam; cam.location = (0, -9.4, 3.3); cam.rotation_euler = (-cam.location).to_track_quat("-Z", "Y").to_euler()
for f in only:
    t = f/(N-1)
    for s in steps: s(t)
    root.rotation_euler.z = math.radians(38+lerp(0, 14 if kind != "design" else 0, ease(t)))
    S.render.filepath = f"{out}/{kind}_{f:02d}.png"; bpy.ops.render.render(write_still=True)
