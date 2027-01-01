"""Everything that isn't a dish: box, lid, pots, sauces, bag, table, plates, rice, QR stand, slip.
blender -b --factory-startup --python props.py -- <out.glb> <out.blend> <render prefix>
Each object keeps the origin its part has in BoxScene.js, and its name is how the site finds it.
Blender (x, y, z) arrives on the site as (x, z, -y): the site's front is -y here."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit
from kit import *

OUT, BLEND, SHOT = sys.argv[sys.argv.index("--") + 1:][:3]
kit.reset(11)
U, TAU = R.uniform, math.tau
ALL = {}


def add(o, name, shade="#B9AFA0", dark=0, reach=.5):
    """Name it, shade it, keep it."""
    if isinstance(o, list):
        bpy.ops.object.select_all(action="DESELECT")
        for p in o:
            p.select_set(True)
        bpy.context.view_layer.objects.active = o[0]
        bpy.ops.object.join()
        o = o[0]
    o.name = o.data.name = name
    o.data.color_attributes.active_color = o.data.color_attributes["Col"]
    if dark:
        kit.bake(o.data, shade, dark, reach)
    ALL[name] = o
    return o


def rr(hw, hd, r, z, arc=8, line=7):
    """A rounded rectangle, always the same number of points, so a stack of them makes a wall."""
    r = min(r, hw, hd)
    out, cs = [], [(hw - r, hd - r, 0), (-hw + r, hd - r, 1), (-hw + r, -hd + r, 2), (hw - r, -hd + r, 3)]
    for i, (cx, cy, q) in enumerate(cs):
        for k in range(arc + 1):
            a = (q + k / arc) * math.pi / 2
            out.append((cx + math.cos(a) * r, cy + math.sin(a) * r, z))
        nx, ny, q2 = cs[(i + 1) % 4]
        a = (q + 1) * math.pi / 2
        A = Vector((cx + math.cos(a) * r, cy + math.sin(a) * r, z))
        B = Vector((nx + math.cos(a) * r, ny + math.sin(a) * r, z))
        out += [tuple(A.lerp(B, (k + 1) / (line + 1))) for k in range(line)]
    return out


def loft(name, mat, loops, colour):
    c = colour if callable(colour) else (lambda p, _=lin(colour): _)
    return grids(name, mat, [([[(p, c(p)) for p in l] for l in loops], True)])


def fillet(a, b, c, r, n=4):
    """Round the corner b of a profile of (inset, height) points."""
    a, b, c = (Vector((*p, 0)) for p in (a, b, c))
    p, q = b + (a - b).normalized() * r, b + (c - b).normalized() * r
    return [tuple((p * (1 - t) ** 2 + b * 2 * t * (1 - t) + q * t * t))[:2] for t in (k / n for k in range(n + 1))]


def rounded(profile):
    """Profile points (half width, height, corner radius) with every corner rounded."""
    out = [profile[0][:2]]
    for a, b, c in zip(profile, profile[1:], profile[2:]):
        out += fillet(a[:2], b[:2], c[:2], b[2]) if b[2] else [b[:2]]
    return out + [profile[-1][:2]]


def moulded(name, profile, corner, diff):
    """Foam moulded round a rounded rectangle. `diff`: how much shallower it is than wide."""
    loops = []
    for w, z in rounded(profile):
        d = max(w - diff, .001)
        loops.append(rr(w, d, corner * min(1, w / 2.2), z))
    return loft(name, "foam", loops, "#FFFFFF")


def slab(name, hw, hd, r, z0, z1, b, mat, colour):
    """A soft-edged slab."""
    prof = [(0, z0)] + [(hw - b + b * math.sin(t), z0 + b - b * math.cos(t)) for t in (k / 4 * math.pi / 2 for k in range(5))]
    prof += [(hw - b + b * math.cos(t), z1 - b + b * math.sin(t)) for t in (k / 4 * math.pi / 2 for k in range(5))] + [(0, z1)]
    k = hd / hw
    loops = [rr(max(w, .001), max(hd - (hw - w), .001) if w > hw * .5 else .001, max(.001, r - (hw - w)), z) for w, z in prof]
    return loft(name, mat, loops, colour)


def lathe(name, mat, prof, colour, seg=56, wob=0):
    c = colour if callable(colour) else (lambda p, _=lin(colour): _)
    rows = []
    for r, z in prof:
        row = []
        for k in range(seg):
            g = k / seg * TAU
            p = (math.cos(g) * r, math.sin(g) * r, z)
            row.append((p, c(p)))
        rows.append(row)
    return grids(name, mat, [(rows, True)])


def tube(name, mat, pts, rad, colour, seg=12, flat=1):
    """A bar along a smooth curve through `pts`. `flat` squashes it into a strap."""
    c = colour if callable(colour) else (lambda p, _=lin(colour): _)
    P = [Vector(p) for p in pts]
    P = [P[0] * 2 - P[1]] + P + [P[-1] * 2 - P[-2]]
    path = []
    for i in range(1, len(P) - 2):
        for k in range(7):
            t = k / 7
            path.append(.5 * ((2 * P[i]) + (P[i + 1] - P[i - 1]) * t + (2 * P[i - 1] - 5 * P[i] + 4 * P[i + 1] - P[i + 2]) * t * t + (3 * P[i] - P[i - 1] - 3 * P[i + 1] + P[i + 2]) * t ** 3))
    path.append(P[-2])
    rows, side = [], None
    for i, p in enumerate(path):
        d = (path[min(i + 1, len(path) - 1)] - path[max(i - 1, 0)]).normalized()
        side = (side - d * side.dot(d)).normalized() if side else d.cross(Vector((.13, .9, .2))).normalized()
        up = d.cross(side)
        rows.append([(tuple(p + (side * math.cos(g) * flat + up * math.sin(g)) * rad), c(p)) for g in (k / seg * TAU for k in range(seg))])
    for i, e in ((0, path[0]), (-1, path[-1])):
        cap = [(tuple(e), c(e))] * seg
        rows = [cap] + rows if i == 0 else rows + [cap]
    return grids(name, mat, [(rows, True)])


def uv(o, fn):
    """Texture coordinates, face by face."""
    l = o.data.uv_layers.new(name="UVMap")
    for f in o.data.polygons:
        for i in f.loop_indices:
            l.data[i].uv = fn(o.data.vertices[o.data.loops[i].vertex_index].co, f.normal)


def foam_uv(co, n):
    a = max(range(3), key=lambda k: abs(n[k]))
    return (co.x, co.y) if a == 2 else (co.x, co.z) if a == 1 else (co.y, co.z)


# ── the styrofoam box: one moulded shell, a stepped lip, a latch and a hinge ──
W, D, H, LID = 4.9 / 2, 3.9 / 2, 1.0, .85
base = moulded("box", [
    (0, .05, 0), (1.35, .05, .1), (1.5, 0, .05), (1.95, 0, .1), (2.3, .78, .05), (W + .21, .8, .05), (W + .21, .99, .07),
    (W + .02, 1.0, .03), (W - .03, .955, .03), (W - .24, .955, .03), (W - .29, 1.0, .03), (1.97, 1.0, .09), (1.68, .1, .2), (0, .07, 0)], .85, .5)
tab = slab("tab", .78, .33, .2, 0, .17, .07, "foam", "#FFFFFF")
turn(tab, loc=(0, -(D + .38), H - .19))
catch = slab("catch", .34, .07, .06, 0, .07, .03, "foam", "#FFFFFF")
turn(catch, loc=(0, -(D + .47), H - .05))
hinge = [slab("hinge", 1.76, .055, .05, 0, .09, .03, "foam", "#FFFFFF") for _ in range(3)]
for k, h in enumerate(hinge):
    turn(h, loc=(0, D + .06 + k * .085, H - .1))
uv(add([base, tab, catch] + hinge, "box", "#CBBFAF", .62, .8), foam_uv)

# the lid, lying shut: its lip at z = 0, the sticker on top, the name card on the panel inside
lid = moulded("lid", [
    (0, LID - .07, 0), (1.72, LID - .07, .12), (1.97, .0, .09), (W - .28, .0, .03), (W - .23, .035, .03), (W - .04, .035, .03), (W + .01, .0, .03),
    (W + .21, .01, .07), (W + .21, .2, .07), (2.36, .22, .07), (2.1, LID, .16), (0, LID, 0)], .85, .5)
front = slab("front", .78, .3, .2, .02, .17, .07, "foam", "#FFFFFF")
turn(front, loc=(0, -(D + .34), 0))
uv(add([lid, front], "lid", "#D6CCBE", .45, .7), foam_uv)

# ── the pots ──
def steel(p):
    """Brushed steel with the room's soft streaks painted in, since the scene has nothing to reflect."""
    g = math.atan2(p[1], p[0])
    s = .5 + .28 * math.sin(g * 3 + .6) + .2 * math.sin(g * 7 + 2) + .1 * math.sin(p[2] * 90)
    return mix(lin("#8F99A3"), lin("#EEF2F5"), s)


pot = [lathe("pot", "steel", [(0, .02), (.62, .02), (.69, .0), (.735, .035), (.75, .1), (.75, .3), (.757, .32), (.757, .345), (.75, .365), (.75, .72),
                              (.765, .75), (.795, .765), (.81, .785), (.8, .808), (.77, .812), (.735, .8), (.715, .77), (.71, .6), (.7, .5), (0, .5)], steel, 72)]
for s in (-1, 1):
    a = [(s * .73, -.21, .56), (s * .83, -.2, .57), (s * .935, -.13, .585), (s * .955, 0, .59), (s * .935, .13, .585), (s * .83, .2, .57), (s * .73, .21, .56)]
    pot.append(tube("grip", "steel", a, .032, steel, 10))
    for y in (-.21, .21):
        pad = solid("pad", (.03, .075, .075), ("#9AA4AD", "#C3CBD2", "#E6EAED"), "steel", 3, 0, sub=3)
        pot.append(turn(pad, loc=(s * .722, y, .56)))
add(pot, "pot", "#5E6873", .7, .4)


def pool(name, ramp, rough, chunks=()):
    """What is in a pot: a surface with its own swirls, and a few things floating in it."""
    s, cs, rows = U(0, 50), [lin(c) for c in ramp], []
    for i in range(27):
        t, row = i / 26, []
        for k in range(72):
            g = k / 72 * TAU
            x, y = math.cos(g) * t * .725, math.sin(g) * t * .725
            q = Vector((x, y, 0))
            q += Vector((N(q, 2.2, s), N(q, 2.2, s + 2), 0)) * .25  # stirred
            n = N(q, 5, s) + .5 * N(q, 13, s)
            z = .765 + rough * (n + .6 * abs(N(q, 9, s + 1))) + .014 * t ** 12
            v = .5 + n * .9
            row.append(((x, y, z), mix(cs[0], cs[1], v * 2) if v < .5 else mix(cs[1], cs[2], v * 2 - 1)))
        rows.append(row)
    return [grids(name, "sauce", [(rows, True)])] + list(chunks)


def bob(x, y, size, cols, mat="gloss", power=3, **k):
    return turn(solid("bob", [size * U(.85, 1.2), size * U(.8, 1), size * .62], cols, mat, power, .3, sub=3, **k), U(-.3, .3), U(-.3, .3), U(0, 6), (x, y, .775))


spud, hen = ("#D99A22", "#F0C23C", "#FADF7C"), ("#A85A18", "#D08A34", "#E8B060")
add(pool("currypot", ("#DD7A0E", "#F0A21C", "#F8BE48"), .018,
         [bob(-.3, .2, .12, spud, power=4), bob(-.35, -.22, .1, hen), bob(.1, -.42, .12, spud, power=4), bob(.28, .42, .11, hen), bob(-.02, .5, .07, spud, power=4)]), "currypot", "#8A3E04", .8, .25)
flakes = []
for k in range(70):
    g, r = U(0, TAU), .66 * math.sqrt(U(0, 1))
    c = R.choice([("#F2B84A", "#F8D27A", "#FCE6A8")] * 2 + [("#8E140E", "#A81C14", "#C02A1E")])
    flakes.append(turn(solid("flake", (U(.012, .024), U(.01, .016), .007), c, "gloss", 2, .3, sub=2), U(-.4, .4), U(-.4, .4), U(0, 6), (math.cos(g) * r, math.sin(g) * r, .785)))
add(pool("sambalpot", ("#A81A12", "#D8372E", "#EE5A3C"), .05, flakes), "sambalpot", "#5A0A06", .8, .2)


# ── the two serving tools, each with its origin in the middle of its bowl, so it tips from there ──
cup = lathe("cup", "steel", [(.0, -.1), (.1, -.085), (.17, -.03), (.2, .05), (.208, .06), (.2, .068), (.188, .05), (.16, -.02), (.09, -.07), (0, -.08)], steel, 32)
add([cup, tube("handle", "steel", [(.18, 0, .05), (.3, 0, .17), (.5, 0, .39), (.72, 0, .62), (.81, 0, .71), (.88, 0, .71), (.89, 0, .63)], .034, steel, 10, 1.25)], "ladle", "#5E6873", .4, .2)
add(lathe("fill", "sauce", [(0, .05), (.1, .048), (.17, .042), (.19, .03)], lambda p: mix(lin("#F3AC2C"), lin("#DD860F"), .5 + N(p, 9)), 32), "ladlefill")
bowl = lathe("cup", "steel", [(0, -.055), (.08, -.045), (.13, -.015), (.15, .01), (.147, .019), (.137, .012), (.115, -.012), (.07, -.035), (0, -.043)], steel, 32)
bowl.data.transform(Matrix.Diagonal((1.35, 1, 1, 1)))
add([bowl, tube("handle", "steel", [(.18, 0, .012), (.3, 0, .05), (.52, 0, .24), (.76, 0, .49), (.9, 0, .6)], .02, steel, 10, 2.1)], "spoon", "#5E6873", .4, .2)
paste = ("#8E120C", "#CC2A20", "#EA5038")
clump = [turn(solid("clump", (.155, .115, .07), paste, "sauce", 2.1, .3, 0, .05, nf=2.8, knobs=.35), loc=(0, 0, .03))]
for k in range(12):
    g, r = U(0, TAU), .1 * math.sqrt(U(0, 1))
    clump.append(turn(solid("seed", (.014, .01, .007), ("#F2B84A", "#F8D27A", "#FCE6A8"), "gloss", 2, .2, sub=2), U(-.5, .5), U(-.5, .5), U(0, 6), (math.cos(g) * r, math.sin(g) * r * .7, .03 + .085 * math.sqrt(max(0, 1 - (r / .14) ** 2)))))
add(clump, "spoonful", "#4A0804", .7, .1)


# ── sauces served: the site drapes the curry over whatever is in the box ──
def ladled():
    """One ladle of curry swung across the box: a ribbon that doubles back, runs at its
    edges and breaks over the gaps. Its rim dips below zero, so it meets the food softly."""
    s = U(0, 50)
    path = [Vector(p) for p in ((-1.5, .62, 0), (-1.15, -.55, 0), (-.62, .5, 0), (-.2, -.72, 0), (.25, .55, 0), (.62, -.5, 0), (1.05, .5, 0), (1.3, -.2, 0))]
    nx, ny, step = 92, 62, .038
    vs, cs, keep, fs = [], [], [], []
    for j in range(ny):
        for i in range(nx):
            q = Vector(((i - nx / 2) * step - .1, (j - ny / 2) * step, 0))
            w = q + Vector((N(q, 1.6, s), N(q, 1.6, s + 4), 0)) * .22
            f = -1
            for a, b in zip(path, path[1:]):
                t = max(0, min(1, (w - a).dot(b - a) / (b - a).length_squared))
                f = max(f, 1 - (w - a.lerp(b, t)).length / (.2 + .07 * N(q, 1.3, s + 7)))
            f = max(f, 1 - (w - Vector((-.05, -.5, 0))).length / .42) + .22 * N(q, 4.5, s + 2)
            k = max(0, min(1, f / .55))
            z = -.07 + .15 * k ** .5 * (1 + .25 * N(q, 5, s + 3)) if f > 0 else -.1 + .2 * max(f, -.3)
            vs.append((q.x, q.y, z))
            cs.append(mix(lin("#F6B63E"), mix(lin("#D9820F"), lin("#EFA224"), .5 + N(q, 3, s)), k * 1.3))
            keep.append(f > -.25)
    for j in range(ny - 1):
        for i in range(nx - 1):
            c = [j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i]
            if all(keep[k] for k in c):
                fs.append(c)
    used = sorted({k for f in fs for k in f})
    at = {k: n for n, k in enumerate(used)}
    me = bpy.data.meshes.new("curry")
    me.from_pydata([vs[k] for k in used], [], [[at[k] for k in f] for f in fs])
    return obj("curry", me, "sauce", [cs[k] for k in used])


add(ladled(), "currypour")
add([turn(solid("spud", (.17, .14, .125), spud, "gloss", 4.5, .18, .02, .03), .2, .1, .4)], "spud", "#8A3E04", .5, .2)
rows = []
for i in range(26):
    z = i / 25 * 3.4 - 1.7
    row = []
    for k in range(16):
        g = k / 16 * TAU
        r = (.13 + .05 * (z + 1.7) / 3.4 + .1 * max(0, -z - 1.3)) * (1 + .12 * math.sin(g * 3 + z * 4) + .06 * math.sin(z * 9))
        row.append(((math.cos(g) * r + .03 * math.sin(z * 3), math.sin(g) * r, z), mix(lin("#DE9418"), lin("#F4B544"), .5 + .5 * math.sin(g * 2 + z * 3))))
    rows.append(row)
add(grids("stream", "sauce", [(rows, True)]), "stream")
paste = ("#8E120C", "#CC2A20", "#EA5038")
dollop = [turn(solid("dollop", (.4, .33, .17), paste, "sauce", 2.1, .3, 0, .05, nf=3, sub=5, knobs=.3), loc=(0, 0, .11)),
          turn(solid("dollop", (.24, .2, .12), paste, "sauce", 2.1, .3, 0, .05, nf=2.6, knobs=.35), .2, 0, .9, (-.04, .03, .25)),
          turn(solid("dollop", (.2, .15, .07), paste, "sauce", 2.1, .35, 0, .05, knobs=.25), loc=(-.34, -.16, .05))]
for k in range(34):
    g, r = U(0, TAU), .31 * math.sqrt(U(0, 1))
    x, y = math.cos(g) * r, math.sin(g) * r * .8
    dollop.append(turn(solid("seed", (.017, .013, .008), ("#F2B84A", "#F8D27A", "#FCE6A8"), "gloss", 2, .2, sub=2), U(-.6, .6), U(-.6, .6), U(0, 6), (x, y, .3 * math.sqrt(max(0, 1 - (r / .42) ** 2)) + .02)))
add(dollop, "sambal", "#4A0804", .9, .2)


# ── the red bag: one thin crumpled skin, its two handles drawn up out of the rim ──
def smooth(x, a, b):
    t = max(0, min(1, (x - a) / (b - a)))
    return t * t * (3 - 2 * t)


s, rows, red, deep, pale = U(0, 50), [], lin("#FFFFFF"), lin("#D9A6A0"), lin("#FFFFFF")
for i in range(35):
    t, row = i / 34, []
    for k in range(96):
        a = k / 96 * TAU
        d = (math.cos(a), math.sin(a), 0)
        r = .06 + .24 * smooth(t, 0, .05) + .5 * smooth(t, 0, .34) - .15 * smooth(t, .55, 1)
        # sharp folds that run up the bag and fan out, softer dents between them
        fold = (1 - abs(N((d[0] * 2.4, d[1] * 2.4, t * .9), 1.5, s))) ** 4
        dent = N((d[0], d[1], t * 1.6), 2.6, s + 1)
        gather = math.cos(a * 13 + 2 * N(d, 2, s)) * (.09 * (1 - smooth(t, 0, .22)) + .03 * smooth(t, .7, 1))
        r *= 1 + (.13 * (fold - .45) + .11 * dent) * (.3 + .7 * t) + gather
        ends = max(0, math.cos(2 * a)) ** 3
        z = t * 1.45 + .36 * t ** 3 * ends + .05 * N(d, 2.5, s + 3) * t + .012 * math.sin(a * 16) * t ** 6
        row.append(((math.cos(a) * r * 1.05, -math.sin(a) * r * .78, z), mix(deep, pale, .35 + fold * .75 + dent * .5)))
    rows.append(row)
bag = [grids("bag", "bag", [(rows, True)])]
for side in (-1, 1):
    # each handle is a flat band: wide where it leaves the rim, narrow where fingers go
    rows, pts = [], [(-.2, 1.28), (-.19, 1.62), (-.14, 1.95), (-.05, 2.2), (.05, 2.2), (.14, 1.95), (.19, 1.62), (.2, 1.28)]
    for i in range(36):
        f = i / 35 * (len(pts) - 1)
        j = min(int(f), len(pts) - 2)
        u = f - j
        g = [pts[max(0, min(len(pts) - 1, j + q))] for q in (-1, 0, 1, 2)]
        x, z = (.5 * (2 * g[1][c] + (g[2][c] - g[0][c]) * u + (2 * g[0][c] - 5 * g[1][c] + 4 * g[2][c] - g[3][c]) * u * u + (3 * g[1][c] - g[0][c] - 3 * g[2][c] + g[3][c]) * u ** 3) for c in (0, 1))
        up = smooth(z, 1.3, 2.1)
        w, row = .26 - .15 * up, []
        for q in range(9):
            v = q / 8 * 2 - 1
            crease = .022 * math.cos(v * 7 + side) * (.4 + up) + .02 * N((x * 3, v, z * 3), 2, s + side)
            row.append(((side * (.6 + .05 * up) + x * (1 + .12 * v * side) + crease, v * w, z + .02 * v * v), mix(deep, pale, .6 + crease * 16)))
        rows.append(row)
    bag.append(grids("grip", "bag", [(rows, False)]))
add(bag, "bag")

# ── the table: a hawker stall's laminate top with a soft lip and a darker band under it ──
TW, TD = 7.1, 5.8
orange, band = lin("#F28A4B"), lin("#D46F34")
prof = [(0, -.45), (TW - .5, -.45), (TW - .3, -.44), (TW - .14, -.38), (TW - .1, -.3), (TW - .1, -.25), (TW - .03, -.235), (TW, -.19), (TW, -.09), (TW - .02, -.035), (TW - .07, -.006),
        (TW - .12, 0), (TW - .2, -.004), (TW - .25, -.012), (TW - .3, -.014), (TW - 2, -.0), (0, 0)]
loops = [rr(max(w, .001), max(w - (TW - TD), .001), 1.1 * min(1, w / TW), z) for w, z in prof]
add(loft("table", "table", loops, lambda p: orange if p[2] > -.24 else band), "table")

# ── china ──
def glazed(p):
    return lin("#FFFFFF")


add(lathe("plate", "china", [(0, .02), (.46, .02), (.47, 0), (.52, 0), (.54, .025), (.64, .05), (.78, .105), (.89, .155), (.905, .17), (.9, .183), (.885, .186), (.865, .18),
                             (.845, .168), (.74, .112), (.66, .076), (.6, .062), (.5, .058), (0, .058)], glazed, 72), "plate", "#B5AEA6", .7, .25)
add(lathe("bowl", "china", [(0, .03), (.27, .03), (.28, 0), (.33, 0), (.345, .035), (.43, .09), (.52, .2), (.585, .34), (.62, .45), (.632, .468), (.625, .482), (.608, .482),
                            (.595, .465), (.56, .4), (.515, .325), (.44, .19), (.34, .1), (0, .08)], glazed, 64), "bowl", "#B5AEA6", .7, .3)

# ── rice: the bed, and one long grain the site scatters ──
rows = []
for i in range(25):
    t = i / 24
    loop = rr(max(1.93 * t, .001), max(1.43 * t, .001), .34 * t, 0, 8, 7)
    rows.append([((x, y, (.57 + .05 * (1 - t * t) + .035 * N((x, y, 0), 5) + .02 * N((x, y, 0), 13)) if t < .97 else .5), mix(lin("#E9E4D8"), lin("#FFFFFF"), .6 + N((x, y, 0), 5))) for x, y, _ in loop])
rows.append([((x, y, .1), lin("#E9E4D8")) for (x, y, _), _ in rows[-1]])
add(grids("ricebed", "rice", [(rows, True)]), "ricebed")
rows = []
for i in range(8):
    t = i / 7 * 2 - 1
    r = .5 * (1 - abs(t) ** 2.6) ** .55 * (1 - .12 * t)
    rows.append([((t * .5, math.cos(k / 7 * TAU) * r + .1 * t * t, math.sin(k / 7 * TAU) * r), lin("#FFFFFF")) for k in range(7)])
add(grids("grain", "rice", [(rows, True)]), "grain")

# ── the QR stand: a folded white card holder. The code itself is drawn by the site ──
panel = slab("panel", .48, .6, .07, -.025, .025, .02, "china", "#FFFFFF")
turn(panel, math.pi / 2 - .3, 0, 0, (0, 0, .72))
foot = slab("foot", .52, .3, .09, 0, .1, .035, "china", "#FFFFFF")
turn(foot, loc=(0, -.12, 0))
lip = slab("lip", .48, .035, .03, 0, .075, .025, "china", "#FFFFFF")
turn(lip, -.3, 0, 0, (0, -.245, .085))
add([panel, foot, lip], "stand", "#C2BAB0", .5, .3)

# ── the resume slip: thin card with a lifted corner and a notched edge, like a voucher ──
rows = []
for j in range(13):
    row = []
    for i in range(41):
        x, y = i / 40 * 2 - 1, j / 12 * .8 - .4
        curl = .1 * max(0, (x - .45) / .55 + (-y - .1) / .5 * .5) ** 2 + .035 * max(0, (-x - .7) / .3) ** 2
        notch = .018 * (1 if j % 2 else 0) * (i == 40) + (-.018) * (1 if j % 2 else 0) * (i == 0)
        row.append(((x - notch, y, curl + .004), lin("#FFFFFF")))
    rows.append(row)
slip = add(grids("slip", "paper", [(rows, False)]), "slip")
uv(slip, lambda co, n: (co.x / 2 + .5, .5 - co.y / .8))  # the export flips v

bpy.ops.wm.save_as_mainfile(filepath=BLEND)
bpy.ops.object.select_all(action="SELECT")
for n, o in ALL.items():
    print("TRIS", n, sum(len(p.vertices) - 2 for p in o.data.polygons), [round(x, 2) for x in o.dimensions])
bpy.ops.export_scene.gltf(filepath=OUT, export_format="GLB", use_selection=True, export_apply=True, export_texcoords=True,
                          export_vertex_color="ACTIVE", export_yup=True, export_meshopt_compression_enable=True)

# ── spread them out for a picture ──
def show(n, x, y, k=1, rot=0, z=0):
    o = ALL[n].copy(); o.hide_render = False; bpy.context.scene.collection.objects.link(o)
    o.location, o.scale, o.rotation_euler = (x, y, z), (k, k, k), (rot, 0, 0)


for o in ALL.values():
    o.hide_render = True
show("box", 0, 0); show("ricebed", 0, 0); show("lid", 0, 4.3, 1, -2.1, 1.9)
show("pot", -4.6, 1, 1.5); show("currypot", -4.6, 1, 1.5); show("ladle", -2.9, 2.6, 2); show("ladlefill", -2.9, 2.6, 2); show("spoon", -2.9, -2.4, 2); show("spoonful", -2.9, -2.4, 2); show("pot", -4.6, -1.8, 1.5); show("sambalpot", -4.6, -1.8, 1.5)
show("bag", 4.6, 1, 1.5); show("plate", -2.2, -4); show("bowl", -.2, -4); show("stand", 3.6, -2.2, 1.4); show("slip", 2, -4, 1.3); show("sambal", 1, -.4, 1.2, 0, .6); show("currypour", -.8, 0, .7, 0, .65)
kit.look(SHOT, 6.2)
