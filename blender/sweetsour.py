"""Sweet and sour pork, built and exported by Blender.
blender -b --factory-startup --python sweetsour.py -- <out.glb> <out.blend> <render prefix>
Blender is Z up; the dish sits on z = 0, inside about 1.2 x 1.0 x 0.5."""
import bpy, sys, math, random
from mathutils import Vector, noise, Euler

OUT, BLEND, SHOT = sys.argv[sys.argv.index("--") + 1:][:3]
R = random.Random(7)
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
col = scene.collection


def lin(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c] + [1]


def material(name, hexes, rough, coat, two=False):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = (1, 1, 1, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Coat Weight"].default_value = coat
    b.inputs["Coat Roughness"].default_value = 0.12
    a = m.node_tree.nodes.new("ShaderNodeVertexColor")
    a.layer_name = "Col"
    m.node_tree.links.new(a.outputs["Color"], b.inputs["Base Color"])
    m.use_backface_culling = not two
    return m


GLAZE = material("glaze", None, 0.3, 1)
VEG = material("veg", None, 0.36, 0.8)


def obj(name, mesh, mat):
    o = bpy.data.objects.new(name, mesh)
    col.objects.link(o)
    mesh.materials.clear()
    mesh.materials.append(mat)
    for p in mesh.polygons:
        p.use_smooth = True
    return o


def paint(me, fn):
    a = me.color_attributes.new("Col", "FLOAT_COLOR", "POINT")
    for v in me.vertices:
        a.data[v.index].color = fn(v.co, v.normal)
    me.color_attributes.active_color = a


def mix(a, b, t):
    t = max(0, min(1, t))
    return [x + (y - x) * t for x, y in zip(a, b)]


def ico(sub, r=1):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub, radius=r)
    o = bpy.context.object
    me = o.data
    bpy.data.objects.remove(o)
    return me


def place(me, loc, rot):
    me.transform(Euler(rot).to_matrix().to_4x4())
    me.transform(__import__("mathutils").Matrix.Translation(loc))
    me.update()


def chunk(i, loc, size):
    """A battered cube of pork: squared off, craggy, and darker where it fried hardest."""
    me = ico(4)
    off = Vector((i * 7.3, i * 3.1, i * 5.7))
    dims = Vector((R.uniform(.9, 1.2), R.uniform(.8, 1.0), R.uniform(.72, .92))) * size
    crag = {}
    for v in me.vertices:
        d = v.co.normalized()
        p = 3.2  # between a ball and a cube
        k = (abs(d.x) ** p + abs(d.y) ** p + abs(d.z) ** p) ** (-1 / p)
        big = noise.noise(d * 1.5 + off) * .26
        nub = (1 - abs(noise.noise(d * 3.6 + off * 2))) ** 3 * .17
        fine = noise.noise(d * 8 + off) * .05
        crag[v.index] = nub + fine
        v.co = Vector(x * y for x, y in zip(d * k * (1 + big + nub + fine), dims))
    me.update()
    base, hot, dark = lin(R.choice(["#E4481C", "#EA5424", "#DE3F1A"])), lin("#F47A34"), lin("#B42A10")
    cs = list(crag.values())
    lo, hi = min(cs), max(cs)
    vals = {k: (c - lo) / (hi - lo) for k, c in crag.items()}
    a = me.color_attributes.new("Col", "FLOAT_COLOR", "POINT")
    for v in me.vertices:
        t = vals[v.index]
        a.data[v.index].color = mix(dark, base, t * 2) if t < .5 else mix(base, hot, (t - .5) * 1.3)
    place(me, loc, (R.uniform(-.5, .5), R.uniform(-.5, .5), R.uniform(0, 6.3)))
    return obj(f"pork{i}", me, GLAZE)


def softened(o, width, seg=3, sub=1):
    """Bevel and subdivide, then bake the modifiers in."""
    b = o.modifiers.new("b", "BEVEL"); b.width = width; b.segments = seg; b.limit_method = "ANGLE"
    if sub:
        s = o.modifiers.new("s", "SUBSURF"); s.levels = sub; s.subdivision_type = "SIMPLE"
    me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    bpy.data.objects.remove(o)
    return me


def pineapple(i, loc):
    """A wedge cut from a ring: curved rind edge, narrow core edge, fibres running inward."""
    n, r0, r1, h, half = 14, .05, .215, .085, .46
    vs, fs = [], []
    for z in (-h / 2, h / 2):
        for r in (r0, r1):
            for k in range(n + 1):
                t = -half + 2 * half * k / n
                vs.append((math.cos(t) * r - .13, math.sin(t) * r, z))
    w = n + 1
    for k in range(n):
        a = k
        fs += [(a, a + 1, a + w + 1, a + w), (a + 2 * w, a + 3 * w, a + 3 * w + 1, a + 2 * w + 1),
               (a, a + 2 * w, a + 2 * w + 1, a + 1), (a + w, a + w + 1, a + 3 * w + 1, a + 3 * w)]
    fs += [(0, w, 3 * w, 2 * w), (n, n + 2 * w, n + 3 * w, n + w)]
    me = bpy.data.meshes.new("pine"); me.from_pydata(vs, [], fs); me.update()
    me = softened(obj("t", me, VEG), .016, 2, 0)
    a, b = lin("#FBD44C"), lin("#EFA91F")
    for v in me.vertices:
        ang = math.atan2(v.co.y, v.co.x + .13)
        v.co += Vector((noise.noise(v.co * 14 + Vector((i, 3, 0))), noise.noise(v.co * 14 + Vector((9, i, 0))), noise.noise(Vector((ang * 9, v.co.x * 5, i))))) * .009
    paint(me, lambda c, n: mix(a, b, .35 + .45 * noise.noise(Vector((math.atan2(c.y, c.x + .13) * 16, c.x * 4, i))) + (.35 if c.x > .06 else 0)))
    place(me, loc, (R.uniform(-.25, .25), R.uniform(-.3, .1), R.uniform(0, 6.3)))
    return obj(f"pine{i}", me, VEG)


def petal(i, loc, skin, flesh, size, name):
    """A curved square of pepper or onion: shiny skin outside, paler flesh inside."""
    n = 9
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=n, y_subdivisions=n, size=1)
    o = bpy.context.object
    off = Vector((i * 4.1, 2.2, i))
    for v in o.data.vertices:
        x, y = v.co.x, v.co.y
        k = 1 - .22 * (abs(x * 2) ** 3 * abs(y * 2) ** 3)
        x *= k * (1 + .16 * noise.noise(Vector((y * 3, 0, 0)) + off)); y *= k * (1 + .16 * noise.noise(Vector((0, x * 3, 0)) + off))
        v.co = Vector((x * size[0], y * size[1], (-x * x * 1.0 - y * y * .25 + noise.noise(v.co * 3 + off) * .07) * size[0]))
    s = o.modifiers.new("s", "SOLIDIFY"); s.thickness = size[2]; s.offset = -1
    me = softened(o, size[2] * .35, 2, 0)
    A, B = lin(skin), lin(flesh)
    paint(me, lambda c, nn: mix(B, A, nn.z * 3 + .4))
    place(me, loc, (R.uniform(-.2, .2), R.uniform(-.2, .2), R.uniform(0, 6.3)))
    return obj(f"{name}{i}", me, VEG)


def sauce():
    """Thick glaze pooled under everything, running out to uneven lobes."""
    rings, seg = 16, 72
    vs, fs = [(0, 0, .09)], []
    for r in range(1, rings + 1):
        t = r / rings
        for s in range(seg):
            a = s / seg * math.tau
            e = 1 + .15 * noise.noise(Vector((math.cos(a) * 1.7, math.sin(a) * 1.7, 4))) + .08 * noise.noise(Vector((math.cos(a) * 4, math.sin(a) * 4, 9)))
            x, y = math.cos(a) * t * e * .575, math.sin(a) * t * e * .475
            z = .075 * (1 - t ** 5) + .018 * noise.noise(Vector((x * 7, y * 7, 1))) * (1 - t ** 3) + .012 * (1 - t)
            vs.append((x, y, max(0, z)))
    for s in range(seg):
        fs.append((0, 1 + s, 1 + (s + 1) % seg))
    for r in range(rings - 1):
        for s in range(seg):
            a, b = 1 + r * seg + s, 1 + r * seg + (s + 1) % seg
            fs.append((a, a + seg, b + seg, b))
    me = bpy.data.meshes.new("sauce"); me.from_pydata(vs, [], fs); me.update()
    deep, thin = lin("#CF3414"), lin("#EA6430")
    paint(me, lambda c, n: mix(deep, thin, (.05 - c.z) * 22))
    return obj("sauce", me, GLAZE)


# ── lay it out: a lower ring, an upper layer resting on it, one on top ──
parts = [sauce()]
i = 0
for count, rad, z, s in ((8, .375, .125, .104), (5, .2, .25, .1), (1, .03, .345, .098)):
    for k in range(count):
        a = (k + R.uniform(-.18, .18)) / count * math.tau + z * 9
        r = rad * R.uniform(.9, 1.08)
        parts.append(chunk(i, (math.cos(a) * r * 1.12, math.sin(a) * r * .92, z + R.uniform(-.012, .012)), s * R.uniform(.92, 1.14)))
        i += 1
from mathutils.bvhtree import BVHTree


def rest(o, x, y, sink):
    """Drop a piece onto the pile: lean it with the surface there, then lower it until it is bedded in."""
    vs, fs = [], []
    for p in parts:
        n = len(vs)
        vs += [v.co for v in p.data.vertices]
        fs += [[n + k for k in f.vertices] for f in p.data.polygons]
    t = BVHTree.FromPolygons(vs, fs)
    n = Vector()
    for dx in (-.06, 0, .06):
        for dy in (-.06, 0, .06):
            h = t.ray_cast(Vector((x + dx, y + dy, 2)), Vector((0, 0, -1)))
            if h[0]:
                n += h[1]
    n = (n.normalized() * .75 + Vector((0, 0, .25))).normalized()
    o.data.transform(Vector((0, 0, 1)).rotation_difference(n).to_matrix().to_4x4())
    o.data.transform(__import__("mathutils").Matrix.Translation((x, y, 0)))
    gaps = []
    for v in o.data.vertices:
        h = t.ray_cast(Vector((v.co.x, v.co.y, 2)), Vector((0, 0, -1)))
        if h[0]:
            gaps.append(h[0].z - v.co.z)
    gaps.sort()
    o.data.transform(__import__("mathutils").Matrix.Translation((0, 0, gaps[int(len(gaps) * (1 - sink))])))
    o.data.update()
    parts.append(o)


O = (0, 0, 0)
for k, (x, y) in enumerate([(-.36, -.15), (.1, .3)]):
    rest(petal(k + 9, O, "#F6E3CF", "#FFF4E4", (.17, .14, .013), "onion"), x, y, .2)
for k, (x, y) in enumerate([(.2, -.24), (-.2, .08), (.25, .17)]):
    rest(pineapple(k, O), x, y, .22)
for k, (x, y) in enumerate([(-.08, -.27), (.4, -.02), (-.24, .27), (.03, -.04)]):
    rest(petal(k, O, "#3F9E34", "#A6D977", (.19, .15, .02), "pepper"), x, y, .2)

# glaze catches on the veg too: tint what sits low in the pile
for o in parts:
    print("PART", o.name, len(o.data.polygons))

bpy.ops.object.select_all(action="DESELECT")
for o in parts:
    o.select_set(True)
bpy.context.view_layer.objects.active = parts[0]
bpy.ops.wm.save_as_mainfile(filepath=BLEND)  # parts still separate, for editing by hand
bpy.ops.object.join()
dish = bpy.context.object
dish.name = dish.data.name = "sweetsour"
me = dish.data

# ── soft shade in the gaps, baked into the vertex colours ──
from mathutils.bvhtree import BVHTree
me.calc_loop_triangles()
tree = BVHTree.FromPolygons([v.co for v in me.vertices], [t.vertices for t in me.loop_triangles])
dirs = []
for k in range(48):  # cosine-weighted directions on a hemisphere
    u, a = (k + .5) / 48, k * 2.39996
    dirs.append(Vector((math.sqrt(u) * math.cos(a), math.sqrt(u) * math.sin(a), math.sqrt(1 - u))))
cd = me.color_attributes["Col"].data
tint = lin("#7A1606")
for v in me.vertices:
    q = Vector((0, 0, 1)).rotation_difference(v.normal)
    o = v.co + v.normal * .004
    hit = 0
    for d in dirs:
        w = q @ d
        h = tree.ray_cast(o, w, .22)
        if h[0] is not None:
            hit += 1 - h[3] / .22 * .6
    k = min(1, hit / len(dirs) * 1.15)
    c = cd[v.index].color
    cd[v.index].color = [c[j] * (1 - k) + c[j] * tint[j] ** .35 * k for j in range(3)] + [1]

tris = sum(len(p.vertices) - 2 for p in me.polygons)
print("TRIS", tris, "SIZE", [round(x, 3) for x in dish.dimensions])
bpy.ops.export_scene.gltf(filepath=OUT, export_format="GLB", use_selection=True, export_apply=True,
                          export_texcoords=False, export_vertex_color="ACTIVE", export_yup=True,
                              export_meshopt_compression_enable=True)

# ── a look at it, lit like the site ──
def light(kind, loc, e, size=1):
    l = bpy.data.lights.new(kind, kind); l.energy = e
    if kind == "AREA": l.size = size
    o = bpy.data.objects.new(kind, l); col.objects.link(o); o.location = loc
    o.rotation_euler = (-Vector(loc)).to_track_quat("-Z", "Y").to_euler()
light("SUN", (-6, -7, 13), 3.2)
scene.world = bpy.data.worlds.new("w"); scene.world.use_nodes = True
scene.world.node_tree.nodes["Background"].inputs[0].default_value = (1, .95, .9, 1)
scene.world.node_tree.nodes["Background"].inputs[1].default_value = .65
bpy.ops.mesh.primitive_plane_add(size=6, location=(0, 0, -.001))
f = bpy.context.object; fm = bpy.data.materials.new("floor"); fm.use_nodes = True
next(n for n in fm.node_tree.nodes if n.type == "BSDF_PRINCIPLED").inputs["Base Color"].default_value = (.9, .89, .86, 1)
f.data.materials.append(fm)
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); col.objects.link(cam); scene.camera = cam
cam.data.lens = 70
scene.render.engine = "CYCLES"; scene.cycles.samples = 20; scene.cycles.use_denoising = True
scene.render.resolution_x, scene.render.resolution_y = 720, 560
scene.view_settings.view_transform = "Standard"
for name, loc in (("a", (0, -2.3, 2.1)), ("b", (1.9, -1.9, 1.0))):
    cam.location = loc
    cam.rotation_euler = (Vector((0, 0, .16)) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    scene.render.filepath = f"{SHOT}-{name}.png"
    bpy.ops.render.render(write_still=True)
