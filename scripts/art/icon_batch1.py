"""Icon batch 1 (owner, Dec 8, 2026): the ten GAME-row icons redrawn from the
real hardware of each era, in the pure 32-bit SotN style of
docs/game-rules.md (Art). No text, no logos, nothing branded.

Each one follows the real object's silhouette, layout and signature parts:
- punchcards (c. 1890): a stack of manila census cards, the top one with its
  rows of round punched holes and the cut corner that showed which way up a
  card went.
- copper (raw stock): native copper in its rock: branching metal veins with a
  green malachite crust.
- tubes (c. 1946): an octal glass valve of the ENIAC years: black eight-pin
  base with its locating key, a straight glass bulb, a grey plate between
  two mica spacers, the silver getter flash at the top, the heater's glow.
- transistors (c. 1954): an early germanium transistor in a metal can with a
  rim, a glass-sealed header, three wire leads and the collector's red dot.
- ics (c. 1965): a 14-pin ceramic dual in-line package: two ceramic halves
  with the glass seal line between them, the pin-1 notch and dot, tinned leads.
- cpu (c. 1971): the first microprocessors' 16-pin white ceramic package with
  grey bands, a gold lid over the die and gold-plated leads.
- homepc (c. 1977): an all-in-one home computer of 1977: sheet-metal hood
  with a built-in 9-inch screen, a sloped keyboard of small square keys and a
  built-in cassette deck.
- gpu (c. 1999): an AGP graphics card: green board, a small heatsink and fan
  over the chip, memory chips round it, the gold AGP fingers and a bracket
  with the 15-pin monitor port.
- rgb (c. 2015): a gaming tower with a tempered-glass side: three ring-lit
  front fans, a lit graphics card, lit memory and a tower cooler inside.
- quantum (c. 2019): a dilution refrigerator's "chandelier": gold-plated
  stages getting smaller towards the bottom, rods between them, coaxial lines
  coiled down to the chip mount at the bottom.

128 x 128 on the row icons' ground (#0D0E20), a three-quarter view from a
little above like the reference row icons (filament, glass, germanium):
key light from the top left, a cold rim light on the right, a dithered floor
shadow. Hand-picked hue-shifted ramps only.

Usage: python3 scripts/art/icon_batch1.py [outdir]   (default public/icons)
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from icon_batch0 import N, R, RIM, Icon  # noqa: E402
from shrink_icons import save_small  # noqa: E402

R.update({
    "wood": [(30, 16, 14), (58, 34, 24), (92, 58, 36), (130, 88, 52), (170, 124, 76), (206, 166, 108)],
    "manila": [(70, 52, 34), (120, 94, 62), (168, 140, 98), (206, 182, 136), (232, 214, 172), (246, 236, 206)],
    "rock": [(20, 18, 24), (40, 34, 40), (62, 54, 58), (88, 78, 76), (118, 106, 98), (150, 138, 124)],
    "mala": [(10, 36, 30), (18, 70, 52), (34, 110, 74), (70, 152, 100), (130, 196, 138)],
    "cu": [(60, 22, 14), (112, 50, 26), (168, 88, 44), (214, 134, 72), (244, 186, 120), (255, 232, 190)],
    "bake": [(10, 9, 12), (22, 20, 26), (38, 34, 42), (58, 54, 64), (86, 80, 92)],
    "glassb": [(18, 22, 40), (30, 40, 64), (52, 68, 94), (96, 118, 140), (170, 194, 206), (236, 246, 244)],
    "steel": [(20, 22, 32), (40, 44, 60), (66, 72, 90), (100, 106, 120), (146, 150, 158), (200, 200, 196), (240, 238, 226)],
    "mica": [(80, 74, 60), (132, 124, 100), (186, 178, 148), (226, 220, 192)],
    "glow": [(110, 30, 10), (200, 80, 20), (250, 160, 60), (255, 226, 150)],
    "ceram": [(64, 60, 70), (120, 116, 124), (172, 168, 170), (214, 210, 204), (240, 236, 226), (252, 250, 242)],
    "red": [(70, 12, 14), (140, 28, 26), (204, 56, 44), (240, 110, 84)],
    "case": [(16, 16, 22), (28, 28, 38), (44, 44, 58), (64, 64, 80), (92, 92, 108), (130, 130, 144)],
    "petg": [(60, 58, 56), (106, 104, 98), (150, 148, 138), (190, 188, 176), (222, 220, 206), (244, 242, 230)],
    "phos": [(6, 26, 16), (16, 64, 34), (34, 124, 58), (84, 196, 96), (176, 248, 166)],
    "blue": [(10, 18, 50), (20, 40, 96), (40, 74, 150), (80, 120, 200), (150, 180, 236)],
    "magenta": [(50, 10, 44), (110, 24, 96), (180, 50, 160), (230, 110, 220), (250, 180, 246)],
    "cyan": [(6, 40, 50), (14, 90, 110), (30, 150, 170), (90, 210, 220), (180, 246, 246)],
    "lime": [(20, 46, 10), (44, 96, 20), (80, 160, 40), (140, 220, 80), (210, 250, 160)],
})
SHADOW = (7, 8, 20)


# ---------------------------------------------------------------- helpers
def floor_shadow(ic, cx, cy, rx, ry):
    """Dithered elliptical floor shadow, drawn before the object."""
    for y in range(int(cy - ry), int(cy + ry) + 1):
        for x in range(int(cx - rx), int(cx + rx) + 1):
            d = ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2
            if d <= 1 and (d < 0.55 or (x + y) % 2 == 0):
                ic.raw(x, y, SHADOW)


def ellipse(ic, cx, cy, rx, ry, m, base, shade=True):
    for y in range(int(cy - ry) - 1, int(cy + ry) + 2):
        for x in range(int(cx - rx) - 1, int(cx + rx) + 2):
            nx, ny = (x + 0.5 - cx) / rx, (y + 0.5 - cy) / ry
            if nx * nx + ny * ny <= 1:
                s = base
                if shade:
                    k = nx * 0.6 + ny * 0.8
                    s = base + (1 if k < -0.35 else (-1 if k > 0.5 else 0))
                ic.put(x, y, m, s)


def cylinder(ic, cx, y0, y1, rx, ry, m, base, cap=True, cap_step=2):
    """Vertical cylinder: body shaded across (lit left, dark right, rim far
    right), lit top cap ellipse."""
    for y in range(int(y0), int(y1) + 1):
        for x in range(int(cx - rx), int(cx + rx) + 1):
            u = (x + 0.5 - cx) / rx
            if abs(u) > 1:
                continue
            # bottom edge follows the ellipse
            if y > y1 - ry * math.sqrt(max(0.0, 1 - u * u)) * -1 and y > y1:
                continue
            s = base + (2 if -0.75 < u < -0.45 else (1 if u < 0.1 else (0 if u < 0.6 else -1)))
            ic.put(x, y, m, s)
    for x in range(int(cx - rx), int(cx + rx) + 1):      # rounded bottom
        u = (x + 0.5 - cx) / rx
        if abs(u) <= 1:
            for y in range(int(y1), int(y1 + ry * math.sqrt(1 - u * u)) + 1):
                ic.put(x, y, m, base - 1 if u > 0.3 else base)
    if cap:
        ellipse(ic, cx, y0, rx, ry, m, base + cap_step, shade=False)
        for x in range(int(cx - rx * 0.6), int(cx)):
            ic.put(x, int(y0 - ry * 0.55), m, base + cap_step + 1)


def box3(ic, x, y, w, h, d, m, base, top=True):
    """Box in a three-quarter view: front face w x h at (x, y), top face going
    back d pixels up and to the right, right side face."""
    for yy in range(y, y + h):
        for xx in range(x, x + w):
            s = base
            if xx == x:
                s = base + 1
            if yy == y + h - 1 or xx == x + w - 1:
                s = base - 1
            ic.put(xx, yy, m, s)
    for k in range(d):                     # right side
        for yy in range(y - k, y + h - k):
            ic.put(x + w + k, yy, m, base - 1 if k < d - 1 else base - 2)
    if top:
        for k in range(d):
            for xx in range(x + k, x + w + k):
                ic.put(xx, y - 1 - k, m, base + 2 if k < d - 1 else base + 3)


def rim_right(ic, pts):
    for x, y in pts:
        ic.raw(x, y, RIM[0])


def dither_mix(ic, x0, y0, x1, y1, m, a, b):
    for y in range(y0, y1):
        for x in range(x0, x1):
            if (x, y) in ic.p:
                ic.put(x, y, m, a if (x + y) % 2 else b)


def edge_cells(ic, side="right"):
    """Outermost cells on one side of each row (for the rim light)."""
    rows = {}
    for (x, y) in ic.p:
        if ic.p[(x, y)] == SHADOW:
            continue
        rows.setdefault(y, []).append(x)
    if side == "right":
        return [(max(xs), y) for y, xs in rows.items()]
    return [(min(xs), y) for y, xs in rows.items()]


# ---------------------------------------------------------------- richness pass
# Owner, Dec 8, 2026: row icons match the richness of filament and glass
# (about 48-64 colours). Every ramp gets in-between steps (hue-shifted: the
# upper ones lean warm, the lower ones cool); the drawing above uses the main
# steps and this pass moves pixels by half a step for form, light falloff and
# surface texture. Shapes don't change; emitters (screens, LEDs, glow) don't
# take it.
EMITTERS = {"phos", "glow", "magenta", "cyan", "blue", "lime", "red", "amber", "fire"}
ROUGH = {"wood", "rock", "bake", "manila", "pcbg", "pcbb", "case", "ceram", "petg", "chip", "mala", "beige", "brown"}
METAL = {"steel", "alu", "gold", "cu", "copper"}
BOUNCE = {"steel", "alu", "gold", "glassb", "ceram", "chip", "case"}


def _shift(c, toward, amount):
    import colorsys
    h, s_, v = colorsys.rgb_to_hsv(*(k / 255 for k in c))
    d = ((toward - h + 0.5) % 1.0) - 0.5
    h = (h + d * amount) % 1.0
    r, g, b = colorsys.hsv_to_rgb(h, s_, v)
    return (round(r * 255), round(g * 255), round(b * 255))


def half_ramp(ramp):
    """3n-2 colours: the ramp's own steps at every third place and two
    hue-shifted in-between steps (upper ones lean warm, lower ones cool)."""
    out = []
    n = len(ramp)
    for i, c in enumerate(ramp):
        out.append(c)
        if i < n - 1:
            nxt = ramp[i + 1]
            warm = i >= (n - 1) / 2
            for f in (1 / 3, 2 / 3):
                mid = tuple(round(a + (b - a) * f) for a, b in zip(c, nxt))
                out.append(_shift(mid, 0.12 if warm else 0.66, 0.05))
    return out


def richen(ic):
    """Half-step shading: each material region gets a soft height (its
    distance from the region's edge, capped), a normal from that height, and
    is lit from the top left and front; the result moves pixels up to three
    half-steps along the material's own ramp, with ordered dither between
    levels. Metal and glass get a specular step at the brightest spot. A
    light speckle on rough surfaces, brushed lines on metal."""
    from collections import deque
    lookup = {}
    for m, r in R.items():
        for i, c in enumerate(r):
            lookup.setdefault(c, (m, i))
    halves = {m: half_ramp(r) for m, r in R.items()}
    bayer = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]
    src = {q: lookup[c] for q, c in ic.p.items() if c != SHADOW and c in lookup}
    mat = {q: v[0] for q, v in src.items()}
    # distance from the edge of each material region (4-neighbour BFS)
    h = {}
    dq = deque()
    for (x, y), m in mat.items():
        if any(mat.get((x + dx, y + dy)) != m for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
            h[(x, y)] = 0
            dq.append((x, y))
    while dq:
        x, y = dq.popleft()
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            q = (x + dx, y + dy)
            if q in mat and q not in h and mat[q] == mat[(x, y)]:
                h[q] = h[(x, y)] + 1
                dq.append(q)
    cap = 5.0
    L = (-0.55, -0.65, 0.52)

    def H(x, y, m):
        if mat.get((x, y)) != m:
            return 0.0
        return min(cap, h.get((x, y), 0)) / cap

    for (x, y), (m, s) in src.items():
        if m in EMITTERS or m == "ink":
            continue
        gx = H(x + 1, y, m) - H(x - 1, y, m)
        gy = H(x, y + 1, m) - H(x, y - 1, m)
        nz = 0.9
        ln = (gx * gx + gy * gy + nz * nz) ** 0.5
        dot = (-gx * L[0] - gy * L[1] + nz * L[2]) / ln
        t = (bayer[y & 3][x & 3] + 0.5) / 16 - 0.5
        off = (dot - 0.52) * 7.5 + t * (0.6 if m == "gold" else 1.1)
        # broad key-light falloff across the whole icon
        off += 1.3 - ((x / N) * 0.6 + (y / N) * 0.8) * 2.6
        k = (x * 73856093 ^ y * 19349663) & 1023
        if m in ROUGH and m not in ("manila", "ceram", "petg"):
            off += -1.2 if k < 20 else (1.2 if k > 1010 else 0)
        elif m in ("steel", "alu") and ((x * 3 + y * 7) // 5) % 7 == 0:
            off += 0.8
        d = int(round(off))
        d = max(-5, min(5, d))
        hs = halves[m]
        i = s * 3 + d
        if m in METAL or m in ("glassb", "ceram"):
            if dot > 0.9 and s >= len(R[m]) - 3:
                i = len(hs) - 1          # specular
        c = hs[max(0, min(len(hs) - 1, i))]
        # cool bounce light from the floor on faces turned down (hard,
        # shiny materials only): the SotN rim/bounce look
        if m in BOUNCE and gy < -0.15 and d <= 0:
            c = tuple(round(a + (b - a) * 0.24) for a, b in zip(c, RIM[0]))
        ic.p[(x, y)] = c


def finish(ic, rim=True, ground=(13, 14, 32)):
    """Floor shadow apart, richness pass, outline the object, add the rim
    light, then paint: ground, shadow, object."""
    from PIL import Image
    shadow = {q for q, c in ic.p.items() if c == SHADOW}
    for q in shadow:
        del ic.p[q]
    richen(ic)
    ic.outline()
    if rim:
        rim_right(ic, [(x - 1, y) for x, y in edge_cells(ic) if (x - 1, y) in ic.p])
    im = Image.new("RGB", (N, N), ground)
    px = im.load()
    for (x, y) in shadow:
        if 0 <= x < N and 0 <= y < N:
            px[x, y] = SHADOW
    for (x, y), c in ic.p.items():
        if 0 <= x < N and 0 <= y < N:
            px[x, y] = c
    return im


# ---------------------------------------------------------------- the icons
def punchcards():
    ic = Icon()
    floor_shadow(ic, 64, 106, 54, 8)
    # a shallow wooden card tray the stack sits in
    box3(ic, 10, 92, 104, 10, 10, "wood", 3)
    for x in range(12, 112, 13):
        ic.put(x, 96, "wood", 2)                    # board joints
    # a stack of cards, about 2:1, in a three-quarter view, a little fanned
    for k in range(12):
        oy = 90 - k * 2
        ox = 14 + (k % 3)
        for yy in range(oy, oy + 2):
            for xx in range(ox, ox + 96):
                ic.put(xx, yy, "manila", 1 if yy == oy + 1 else 2)
        ic.put(ox, oy, "manila", 3)
    # top card face (parallelogram going back)
    top = 68
    for k in range(34):
        x0 = 16 + k // 2
        for xx in range(x0, x0 + 96):
            u = (xx - x0) / 96
            s = 4 if k < 30 else 3
            if k < 3:
                s = 3
            ic.put(xx, top - k + 0, "manila", s)
    # the cut corner (top left at the back)
    for k in range(6):
        for xx in range(16 + (33 - k) // 2, 16 + (33 - k) // 2 + 6 - k):
            ic.p.pop((xx, top - 33 + k), None)
    # round punched holes in rows and columns, some punched, some not
    for row in range(8):
        for col in range(22):
            k = 4 + row * 3.6
            yy = int(top - k)
            xx = 22 + int(k // 2) + col * 4
            if (row * 7 + col * 3) % 5 in (0, 2) or (col % 6 == row % 6):
                ic.put(xx, yy, "ink", 1)
                ic.put(xx + 1, yy, "ink", 1)
                ic.put(xx, yy + 1, "manila", 2)
            else:
                ic.put(xx, yy, "manila", 3)
    # a kraft paper band and string tied round the bundle, as stored
    for y in range(68, 92):
        for x in range(74, 84):
            if (x, y) in ic.p:
                ic.put(x, y, "brown", 4 if x < 77 else (3 if x < 82 else 2))
    for k in range(34):
        x = 78 + k // 2
        ic.put(x, 68 - k, "brown", 4)
        ic.put(x + 1, 68 - k, "brown", 3)
    for y in range(66, 92, 1):
        ic.put(70, y, "red", 2 if y % 2 else 3)
    for k in range(34):
        ic.put(70 + k // 2, 66 - k, "red", 3)
    ellipse(ic, 71, 64, 3, 2, "red", 2, shade=False)
    # a printed field line (no letters): faint rules across the card
    for k in (12, 24):
        for xx in range(18 + k // 2, 110 + k // 2):
            if xx % 3:
                ic.put(xx, top - k, "manila", 3)
    return finish(ic)


def copper():
    ic = Icon()
    floor_shadow(ic, 64, 104, 50, 8)
    # an irregular chunk of rock
    pts = [(14, 88), (22, 58), (44, 40), (72, 34), (98, 44), (114, 70), (110, 96), (78, 104), (40, 104)]

    def inside(x, y):
        c = False
        j = len(pts) - 1
        for i in range(len(pts)):
            xi, yi = pts[i]
            xj, yj = pts[j]
            if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi) + xi:
                c = not c
            j = i
        return c

    for y in range(30, 108):
        for x in range(10, 118):
            if inside(x + 0.5, y + 0.5):
                # facets: shade by a coarse normal from position
                fx = (x - 64) / 50
                fy = (y - 70) / 36
                k = fx * 0.6 + fy * 0.8
                s = 3 + (1 if k < -0.35 else 0) - (1 if k > 0.35 else 0) - (1 if k > 0.75 else 0)
                if (x * 7 + y * 13) % 23 == 0:
                    s += 1
                ic.put(x, y, "rock", s)
    # facet edges (light ridges)
    for a, b in (((22, 58), (60, 66)), ((60, 66), (98, 44)), ((60, 66), (64, 102))):
        for t in range(40):
            x = a[0] + (b[0] - a[0]) * t / 40
            y = a[1] + (b[1] - a[1]) * t / 40
            if (int(x), int(y)) in ic.p:
                ic.put(x, y, "rock", 5)
    # native copper: a branching (dendritic) mass with polished highlights
    def branch(x, y, ang, n, w, depth):
        for i in range(n):
            ang += 0.28 * math.sin(i * 1.3 + x * 0.1)
            x += math.cos(ang) * 1.3
            y += math.sin(ang) * 1.3
            for dx in range(-w, w + 1):
                for dy in range(-w, w + 1):
                    if dx * dx + dy * dy <= w * w and (int(x + dx), int(y + dy)) in ic.p:
                        k = -dx * 0.6 - dy * 0.8
                        ic.put(x + dx, y + dy, "cu", 3 + (1 if k > 0.6 else 0) - (1 if k < -0.6 else 0))
            if (int(x), int(y - w)) in ic.p:
                ic.put(x, y - w, "cu", 5 if i % 3 == 0 else 4)
            if depth and i % 6 == 4:
                branch(x, y, ang + (1.1 if i % 12 == 4 else -1.1), n // 2, max(1, w - 1), depth - 1)

    branch(28, 86, -0.55, 30, 2, 2)
    branch(58, 96, -1.4, 26, 2, 2)
    branch(84, 82, -2.3, 24, 2, 2)
    # milky quartz crystals in the matrix, lit faces up-left
    for (qx, qy) in ((40, 58), (44, 60), (92, 68), (95, 70)):
        for k in range(4):
            for j in range(-(k // 2), k // 2 + 1):
                if (qx + j, qy + k) in ic.p:
                    ic.put(qx + j, qy + k, "ceram", 3 if j < 0 else (2 if j == 0 else 1))
        ic.put(qx, qy, "ceram", 4)
    # green malachite crust, dithered
    for y in range(34, 106):
        for x in range(12, 116):
            if (x, y) in ic.p and ic.p[(x, y)] in R["rock"]:
                v = math.sin(x * 0.21 + y * 0.13) + math.cos(x * 0.07 - y * 0.19)
                if v > 1.25 and (x + y) % 2 == 0:
                    ic.put(x, y, "mala", 2 if v < 1.5 else 3)
    return finish(ic)


def tubes():
    ic = Icon()
    floor_shadow(ic, 64, 112, 30, 6)
    # pins and the key post under the base
    for k in range(8):
        a = math.pi * (0.15 + k * 0.1)
        x = 64 + math.cos(a + math.pi) * 13
        for y in range(106, 112):
            ic.put(x, y, "steel", 5 if k < 4 else 3)
    # black bakelite octal base
    cylinder(ic, 64, 90, 106, 19, 4, "bake", 2)
    for x in range(46, 83):
        ic.put(x, 97, "bake", 1)
    # glass bulb: straight sides, dome top, exhaust tip
    gx0, gx1, gy0, gy1 = 48, 80, 26, 90
    for y in range(gy0 - 10, gy1):
        for x in range(gx0, gx1 + 1):
            u = (x + 0.5 - 64) / 16
            if y < gy0:
                if u * u + ((y - gy0) / 10) ** 2 > 1:
                    continue
            if abs(u) > 1:
                continue
            ic.put(x, y, "glassb", 1 if abs(u) < 0.85 else 2)
    for y in range(gy0 - 15, gy0 - 9):
        ic.put(64, y, "glassb", 3)
        ic.put(65, y, "glassb", 2)
    # getter flash: silver mirror inside the dome
    for y in range(gy0 - 8, gy0 + 6):
        for x in range(gx0 + 2, gx1 - 1):
            u = (x + 0.5 - 64) / 15
            if abs(u) <= 1 and (u * u + ((y - gy0) / 9) ** 2 <= 1 or y >= gy0):
                ic.put(x, y, "steel", 5 if u < -0.3 else (4 if u < 0.4 else 3))
    # mica spacers, support rods, the plate
    for my in (40, 80):
        ellipse(ic, 64, my, 13, 3, "mica", 2, shade=False)
        ic.put(56, my - 1, "mica", 3)
    for rx in (54, 74):
        for y in range(38, 86):
            ic.put(rx, y, "steel", 4 if rx < 64 else 3)
    for y in range(44, 78):
        for x in range(57, 72):
            s = 3 if x < 61 else (2 if x < 68 else 1)
            if (y - 44) % 8 == 0:
                s = 1
            ic.put(x, y, "steel", s)
    for y in range(52, 72, 6):                       # slots in the plate
        for x in range(60, 69):
            ic.put(x, y, "ink", 1)
    for x in range(61, 68):                          # heater glow through the slots
        ic.put(x, 76, "glow", 2)
        ic.put(x, 77, "glow", 1)
    ic.put(64, 76, "glow", 3)
    # glass highlights: a long streak on the left, a short one on the right
    for y in range(gy0 - 4, gy1 - 4):
        ic.put(51, y, "glassb", 5 if y % 9 else 4)
        ic.put(52, y, "glassb", 4)
    for y in range(gy0 + 10, gy0 + 30):
        ic.put(77, y, "glassb", 4)
    return finish(ic)


def transistors():
    ic = Icon()
    floor_shadow(ic, 64, 112, 26, 5)
    # three leads in a line, tinned, fanning a little at the ends
    for k, dx in enumerate((-8, 0, 8)):
        for i in range(40):
            y = 70 + i
            x = 64 + dx + (dx // 4 if i > 28 else 0)
            ic.put(x, y, "steel", 5 if k == 0 else 4)
            ic.put(x + 1, y, "steel", 3 if k < 2 else 2)
    # glass-sealed header: green-grey glass with three metal eyelets
    cylinder(ic, 64, 64, 70, 24, 6, "glassb", 2, cap=False)
    for dx in (-8, 0, 8):
        ellipse(ic, 64 + dx, 69, 2, 1.2, "steel", 4, shade=False)
    # rim flange
    cylinder(ic, 64, 60, 64, 27, 7, "steel", 3, cap=True, cap_step=1)
    # the can
    cylinder(ic, 64, 26, 60, 22, 6, "steel", 3, cap=True, cap_step=2)
    for x in range(50, 58):                          # brushed highlight band
        for y in range(30, 58):
            if (x + y) % 3 == 0:
                ic.put(x, y, "steel", 6)
    # the collector's red dot on the can
    ellipse(ic, 78, 48, 3, 3, "red", 2, shade=False)
    ic.put(77, 47, "red", 3)
    # seam line at the crimp
    for x in range(42, 87):
        if (x, 58) in ic.p:
            ic.put(x, 58, "steel", 1)
    return finish(ic)


def dip_package(ic, x0, y0, length, depth, pins, body, base, lid=None):
    """A dual in-line package in a three-quarter view: the body as a low box,
    leads along the front and back edges bending down to the floor."""
    h = 8
    # back row of leads (seen behind)
    for p in range(pins // 2):
        lx = x0 + 5 + depth // 2 + p * ((length - 10) / (pins // 2 - 1))
        for y in range(y0 - depth + 2, y0 - depth + 10):
            ic.put(lx, y, "steel", 3)
            ic.put(lx + 1, y, "steel", 2)
    box3(ic, x0, y0, length, h, depth, body, base)
    # front leads: out, then down
    for p in range(pins // 2):
        lx = int(x0 + 5 + p * ((length - 10) / (pins // 2 - 1)))
        for x in range(lx, lx + 3):
            ic.put(x, y0 + h - 2, "steel", 5 if x == lx else 4)
            for y in range(y0 + h - 1, y0 + h + 9):
                ic.put(x, y, "steel", 5 if x == lx else (4 if x == lx + 1 else 2))
    # pin-1 notch at the left end of the top, and the dot
    for k in range(4, depth - 3):
        ic.put(x0 + k + 1, y0 - 1 - k, body, base)
    ellipse(ic, x0 + depth // 2 + 8, y0 - depth + 6, 2, 1.5, body, base - 1, shade=False)
    if lid:
        lid(ic)


def ics():
    ic = Icon()
    floor_shadow(ic, 64, 96, 54, 9)
    x0, y0, L, D = 12, 80, 92, 26
    dip_package(ic, x0, y0, L, D, 14, "case", 2)
    # glass seal line between the two ceramic halves
    for x in range(x0, x0 + L):
        ic.put(x, y0 + 3, "glassb", 3)
    for k in range(D):
        ic.put(x0 + L + k, y0 + 3 - k, "glassb", 2)
    # where the leads leave the body: the lead frame shows a little
    for p in range(7):
        lx = int(x0 + 5 + p * ((L - 10) / 6))
        for x in range(lx, lx + 3):
            ic.put(x, y0 + 6, "gold", 2)
    return finish(ic)


def cpu():
    ic = Icon()
    floor_shadow(ic, 64, 96, 54, 9)
    x0, y0, L, D = 14, 78, 88, 24

    def lid(ic2):
        # gold lid square over the die, set into the middle of the top
        cx0 = x0 + 34
        for k in range(4, 18):
            for xx in range(cx0 + k // 2, cx0 + 22 + k // 2):
                s = 3 if k > 6 else 4
                if xx == cx0 + k // 2:
                    s = 4
                if k == 4 or xx == cx0 + 21 + k // 2:
                    s = 1
                ic2.put(xx, y0 - 1 - k, "gold", s)
        ic2.put(cx0 + 6, y0 - 12, "gold", 4)
        ic2.put(cx0 + 8, y0 - 14, "gold", 4)
        # grey bands across the white ceramic (no lettering)
        for k in (3, D - 4):
            for xx in range(x0 + k // 2, x0 + L + k // 2):
                # keep each band on the top face (left edge x0 + k): the back band
                # (k = D - 4) used to run past it and stick out left of the package
                if not (cx0 - 2 + k // 2 <= xx <= cx0 + 24 + k // 2) and xx >= x0 + k:
                    ic2.put(xx, y0 - 1 - k, "ceram", 2)

    dip_package(ic, x0, y0, L, D, 16, "ceram", 3, lid)
    for x in range(x0, x0 + L):                   # the two ceramic layers' seal
        ic.put(x, y0 + 4, "case", 3)
    for k in range(D):
        ic.put(x0 + L + k, y0 + 4 - k, "case", 2)
    # gold-plated leads instead of tinned
    for (x, y), c in list(ic.p.items()):
        if c in R["steel"] and y > y0 - D:
            ic.put(x, y, "gold", min(4, R["steel"].index(c) - 1))
    return finish(ic)


def homepc():
    ic = Icon()
    floor_shadow(ic, 64, 110, 56, 7)
    # sloped base with the keyboard
    for y in range(76, 106):
        t = (y - 76) / 30
        x0 = int(10 + (1 - t) * 6)
        for x in range(x0, 118 - int((1 - t) * 6)):
            s = 3 if y < 80 else 2
            if x == x0:
                s = 4
            ic.put(x, y, "petg", s)
    for x in range(10, 118):
        ic.put(x, 106, "petg", 1)
        ic.put(x, 107, "petg", 0)
    # small square keys in a grid, and the cassette deck on the left
    for r in range(5):
        for k in range(11):
            kx = 42 + k * 6 - (4 - r)
            ky = 80 + r * 5
            for y in range(ky, ky + 3):
                for x in range(kx, kx + 4):
                    ic.put(x, y, "bake", 3 if y == ky else 2)
            ic.put(kx, ky, "petg", 4)
    for y in range(80, 102):
        for x in range(16, 38):
            fr = y in (80, 101) or x in (16, 37)
            ic.put(x, y, "bake", 2 if fr else 1)
    for y in range(83, 92):
        for x in range(19, 35):
            ic.put(x, y, "ink", 1)
    for cx in (23, 31):
        ellipse(ic, cx, 87, 2.5, 2.5, "petg", 3, shade=False)
    for k in range(4):
        for y in range(95, 99):
            for x in range(19 + k * 4, 22 + k * 4):
                ic.put(x, y, "steel", 4 if y == 95 else 3)
    # the hood with its built-in screen, set back on the base
    hx0, hx1, hy0, hy1 = 24, 104, 18, 76
    for y in range(hy0, hy1):
        for x in range(hx0, hx1):
            s = 3
            if y < hy0 + 3:
                s = 5
            elif x < hx0 + 3:
                s = 4
            elif x > hx1 - 4:
                s = 2
            ic.put(x, y, "petg", s)
    for k in range(6):                               # hood side (depth)
        for y in range(hy0 - k, hy1 - k):
            ic.put(hx1 + k, y, "petg", 1)
    # black bezel and the screen, a lit cursor row (no letters)
    for y in range(hy0 + 6, hy1 - 8):
        for x in range(hx0 + 8, hx1 - 8):
            ic.put(x, y, "bake", 1)
    for y in range(hy0 + 10, hy1 - 12):
        for x in range(hx0 + 12, hx1 - 12):
            u = (x - 64) / 28
            v = (y - 42) / 18
            ic.put(x, y, "phos", 0 if u * u + v * v < 0.9 else 1)
    for r in range(4):
        for x in range(hx0 + 15, hx0 + 15 + [30, 22, 36, 6][r]):
            if (x // 3 + r) % 4:
                ic.put(x, hy0 + 14 + r * 5, "phos", 3)
    for x in range(hx0 + 15, hx0 + 19):
        ic.put(x, hy0 + 34, "phos", 4)
    for y in range(hy0 + 11, hy1 - 14):              # curved glass glint
        ic.put(hx0 + 14, y, "phos", 2)
    return finish(ic)


def gpu():
    ic = Icon()
    floor_shadow(ic, 64, 104, 54, 6)
    # the card face on: bracket on the left, board, gold AGP fingers below
    bx0, bx1, by0, by1 = 22, 118, 34, 92
    for y in range(by0, by1):
        for x in range(bx0, bx1):
            s = 2
            if y == by0 or x == bx1 - 1 and False:
                s = 4
            elif y == by0 + 1:
                s = 3
            elif y >= by1 - 2 or x >= bx1 - 2:
                s = 1
            ic.put(x, y, "pcbg", s)
    for k in range(6):                               # traces
        y = by0 + 6 + k * 9
        for x in range(bx0 + 4, bx1 - 4):
            if (x * 3 + k * 5) % 11 < 5:
                ic.put(x, y, "pcbg", 3)
    for x in range(44, 106):                         # AGP fingers with the key notch
        if 74 <= x <= 76:
            continue
        for y in range(by1, by1 + 7):
            ic.put(x, y, "gold", 3 if x % 2 else 2)
            if y == by1:
                ic.put(x, y, "gold", 4)
    # memory chips round the GPU
    for (mx, my) in ((40, 40), (52, 40), (94, 40), (106, 40), (40, 76), (52, 76), (94, 76), (106, 76)):
        for y in range(my, my + 8):
            for x in range(mx - 4, mx + 5):
                ic.put(x, y, "chip", 2 if y == my else 1)
    # heatsink with fins and a fan over the chip
    for y in range(44, 82):
        for x in range(56, 94):
            s = 3 if (x - 56) % 4 < 2 else 2
            if y == 44:
                s = 5
            ic.put(x, y, "steel", s)
    for y in range(47, 79):
        for x in range(59, 91):
            d = math.hypot(x + 0.5 - 75, y + 0.5 - 63)
            if d <= 15:
                a = math.atan2(y - 63, x - 75)
                blade = int((a + math.pi + d * 0.06) * 7 / math.pi) % 2
                s = 1 if d > 14 else (2 if blade else 3)
                if d < 4:
                    s = 4 if d < 2.5 else 2
                ic.put(x, y, "case", s + (1 if (x < 75 and y < 63) else 0))
    # capacitors
    for cx in (34, 112):
        cylinder(ic, cx, 56, 64, 3, 1.5, "blue", 2)
    # the bracket and its 15-pin monitor port
    for y in range(24, 110):
        for x in range(10, 22):
            s = 4 if x < 13 else (3 if x < 19 else 2)
            if y == 24:
                s = 5
            ic.put(x, y, "steel", s)
    for y in range(54, 70):
        w = 3 if y < 56 or y > 67 else 4
        for x in range(16 - w, 17 + w):
            ic.put(x, y, "blue", 2 if (y + x) % 3 else 1)
    for y in range(57, 67, 3):
        for x in range(14, 19, 2):
            ic.put(x, y, "ink", 0)
    return finish(ic)


def rgb():
    ic = Icon()
    floor_shadow(ic, 66, 114, 50, 6)
    # a mid tower in a three-quarter view: glass side facing us, front to the right
    sx0, sx1, sy0, sy1 = 18, 86, 14, 108
    D = 22
    for y in range(sy0, sy1):
        for x in range(sx0, sx1):
            fr = x < sx0 + 3 or x > sx1 - 4 or y < sy0 + 3 or y > sy1 - 4
            ic.put(x, y, "case", 2 if fr else 0)
    for k in range(D):                               # front panel going back to the right
        for y in range(sy0 - k // 2, sy1 - k // 2):
            ic.put(sx1 + k, y, "case", 3 if k > 1 else 4)
    for k in range(D):                               # top
        for x in range(sx0 + k, sx1 + k):
            ic.put(x, sy0 - 1 - k // 2, "case", 4)
    # three ring-lit front fans on the front panel (seen at an angle)
    hues = ["magenta", "cyan", "blue"]
    for i, hue in enumerate(hues):
        cy = sy0 + 18 + i * 28
        for y in range(cy - 11, cy + 12):
            for x in range(sx1 + 2, sx1 + D - 1):
                k = x - sx1
                u = (k - D / 2) / (D / 2 - 1)
                v = (y + k / 2 - cy) / 11
                d = math.hypot(u, v)
                if 0.78 <= d <= 1.0:
                    ic.put(x, y - k // 2 + k // 2, hue, 3 if (x + y) % 2 else 4)
                elif d < 0.78:
                    ic.put(x, y, "case", 1 if d > 0.25 else 2)
    # inside, through the glass: graphics card with a light strip
    for y in range(62, 76):
        for x in range(sx0 + 6, sx1 - 8):
            ic.put(x, y, "case", 3 if y == 62 else 2)
    for x in range(sx0 + 10, sx1 - 14):
        ic.put(x, 64, "magenta", 3 if x % 2 else 4)
    for fx in (34, 58):
        for y in range(66, 75):
            for x in range(fx - 6, fx + 7):
                if math.hypot(x - fx, (y - 70) * 1.3) < 6:
                    ic.put(x, y, "case", 1)
    # tower cooler and lit memory sticks
    for y in range(26, 50):
        for x in range(40, 56):
            ic.put(x, y, "steel", 4 if (y - 26) % 3 == 0 else 2)
    for k in range(4):
        for y in range(24, 46):
            hue = ["lime", "cyan", "magenta", "blue"][k]
            ic.put(60 + k * 4, y, "case", 3)
            ic.put(61 + k * 4, y, "case", 2)
            if y < 27:
                ic.put(60 + k * 4, y, hue, 4)
                ic.put(61 + k * 4, y, hue, 3)
    # the motherboard behind, PSU shroud at the bottom
    for y in range(80, sy1 - 4):
        for x in range(sx0 + 4, sx1 - 4):
            ic.put(x, y, "case", 2 if y > 81 else 3)
    for x in range(sx0 + 6, sx1 - 6):
        ic.put(x, sy1 - 6, "cyan", 2 if x % 2 else 3)
    # glass reflection streaks across the side
    for i in range(30):
        for t in (0, 1):
            x = sx0 + 8 + i + t
            y = sy0 + 4 + i * 2
            if (x, y) in ic.p:
                ic.raw(x, y, R["glassb"][4] if t == 0 else R["glassb"][3])
    return finish(ic)


def quantum():
    ic = Icon()
    floor_shadow(ic, 64, 120, 28, 4)
    stages = [(16, 46), (36, 40), (56, 33), (74, 26), (90, 20)]
    # coaxial lines running down between the stages in a ring (back ones
    # darker, drawn first), with a coil in each run
    for k, (ya, ra) in enumerate(stages[:-1]):
        yb, rb = stages[k + 1]
        for j in range(10):
            a = j / 10 * 2 * math.pi + k * 0.3
            front = math.sin(a) > 0
            for y in range(ya + 1, yb):
                t = (y - ya) / (yb - ya)
                r = ra * 0.8 * (1 - t) + rb * 0.8 * t
                x = 64 + math.cos(a) * r
                if 0.35 < t < 0.6 and j % 3 == 0:
                    x += math.sin(t * 40) * 2          # a coil
                if front:
                    ic.put(x, y, "steel", 5 if math.cos(a) < 0 else 4)
                elif (x, y) not in ic.p:
                    ic.put(x, y, "blue", 1)
        for y in range(ya, yb):                        # the central column
            ic.put(63, y, "gold", 2)
            ic.put(64, y, "gold", 3)
            ic.put(65, y, "gold", 1)
    for y, r in stages:
        ry = max(3, r * 0.16)
        ellipse(ic, 64, y + 2, r, ry, "gold", 1, shade=False)      # plate edge
        ellipse(ic, 64, y, r, ry, "gold", 3, shade=True)            # plate top
        for x in range(int(64 - r * 0.7), int(64 - r * 0.15)):
            ic.put(x, int(y - ry * 0.4), "gold", 5)
        for j in range(10):                                         # cable feedthroughs
            a = j / 10 * 2 * math.pi
            if math.sin(a) > 0:
                ic.put(64 + math.cos(a) * r * 0.8, y + 1, "steel", 2)
    # copper attenuators and silver filters on the lines at each stage
    for y, r in stages[1:]:
        for j in range(5):
            a = j / 5 * 2 * math.pi + 0.4
            if math.sin(a) > 0:
                ax = int(64 + math.cos(a) * r * 0.8)
                for yy in range(y - 4, y):
                    for xx in range(ax - 1, ax + 2):
                        ic.put(xx, yy, "cu" if j % 2 else "steel", 4 if xx == ax - 1 else 3)
    # the mixing chamber and the chip mount at the bottom
    cylinder(ic, 64, 96, 108, 9, 2, "gold", 2)
    for y in range(108, 116):
        for x in range(57, 72):
            ic.put(x, y, "copper", 2 if x < 64 else 1)
    for y in range(110, 114):
        for x in range(61, 68):
            ic.put(x, y, "chip", 1)
    ic.put(62, 110, "cyan", 3)
    # it hangs from the frame above
    for x in range(8, 120):
        ic.put(x, 4, "steel", 3)
        ic.put(x, 5, "steel", 2)
    for y in range(6, 15):
        ic.put(40, y, "steel", 4)
        ic.put(88, y, "steel", 3)
    return finish(ic)


ICONS = {
    "punchcards": punchcards, "copper": copper, "tubes": tubes, "transistors": transistors, "ics": ics,
    "cpu": cpu, "homepc": homepc, "gpu": gpu, "rgb": rgb, "quantum": quantum,
}


MAX_COLOURS = 64


def cap_colours(im, limit=MAX_COLOURS):
    """Keep an icon inside the richness benchmark's top end: the rarest
    colours fold into the nearest kept one (no new colours are made)."""
    cols = sorted(im.getcolors(4096), reverse=True)
    if len(cols) <= limit:
        return im
    keep = [c for _, c in cols[:limit]]
    fold = {}
    for _, c in cols[limit:]:
        fold[c] = min(keep, key=lambda k: sum((a - b) ** 2 for a, b in zip(k, c)))
    px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            c = px[x, y]
            if c in fold:
                px[x, y] = fold[c]
    return im


def main(outdir):
    for name, fn in ICONS.items():
        save_small(cap_colours(fn()), os.path.join(outdir, f"{name}.png"))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "public", "icons"))
