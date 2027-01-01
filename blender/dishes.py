"""Eight of the nine dishes (sweet and sour pork has its own file).
blender -b --factory-startup --python dishes.py -- <dish> <out.glb> <out.blend> <render prefix>"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit
from kit import *
from mathutils import Vector

KIND, OUT, BLEND, SHOT = sys.argv[sys.argv.index("--") + 1:][:4]
U = R.uniform


def leaf(big):
    """A torn piece of cabbage: thick white rib, pale flesh, greener frilled edge."""
    s, nx, ny = U(0, 90), 20, 16
    white, pale, green = lin("#F8F8EC"), lin(R.choice(["#E3EDB9", "#DAE8A8", "#E9F0C6"])), lin(R.choice(["#9CC653", "#ABCF62", "#8BBA45"]))
    L, W, curl = big * U(.9, 1.15), big * U(.66, .9), U(.05, .55)
    rows = []
    for j in range(ny + 1):
        row = []
        for i in range(nx + 1):
            u, v = i / nx * 2 - 1, j / ny * 2 - 1
            # square to round, so the outline is a leaf and the grid stays even
            a, b = u * math.sqrt(1 - v * v / 2), v * math.sqrt(1 - u * u / 2)
            r, g = math.hypot(a, b), math.atan2(b, a)
            e = 1 + .2 * N((math.cos(g), math.sin(g), 0), 1.6, s) + .1 * N((math.cos(g), math.sin(g), 0), 5, s) * r
            x, y = a * e * L / 2, b * e * W / 2
            frill = r ** 3 * (.02 * math.sin(g * 5 + s) + .013 * math.sin(g * 9 + s * 2))
            rib = math.exp(-(b * 7 / (1.3 - a * .7)) ** 2)
            vein = max(0, math.sin((abs(b) * 1.6 - a) * 9)) ** 10 * (1 - r ** 3) * (abs(b) > .05)
            z = curl * (y * y * 2.2 + x * x * .7) + frill + rib * .018 + vein * .006 + .05 * N((x, y, 0), 4, s)
            c = mix(pale, green, r ** 2.4 * 1.05 + N((a, b, 0), 2.5, s) * .35 - .05)
            row.append(((x, y, z), mix(c, white, max(rib * (.95 - .45 * max(0, a)), vein * .55))))
        rows.append(row)
    return grids("leaf", "thin", [(rows, False)])


def stick(name, L, w, h, cols, mat="gloss", bend=.1):
    """A cut baton, slightly bent."""
    a, b = lin(cols[0]), lin(cols[1])
    s, rows = U(0, 90), []
    for i in range(9):
        t = i / 8 * 2 - 1
        k = 1 if abs(t) < 1 else .8
        row = []
        for q in range(12):
            g = (q + .5) / 12 * math.tau
            c, d = math.cos(g), math.sin(g)
            f = (abs(c) ** 5 + abs(d) ** 5) ** (-.2) * k
            p = (t * L / 2, c * f * w / 2 + bend * L * t * t, d * f * h / 2)
            row.append((p, mix(a, b, .5 + N(p, 16, s))))
        rows.append(row)
    for r, x in ((0, -L / 2), (-1, L / 2)):
        m = sum((Vector(p) for p, _ in rows[r]), Vector()) / 12
        ring = [(tuple(m), b)] * 12
        rows = [ring] + rows if r == 0 else rows + [ring]
    return grids(name, mat, [(rows, True)])


def cabbage():
    sauce("#E3D48C", "#EFE6B6", .55, .46, .035)
    for n, rx, ry, big in ((8, .36, .28, .46), (6, .27, .2, .42), (4, .13, .1, .36)):
        for x, y in spiral(n, rx, ry):
            o = turn(leaf(big), U(-.22, .22), U(-.22, .22), U(0, 6.3))
            rest(o, x, y, .3, .5, .09, drape=True)
    for x, y in spiral(11, .36, .28, .05):
        c = stick("carrot", U(.17, .26), .034, .024, ("#EE6A1C", "#F98E38"), bend=U(-.28, .28))
        rest(turn(c, z=U(0, 6.3)), x, y, .3, .8, .04)
    bits(9, .36, .3)
    return dict(shade="#6F8A2A", dark=.8)


def tomato(size):
    """A wedge: glossy skin outside, and a cut face with flesh, seeds and pale core."""
    s, half = U(0, 90), .62
    red, skin, flesh, gel, core = map(lin, ("#D9341A", "#EE5230", "#F2694A", "#F59A3C", "#F9B79A"))
    def at(r, lat, g):
        return (r * abs(math.cos(lat)) ** .6 * math.cos(g), r * abs(math.cos(lat)) ** .6 * math.sin(g), r * math.sin(lat) * .85)
    out = [[(at(1, la / 10 * math.pi - math.pi / 2, half - g / 8 * 2 * half), mix(red, skin, .5 + N((g / 3, la / 3, 0), 1, s))) for g in range(9)] for la in range(11)]
    sheets = [(out, False)]
    for side in (1, -1):
        face = []
        for la in range(11):
            lat = la / 10 * math.pi - math.pi / 2
            row = []
            for k in range(8):
                r = k / 7
                pocket = math.exp(-((r - .58) / .17) ** 2) * (abs(lat) < 1.0)
                c = mix(mix(core, flesh, r * 2.4), gel, pocket * (.75 + N((r * 9, lat * 6, side), 1, s)))
                x, y, z = at(r, lat, side * half)
                row.append(((x + pocket * .05, y - side * pocket * .05, z), c if r < .93 else skin))
            face.append(row)
        sheets.append(([r[::-side] for r in face], False))
    o = grids("tomato", "gloss", sheets, lambda p: Vector((N(p, 1.6, s), N(p, 1.6, s + 3), N(p, 1.6, s + 6))) * .16)
    return turn(o, loc=(-.55, 0, 0)), size


def scale(o, k):
    o.data.transform(Matrix.Diagonal((*k, 1)) if isinstance(k, tuple) else Matrix.Scale(k, 4))
    o.data.update()
    return o


def tomatoegg():
    sauce("#DE5222", "#F08A4C", .54, .45, .05)
    cols = (("#E8B21C", "#F8D43A", "#FFEA86"), ("#EDB820", "#FBDD50", "#FFF0A0"))
    for n, rx, ry, k in ((9, .39, .31, .128), (3, .15, .12, .12)):
        for x, y in spiral(n, rx, ry):
            o = solid("egg", (k * U(1, 1.35), k * U(.85, 1.1), k * U(.5, .7)), R.choice(cols), "egg", 2.2, .45, 0, .03, nf=2.2, knobs=.55)
            rest(turn(o, U(-.3, .3), U(-.3, .3), U(0, 6.3)), x, y, .45, .4)
    for x, y, r in ((-.3, -.2, .3), (.1, -.3, 2.2), (.38, -.04, 4), (.14, .26, 1), (-.3, .2, 5.2), (-.1, -.1, 2.9)):
        o, _ = tomato(0)
        rest(turn(scale(o, .15), U(1.0, 1.9), 0, r), x, y, .42, .4)
    coat("#EB6A30", .07)
    return dict(shade="#A04A08", dark=.95)


def curry():
    sauce("#D67C12", "#F0A93C", .57, .48, .075)
    hen = (("#A85A18", "#D68F36", "#EDB866"), ("#B4641C", "#DE9A42", "#F0C072"))
    spots = [(-.33, -.14), (.02, -.3), (.36, -.1), (.27, .24), (-.12, .3), (-.38, .14)]
    for x, y in spots:
        o = solid("chicken", (.165 * U(.95, 1.2), .125 * U(.9, 1.15), .1 * U(.9, 1.2)), R.choice(hen), "gloss", 2.5, .42, .2, .06, nf=2.3)
        rest(turn(o, U(-.3, .3), U(-.3, .3), U(0, 6.3)), x, y, .3, .5)
    spud = ("#E5B534", "#F6D250", "#FCE587")
    for x, y in ((-.14, -.06), (.15, .01), (.0, .13)):
        o = solid("potato", (.13 * U(.95, 1.2), .11, .1), spud, "gloss", 4.5, .16, .02, .03)
        rest(turn(o, U(-.4, .4), U(-.4, .4), U(0, 6.3)), x, y, .25, .4)
    o = solid("chicken", (.15, .11, .085), hen[1], "gloss", 2.5, .42, .2, .06, nf=2.3)
    rest(turn(o, z=.6), .02, .0, .38, .5)
    coat("#DE8A1C", .15, .12)
    return dict(shade="#8A3E04", dark=1)


CRUST = (("#8A4A12", "#CE8228", "#EBB45A"), ("#94501A", "#D68C30", "#F0BE66"))


def friedchicken():
    def crisp(d, shape=None, power=2.2):
        return solid("crust", d, R.choice(CRUST), "crisp", power, .3, 0, .05, nf=3.4, sub=5, shape=shape, knobs=.42)

    def drum(p):  # fat at one end, narrow where the bone comes out
        t = (p.x + 1) / 2
        k = .36 + .74 * max(0, min(1, t)) ** 1.2
        return Vector((p.x, p.y * k, p.z * k))

    rest(turn(crisp((.27, .2, .15)), 0, 0, .5), -.22, .1, .12, .3)
    rest(turn(crisp((.24, .18, .14)), 0, 0, 2.2), .25, .13, .12, .3)
    leg = crisp((.33, .19, .17), drum)
    bone = solid("bone", (.085, .05, .05), ("#E4CFA4", "#F3E5C4", "#FBF3DF"), "soft", 2, .25, sub=3)
    turn(bone, loc=(-.37, 0, 0))
    knob = solid("bone", (.05, .068, .055), ("#E4CFA4", "#F3E5C4", "#FBF3DF"), "soft", 2, .3, sub=3)
    turn(knob, loc=(-.44, 0, 0))
    before = len(parts)
    # the leg lies across the front, and its bone moves with it
    for o in (leg, bone, knob):
        put(o, (.02, -.19, .2), (.1, -.1, .25))
    assert len(parts) == before + 3
    rest(turn(crisp((.17, .12, .1)), 0, .2, 1), .02, .17, .36, .4)
    for k in range(6):
        a = U(0, 6.3)
        o = solid("crumb", [U(.012, .022) for _ in range(3)], CRUST[1], "crisp", 2, .5, sub=2)
        rest(o, math.cos(a) * U(.42, .54), math.sin(a) * U(.34, .44), .2)
    return dict(shade="#5A2A06", dark=1.05)


def bean():
    """A cut French bean: a gentle bow, faint swells over the seeds, pale cut ends."""
    L, r, s = U(.34, .5), U(.031, .038), U(0, 90)
    bow, n, seg = U(-.35, .35), 14, 9
    deep, mid = lin(R.choice(["#2C8233", "#348F3A", "#26752F"])), lin(R.choice(["#55AE48", "#4BA344", "#63B850"]))
    rows = []
    for i in range(n + 1):
        t = i / n * 2 - 1
        k = r * (1 + .07 * math.sin(t * 15 + s)) * (1 - .22 * t ** 8)
        row = []
        for q in range(seg):
            g = q / seg * math.tau
            p = (t * L / 2, math.cos(g) * k * 1.08 + bow * L * t * t * .5, math.sin(g) * k)
            row.append((p, mix(deep, mid, .5 + .6 * math.sin(g) + N(p, 12, s) * .6)))
        rows.append(row)
    sheets = [(rows, True)]
    cut, heart = lin("#8CC76A"), lin("#CBE6A0")
    for e, row in ((-1, rows[0]), (1, rows[-1])):
        m = sum((Vector(p) for p, _ in row), Vector()) / seg
        ring = [(p, cut) for p, _ in row]
        mid_ring = [(tuple(m), heart)] * seg
        sheets.append(([mid_ring, ring] if e < 0 else [ring, mid_ring], True))
    return grids("bean", "gloss", sheets)


def frenchbean():
    sauce("#B89A54", "#D8C48A", .48, .4, .03)
    for n, rx, ry in ((16, .36, .3), (12, .25, .21), (7, .12, .1)):
        for x, y in spiral(n, rx, ry):
            # mostly lying one way, as they fall from the ladle, with a few across
            z = R.gauss(.45, .4) if U(0, 1) < .78 else U(0, 3.14)
            rest(turn(bean(), U(0, .5), 0, z), x, y, .34, .6, .08)
    bits(26, .36, .3)
    return dict(shade="#1E4A16", dark=1)


def aubergine():
    """A braised baton: taut purple skin round the outside, soft tan flesh where it was cut."""
    L, r, s, n, seg = U(.3, .42), U(.078, .096), U(0, 90), 10, 12
    dark, skin, flesh, edge = map(lin, ("#3E1C60", R.choice(["#6B3596", "#5E2C88", "#743DA0"]), "#DDBB76", "#B58546"))
    def p(t, g, k):
        f = (1 - .1 * t ** 6) * k * r
        return (t * L / 2, math.cos(g) * f, math.sin(g) * f * .95)
    sheets = [([[(p(i / n * 2 - 1, -.25 + q / seg * 3.64, 1), mix(dark, skin, .5 + N((i, q, 0), .35, s) + .2 * math.sin(q / seg * 3.14))) for q in range(seg + 1)] for i in range(n + 1)], False)]
    a, b = -.25, 3.39
    face = []
    for i in range(n + 1):
        t = i / n * 2 - 1
        A, B = Vector(p(t, b, 1)), Vector(p(t, a, 1))
        row = []
        for q in range(8):
            u = q / 7
            c = mix(flesh, edge, abs(u * 2 - 1) ** 3 + .5 * abs(N((t * 3, u * 4, 0), 1.5, s)) * 2)
            row.append((tuple(A.lerp(B, u) + Vector((0, 0, -.16 * r * math.sin(u * math.pi) * (1 - t ** 8)))), c))
        face.append(row)
    sheets.append((face, False))
    for t in (-1, 1):
        m = Vector((t * L / 2, 0, r * .3))
        ring = [(p(t, -.25 + q / seg * 3.64, 1), edge) for q in range(seg + 1)]
        ring.append((p(t, a, 1), edge))
        mid = [(tuple(m), flesh)] * len(ring)
        sheets.append(([mid, ring] if t < 0 else [ring, mid], False))
    return grids("aubergine", "gloss", sheets, lambda v: Vector((0, N(v, 5, s), N(v, 5, s + 4))) * .035)


def eggplant():
    sauce("#5E3014", "#8E5A2C", .56, .47, .06)
    for n, rx, ry in ((7, .38, .31), (4, .2, .15), (1, .0, .0)):
        for k, (x, y) in enumerate(spiral(n, rx, ry)):
            # two in five show their cut side
            o = turn(aubergine(), (2.5 if k % 5 in (1, 3) else 0) + U(-.5, .5), 0, U(0, 6.3))
            rest(o, x, y, .36, .5, .08)
    coat("#6E3C18", .08, .3)
    bits(20, .36, .3)
    return dict(shade="#2A1208", dark=.95)


def ring(r):
    """A slice of spring onion: a hollow green ring."""
    a, b, h = lin("#3F9638"), lin("#A8D977"), U(.012, .02)
    rows = []
    for rr, z, c in ((1, 0, a), (1.04, h * .6, a), (.95, h, b), (.68, h, b), (.6, h * .5, b), (.62, 0, b)):
        rows.append([((math.cos(k / 12 * math.tau) * r * rr, math.sin(k / 12 * math.tau) * r * rr * .9, z), c) for k in range(12)])
    return grids("onion", "gloss", [(rows, True)])


def steamedegg():
    # the surface only: the bowl round it is on the site, and hides the rest
    a, b = lin("#F3D069"), lin("#FAE596")
    rows = []
    for i in range(15):
        t, row = i / 14, []
        for k in range(56):
            g = k / 56 * math.tau
            x, y = math.cos(g) * t * .55, math.sin(g) * t * .55
            dent = sum(math.exp(-(((x - X) ** 2 + (y - Y) ** 2) / .0016)) for X, Y in ((.3, .1), (-.22, -.27), (-.33, .16), (.12, .36), (.26, -.28)))
            row.append(((x, y, .03 + .012 * t ** 10 + .006 * N((x, y, 0), 5) - dent * .008), mix(b, a, t ** 3 + N((x, y, 0), 4) * .5)))
        rows.append(row)
    put(grids("custard", "gloss", [(rows, True)]))
    # soy and sesame oil, settled in the middle
    for x, y, s in ((.03, -.03, .2), (-.19, .1, .085), (.2, .13, .07), (.1, -.24, .05)):
        seed, dark, thin, soy = U(0, 50), lin("#5E3210"), lin("#A8692A"), []
        for i in range(7):
            t = i / 6
            soy.append([((x + math.cos(k / 32 * math.tau) * t * s * (1 + .5 * N((math.cos(k / 32 * math.tau), math.sin(k / 32 * math.tau), 0), 1.6, seed)),
                          y + math.sin(k / 32 * math.tau) * t * s * (1 + .5 * N((math.cos(k / 32 * math.tau), math.sin(k / 32 * math.tau), 0), 1.6, seed)),
                          .034 + .008 * (1 - t ** 4)), mix(dark, thin, t ** 4)) for k in range(32)])
        put(grids("soy", "gloss", [(soy, True)]))
    for x, y in spiral(22, .27, .25, .05):
        rest(turn(ring(U(.022, .034)), U(-.3, .3), U(-.3, .3), U(0, 6)), x, y, .25, .5, .01)
    return dict(shade="#9A6A14", dark=.8)


def tofu():
    """A thick coin of egg tofu: seared, wrinkled skin, browner at the edges."""
    r, h, s, seg = U(.19, .215), U(.15, .175), U(0, 90), 40
    pale, gold, brown, side = map(lin, ("#F8D68A", "#EDB352", "#B96E22", "#F6DC94"))
    prof = [(0, 1), (.3, 1), (.55, 1), (.75, 1), (.88, .99), (.96, .93), (1, .8), (1.0, .4), (1.0, 0), (1.0, -.4), (1, -.8), (.94, -.96), (.6, -1), (0, -1)]
    rows = []
    for rr, zz in prof[::-1]:
        row = []
        for k in range(seg):
            g = k / seg * math.tau
            x, y = math.cos(g) * r * rr, math.sin(g) * r * rr
            n = N((x, y, zz * h), 9, s)
            p = (x * (1 + n * .05), y * (1 + n * .05), zz * h / 2 + n * .014 * (rr < .97) - .01 * (1 - rr) * (zz > 0))
            if abs(zz) > .9:  # the seared faces: a gold middle, mottled, darker at the rim
                c = mix(mix(pale, gold, .45 + n * 1.6), brown, max(0, (rr - .62) * 2) + max(0, N((x, y, 0), 22, s)) * .9)
            else:  # the cut side, pale between two seared edges
                c = mix(side, brown, abs(zz) ** 3 * 1.1 + max(0, n) * .5)
            row.append((p, c))
        rows.append(row)
    return grids("tofu", "gloss", [(rows, True)])


def eggtofu():
    sauce("#9E5A22", "#CC8C4A", .57, .48, .055)
    for x, y in ((-.34, .02), (-.12, .27), (.25, .22), (.36, -.12), (.03, -.27)):
        rest(turn(tofu(), U(-.12, .12), U(-.12, .12), U(0, 6)), x, y, .22, .3)
    rest(turn(tofu(), .12, -.2, 1), .03, .0, .2, .5, .12)
    coat("#B06C2C", .045, .35)
    bits(20, .4, .33)
    return dict(shade="#5A2A08", dark=1)


kit.reset(sum(map(ord, KIND)))
finish(KIND, OUT, BLEND, SHOT, **globals()[KIND]())
