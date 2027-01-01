"""Shared tools for the dishes: shapes, piling, shading, export, test renders.
Blender is Z up. A dish sits on z = 0, centred, inside about 1.2 x 1.0 x 0.5."""
import bpy, math, random
from mathutils import Vector, Matrix, Euler, noise
from mathutils.bvhtree import BVHTree

R = random.Random(7)
parts = []
PREVIEW = []


def reset(seed):
    R.seed(seed)
    parts.clear()
    PREVIEW.clear()
    bpy.ops.wm.read_factory_settings(use_empty=True)


def lin(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c] + [1]


def mix(a, b, t):
    t = max(0, min(1, t))
    return [x + (y - x) * t for x, y in zip(a, b)]


def N(v, f=1, o=0):
    return noise.noise(Vector(v) * f + Vector((o * 7.3, o * 3.1, o * 5.7)))


# the site swaps in its own material with the same name (MODEL_MAT in BoxScene.js)
SURFACE = {"gloss": (.3, 1), "soft": (.7, 0), "egg": (.5, .2), "crisp": (.9, 0), "thin": (.42, .5),
           "foam": (.62, 0), "steel": (.38, .3), "china": (.3, .6), "table": (.85, 0), "paper": (.9, 0), "bag": (.2, .5), "sauce": (.14, 1), "rice": (.55, 0)}


def material(name):
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Roughness"].default_value, b.inputs["Coat Weight"].default_value = SURFACE[name]
    if name not in ("thin", "bag", "paper"):
        g, t, x = (m.node_tree.nodes.new("ShaderNode" + k) for k in ("NewGeometry", "BsdfTransparent", "MixShader"))
        o = next(n for n in m.node_tree.nodes if n.type == "OUTPUT_MATERIAL")
        PREVIEW.append((m.node_tree, g, b, t, x, o))
    a = m.node_tree.nodes.new("ShaderNodeVertexColor")
    a.layer_name = "Col"
    m.node_tree.links.new(a.outputs["Color"], b.inputs["Base Color"])
    m.use_backface_culling = name not in ("thin", "bag", "paper")
    return m


def obj(name, me, mat, colours):
    """Wrap a mesh as an object. `colours`: one per vertex, or a function of the vertex."""
    me.update()
    a = me.color_attributes.new("Col", "FLOAT_COLOR", "POINT")
    for v in me.vertices:
        a.data[v.index].color = colours(v) if callable(colours) else colours[v.index]
    me.color_attributes.active_color = a
    me.materials.clear()
    me.materials.append(material(mat))
    for p in me.polygons:
        p.use_smooth = True
    o = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(o)
    return o


def grids(name, mat, sheets, warp=None):
    """One object from several grids of (point, colour). Grids share no vertices, so
    the edge where two meet stays crisp, like a cut."""
    vs, cs, fs, spans = [], [], [], []
    for rows, closed in sheets:
        spans.append(len(fs))
        n, w = len(vs), len(rows[0])
        for row in rows:
            for p, c in row:
                p = Vector(p)
                vs.append(p + warp(p) if warp else p)
                cs.append(c)
        for r in range(len(rows) - 1):
            for k in range(w if closed else w - 1):
                a, b = n + r * w + k, n + r * w + (k + 1) % w
                q = [a, b, b + w, a + w]
                # a row squeezed to a point makes triangles
                q = [x for j, x in enumerate(q) if (vs[x] - vs[q[j - 1]]).length > 1e-6]
                if len(q) > 2:
                    fs.append(q)
    # every sheet must face outwards (a lone flat one, up): the site skips the backs of surfaces
    mid = sum(vs, Vector()) / len(vs)
    for a, b in zip(spans, spans[1:] + [len(fs)]):
        ns = [(vs[q[0]], (vs[q[1]] - vs[q[0]]).cross(vs[q[2]] - vs[q[0]])) for q in fs[a:b]]
        up = sum(n.z for _, n in ns)
        flat = len(sheets) == 1 and abs(up) > .6 * sum(n.length for _, n in ns)
        out = up if flat else sum((p - mid).dot(n) for p, n in ns)
        if out < 0:
            fs[a:b] = [q[::-1] for q in fs[a:b]]
    me = bpy.data.meshes.new(name)
    me.from_pydata(vs, [], fs)
    return obj(name, me, mat, cs)


def solid(name, dims, cols, mat="gloss", power=2, big=.2, nub=0, fine=0, nf=3.6, sub=4, shape=None, knobs=0):
    """A lumpy solid, from ball (power 2) to soft cube (power 5). `cols`: hollow, middle, raised.
    `nub` raises sharp ridges; `knobs` raises round bumps with creases between, like batter."""
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub, radius=1)
    t = bpy.context.object
    me = t.data
    bpy.data.objects.remove(t)
    s = R.uniform(0, 50)
    h = []
    for v in me.vertices:
        d = v.co.normalized()
        k = sum(abs(x) ** power for x in d) ** (-1 / power)
        n = (1 - abs(N(d, nf, s * 2))) ** 3 * nub + N(d, nf * 2.3, s) * fine + knobs * (abs(N(d, nf, s)) + .5 * abs(N(d, nf * 2.1, s + 9))) ** .8
        h.append(n)
        p = d * k * (1 + N(d, 1.5, s) * big + n)
        v.co = Vector(x * y for x, y in zip(shape(p) if shape else p, dims))
    lo, hi = min(h), max(h)
    a, b, c = map(lin, cols)

    def colour(v):
        t = (h[v.index] - lo) / (hi - lo + 1e-9)
        return mix(a, b, t * 2) if t < .5 else mix(b, c, t * 2 - 1)

    return obj(name, me, mat, colour)


def turn(o, x=0, y=0, z=0, loc=(0, 0, 0)):
    o.data.transform(Matrix.Translation(loc) @ Euler((x, y, z)).to_matrix().to_4x4())
    o.data.update()
    return o


def put(o, loc=(0, 0, 0), rot=(0, 0, 0)):
    parts.append(turn(o, *rot, loc))
    return o


def rest(o, x, y, sink=.2, lean=.75, reach=.06, drape=False):
    """Lower a piece onto the pile: lean it with the surface there, then bed it in.
    `drape` lifts whatever would sink, so a soft leaf lies over what is under it."""
    vs, fs = [(-3, -3, 0), (3, -3, 0), (3, 3, 0), (-3, 3, 0)], [[0, 1, 2, 3]]
    for p in parts:
        n = len(vs)
        vs += [v.co for v in p.data.vertices]
        fs += [[n + k for k in f.vertices] for f in p.data.polygons]
    t = BVHTree.FromPolygons(vs, fs)
    down = Vector((0, 0, -1))
    n = Vector()
    for dx in (-reach, 0, reach):
        for dy in (-reach, 0, reach):
            m = t.ray_cast(Vector((x + dx, y + dy, 2)), down)[1]
            n += m if m.z > 0 else -m
    n = (n.normalized() * lean + Vector((0, 0, 1 - lean))).normalized()
    o.data.transform(Matrix.Translation((x, y, 0)) @ Vector((0, 0, 1)).rotation_difference(n).to_matrix().to_4x4())
    gaps = sorted(t.ray_cast(Vector((v.co.x, v.co.y, 2)), down)[0].z - v.co.z for v in o.data.vertices)
    o.data.transform(Matrix.Translation((0, 0, gaps[int((len(gaps) - 1) * (1 - sink))])))
    if drape:
        for v in o.data.vertices:
            v.co.z = max(v.co.z, t.ray_cast(Vector((v.co.x, v.co.y, 2)), down)[0].z + .006)
    o.data.update()
    parts.append(o)
    return o


def spiral(n, rx, ry, jitter=.03):
    """Points from the rim inwards, so later pieces land on top in the middle."""
    return [(math.cos(k * 2.39996) * math.sqrt((n - k - .5) / n) * rx + R.uniform(-jitter, jitter),
             math.sin(k * 2.39996) * math.sqrt((n - k - .5) / n) * ry + R.uniform(-jitter, jitter)) for k in range(n)]


def sauce(deep, thin, rx=.56, ry=.47, h=.06, wobble=1, mat="gloss"):
    """Pooled under everything, running out to uneven lobes."""
    s, a, b, rows = R.uniform(0, 50), lin(deep), lin(thin), []
    for r in range(13):
        t, row = r / 12, []
        for k in range(72):
            g = k / 72 * math.tau
            d = (math.cos(g), math.sin(g), 0)
            e = 1 + wobble * (.15 * N(d, 1.7, s) + .07 * N(d, 4, s))
            x, y = d[0] * t * e * rx, d[1] * t * e * ry
            z = max(0, h * (1 - t ** 5) + .016 * N((x, y, 0), 7, s) * (1 - t ** 3))
            row.append(((x, y, z), mix(a, b, 1 - z / h * .9)))
        rows.append(row)
    return put(grids("sauce", mat, [(rows, True)]))


def coat(colour, level, keep=.25):
    """Sauce clings to whatever sits low in the pile, with a ragged tide line."""
    c = lin(colour)
    for o in parts:
        if o.name.startswith("sauce"):
            continue
        cd = o.data.color_attributes["Col"].data
        for v in o.data.vertices:
            k = (level + N(v.co, 9) * .09 - v.co.z) * 16
            cd[v.index].color = mix(cd[v.index].color, c, min(1 - keep, max(0, k)))


def bits(n, rx, ry, size=.017, cols=("#F0DDA8", "#F8EBC4", "#FFF8E2")):
    """Chopped garlic scattered over the top."""
    for x, y in spiral(n, rx, ry, .05):
        o = solid("garlic", [size * R.uniform(.7, 1.3) for _ in range(3)], cols, "soft", 3, .3, sub=2)
        rest(turn(o, z=R.uniform(0, 6)), x, y, .3, reach=.015)


def bake(me, shade="#6A3A1A", dark=1.1, reach=.2, rays=40):
    """Soft shade in the gaps, baked into the vertex colours."""
    me.calc_loop_triangles()
    tree = BVHTree.FromPolygons([v.co for v in me.vertices], [t.vertices for t in me.loop_triangles])
    dirs = [Vector((math.sqrt((k + .5) / rays) * math.cos(k * 2.39996), math.sqrt((k + .5) / rays) * math.sin(k * 2.39996), math.sqrt(1 - (k + .5) / rays))) for k in range(rays)]
    tint = [x ** .35 for x in lin(shade)]
    cd = me.color_attributes["Col"].data
    for v in me.vertices:
        # thin pieces can face down: shade them by the side that is seen
        n = -v.normal if v.normal.z < -.2 and len(me.materials) and any(m.name == "thin" for m in me.materials) else v.normal
        q, hit = Vector((0, 0, 1)).rotation_difference(n), 0
        for d in dirs:
            h = tree.ray_cast(v.co + n * .005, q @ d, reach)
            if h[0] is not None:
                hit += 1 - h[3] / reach * .6
        k, c = min(1, hit / rays * dark), cd[v.index].color
        cd[v.index].color = [c[j] * (1 - k + tint[j] * k) for j in range(3)] + [1]


def finish(name, out, blend, shot, shade="#6A3A1A", dark=1.1):
    bpy.ops.wm.save_as_mainfile(filepath=blend)  # pieces still separate, for editing by hand
    bpy.ops.object.select_all(action="DESELECT")
    for o in parts:
        o.select_set(True)
    bpy.context.view_layer.objects.active = parts[0]
    bpy.ops.object.join()
    dish = bpy.context.object
    dish.name = dish.data.name = name
    me = dish.data
    bake(me, shade, dark)
    print("TRIS", name, sum(len(p.vertices) - 2 for p in me.polygons), [round(x, 2) for x in dish.dimensions])
    bpy.ops.export_scene.gltf(filepath=out, export_format="GLB", use_selection=True, export_apply=True,
                              export_texcoords=False, export_vertex_color="ACTIVE", export_yup=True,
                              export_meshopt_compression_enable=True)
    look(shot)


def look(shot, far=1):
    """Two test renders, lit roughly like the site."""
    for t, g, b, clear, x, o in PREVIEW:
        for p, q in ((g.outputs["Backfacing"], x.inputs[0]), (b.outputs[0], x.inputs[1]), (clear.outputs[0], x.inputs[2]), (x.outputs[0], o.inputs[0])):
            t.links.new(p, q)
    scene = bpy.context.scene
    link = scene.collection.objects.link
    l = bpy.data.lights.new("sun", "SUN"); l.energy = 2.6
    o = bpy.data.objects.new("sun", l); link(o)
    o.rotation_euler = Vector((6, 7, -13)).to_track_quat("-Z", "Y").to_euler()
    w = scene.world = bpy.data.worlds.new("w"); w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (1, .95, .9, 1)
    w.node_tree.nodes["Background"].inputs[1].default_value = .55
    bpy.ops.mesh.primitive_plane_add(size=6 * far, location=(0, 0, -.04 if "steamed" in shot else -.001))
    cam = scene.camera = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); link(cam)
    cam.data.lens = 72
    scene.render.engine = "CYCLES"; scene.cycles.samples = 12; scene.cycles.use_denoising = True
    scene.render.threads_mode = "FIXED"; scene.render.threads = 4
    scene.render.resolution_x, scene.render.resolution_y = 560, 430
    scene.view_settings.view_transform = "Standard"
    for n, loc in (("a", (0, -2.3, 2.1)), ("b", (1.9, -1.9, 1.0))):
        loc = [x * far for x in loc]
        cam.location = loc
        cam.rotation_euler = (Vector((0, 0, .15)) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
        scene.render.filepath = f"{shot}-{n}.png"
        bpy.ops.render.render(write_still=True)
