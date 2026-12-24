"""HQ rooms v5, pure 32-bit SotN standard (owner's master rules, Dec 7, 2026).

Modular kit: each room is one static 360x200 shell plus transparent prop
layers at fixed anchors inside the phone crop (rows 76-167), chosen by game
state (Drive rules, section 5).

- Palette-locked: every pixel comes from the hand-picked ramps below.
- Light is discrete: a light map is quantised into 4 levels with a 4x4 Bayer
  dither, and each surface moves along its own ramp. No smooth gradient, no
  glow, no vignette.
- Figures are 40-52 px tall, built from posed body parts and finished by hand.
- No text, logos or brands anywhere.

Usage: python3 hq_rooms_v5.py <outdir>
Writes <outdir>/kit/<room>/{shell.png, <layer>.png}, <outdir>/kit/manifest.json
and the review mockups.
"""
import json
import math
import os
import sys

from PIL import Image

W, H = 360, 200
FL = 164          # floor line: feet stand on row FL-1
CROP = (76, 168)  # rows the phone card shows

# ---------------------------------------------------------------- palette
# Dark to light. Big surfaces run cold-dark to warm-light, so only lamp-lit
# pixels get warm (chiaroscuro without any tint pass).
R = {
    "ink":    [(11, 13, 20), (18, 22, 34), (26, 32, 48)],
    "block":  [(12, 15, 24), (20, 26, 40), (31, 39, 58), (46, 55, 76), (70, 74, 88), (104, 98, 98), (146, 128, 110)],
    "teal":   [(9, 20, 24), (18, 40, 42), (29, 59, 58), (44, 82, 76), (70, 110, 96), (108, 140, 110)],
    "floor":  [(10, 12, 18), (17, 21, 31), (27, 32, 45), (40, 45, 58), (60, 62, 70), (92, 86, 82), (130, 116, 98)],
    "steel":  [(14, 16, 26), (28, 32, 48), (48, 54, 74), (76, 84, 104), (116, 122, 136), (168, 170, 172), (222, 218, 204)],
    "rack":   [(30, 12, 16), (64, 24, 22), (104, 42, 28), (146, 70, 36), (186, 108, 52), (222, 152, 84)],
    "wood":   [(26, 14, 14), (54, 30, 22), (88, 54, 32), (126, 84, 46), (166, 120, 68), (204, 164, 104), (232, 204, 150)],
    "card":   [(36, 22, 18), (70, 46, 30), (106, 76, 46), (144, 108, 66), (180, 144, 94), (210, 180, 128)],
    "drum":   [(14, 20, 24), (28, 40, 42), (46, 64, 62), (70, 92, 84), (102, 124, 108), (146, 160, 132)],
    "rust":   [(40, 16, 14), (80, 34, 20), (124, 60, 30), (164, 94, 48)],
    "yellow": [(44, 24, 12), (98, 58, 14), (156, 104, 18), (204, 150, 34), (236, 196, 84), (250, 232, 160)],
    "amber":  [(84, 36, 12), (160, 80, 20), (226, 142, 40), (250, 200, 96), (255, 240, 190)],
    "skin":   [(52, 24, 26), (100, 50, 42), (152, 90, 64), (196, 134, 96), (226, 176, 134)],
    "hair":   [(12, 10, 16), (28, 22, 28), (50, 38, 36), (78, 58, 46)],
    "vest":   [(44, 44, 10), (96, 104, 16), (152, 166, 30), (198, 210, 70), (230, 236, 140)],
    "refl":   [(70, 72, 78), (132, 134, 136), (190, 190, 182), (236, 234, 220)],
    "navy":   [(12, 14, 30), (24, 30, 56), (40, 50, 86), (62, 76, 118), (92, 106, 146)],
    "trou":   [(14, 14, 20), (28, 28, 38), (46, 46, 58), (68, 68, 82), (96, 94, 106)],
    "boot":   [(18, 12, 12), (40, 26, 22), (66, 44, 34), (96, 68, 50)],
    "paper":  [(88, 84, 80), (140, 134, 122), (192, 184, 164), (232, 224, 200)],
    "cat":    [(48, 18, 14), (106, 46, 22), (166, 88, 38), (214, 138, 70), (242, 190, 126)],
    "glass":  [(16, 26, 36), (34, 58, 72), (64, 98, 110), (110, 150, 154), (176, 208, 200), (230, 244, 232)],
    "copper": [(38, 14, 12), (86, 36, 22), (140, 68, 34), (190, 108, 56), (228, 160, 102), (252, 214, 168)],
    "brick":  [(30, 22, 30), (58, 44, 48), (94, 76, 72), (134, 112, 96), (172, 150, 122), (204, 186, 152), (230, 216, 182)],
    "soot":   [(14, 12, 16), (26, 22, 26), (40, 34, 38), (58, 50, 52)],
    "iron":   [(14, 12, 18), (28, 24, 32), (46, 40, 48), (70, 62, 66), (104, 92, 88), (150, 132, 114), (200, 178, 140)],
    "fire":   [(70, 12, 10), (146, 34, 12), (214, 84, 20), (246, 150, 44), (255, 214, 110), (255, 246, 210)],
    "leather": [(30, 16, 14), (60, 34, 24), (94, 58, 36), (130, 88, 54), (166, 120, 76)],
    "sand":   [(58, 44, 32), (100, 80, 54), (146, 120, 82), (188, 160, 114), (220, 198, 152)],
    "brass":  [(46, 26, 12), (96, 62, 20), (150, 108, 34), (198, 156, 58), (236, 206, 110), (252, 240, 180)],
    "beige":  [(38, 32, 34), (80, 70, 64), (128, 116, 100), (172, 160, 138), (208, 198, 174), (234, 228, 206)],
    "phos":   [(6, 26, 16), (16, 64, 34), (34, 124, 58), (84, 196, 96), (176, 248, 166)],
    "panel":  [(14, 18, 30), (26, 34, 54), (42, 54, 82), (64, 80, 112), (96, 112, 140), (140, 152, 172)],
    "daylit": [(40, 52, 66), (70, 88, 104), (110, 128, 140), (156, 170, 176), (204, 212, 210)],
}
COLOR = {}
for _m, _r in R.items():
    for _i, _c in enumerate(_r):
        COLOR.setdefault(_c, (_m, _i))

BAYER = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]


def bayer(x, y):
    return (BAYER[y & 3][x & 3] + 0.5) / 16


def h32(*a):
    """Deterministic hash in [0, 1) for texture decisions."""
    v = 2166136261
    for n in a:
        v = ((v ^ (int(n) & 0xFFFFFFFF)) * 16777619) & 0xFFFFFFFF
    v ^= v >> 13
    v = (v * 1274126177) & 0xFFFFFFFF
    return (v & 0xFFFFFF) / 0x1000000


# ---------------------------------------------------------------- light
class Light:
    """Lamps are cones (amber) or panes (daylight); the sum is quantised to
    levels 0-3 with Bayer dither, so falloff is stepped bands."""

    def __init__(self, ambient=0.0):
        self.ambient = ambient
        self.cones = []   # (x, y, rx, ry, strength)
        self.rects = []   # (x0, y0, x1, y1, strength, slant)

    def cone(self, x, y, rx, ry, s=1.0):
        self.cones.append((x, y, rx, ry, s))
        return self

    def radial(self, x, y, r, s=1.0, squash=1.0):
        """A round source (a firebox): light falls off the same every way."""
        self.cones.append((x, y, r, -r * squash, s))
        return self

    def rect(self, x0, y0, x1, y1, s=0.5, slant=0.0):
        self.rects.append((x0, y0, x1, y1, s, slant))
        return self

    def intensity(self, x, y):
        v = self.ambient
        for lx, ly, rx, ry, s in self.cones:
            if ry < 0:
                d = math.hypot((x - lx) / rx, (y - ly) / -ry)
                if d < 1:
                    v += s * (1 - d) ** 1.4
                continue
            dy = (y - ly) / ry
            if dy < -0.15:
                dy *= 3.0   # little light above the lamp
            # the cone widens as it falls
            spread = rx * (0.55 + 0.45 * max(0.0, min(1.0, dy)))
            d = math.hypot((x - lx) / spread, dy)
            if d < 1:
                v += s * (1 - d) ** 1.6
        for x0, y0, x1, y1, s, slant in self.rects:
            xs = x - slant * (y - y0)
            if x0 <= xs < x1 and y0 <= y < y1:
                v += s
        return v

    def build(self):
        lv = [[0] * W for _ in range(H)]
        for y in range(H):
            for x in range(W):
                lv[y][x] = max(0, min(3, int(self.intensity(x, y) * 3 + bayer(x, y))))
        return lv


# ---------------------------------------------------------------- cells
class Cells:
    """A sprite or room in material cells: (mat, step, fixed). fixed cells
    don't take light (outlines, emitters). SH marks a cast-shadow cell."""

    def __init__(self):
        self.c = {}

    def put(self, x, y, mat, step, fixed=False):
        n = len(R[mat]) - 1
        self.c[(int(x), int(y))] = (mat, max(0, min(n, int(step))), fixed)

    def get(self, x, y):
        return self.c.get((x, y))

    def shadow(self, x, y, depth=2):
        if (x, y) not in self.c:
            self.c[(int(x), int(y))] = ("SH", depth, True)

    def rect(self, x0, y0, x1, y1, mat, step, fixed=False):
        for y in range(y0, y1):
            for x in range(x0, x1):
                self.put(x, y, mat, step, fixed)

    def box(self, x0, y0, x1, y1, mat, face=3, bevel=True):
        """A bevelled block: lit top and left edges, dark right and bottom."""
        for y in range(y0, y1):
            for x in range(x0, x1):
                s = face
                if bevel:
                    if y == y0:
                        s = face + 2
                    elif x == x0 or y == y0 + 1:
                        s = face + 1
                    elif x == x1 - 1 or y == y1 - 1:
                        s = face - 1
                self.put(x, y, mat, s)

    def outline(self, top_step=1):
        """Outline outside the shape in each neighbour's darkest step; on the
        lit (top/left) side one step lighter: selective outlining."""
        add = {}
        for (x, y), (m, s, f) in self.c.items():
            if m == "SH":
                continue
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                q = (x + dx, y + dy)
                if q in self.c and self.c[q][0] != "SH":
                    continue
                step = 0 if (dx > 0 or dy > 0) else min(top_step, len(R[m]) - 1)
                if q not in add or step < add[q][1]:
                    add[q] = (m, step, True)
        for q, v in add.items():
            if q not in self.c or self.c[q][0] == "SH":
                self.c[q] = v
        return self

    def bounds(self):
        xs = [p[0] for p in self.c]
        ys = [p[1] for p in self.c]
        return min(xs), min(ys), max(xs) + 1, max(ys) + 1

    def flip(self):
        x0, _, x1, _ = self.bounds()
        out = Cells()
        out.c = {(x0 + x1 - 1 - x, y): v for (x, y), v in self.c.items()}
        return out

    def drop_shadow(self, floor_y, length=6, dx=1):
        """Contact shadow on the floor: dithered, falls to the lower right."""
        xs = [x for (x, y), v in self.c.items() if v[0] != "SH" and y >= floor_y - 2]
        if not xs:
            return self
        a, b = min(xs), max(xs)
        for i, y in enumerate(range(floor_y, floor_y + 3)):
            for x in range(a + dx + i, b + length - i):
                if i == 2 and (x + y) % 2:
                    continue
                self.shadow(x, y, 2 if i < 2 else 1)
        return self


def thick(cells, p, q, w, mat, step, L=(-0.6, -0.8)):
    """A capsule from p to q, width w, shaded by its surface normal against a
    top-left light."""
    (x0, y0), (x1, y1) = p, q
    r = w / 2
    for y in range(int(min(y0, y1) - r - 1), int(max(y0, y1) + r + 2)):
        for x in range(int(min(x0, x1) - r - 1), int(max(x0, x1) + r + 2)):
            px, py = x + 0.5, y + 0.5
            vx, vy = x1 - x0, y1 - y0
            ll = vx * vx + vy * vy
            t = 0 if ll == 0 else max(0, min(1, ((px - x0) * vx + (py - y0) * vy) / ll))
            cx, cy = x0 + t * vx, y0 + t * vy
            d = math.hypot(px - cx, py - cy)
            if d <= r:
                nx, ny = (px - cx) / max(r, 0.01), (py - cy) / max(r, 0.01)
                sh = -(nx * L[0] + ny * L[1])
                cells.put(x, y, mat, step + (1 if sh < -0.35 else (-1 if sh > 0.45 else 0)))


def oval(cells, cx, cy, rx, ry, mat, step):
    for y in range(int(cy - ry - 1), int(cy + ry + 2)):
        for x in range(int(cx - rx - 1), int(cx + rx + 2)):
            nx, ny = (x + 0.5 - cx) / rx, (y + 0.5 - cy) / ry
            if nx * nx + ny * ny <= 1:
                sh = nx * 0.6 + ny * 0.8
                cells.put(x, y, mat, step + (1 if sh < -0.4 else (-1 if sh > 0.5 else 0)))


# ---------------------------------------------------------------- render
def render(cells, light, base=None, fire=None):
    """Cells to an RGBA image. Light levels move unfixed cells along their
    ramp (-1..+2). Shadow cells darken whatever is in `base` there."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    px = im.load()
    bpx = base.load() if base is not None else None
    for (x, y), (m, s, f) in cells.c.items():
        if not (0 <= x < W and 0 <= y < H):
            continue
        if m == "SH":
            if bpx is None:
                continue
            under = bpx[x, y][:3]
            bm, bs = COLOR.get(under, ("ink", 1))
            px[x, y] = R[bm][max(0, bs - s)] + (255,)
            continue
        n = len(R[m]) - 1
        if not f:
            lv = light[y][x]
            if fire is not None:
                lv = max(lv, fire[y][x])
            s = s + lv - 1
            s = max(1 if cells.get(x, y)[1] > 0 else 0, min(n, s))
        px[x, y] = R[m][s] + (255,)
    return im


def place(room, sprite, ax, ay):
    """Copy a sprite (local coords) into room coords at anchor ax, ay."""
    out = Cells()
    for (x, y), v in sprite.c.items():
        out.c[(x + ax, y + ay)] = v
    return out


# ---------------------------------------------------------------- figures
def figure(kind, facing=1, pose=0):
    """A 44-48 px worker built from posed parts, then finished by hand.
    kind: 'clipboard' (B2 logistics, hi-vis) or 'kiln' (1F, apron, gauntlets,
    tongs). Local origin: feet on row 46, body centred near x=12.

    pose (animation frames, Dec 17, 2026; 0 is the still picture):
    clipboard 1 = looks up from the board, 2 = pencil stroke;
    kiln 1-3 = the tongs and gauntlets push 1-3 px further into the fire."""
    c = Cells()
    cx = 12
    if kind in ("clipboard", "tech"):
        shirt, legs = ("navy", 2), ("trou", 2)
        # back arm (holding the board's lower edge)
        thick(c, (cx + 4.5, 13), (cx + 5.5, 20), 3.2, *shirt)
        thick(c, (cx + 5.5, 20), (cx + 1.5, 22.5), 3.0, *shirt)
        # legs, a relaxed stance
        thick(c, (cx - 2, 27), (cx - 2.8, 42), 4.6, *legs)
        thick(c, (cx + 2.2, 27), (cx + 3.4, 42), 4.6, *legs)
        for bx in (cx - 3, cx + 3.6):
            thick(c, (bx - 1.6, 43.5), (bx + 2.2, 43.5), 3.6, "boot", 2)
        # torso
        for y in range(10, 28):
            t = (y - 10) / 17
            half = 6.2 - 1.6 * t if y > 11 else 5.0
            for x in range(int(cx - half), int(cx + half) + 1):
                nx = (x + 0.5 - cx) / half
                c.put(x, y, "navy", 2 + (1 if nx < -0.45 else (-1 if nx > 0.5 else 0)))
        if kind == "clipboard":
            # hi-vis vest over the torso, open at the front
            for y in range(11, 26):
                t = (y - 11) / 14
                half = 5.6 - 1.4 * t
                for x in range(int(cx - half), int(cx + half) + 1):
                    if abs(x + 0.5 - cx) < 1.0 and y > 13:
                        continue
                    nx = (x + 0.5 - cx) / half
                    c.put(x, y, "vest", 2 + (1 if nx < -0.4 else (-1 if nx > 0.5 else 0)))
            for y in (18, 19, 23):
                for x in range(cx - 5, cx + 6):
                    p = c.get(x, y)
                    if p and p[0] == "vest":
                        c.put(x, y, "refl", 2 if x < cx else 1)
            # belt
            for x in range(cx - 5, cx + 5):
                c.put(x, 26, "leather", 1 if x > cx + 1 else 2)
            c.put(cx - 1, 26, "brass", 3)
        else:
            # grey lab coat to the knees, open over a dark tie
            for y in range(11, 35):
                t = (y - 11) / 23
                half = 6.0 - 0.6 * t if y < 27 else 5.6 + (y - 27) * 0.12
                for x in range(int(cx - half), int(cx + half) + 1):
                    nx = (x + 0.5 - cx) / half
                    if abs(x + 0.5 - cx) < 1.0 and 12 < y < 27:
                        c.put(x, y, "navy", 1)
                        continue
                    st = 2 + (1 if nx < -0.4 else (-1 if nx > 0.5 else 0))
                    if y == 34 or (abs(x + 0.5 - cx) < 1.5 and y >= 27):
                        st = 1
                    c.put(x, y, "paper", st)
            c.put(cx - 4, 16, "paper", 1)        # breast pocket and a pen
            c.put(cx - 3, 16, "paper", 1)
            c.put(cx - 3, 15, "navy", 3)
        # head, looking down at the board
        oval(c, cx - 0.2, 6.2, 3.3, 3.9, "skin", 3)
        for x in range(cx - 3, cx + 3):      # neck
            c.put(x, 10, "skin", 2)
        if kind == "clipboard":
            # hard hat
            for y, (a, b) in zip(range(0, 5), [(-2, 2), (-3, 3), (-4, 4), (-4, 4), (-5, 5)]):
                for x in range(cx + a, cx + b + 1):
                    nx = (x - cx) / max(1, b)
                    step = 4 if (nx < -0.3 and y < 3) else (3 if nx < 0.4 else 2)
                    if y == 4:
                        step = 2 if x < cx + 3 else 1
                    c.put(x, y, "yellow", step)
            c.put(cx - 2, 1, "yellow", 5)
        else:
            # short side-parted hair
            for y, (a, b) in zip(range(2, 6), [(-2, 2), (-3, 3), (-4, 4), (-4, -2)]):
                for x in range(cx + a, cx + b + 1):
                    c.put(x, y, "hair", 3 if x < cx - 1 and y < 4 else 2)
            c.put(cx + 3, 5, "hair", 1)
            c.put(cx + 3, 4, "hair", 1)
        # face: brow shadow, lowered eyes, ear, mouth
        for x in range(cx - 3, cx + 3):
            c.put(x, 5, "skin", 2)
        eye = 6 if (kind == "clipboard" and pose == 1) else 7
        if eye == 6:
            for x in range(cx - 3, cx + 3):   # brow lifts with the eyes
                c.put(x, 5, "skin", 3)
            c.put(cx - 2, 4, "skin", 2)
        c.put(cx - 2, eye, "hair", 1)
        c.put(cx + 1, eye, "hair", 1)
        c.put(cx + 3, 6, "skin", 2)
        c.put(cx - 1, 9, "skin", 1)
        c.put(cx, 9, "skin", 1)
        c.put(cx - 3, 6, "hair", 2)
        # clipboard held at the chest
        for y in range(15, 24):
            for x in range(cx - 4, cx + 3):
                edge = y in (15, 23) or x in (cx - 4, cx + 2)
                c.put(x, y, "wood", 3 if edge else 2)
        for y in range(16, 23):
            for x in range(cx - 3, cx + 2):
                c.put(x, y, "paper", 3 if (x < cx and y < 19) else 2)
        for y in (17, 19, 21):
            for x in range(cx - 3, cx + 1):
                if (x + y) % 3:
                    c.put(x, y, "paper", 1)
        c.put(cx - 1, 15, "steel", 4)
        c.put(cx, 15, "steel", 3)
        # front arm, hand on the board's edge with a pencil
        thick(c, (cx - 5, 12.5), (cx - 6, 19.5), 3.4, "navy", 3)
        thick(c, (cx - 6, 19.5), (cx - 3.2, 21.5), 3.0, "navy", 3)
        c.put(cx - 3, 21, "skin", 3)
        c.put(cx - 2, 21, "skin", 3)
        c.put(cx - 2, 22, "skin", 2)
        if kind == "clipboard" and pose == 2:
            c.put(cx - 2, 20, "yellow", 4)   # pencil tip a step left: a stroke
            c.put(cx - 1, 19, "yellow", 3)
            c.put(cx - 3, 19, "paper", 1)
            c.put(cx - 2, 19, "paper", 1)
        else:
            c.put(cx - 1, 20, "yellow", 4)
            c.put(cx, 19, "yellow", 3)
    else:  # kiln
        shirt, legs = ("navy", 2), ("trou", 2)
        # back leg braced, front leg forward: leaning into the work
        thick(c, (cx + 2, 27), (cx + 5.5, 42), 4.8, *legs)
        thick(c, (cx - 2, 27), (cx - 5, 42), 4.8, "trou", 3)
        thick(c, (cx + 4.2, 43.5), (cx + 8, 43.5), 3.6, "boot", 2)
        thick(c, (cx - 7.2, 43.5), (cx - 3.4, 43.5), 3.6, "boot", 2)
        # back arm on the tongs
        thick(c, (cx + 3, 13), (cx + 1, 19), 3.4, *shirt)
        thick(c, (cx + 1, 19), (cx - 5, 20.5), 3.2, *shirt)
        # torso, leaning forward a little
        for y in range(10, 28):
            lean = (27 - y) * -0.12
            half = 6.0 - 1.4 * (y - 10) / 17
            for x in range(int(cx + lean - half), int(cx + lean + half) + 1):
                nx = (x + 0.5 - cx - lean) / half
                c.put(x, y, "navy", 2 + (1 if nx < -0.45 else (-1 if nx > 0.5 else 0)))
        # leather apron, bib to the knees
        for y in range(13, 36):
            lean = (27 - y) * -0.12 if y < 28 else 0
            half = 3.6 if y < 18 else (5.4 if y < 28 else 5.8)
            for x in range(int(cx + lean - half), int(cx + lean + half) + 1):
                nx = (x + 0.5 - cx - lean) / half
                s = 2 + (1 if nx < -0.4 else (-1 if nx > 0.5 else 0))
                if y == 35:
                    s = 1
                c.put(x, y, "leather", s)
        for y in range(13, 19):      # neck strap
            c.put(cx - 4 - (18 - y) // 3, y - 2, "leather", 1)
        for y in (24, 30):
            for x in range(cx - 4, cx + 5):
                if (x * 7 + y) % 5 == 0:
                    c.put(x, y, "soot", 2)
        # head in a flat cap, face lit from the fire (left)
        oval(c, cx - 1.2, 6.4, 3.3, 3.9, "skin", 3)
        for x in range(cx - 4, cx + 2):
            c.put(x, 10, "skin", 2)
        for y, (a, b) in zip(range(1, 5), [(-3, 2), (-4, 3), (-5, 3), (-7, 3)]):
            for x in range(cx + a, cx + b + 1):
                c.put(x, y, "trou", 3 if x < cx - 1 else 2)
        c.put(cx - 6, 4, "trou", 1)
        c.put(cx - 3, 7, "hair", 1)
        c.put(cx, 6, "hair", 2)
        c.put(cx + 1, 5, "hair", 2)
        c.put(cx + 1, 6, "hair", 1)
        c.put(cx - 2, 9, "skin", 1)
        c.put(cx - 4, 6, "skin", 4)
        # front arm reaching out, long gauntlet
        thick(c, (cx - 4, 12.5), (cx - 7, 18), 3.4, "navy", 3)
        thick(c, (cx - 7, 18), (cx - 11 - pose, 20), 3.6, "leather", 3)
        thick(c, (cx - 6, 20.5), (cx - 10 - pose, 21.5), 3.2, "leather", 2)
    if kind == "kiln":
        # the tongs, held out toward the firebox (to the left)
        for i in range(0, 15):
            x = cx - 12 - i - pose
            y = 20 + i * 0.32
            c.put(x, round(y), "steel", 4 if i % 4 else 5)
            c.put(x, round(y) + 1, "steel", 2)
        c.put(cx - 27 - pose, 25, "steel", 3)
        c.put(cx - 27 - pose, 24, "steel", 4)
    c.outline()
    if facing < 0:
        c = c.flip()
    return c


def sleeping_cat(tail=0):
    """Orange tabby, a curled loaf, tail round the front, head on paws.
    tail 1-2: the tip lifts and curls (a dreaming twitch); 0 is the still."""
    rows = [
        "....3344....",
        "..23444443..",
        ".2343434432.",
        "23443344343.",
        "2232223322221",
        ".122112112211",
        "..1111111111.",
    ]
    c = Cells()
    for y, r in enumerate(rows):
        for x, ch in enumerate(r):
            if ch.isdigit():
                c.put(x, y, "cat", int(ch))
    # ears and closed eye on the head (left end)
    c.put(1, 2, "cat", 4)
    c.put(0, 3, "cat", 3)
    c.put(1, 1, "cat", 3)
    c.put(2, 4, "ink", 1)
    c.put(3, 4, "cat", 1)
    # stripes
    for x in (5, 8):
        c.put(x, 2, "cat", 2)
        c.put(x, 3, "cat", 2)
    if tail:
        # the tail tip (right end, rows 4-5) lifts off the crate and curls back
        for p in ((12, 4), (12, 5)):
            c.c.pop(p, None)
        c.put(12, 3, "cat", 2)
        c.put(11, 4, "cat", 2)
        if tail == 2:
            c.put(13, 2, "cat", 3)
            c.put(12, 2, "cat", 4)
        else:
            c.put(13, 3, "cat", 3)
    c.outline()
    return c


# ---------------------------------------------------------------- props (B2)
def crate(w, h, mat="wood", face=3):
    """A slatted crate: frame boards, plank seams, a brace, nail heads."""
    c = Cells()
    c.box(0, 0, w, h, mat, face)
    for y in range(3, h - 2, 4):
        for x in range(2, w - 2):
            c.put(x, y, mat, face - 1)
    for x in range(1, w - 1):           # frame boards
        c.put(x, 1, mat, face + 1)
        c.put(x, h - 2, mat, face)
    for y in range(1, h - 1):
        c.put(1, y, mat, face + 1)
        c.put(w - 2, y, mat, face - 1)
    for i in range(2, min(w, h) * 3):
        x = 2 + i * (w - 4) / max(1, (h - 4))
        y = 2 + i
        if 2 <= x < w - 2 and 2 <= y < h - 2:
            c.put(int(x), int(y), mat, face + 1)
            c.put(int(x) + 1, int(y), mat, face - 1)
    for x, y in ((2, 2), (w - 3, 2), (2, h - 3), (w - 3, h - 3)):
        c.put(x, y, "steel", 4)
    if h > 8:
        for y in range(3, h - 3, 3):
            if h32(w, h, y) < 0.3:
                c.put(int(w * h32(y, w)) % (w - 4) + 2, y, mat, face - 2)
    c.outline()
    return c


def carton(w, h, step=3):
    c = Cells()
    c.box(0, 0, w, h, "card", step)
    for y in range(1, h - 1):
        c.put(w // 2, y, "card", step - 1)
    c.put(w // 2, 1, "card", step + 2)
    for x in range(1, w - 1):
        if h > 6:
            c.put(x, 2, "paper", 1 if x % 2 else 2) if x in (w // 2 - 1, w // 2 + 1) else None
    if w > 6 and h > 6:
        for y in range(h - 4, h - 2):
            for x in range(2, 5):
                c.put(x, y, "paper", 2)
    c.outline()
    return c


def drum(h=17, w=11):
    """A plain weathered steel drum: rolling hoops, rust streaks, lid rim."""
    c = Cells()
    for y in range(h):
        for x in range(w):
            nx = (x + 0.5) / w * 2 - 1
            s = 3 if nx < -0.45 else (2 if nx < 0.35 else 1)
            if nx < -0.7:
                s = 4
            c.put(x, y, "drum", s)
    for y in (0, 1):
        for x in range(w):
            c.put(x, y, "drum", 4 if y == 0 and x < w - 2 else 2)
    for y in (h // 3, 2 * h // 3):
        for x in range(w):
            c.put(x, y, "drum", 4 if x < w // 2 else 2)
            c.put(x, y + 1, "drum", 1)
    for x in range(w):
        if h32(x, h, 7) < 0.35:
            for y in range(2, 2 + int(h32(x, 3) * (h - 4))):
                if (y + x) % 2 == 0:
                    c.put(x, y, "rust", 1 if x > w // 2 else 2)
    c.put(2, 0, "drum", 5)
    c.outline()
    return c


def pallet(w=30):
    c = Cells()
    for x in range(w):
        c.put(x, 0, "wood", 4 if x < w - 1 else 2)
        c.put(x, 1, "wood", 3)
    for bx in (0, w // 2 - 2, w - 4):
        for y in range(2, 4):
            for x in range(bx, bx + 4):
                c.put(x, y, "wood", 2 if x < bx + 3 else 1)
    for x in range(w):
        c.put(x, 4, "wood", 2)
    c.outline()
    return c


def wrapped_load(w, h):
    """Stretch-wrapped cartons on a pallet: wrap highlights in bands."""
    c = Cells()
    c.box(0, 0, w, h, "card", 3)
    for y in range(0, h):
        for x in range(w):
            if (y % 5 == 1 and (x + y) % 3) or (x == w // 2 and y % 6):
                c.put(x, y, "card", 2)
    for y in range(1, h - 1, 3):
        for x in range(1, w - 1):
            if (x * 3 + y * 5) % 11 == 0:
                c.put(x, y, "paper", 3)
    for x in range(1, w - 1, 4):
        c.put(x, 1, "paper", 3)
    p = place(None, pallet(w), 0, h)
    c.c.update(p.c)
    c.outline()
    return c


def forklift(loaded=False, stack=1, topped=False):
    """A counterbalance forklift, mast at the left, forks forward, empty cab
    (the driver is off with the clipboard). About 2.1 m tall at the mast."""
    c = Cells()
    # body and counterweight
    for y in range(26, 44):
        for x in range(14, 52):
            if y < 30 and x < 20:
                continue
            s = 3
            if y == 26 or (y < 30 and x == 20):
                s = 5
            elif y < 29:
                s = 4
            elif x > 47:
                s = 2
            elif y > 40:
                s = 2
            c.put(x, y, "yellow", s)
    for y in range(30, 44):              # counterweight shading, dark grille
        for x in range(46, 52):
            c.put(x, y, "yellow", 2 if x < 50 else 1)
    for y in range(32, 38):
        for x in range(28, 40):
            if y in (32, 37) or x in (28, 39):
                continue
            c.put(x, y, "yellow", 2 if (y % 2) else 1)
    # overhead guard: posts and roof
    for y in range(4, 27):
        c.put(22, y, "steel", 3)
        c.put(23, y, "steel", 2)
        c.put(44, y, "steel", 2)
        c.put(45, y, "steel", 1)
    for x in range(20, 48):
        c.put(x, 3, "steel", 4)
        c.put(x, 4, "steel", 2)
    for x in range(23, 44, 3):
        c.put(x, 5, "steel", 1)
    # seat and wheel
    c.rect(32, 19, 42, 22, "trou", 2)
    c.rect(38, 11, 42, 20, "trou", 2)
    c.put(38, 11, "trou", 4)
    c.put(38, 19, "trou", 3)
    for i in range(5):                   # steering column and a round wheel
        c.put(30 + i // 3, 19 - i, "steel", 3)
    for (x, y) in ((28, 12), (29, 11), (30, 11), (31, 11), (32, 12), (28, 13), (32, 13), (29, 14), (30, 14), (31, 14)):
        c.put(x, y, "ink", 2, True)
    # tyres
    for wx, r in ((22, 5.5), (44, 5.0)):
        for y in range(int(44 - r * 2), 46):
            for x in range(int(wx - r - 1), int(wx + r + 2)):
                d = math.hypot(x + 0.5 - wx, y + 0.5 - (45 - r))
                if d <= r:
                    s = 1 if d > r - 1.5 else (2 if d > 1.5 else 4)
                    if d <= r - 1.5 and (x + 0.5 - wx) < -1 and (y + 0.5 - (45 - r)) < -1:
                        s = 3
                    c.put(x, y, "steel" if d <= r - 1.5 else "ink", s if d <= r - 1.5 else 1)
    # mast and carriage
    for y in range(0, 45):
        c.put(10, y, "steel", 4)
        c.put(11, y, "steel", 3)
        c.put(13, y, "steel", 2)
        c.put(12, y, "steel", 1)
    for y in range(0, 45, 7):
        c.put(11, y, "steel", 5)
    for y in range(34, 41):
        for x in range(6, 10):
            c.put(x, y, "steel", 2 if x > 7 else 3)
    for x in range(-14, 8):              # forks
        c.put(x, 42, "steel", 4)
        c.put(x, 43, "steel", 2)
    c.put(-14, 43, "steel", 1)
    # warning light on the guard (amber, fixed: it glows)
    c.put(46, 2, "amber", 3, True)
    c.put(46, 1, "amber", 4, True)
    c.put(47, 2, "amber", 2, True)
    if loaded:
        for k in range(stack):
            p = wrapped_load(20, 12)
            oy = 30 - k * 17
            c.c.update(place(None, p, -13, oy).c)
        if topped:
            # a loose carton on the top load: full, but still under the mast head
            c.c.update(place(None, carton(12, 7), -9, 30 - (stack - 1) * 17 - 7).c)
    c.outline()
    return c


def beacon(on=True):
    """The forklift's amber warning lamp alone, at the forklift's own local
    coordinates, for the blink strip: lit (frame 0, the still) or dark."""
    c = Cells()
    if on:
        c.put(46, 2, "amber", 3, True)
        c.put(46, 1, "amber", 4, True)
        c.put(47, 2, "amber", 2, True)
    else:
        c.put(46, 2, "amber", 0, True)
        c.put(46, 1, "amber", 1, True)
        c.put(47, 2, "rust", 0, True)
    return c


def hand_truck():
    c = Cells()
    for y in range(0, 36):
        c.put(0 + y // 9, y, "steel", 4)
        c.put(1 + y // 9, y, "steel", 2)
        c.put(8 + y // 9, y, "steel", 3)
        c.put(9 + y // 9, y, "steel", 1)
    for y in range(4, 34, 6):
        for x in range(1 + y // 9, 9 + y // 9):
            c.put(x, y, "steel", 3)
    for x in range(1, 14):                # toe plate
        c.put(x, 36, "steel", 4)
        c.put(x, 37, "steel", 2)
    for x, y in ((0, 0), (1, 0)):
        c.put(x, y, "ink", 2)
    for y in range(32, 40):               # wheel
        for x in range(6, 14):
            d = math.hypot(x + 0.5 - 10, y + 0.5 - 36)
            if d <= 3.6:
                c.put(x, y, "ink" if d > 2.4 else "steel", 1 if d > 2.4 else 3)
    c.outline()
    return c


# ---------------------------------------------------------------- B2 room
B2_LAMPS = [(74, 86), (210, 86), (318, 88)]
B2_BAYS = [(16, 74), (76, 134)]           # rack bays x ranges
B2_SHELVES = [163, 141, 119, 97]          # shelf tops: floor, low, mid, top
CAGE = (140, 196)


def b2_light():
    L = Light(ambient=-0.05)
    for x, y in B2_LAMPS:
        L.cone(x, y + 6, 58, 96, 1.2)
    return L


def b2_shell():
    c = Cells()
    # cinderblock wall: 16 x 8 blocks, running bond, per-block tone
    for y in range(0, FL):
        row = y // 8
        off = 8 if row % 2 else 0
        for x in range(W):
            bx = (x + off) // 16
            lx, ly = (x + off) % 16, y % 8
            if ly == 7 or lx == 15:
                c.put(x, y, "block", 1)
                continue
            t = h32(bx, row)
            s = 2 + (1 if t > 0.78 else 0) - (1 if t < 0.12 else 0)
            if ly == 0 or lx == 0:
                s += 1
            if ly == 6 or lx == 14:
                s -= 1
            g = h32(x, y, 3)
            if g < 0.04:
                s -= 1           # pits
            elif g > 0.985:
                s += 1           # grain catching light
            if y > FL - 30 and h32(x // 3, y // 5, 9) < (y - (FL - 30)) / 40:
                s -= 1           # damp creeping up from the floor
            c.put(x, y, "block", s)
    # ceiling slab and a riveted beam (above the phone crop, framing it)
    c.rect(0, 0, W, 6, "floor", 1)
    for x in range(W):
        c.put(x, 6, "steel", 2)
        c.put(x, 7, "steel", 4)
        c.put(x, 8, "steel", 3)
        for y in range(9, 18):
            c.put(x, y, "steel", 2 if y < 16 else 1)
        c.put(x, 18, "steel", 3)
        c.put(x, 19, "steel", 1)
        if x % 12 == 5:
            c.put(x, 12, "steel", 4)
            c.put(x, 13, "steel", 1)
    # conduit along the wall and a vent
    for x in range(W):
        c.put(x, 70, "steel", 3)
        c.put(x, 71, "steel", 2)
        c.put(x, 72, "steel", 1)
        if x % 40 == 12:
            for y in range(69, 74):
                c.put(x, y, "steel", 4)
    for y in range(78, 92):
        for x in range(296, 340):
            if y in (78, 91) or x in (296, 339):
                c.put(x, y, "steel", 3 if y == 78 or x == 296 else 1)
            else:
                c.put(x, y, "ink", 1 if (y % 3) else 2, True)
                if y % 3 == 0:
                    c.put(x, y, "steel", 2)
    # teal dado band and darker skirting
    for x in range(W):
        c.put(x, 134, "teal", 4)
        c.put(x, 135, "teal", 3)
        for y in range(136, 140):
            c.put(x, y, "teal", 2)
        c.put(x, 140, "teal", 1)
        for y in range(FL - 4, FL):
            c.put(x, y, "teal", 1 if y > FL - 3 else 2)
    # floor: damp concrete, slab joints, stains, a drain
    for y in range(FL, H):
        for x in range(W):
            s = 2
            if (x + (y - FL) * 0) % 72 == 0 or y == FL + 14:
                s = 1
            if y == FL:
                s = 3
            g = h32(x // 2, y, 21)
            if g < 0.06:
                s -= 1
            elif g > 0.97:
                s += 1
            if h32(x // 9, y // 3, 33) < 0.07:
                s -= 1            # wet patch
            c.put(x, y, "floor", s)
    # rack bays: uprights, beams, decks (empty racking is part of the shell)
    for x0, x1 in B2_BAYS:
        for ux in (x0, x1 - 4):
            for y in range(84, FL):
                for x in range(ux, ux + 4):
                    s = 3 if x == ux else (2 if x < ux + 3 else 1)
                    if (y - 84) % 6 == 2 and x in (ux + 1, ux + 2):
                        s = 0     # punched slots
                    c.put(x, y, "rack", s)
            for x in range(ux, ux + 4):
                c.put(x, 84, "rack", 4)
        for sy in B2_SHELVES[1:]:
            for x in range(x0 + 4, x1 - 4):
                c.put(x, sy, "steel", 4)
                c.put(x, sy + 1, "rack", 3)
                c.put(x, sy + 2, "rack", 2)
                c.put(x, sy + 3, "rack", 1)
            for x in range(x0 + 4, x1 - 4, 9):
                c.put(x, sy + 2, "rack", 4)
        # dark back of the bay behind the shelves
        for y in range(86, FL - 1):
            for x in range(x0 + 4, x1 - 4):
                p = c.get(x, y)
                if p and p[0] == "block":
                    c.put(x, y, "block", max(0, p[1] - 1))
    # padlocked chain-link cage (frame in the shell; its stock is a layer)
    x0, x1 = CAGE
    for y in range(92, FL):
        for x in range(x0, x1):
            frame = x in (x0, x0 + 1, x1 - 2, x1 - 1) or y in (92, 93)
            if frame:
                c.put(x, y, "steel", 4 if x in (x0, x0 + 1) or y == 92 else 2)
            elif (x + y) % 4 == 0 or (x - y) % 4 == 0:
                c.put(x, y, "steel", 3 if (x + y) % 8 == 0 else 2)
    for y in range(94, FL):               # door seam
        c.put(x0 + 28, y, "steel", 3)
    c.rect(x0 + 25, 124, x0 + 31, 130, "brass", 3)
    c.put(x0 + 25, 124, "brass", 5)
    c.put(x0 + 30, 129, "brass", 1)
    c.put(x0 + 27, 122, "steel", 4)
    c.put(x0 + 28, 121, "steel", 4)
    c.put(x0 + 29, 122, "steel", 3)
    # caged lamps on drop cords
    for lx, ly in B2_LAMPS:
        for y in range(20, ly):
            c.put(lx, y, "ink", 2, True)
        for x in range(lx - 4, lx + 5):
            c.put(x, ly, "steel", 3, True)
        for y in range(ly + 1, ly + 7):
            for x in range(lx - 3, lx + 4):
                cage = x in (lx - 3, lx + 3) or y == ly + 6 or x == lx
                if cage:
                    c.put(x, y, "steel", 2, True)
                else:
                    d = abs(x - lx) + (y - ly - 3) * 0.5
                    c.put(x, y, "amber", 4 if d < 1.5 else (3 if d < 2.5 else 2), True)
    # wall board hook and a fire bucket stand-in: a plain red box? (no text)
    return c


def b2_layers():
    """Prop layers with anchors (room coords of the sprite's local 0,0) and
    the warehouse fill tiers that show them (0-3)."""
    L = []

    def add(name, sprite, ax, ay, tiers, note, frames=None, seq=None):
        rec = {"name": name, "cells": sprite, "x": ax, "y": ay, "tiers": tiers, "note": note}
        if frames:
            rec["frames"], rec["seq"] = frames, seq
        L.append(rec)

    # shelf stock per bay and level
    def shelf_stock(level, seed):
        s = Cells()
        top = B2_SHELVES[level]
        for bi, (x0, x1) in enumerate(B2_BAYS):
            x = x0 + 6
            k = 0
            while x < x1 - 8:
                pick = h32(seed, bi, k)
                if pick < 0.42:
                    w, h = 14, 12 if level < 3 else 10
                    sp = crate(w, h)
                elif pick < 0.7:
                    w, h = 11, 14 if level < 3 else 12
                    sp = drum(h, w)
                else:
                    w, h = 12, 9
                    sp = carton(w, h)
                    if h32(seed, k) < 0.5 and level < 3:
                        sp.c.update(place(None, carton(10, 7, 2), 1, -7).c)
                        h += 7
                if x + w > x1 - 5:
                    break
                s.c.update(place(None, sp, x, top - h).c)
                x += w + 2 + int(h32(seed, k, 5) * 3)
                k += 1
        return s

    # Each tier steps the racks, the cage, the forklift and the overflow pile
    # together (Dec 17, 2026): 0 bare racks, 1 low shelves, 2 low and middle,
    # 3 every shelf, the bay floors and the overflow.
    add("shelf-low", shelf_stock(1, 11), 0, 0, [1, 2, 3], "low rack shelves: crates and drums")
    add("shelf-mid", shelf_stock(2, 23), 0, 0, [2, 3], "middle rack shelves")
    add("shelf-top", shelf_stock(3, 37), 0, 0, [3], "top rack shelves")
    floor_bays = Cells()
    for bi, (x0, x1) in enumerate(B2_BAYS):
        w = wrapped_load(x1 - x0 - 14, 14)
        floor_bays.c.update(place(None, w, x0 + 7, FL - 19).c)
    add("bay-floor", floor_bays, 0, 0, [3], "floor level of every bay full")
    # cage interior, filling in three steps
    boxes = [(4, 14, 10), (19, 12, 14), (32, 16, 9), (6, 12, 8), (34, 12, 8)]
    for n, count in ((1, 2), (2, 3), (3, 5)):
        cage = Cells()
        for i, (dx, w, h) in enumerate(boxes[:count]):
            y = FL - h if i < 3 else FL - 10 - h
            sp = carton(w, h) if i % 2 == 0 else crate(w, h)
            cage.c.update(place(None, sp, CAGE[0] + dx, y).c)
        add(f"cage-stock-{n}", cage, 0, 0, [n], f"{count} boxes inside the chain-link cage")
    one = Cells()
    one.c.update(place(None, pallet(28), 0, 0).c)
    one.c.update(place(None, crate(14, 10), 3, -10).c)
    add("floor-pallet", one.drop_shadow(5), 102 - 0, FL - 5, [0, 1, 2, 3], "one floor pallet in front of the racks")
    by_cage = Cells()
    by_cage.c.update(place(None, wrapped_load(22, 16), 0, 0).c)
    add("cage-pallets", by_cage.drop_shadow(21), 136, FL - 21, [3], "extra pallet stacked by the cage")
    add("forklift", forklift(False).drop_shadow(46), 238, FL - 46, [0], "forklift, forks empty")
    add("forklift-loaded", forklift(True, 1).drop_shadow(46), 238, FL - 46, [1], "forklift carrying one pallet")
    add("forklift-double", forklift(True, 2).drop_shadow(46), 238, FL - 46, [2], "forklift with two pallets")
    add("forklift-full", forklift(True, 2, topped=True).drop_shadow(46), 238, FL - 46, [3], "forklift with two pallets and a carton on top")
    # The amber lamp blinks only while the forklift carries a load.
    add("forklift-beacon", beacon(True), 238, FL - 46, [1, 2, 3], "forklift warning lamp, blinking while loaded",
        frames=[beacon(True), beacon(False)], seq=[0] * 7 + [1] * 7)
    worker = lambda pose: figure("clipboard", 1, pose).drop_shadow(47, 5)
    add("worker", worker(0), 197, FL - 47, [0, 1, 2, 3], "logistics worker with a clipboard: looks up, makes a mark",
        frames=[worker(0), worker(1), worker(2)],
        seq=[0] * 40 + [1] * 14 + [0] * 36 + [2, 2, 0, 0, 2, 2, 0, 0, 2, 2] + [0] * 20)
    hand = hand_truck().drop_shadow(40, 4)
    add("hand-truck", hand, 291, FL - 40, [0, 1, 2, 3], "iron hand truck")
    small = Cells()
    small.c.update(place(None, crate(16, 13), 0, 0).c)
    add("overflow-small", small.drop_shadow(13), 306, FL - 13, [2], "one overflow crate beside the hand truck")
    over = Cells()
    over.c.update(place(None, crate(16, 13), 0, 0).c)
    over.c.update(place(None, carton(12, 9), 18, 4).c)
    over.c.update(place(None, crate(13, 11), 2, -11).c)
    add("overflow", over.drop_shadow(13), 306, FL - 13, [3], "overflow crates beside the hand truck")
    def cat_crate(tail):
        cat = Cells()
        cat.c.update(place(None, crate(22, 15), 0, 7).c)
        cat.c.update(place(None, sleeping_cat(tail), 5, 0).c)
        return cat.drop_shadow(22)
    add("cat-crate", cat_crate(0), 336, FL - 22, [0, 1, 2, 3], "front crate with the sleeping shop cat; the tail twitches now and then",
        frames=[cat_crate(0), cat_crate(1), cat_crate(2)],
        seq=[0] * 70 + [1, 1, 2, 2, 1, 1, 2, 2, 1, 1] + [0] * 40)
    return L



# ---------------------------------------------------------------- props (1F)
def coil(r=6):
    """A coil of copper wire seen face on: tight windings round an open
    middle, lit top left, dark lines between the turns."""
    c = Cells()
    for y in range(-r, r + 1):
        for x in range(-r - 1, r + 2):
            d = math.hypot(x / 1.1, y)
            if d > r or d < r * 0.42:
                continue
            sh = (x * -0.6 + y * -0.8) / r
            s = 3 + (1 if sh > 0.3 else (-1 if sh < -0.35 else 0))
            if int(d * 2.4) % 3 == 0:
                s -= 2              # the line between two turns
            elif sh > 0.6:
                s = 5
            c.put(x + r + 1, y + r, "copper", s)
    c.outline()
    return c


def pane(h=32, w=15, skew=5):
    """A sheet of glass seen face on, leaning back on the A-frame: a
    parallelogram with a diagonal reflection band and a lit top edge."""
    c = Cells()
    for y in range(h):
        off = skew * (h - y) // h
        for x in range(w):
            u = x - y * 0.45
            s = 2
            if -2 < (u % 18) < 3:
                s = 4
            elif (u % 18) < 5:
                s = 3
            if x == 0:
                s = 4
            c.put(x + off, y, "glass", s)
    for x in range(w):
        c.put(x + skew, 0, "glass", 5)
    c.outline()
    return c


def scales():
    """A brass balance: column, beam, two pans."""
    c = Cells()
    for y in range(2, 14):
        c.put(7, y, "brass", 4 if y < 6 else 3)
        c.put(8, y, "brass", 2)
    for x in range(0, 16):
        c.put(x, 2, "brass", 5 if x < 8 else 3)
    c.put(7, 1, "brass", 5)
    for px in (1, 14):
        for y in range(3, 8):
            c.put(px, y, "brass", 2)
    for x in range(-2, 5):
        c.put(x, 8, "brass", 4 if x < 1 else 3)
        c.put(x + 13, 8, "brass", 3)
    for x in range(4, 12):
        c.put(x, 14, "brass", 3)
        c.put(x, 15, "brass", 1)
    c.outline()
    return c


def ingot(w=7):
    c = Cells()
    for x in range(w):
        c.put(x, 0, "copper", 5 if x < w - 2 else 4)
        c.put(x, 1, "copper", 3)
        c.put(x, 2, "copper", 2)
    c.put(0, 0, "copper", 4)
    return c


def f1_bench_tools():
    c = Cells()
    c.c.update(place(None, scales(), 4, -16).c)
    for i in range(3):
        c.c.update(place(None, ingot(8), 26 + i * 2, -3 - i * 3).c)
    # calipers: an L of steel with a sliding jaw
    for x in range(40, 52):
        c.put(x, -2, "steel", 5 if x < 46 else 4)
    for y in range(-5, -1):
        c.put(40, y, "steel", 4)
        c.put(45, y, "steel", 3)
    # a hammer
    for x in range(54, 62):
        c.put(x, -2, "wood", 4)
    c.rect(53, -5, 56, -1, "iron", 3)
    c.outline()
    return c


def firebox(hot, phase=0):
    """What shows in the firebox mouth (x 44-76, y 132-156 in the room).
    phase 0-5: the flame tongues rise and fall, coals wink (0 is the still)."""
    c = Cells()
    w, h = 30, 22
    for y in range(h):
        for x in range(w):
            arch = (x - w / 2) ** 2 / (w / 2) ** 2 + (y - 6) ** 2 / 36
            if y < 6 and arch > 1:
                continue
            if hot:
                g = h32(x, y, 77 + phase)
                if y >= h - 5:
                    s = 2 + int(g * 3)         # coals: dark and bright lumps
                    if g > 0.86:
                        s = 5
                else:
                    # tongues: each column has its own height; brightest low
                    # and in the middle, ragged dark red at the tips
                    hx = 6 + 11 * (0.5 + 0.5 * math.sin(x * 0.75 + 1.3 + phase * 1.05)) * (0.6 + 0.4 * h32(x // 2, 5 + phase))
                    hx *= 1 - (abs(x - w / 2) / (w / 2)) ** 2 * 0.5
                    top = (h - 5) - hx
                    if y < top:
                        s = 1 if y > top - 2 and (x + y) % 2 else 0
                        if s == 0:
                            c.put(x, y, "ink", 1, True)
                            continue
                    else:
                        depth = (y - top) / max(1, hx)
                        core = 1 - abs(x - w / 2) / (w / 2)
                        s = 2 + int(depth * 2.2 + core * 1.4 + bayer(x, y) * 0.8)
                c.put(x, y, "fire", max(0, min(5, s)), True)
            else:
                g = h32(x, y, 78)
                s = 0 if y < h - 6 else (1 + int(g * 2))
                c.put(x, y, "ink" if s == 0 else "iron", 1 if s == 0 else s, True)
                if y >= h - 5 and g > 0.93:
                    c.put(x, y, "fire", 1, True)     # one coal still warm
    return c


def f1_shell():
    c = Cells()
    # cream brick, 12 x 5 bricks, sooted near the kiln and the ceiling
    for y in range(0, FL):
        row = y // 5
        off = 6 if row % 2 else 0
        for x in range(W):
            bx = (x + off) // 12
            lx, ly = (x + off) % 12, y % 5
            if ly == 4 or lx == 11:
                c.put(x, y, "brick", 2)
                continue
            t = h32(bx, row, 5)
            s = 4 + (1 if t > 0.8 else 0) - (1 if t < 0.16 else 0)
            if ly == 0:
                s += 1
            if ly == 3 or lx == 10:
                s -= 1
            if h32(x, y, 8) < 0.05:
                s -= 1
            soot = 0.0
            if x < 130:
                soot += max(0, 1 - math.hypot((x - 60) / 70, (y - 60) / 80))
            soot += max(0, (40 - y) / 40) * 0.8
            soot += max(0, (y - (FL - 22)) / 22) * 0.7
            if soot > 0 and soot * 1.2 > bayer(x, y) + 0.15:
                s -= 1 + int(soot > 0.75)
            c.put(x, y, "brick", s)
    # mortar cracks
    for x0, y0, n in ((112, 40, 18), (244, 30, 14), (322, 60, 16)):
        x = x0
        for i in range(n):
            c.put(x, y0 + i, "brick", 1)
            x += 1 if h32(x0, i) > 0.6 else (-1 if h32(x0, i, 2) > 0.8 else 0)
    # ceiling beam (timber, framing the top)
    for x in range(W):
        for y in range(0, 14):
            c.put(x, y, "wood", 2 if y < 11 else 1)
        c.put(x, 3, "wood", 3)
        if x % 30 == 14:
            for y in range(14, 20):
                c.put(x, y, "iron", 3)
    # tall iron-frame windows, muted daylight
    for wx in (148, 262):
        for y in range(58, 128):
            for x in range(wx, wx + 40):
                frame = (x - wx) % 10 in (0, 1) or (y - 58) % 14 in (0, 1) or x == wx + 39 or y == 127
                if frame:
                    c.put(x, y, "iron", 3 if (x - wx) % 10 == 0 or (y - 58) % 14 == 0 else 1, True)
                else:
                    g = h32(x // 2, y // 3, wx)
                    s = 2 + (1 if (x + y) % 13 == 0 else 0) + (1 if g > 0.92 else 0) - (1 if y > 112 else 0)
                    c.put(x, y, "daylit", s, True)
        for x in range(wx - 2, wx + 42):     # sill
            c.put(x, 128, "brick", 6)
            c.put(x, 129, "brick", 4)
            c.put(x, 130, "brick", 2)
    # teal dado and skirting
    for x in range(W):
        c.put(x, 136, "teal", 4)
        c.put(x, 137, "teal", 3)
        for y in range(138, 141):
            c.put(x, y, "teal", 2)
        c.put(x, 141, "teal", 1)
        for y in range(FL - 3, FL):
            c.put(x, y, "teal", 1)
    # floor: worn stone flags, sand spill and slag
    for y in range(FL, H):
        for x in range(W):
            fx = (x + (6 if (y - FL) // 9 % 2 else 0)) % 24
            s = 2 if fx else 1
            if (y - FL) % 9 == 0:
                s = 1
            if y == FL:
                s = 3
            if h32(x // 2, y, 41) < 0.05:
                s -= 1
            c.put(x, y, "floor", s)
    for x in range(250, 300):
        for y in range(FL, FL + 4):
            if h32(x, y, 3) < 0.55 - abs(x - 272) / 50:
                c.put(x, y, "sand", 2 + int(h32(x, y) * 2))
    for x, y in ((92, FL + 1), (98, FL + 2), (130, FL + 1), (84, FL)):
        c.put(x, y, "iron", 4)
        c.put(x + 1, y, "iron", 2)
    # one step darker behind the hopper top, so the sand mound reads on a
    # phone (owner, Dec 7, 2026); the edge is dithered, not a hard box
    for (x, y), (m, st, fx) in list(c.c.items()):
        if m in ("brick", "daylit", "iron") and 250 <= x < 296 and 66 <= y < 100:
            edge = min(x - 250, 295 - x, y - 66, 99 - y)
            if edge >= 3 or (edge >= 1 and bayer(x, y) < edge / 3):
                c.c[(x, y)] = (m, max(0, st - 1), fx)
    # the kiln: brick base, riveted iron front, dome, hood and flue
    kx0, kx1 = 18, 104
    for y in range(100, FL):
        for x in range(kx0, kx1):
            row = (y - 100) // 5
            lx = (x - kx0 + (5 if row % 2 else 0)) % 10
            s = 2 if ((y - 100) % 5 == 4 or lx == 9) else 3
            if x < kx0 + 2:
                s += 1
            if x > kx1 - 3:
                s -= 1
            c.put(x, y, "brick", s - 1)
    for y in range(112, 160):               # iron front plate
        for x in range(36, 86):
            s = 3
            if x == 36 or y == 112:
                s = 5
            elif x == 85 or y == 159:
                s = 1
            elif x < 40:
                s = 4
            c.put(x, y, "iron", s)
    for y in (114, 157):
        for x in range(38, 85, 4):
            c.put(x, y, "iron", 6)
            c.put(x + 1, y + 1, "iron", 1)
    for x in (38, 83):
        for y in range(118, 156, 4):
            c.put(x, y, "iron", 6)
            c.put(x + 1, y + 1, "iron", 1)
    for by in (106, 122):                   # iron bands round the brick
        for x in range(kx0, kx1):
            c.put(x, by, "iron", 4 if x < 60 else 3)
            c.put(x, by + 1, "iron", 2)
            if (x - kx0) % 8 == 3:
                c.put(x, by, "iron", 6)
    for y in range(90, 100):                # dome
        half = (kx1 - kx0) / 2 * math.sqrt(max(0, 1 - ((100 - y) / 11) ** 2))
        for x in range(int(61 - half), int(61 + half)):
            nx = (x - 61) / max(1, half)
            c.put(x, y, "iron", 4 if nx < -0.4 else (3 if nx < 0.4 else 2))
    for y in range(0, 90):                  # flue
        for x in range(52, 70):
            s = 4 if x < 55 else (3 if x < 64 else 2)
            if y % 18 == 0:
                s = 5
            if y % 18 == 1:
                s = 1
            c.put(x, y, "iron", s)
    for y in range(80, 90):                 # hood collar
        for x in range(46 - (y - 80) // 2, 76 + (y - 80) // 2):
            c.put(x, y, "iron", 4 if y == 80 else (3 if x < 61 else 2))
    # firebox mouth frame (the fire itself is a layer)
    for y in range(128, 158):
        for x in range(40, 82):
            arch = (x - 61) ** 2 / 21 ** 2 + (y - 138) ** 2 / 10 ** 2
            if y < 138 and arch > 1:
                continue
            c.put(x, y, "iron", 2)
    c.rect(40, 156, 82, 159, "iron", 4)
    # pressure gauge and valve on the kiln's left cheek
    for y in range(124, 132):
        for x in range(21, 29):
            d = math.hypot(x + 0.5 - 25, y + 0.5 - 128)
            if d <= 4:
                c.put(x, y, "brass" if d > 3 else "paper", 4 if d > 3 else 3)
    c.put(25, 128, "ink", 1)
    c.put(26, 127, "fire", 2, True)
    c.put(27, 126, "fire", 2, True)
    for x in range(24, 27):
        c.put(x, 132, "steel", 3)
    for y in range(132, 146):
        c.put(25, y, "steel", 3)
    for y in range(141, 150):
        for x in range(20, 31):
            d = math.hypot(x + 0.5 - 25.5, y + 0.5 - 145.5)
            if 3.5 <= d <= 5:
                c.put(x, y, "rust", 3 if (x < 26 and y < 146) else 2)
    # ingot moulds, cold iron trays on the floor
    for i in range(4):
        x0 = 110 + i * 11
        for y in range(157, 164):
            for x in range(x0, x0 + 10):
                inner = 1 <= x - x0 <= 8 and 158 <= y <= 160
                c.put(x, y, "iron", 1 if inner else (4 if y == 157 else 2))
    # copper pallet (empty)
    for x in range(154, 188):
        c.put(x, 159, "wood", 4)
        c.put(x, 160, "wood", 3)
        for y in range(161, 164):
            if x in range(154, 158) or x in range(169, 173) or x in range(184, 188):
                c.put(x, y, "wood", 2)
    # heavy timber workbench
    for x in range(192, 254):
        c.put(x, 132, "wood", 5)
        for y in range(133, 137):
            c.put(x, y, "wood", 3 if y < 135 else 2)
        c.put(x, 137, "wood", 1)
        if x % 16 == 4:
            c.put(x, 133, "wood", 1)
        c.put(x, 152, "wood", 4)
        c.put(x, 153, "wood", 2)
    for lx in (194, 248):
        for y in range(138, FL):
            for x in range(lx, lx + 5):
                c.put(x, y, "wood", 4 if x == lx else (3 if x < lx + 4 else 1))
    for i, x in enumerate(range(200, 244, 9)):   # ingots on the lower shelf
        c.put(x, 151, "copper", 4)
        c.put(x + 1, 151, "copper", 3)
        c.put(x + 2, 151, "copper", 2)
    # sand hopper on legs, chute to the conveyor
    for y in range(92, 126):
        t = (y - 92) / 33
        half = 15 - 10 * t if y > 110 else 15
        for x in range(int(272 - half), int(272 + half) + 1):
            nx = (x - 272) / half
            s = 4 if nx < -0.6 else (3 if nx < 0.5 else 2)
            if y == 92:
                s = 5
            c.put(x, y, "steel", s)
        if y in (96, 108):
            for x in range(258, 287):
                c.put(x, y, "steel", 5)
    for lx in (258, 284):
        for y in range(108, FL):
            c.put(lx, y, "steel", 3)
            c.put(lx + 1, y, "steel", 1)
    for y in range(126, 142):
        c.put(270, y, "steel", 4)
        c.put(271, y, "steel", 2)
        c.put(273, y, "steel", 2)
        c.put(272, y, "sand", 3)
    # conveyor
    for x in range(268, 330):
        c.put(x, 142, "trou", 3)
        c.put(x, 143, "trou", 2)
        c.put(x, 144, "steel", 3)
        c.put(x, 145, "steel", 2)
        if x % 7 == 0:
            c.put(x, 144, "steel", 5)
        c.put(x, 146, "steel", 1)
    for lx in (272, 300, 326):
        for y in range(147, FL):
            c.put(lx, y, "steel", 3)
            c.put(lx + 1, y, "steel", 1)
    # A-frame glass rack
    for y in range(124, FL):
        t = (y - 124) / 40
        c.put(int(344 - 9 * t), y, "iron", 4)
        c.put(int(345 + 9 * t), y, "iron", 2)
    for x in range(334, 356):
        c.put(x, 160, "iron", 3)
    # caged lamp over the bench
    lx, ly = 222, 88
    for y in range(14, ly):
        c.put(lx, y, "ink", 2, True)
    for x in range(lx - 4, lx + 5):
        c.put(x, ly, "steel", 3, True)
    for y in range(ly + 1, ly + 7):
        for x in range(lx - 3, lx + 4):
            if x in (lx - 3, lx + 3) or y == ly + 6 or x == lx:
                c.put(x, y, "steel", 2, True)
            else:
                c.put(x, y, "amber", 4 if abs(x - lx) < 2 else 3, True)
    return c


def f1_light():
    L = Light(ambient=0.12)
    L.cone(222, 94, 54, 80, 0.9)
    for wx in (148, 262):
        L.rect(wx + 2, 128, wx + 40, FL + 30, 0.28, slant=-0.35)
        L.rect(wx, 58, wx + 40, 128, 0.22)
    return L


def f1_fire():
    L = Light(ambient=0.0)
    L.radial(61, 146, 92, 1.05, squash=0.7)
    return L


def f1_layers():
    L = []

    def add(name, sprite, ax, ay, state, note, fire=False, frames=None, seq=None):
        rec = {"name": name, "cells": sprite, "x": ax, "y": ay, "state": state, "note": note, "fire": fire}
        if frames:
            rec["frames"], rec["seq"] = frames, seq
        L.append(rec)

    # Everything that moves here moves only while a batch refines; idle is
    # the still, cold room (Dec 17, 2026).
    add("firebox-cold", firebox(False), 46, 134, {"refining": False}, "cold firebox: ash, one warm coal")
    hot = [firebox(True, k) for k in range(6)]
    add("firebox-hot", hot[0], 46, 134, {"refining": True}, "roaring firebox while a batch refines", True,
        frames=hot, seq=[0, 0, 1, 1, 2, 2, 1, 1, 3, 3, 4, 4, 5, 5, 4, 4, 2, 2, 0, 0, 3, 3, 5, 5])

    def moulds(t):
        glow = Cells()
        for i in range(4):
            for x in range(1, 9):
                for y in range(1, 4):
                    hi = (y == 1 and x < 6)
                    glow.put(i * 11 + x, y, "fire", (4 if hi else 3) + ([0, 1, -1][(t + i) % 3] if t and hi else 0) + (1 if t == 1 and not hi and (x + y) % 2 else 0), True)
                glow.put(i * 11 + x, 0, "fire", 2, True)
        return glow
    add("moulds-glow", moulds(0), 110, 157, {"refining": True}, "molten metal in the ingot moulds, its skin glowing", True,
        frames=[moulds(0), moulds(1), moulds(2)], seq=[0] * 8 + [1] * 8 + [0] * 8 + [2] * 8)
    add("worker", figure("kiln", 1).drop_shadow(47, 4), 85, FL - 47, {"refining": False}, "kiln worker resting the tongs: cold room")
    poses = [figure("kiln", 1, k).drop_shadow(47, 4) for k in range(4)]
    add("worker-firelit", poses[0], 85, FL - 47, {"refining": True}, "kiln worker stoking: tongs push into the fire and back", True,
        frames=poses, seq=[0] * 8 + [1] * 3 + [2] * 3 + [3] * 8 + [2] * 3 + [1] * 3)
    for n in (1, 2, 3):
        c = Cells()
        spots = [(0, 0), (12, 0), (6, -10)][:n]
        for sx, sy in spots:
            c.c.update(place(None, coil(6), sx, sy).c)
        add(f"coils-{n}", c, 156, 146, {"coils": n}, f"{n} copper coil(s) on the pallet")
    for n in (1, 2, 3):
        c = Cells()
        peak = [3, 6, 10][n - 1]
        for y in range(92 - peak, 92):
            hw = (y - (92 - peak)) * 1.6 + 1.5
            for x in range(int(272 - hw), int(272 + hw) + 1):
                if abs(x - 272) <= 14:
                    sh = (x - 272) / max(1, hw)
                    c.put(x - 258, y - 80, "sand", 3 + (1 if sh < -0.3 else (-1 if sh > 0.4 else 0)) + (1 if y == 92 - peak else 0))
        for x in range(258, 287):
            if h32(x, n, 9) < 0.5:
                c.put(x - 258, 91 - 80, "sand", 2)
        for x in range(270, 330, 3):
            if h32(x, n) < 0.25 + 0.2 * n:
                c.put(x - 258, 141 - 80, "sand", 3)
        add(f"sand-{n}", c, 258, 80, {"sand": n}, f"sand mound level {n} in the hopper and on the belt")
    for n in (1, 2, 3, 4):
        c = Cells()
        for i in range(n):
            c.c.update(place(None, pane(), i * 3, i).c)
        add(f"glass-{n}", c, 328, 128, {"glass": n}, f"{n} glass pane(s) on the A-frame")
    add("bench-tools", f1_bench_tools(), 200, 132, {}, "scales, ingots, calipers and a hammer on the bench")
    return L


F1_MOCK_STATES = {
    "idle-low": {"refining": False, "sand": 1, "coils": 1, "glass": 1},
    "refining-mid": {"refining": True, "sand": 2, "coils": 2, "glass": 2},
    "refining-full": {"refining": True, "sand": 3, "coils": 3, "glass": 4},
}


def f1_shows(r, st):
    return all(st.get(k) == v for k, v in r.get("state", {}).items())


# ---------------------------------------------------------------- 4F machine room
# Two families, picked by the newest machine installed: the machine-room era
# (consoles, card readers, tape drives, mainframe cabinets) and the rack era
# (towers, open 42U racks, closed cabinets). Each unit has its dark base
# sprite plus two overlays: green lamps and lit screens while running, amber
# while power or cooling is short. Units appear by density tier:
# 0 none, 1 one machine, 2 two, 3 mid (3-7), 4 high (8+).
F4_BENCH = (288, 336)                     # the bench by the door, top at y 140
F4_BAYS = {"b1": 22, "b2": 60, "b3": 98, "b4": 184, "b5": 222, "b6": 260}
F4_MID, F4_HIGH = ("b2", "b4", "b5"), ("b1", "b3", "b6")


def lamps(c, pts, on, color):
    """Indicator lamps: off they are dark glass; on, a lit pixel (fixed).
    'amber-dim' is the low step of the amber warning pulse."""
    for x, y in pts:
        if on:
            ramp, st = ("phos", 4) if color == "green" else (("amber", 1) if color == "amber-dim" else ("amber", 3))
            c.put(x, y, ramp, st, True)
        else:
            c.put(x, y, "ink", 2, True)


def screen(c, x0, y0, w, h, on, color, phase=0):
    """phase > 0: the glyph blocks have moved on (the screen updating)."""
    for y in range(y0, y0 + h):
        for x in range(x0, x0 + w):
            if on:
                ramp = "phos" if color == "green" else "amber"
                st = (2 if (y - y0) % 2 else 3) if ramp == "phos" else (1 if (y - y0) % 2 else 2)
                if (y - y0) % 2 == 0 and h32(x, y, 5 + phase * 17) < 0.35:
                    st += 1                       # scan lines with blocks of glyph-like light, no readable text
                c.put(x, y, ramp, st, True)
            else:
                c.put(x, y, "glass", 1 if (x + y) % 3 else 2, True)


def unit(kind, mode="off", frame=0):
    """mode: off (base sprite), green or amber (overlay pixels only).
    frame (motion pass, Dec 17, 2026; 0 is the still): green 1-3 move a few
    lamps, update the screen and turn the tape reels; amber 1 is the low
    step of the warning pulse (reels stand still while power or cooling is
    short)."""
    c = Cells()
    on = mode != "off"
    base = mode == "off"
    pts = []
    scr = None
    if kind == "tower":                     # 1990s beige tower and CRT
        if base:
            c.box(0, 6, 10, 21, "beige", 3)
            for y in (9, 12):
                c.rect(2, y, 8, y + 2, "beige", 1)
                c.put(2, y, "beige", 4)
            for y in range(15, 20, 2):
                for x in range(2, 8):
                    c.put(x, y, "beige", 2)
            c.box(12, 0, 26, 13, "beige", 3)
            c.rect(14, 2, 24, 10, "ink", 1, True)
            c.rect(16, 13, 22, 15, "beige", 2)
            c.rect(13, 15, 26, 17, "beige", 2)
            for x in range(14, 25, 2):
                c.put(x, 16, "beige", 4)
        pts = [(8, 18)]
        scr = (15, 3, 8, 6)
    elif kind == "tower2":
        if base:
            c.box(0, 0, 10, 21, "beige", 3)
            for y in (3, 6, 9):
                c.rect(2, y, 8, y + 2, "beige", 1)
                c.put(2, y, "beige", 4)
            for y in range(13, 20, 2):
                for x in range(2, 8):
                    c.put(x, y, "beige", 2)
        pts = [(8, 18), (8, 17)]
    elif kind == "rack":                    # open 42U frame, half full
        if base:
            for y in range(0, 52):
                for x in (0, 1, 16, 17):
                    c.put(x, y, "steel", 4 if x in (0, 16) else 2)
            for x in range(0, 18):
                c.put(x, 0, "steel", 4)
                c.put(x, 51, "steel", 1)
            for i, h in enumerate((3, 3, 5, 3, 5, 3, 3, 5)):
                y0 = 50 - sum((3, 3, 5, 3, 5, 3, 3, 5)[:i + 1]) - i
                for y in range(y0, y0 + h):
                    for x in range(2, 16):
                        st = 2
                        if y == y0:
                            st = 3
                        elif y == y0 + h - 1:
                            st = 1
                        elif x > 11 and (x + y) % 2 == 0:
                            st = 1                   # vent holes
                        c.put(x, y, "steel", st)
            for y in range(2, 14, 3):               # empty U positions: rails
                c.put(2, y, "steel", 3)
                c.put(15, y, "steel", 1)
        ys = []
        acc = 0
        for i, h in enumerate((3, 3, 5, 3, 5, 3, 3, 5)):
            acc += h
            ys.append(50 - acc - i + 1)
        pts = [(4, y) for y in ys] + [(6, y) for y in ys[::2]]
    elif kind == "cabinet":                 # closed cabinet, perforated door
        if base:
            c.box(0, 0, 22, 54, "panel", 2)
            for y in range(3, 51):
                for x in range(3, 19):
                    if (x + y) % 2 == 0:
                        c.put(x, y, "ink", 1, True)
                    else:
                        c.put(x, y, "panel", 3 if x < 7 else 2)
            for y in range(6, 50, 4):
                c.put(4, y, "steel", 4)
            c.rect(18, 24, 20, 30, "steel", 4)        # handle
            for x in range(2, 20, 3):
                c.put(x, 1, "ink", 1, True)           # roof vents
        pts = [(x, y) for y in range(6, 49, 4) for x in (9, 13) if (x + y) % 2 == 1]
    elif kind == "console":                 # operator console with lamp panel
        if base:
            c.box(0, 12, 30, 24, "panel", 3)
            for y in range(0, 12):              # sloped lamp panel
                for x in range(2 + (12 - y) // 3, 28 - (12 - y) // 3):
                    c.put(x, y, "panel", 4 if y < 2 else 3)
            c.rect(4, 14, 26, 16, "steel", 4)    # desk edge
            for x in range(6, 25, 3):
                c.put(x, 18, "steel", 3)        # switches
                c.put(x, 19, "steel", 1)
        pts = [(x, y) for y in (3, 6, 9) for x in range(7, 24, 3)]
    elif kind == "cardreader":
        if base:
            c.box(0, 4, 22, 24, "panel", 3)
            c.rect(4, 0, 12, 5, "steel", 3)      # card hopper
            for y in range(1, 5):
                c.put(5, y, "paper", 3)
                c.put(6, y, "paper", 2)
            c.rect(14, 2, 20, 5, "steel", 2)     # stacker
            c.rect(2, 9, 20, 11, "ink", 1, True)
        pts = [(4, 14), (7, 14), (10, 14)]
    elif kind == "tape":                    # tape drive: two reels, vacuum column
        if base:
            c.box(0, 0, 20, 48, "panel", 3)
            c.rect(2, 3, 18, 28, "ink", 2, True)        # window
            for cy in (9, 21):
                for y in range(cy - 5, cy + 6):
                    for x in range(4, 16):
                        d = math.hypot(x + 0.5 - 10, y + 0.5 - cy)
                        if d <= 5:
                            st = 1 if d < 1.5 else (3 if d > 4 else 2)
                            if d <= 4 and int(math.atan2(y - cy, x - 10) * 3 / math.pi) % 2 == 0:
                                st = 4                   # reel spokes
                            c.put(x, y, "steel", st)
            c.rect(3, 31, 17, 44, "panel", 2)
            for y in range(32, 44):
                c.put(9, y, "ink", 1, True)               # vacuum column
                c.put(10, y, "ink", 1, True)
        pts = [(4, 30), (7, 30), (13, 30), (16, 30)]
    elif kind == "mainframe":               # CPU cabinet with a lamp grid
        if base:
            c.box(0, 0, 30, 48, "panel", 3)
            c.rect(3, 4, 27, 20, "panel", 1)
            for y in range(24, 46, 2):
                c.put(2, y, "panel", 2)
                for x in range(4, 26):
                    if y % 4 == 0:
                        c.put(x, y, "panel", 2)
            for x in range(0, 30):
                c.put(x, 22, "steel", 4)
        pts = [(x, y) for y in range(6, 19, 3) for x in range(5, 26, 3)]
    elif kind == "keypunch":                # 1930s card punch on the bench
        if base:
            c.box(0, 8, 24, 22, "iron", 3)
            c.rect(2, 10, 22, 12, "iron", 5)
            for x in range(3, 22, 2):            # keys
                c.put(x, 14, "paper", 2)
                c.put(x, 16, "paper", 2)
            c.rect(3, 0, 11, 8, "iron", 2)       # card hopper with cards
            for y in range(1, 8):
                c.put(4, y, "paper", 3)
                c.put(5, y, "paper", 2)
            c.rect(15, 4, 22, 8, "iron", 4)      # stacker
            c.put(19, 18, "brass", 4)
        pts = [(18, 18), (21, 18)]
    elif kind == "sorter":                  # card sorter: row of pockets
        if base:
            c.box(0, 6, 30, 22, "iron", 3)
            for i in range(9):
                x = 2 + i * 3
                c.rect(x, 12, x + 2, 18, "ink", 1, True)
                c.put(x, 12, "paper", 2)
            c.rect(22, 0, 29, 6, "iron", 2)      # feed hopper
            for y in range(1, 6):
                c.put(24, y, "paper", 3)
            c.rect(1, 8, 29, 10, "brass", 3)
        pts = [(4, 20), (27, 20)]
    elif kind == "tabcab":                  # floor tabulator with plugboard
        if base:
            c.box(0, 6, 30, 36, "iron", 3)
            c.rect(4, 0, 26, 6, "iron", 2)       # printing carriage
            for x in range(4, 26):
                c.put(x, 2, "paper", 3 if x % 3 else 2)
            c.rect(4, 10, 26, 24, "iron", 1)     # plugboard
            for y in range(11, 24, 2):
                for x in range(5, 26, 2):
                    c.put(x, y, "brass", 3 if (x * y) % 7 else 4)
            for i, x in enumerate(range(6, 26, 5)):  # wires on the board
                for y in range(12, 22):
                    if (y + i) % 4 < 2:
                        c.put(x + (y % 3), y, "rust", 3)
            c.rect(2, 27, 28, 29, "iron", 5)
        pts = [(6, 32), (10, 32), (14, 32)]
    if not base:
        # running: lamps on (some off, so it doesn't read as a solid block)
        for i, (x, y) in enumerate(pts):
            lit = mode == "amber" or h32(x, y, len(kind)) < 0.72
            if mode == "green" and frame and h32(x, y, frame, 99) < 0.3:
                lit = not lit                     # a few lamps change each step
            color = "green" if mode == "green" else ("amber-dim" if frame else "amber")
            lamps(c, [(x, y)], lit, color)
        if scr:
            screen(c, *scr, True, mode, phase=frame if mode == "green" else 0)
        if kind == "tape" and mode == "green" and frame:
            # the reels turn: same disc as the base sprite, spokes rotated
            for cy in (9, 21):
                for y in range(cy - 5, cy + 6):
                    for x in range(4, 16):
                        d = math.hypot(x + 0.5 - 10, y + 0.5 - cy)
                        if d <= 5:
                            st = 1 if d < 1.5 else (3 if d > 4 else 2)
                            a = math.atan2(y - cy, x - 10) + frame * math.pi / 6 * (1 if cy == 9 else -1)
                            if d <= 4 and int(math.floor(a * 3 / math.pi)) % 2 == 0:
                                st = 4
                            c.put(x, y, "steel", st)
        return c
    lamps(c, pts, False, "")
    if scr:
        screen(c, *scr, False, "")
    c.outline()
    return c


def f4_shell():
    c = Cells()
    # painted block wall, cold
    for y in range(0, FL):
        row = y // 8
        off = 8 if row % 2 else 0
        for x in range(W):
            lx, ly = (x + off) % 16, y % 8
            if ly == 7 or lx == 15:
                c.put(x, y, "block", 2)
                continue
            s = 3 + (1 if ly == 0 else 0) - (1 if ly == 6 else 0)
            if h32(x // 3, y, 51) < 0.04:
                s -= 1
            c.put(x, y, "block", s)
    # ceiling beam and a cable tray with drops
    for x in range(W):
        for y in range(0, 12):
            c.put(x, y, "steel", 2 if y < 9 else 1)
        c.put(x, 4, "steel", 3)
        c.put(x, 80, "steel", 4)
        c.put(x, 81, "steel", 2)
        c.put(x, 84, "steel", 1)
        if x % 6 == 0:
            for y in (82, 83):
                c.put(x, y, "steel", 3)
        if x % 24 == 3:
            for y in range(12, 80):
                c.put(x, y, "steel", 2)
    # air handler on the wall and a door by the bench
    for y in range(84, 104):                    # air handler grille, louvres lit on top
        for x in range(146, 180):
            fr = y in (84, 103) or x in (146, 179)
            if fr:
                st = 5 if (y == 84 or x == 146) else 1
            else:
                st = (4 if (y - 85) % 3 == 0 else (2 if (y - 85) % 3 == 1 else 1))
            c.put(x, y, "steel", st)
    for x in range(150, 176, 6):
        c.put(x, 104, "ink", 2, True)
    for y in range(96, FL):
        for x in range(338, 358):
            fr = x in (338, 339, 357) or y == 96
            c.put(x, y, "panel", 4 if fr and x == 338 else (1 if fr else 2))
    c.put(342, 130, "brass", 4)
    c.put(343, 130, "brass", 3)
    for y in range(100, 112):
        for x in range(344, 354):
            c.put(x, y, "glass", 2 if (x + y) % 4 else 3)
    # teal dado
    for x in range(W):
        if 338 <= x < 358:
            continue
        c.put(x, 138, "teal", 4)
        c.put(x, 139, "teal", 3)
        for y in range(140, 143):
            c.put(x, y, "teal", 2)
        c.put(x, 143, "teal", 1)
    # raised floor: plinth edge, then tiles with perforated ones by the bays
    for x in range(W):
        c.put(x, FL - 2, "steel", 4)
        c.put(x, FL - 1, "steel", 2)
    for y in range(FL, H):
        for x in range(W):
            tx, ty = x % 20, (y - FL) % 12
            st = 3
            if tx == 0 or ty == 0:
                st = 1
            elif tx == 1 or ty == 1:
                st = 4
            if any(bx - 4 <= x < bx + 34 for bx in F4_BAYS.values()) and y < FL + 12 and (x + y) % 3 == 0 and 2 < tx < 18 and ty > 2:
                st = 1
            c.put(x, y, "floor", st)
    # bay plinths: darker footprints where machines stand
    for bx in F4_BAYS.values():
        for x in range(bx - 2, bx + 32):
            c.put(x, FL - 2, "steel", 3)
    # the bench by the door
    x0, x1 = F4_BENCH
    for x in range(x0, x1):
        c.put(x, 140, "wood", 5)
        c.put(x, 141, "wood", 3)
        c.put(x, 142, "wood", 2)
        c.put(x, 143, "wood", 1)
    for lx in (x0 + 1, x1 - 4):
        for y in range(144, FL - 2):
            for x in range(lx, lx + 3):
                c.put(x, y, "steel", 3 if x == lx else 1)
    # caged lamps
    for lx, ly in ((80, 84), (238, 84)):
        for y in range(12, ly):
            c.put(lx, y, "ink", 2, True)
        for x in range(lx - 4, lx + 5):
            c.put(x, ly, "steel", 3, True)
        for y in range(ly + 1, ly + 7):
            for x in range(lx - 3, lx + 4):
                if x in (lx - 3, lx + 3) or y == ly + 6 or x == lx:
                    c.put(x, y, "steel", 2, True)
                else:
                    c.put(x, y, "amber", 4 if abs(x - lx) < 2 else 3, True)
    return c


def f4_light():
    L = Light(ambient=-0.02)
    L.cone(80, 90, 60, 90, 1.05)
    L.cone(238, 90, 60, 90, 1.05)
    return L


# Motion (Dec 17, 2026), on the room clock (70 ms a frame): green steps
# every 6 frames (lamps chase, screens update, reels turn); amber pulses
# about once a second and a half. Frame 0 is the still.
F4_GREEN_SEQ = [0] * 6 + [1] * 6 + [2] * 6 + [3] * 6
F4_AMBER_SEQ = [0] * 12 + [1] * 12


def f4_layers():
    L = []

    def add(name, sprite, ax, ay, family, tiers, state, note, frames=None, seq=None):
        e = {"name": name, "cells": sprite, "x": ax, "y": ay, "tiers": tiers, "note": note, "state": state}
        if family:
            e["family"] = family
        if frames:
            e["frames"], e["seq"] = frames, seq
        L.append(e)

    fam = {
        "tab": {"bench1": "keypunch", "bench2": "sorter", "mid": "tabcab", "high": "tabcab"},
        "room": {"bench1": "console", "bench2": "cardreader", "mid": "tape", "high": "mainframe"},
        "rack": {"bench1": "tower", "bench2": "tower2", "mid": "rack", "high": "cabinet"},
    }
    size = {"console": (30, 24), "cardreader": (22, 24), "tower": (26, 21), "tower2": (10, 21),
            "rack": (18, 52), "cabinet": (22, 54), "tape": (20, 48), "mainframe": (30, 48),
            "keypunch": (24, 22), "sorter": (30, 22), "tabcab": (30, 36)}
    for f, kinds in fam.items():
        slots = []
        k = kinds["bench1"]
        slots.append(("bench1", k, F4_BENCH[0] + (-2 if f == "tab" else 4), 140 - size[k][1], [1, 2, 3, 4]))
        k = kinds["bench2"]
        slots.append(("bench2", k, F4_BENCH[0] + {"rack": 34, "room": 26, "tab": 22}[f], 140 - size[k][1], [2, 3, 4]))
        for b in F4_MID:
            k = kinds["mid"]
            slots.append((b, k, F4_BAYS[b] + (30 - size[k][0]) // 2, FL - 2 - size[k][1], [3, 4]))
        for b in F4_HIGH:
            k = kinds["high"]
            slots.append((b, k, F4_BAYS[b] + (30 - size[k][0]) // 2, FL - 2 - size[k][1], [4]))
        for slot, k, ax, ay, tiers in slots:
            base = unit(k, "off")
            if slot.startswith("b"):
                base.drop_shadow(size[k][1] + 2, 4)
            add(f"{f}-{slot}", base, ax, ay, f, tiers, {}, f"{k}, dark")
            add(f"{f}-{slot}-green", unit(k, "green"), ax, ay, f, tiers, {"led": "green"}, f"{k}: running lamps and screen, changing as it works",
                frames=[unit(k, "green", n) for n in range(4)], seq=F4_GREEN_SEQ)
            add(f"{f}-{slot}-amber", unit(k, "amber"), ax, ay, f, tiers, {"led": "amber"}, f"{k}: amber, power or cooling short, pulsing",
                frames=[unit(k, "amber", n) for n in range(2)], seq=F4_AMBER_SEQ)
    # cable bundles laid in the tray over the occupied bays, with drops
    cables = []
    for name, bays, tiers in (("cables-mid", F4_MID, [3, 4]), ("cables-high", F4_HIGH, [4])):
        c = Cells()
        for b in bays:
            x0 = F4_BAYS[b] - 6
            for x in range(x0, x0 + 42):
                c.put(x, 76, "teal", 5)
                c.put(x, 77, "navy", 4 if x % 2 else 3)
                c.put(x, 78, "teal", 3)
                c.put(x, 79, "ink", 2)
                if (x - x0) % 8 == 0:
                    for y in range(76, 80):
                        c.put(x, y, "steel", 4 if y == 76 else 3)
            xd = F4_BAYS[b] + 13
            for y in range(80, FL - 54):
                c.put(xd, y, "teal", 4 if y % 6 else 5)
                c.put(xd + 1, y, "navy", 4)
                c.put(xd + 2, y, "teal", 2)
        cables.append((name, c, tiers))
    L[:0] = [{"name": n, "cells": c, "x": 0, "y": 0, "tiers": t, "note": "cable bundles in the tray and drops to the bays", "state": {}} for n, c, t in cables]
    add("operator", figure("tech", 1).drop_shadow(47, 5), 136, FL - 49, None, [0, 1, 2, 3, 4], {}, "operator in a lab coat with a clipboard")
    return L


F4_MOCK_STATES = {
    "tab-d1-green": {"family": "tab", "tier": 1, "led": "green"},
    "tab-d3-green": {"family": "tab", "tier": 3, "led": "green"},
    "room-d1-green": {"family": "room", "tier": 1, "led": "green"},
    "room-d3-off": {"family": "room", "tier": 3, "led": "off"},
    "room-d4-green": {"family": "room", "tier": 4, "led": "green"},
    "room-d4-amber": {"family": "room", "tier": 4, "led": "amber"},
    "rack-d0": {"family": "rack", "tier": 0, "led": "off"},
    "rack-d2-green": {"family": "rack", "tier": 2, "led": "green"},
    "rack-d3-green": {"family": "rack", "tier": 3, "led": "green"},
    "rack-d4-green": {"family": "rack", "tier": 4, "led": "green"},
    "rack-d4-amber": {"family": "rack", "tier": 4, "led": "amber"},
}


def f4_shows(r, st):
    if "family" in r and r["family"] != st["family"]:
        return False
    if "tiers" in r and st["tier"] not in r["tiers"]:
        return False
    return all(st.get(k) == v for k, v in r.get("state", {}).items())


# ---------------------------------------------------------------- export
FIRE_FLICKER = [1.0, 0.86, 1.14]           # firelight strengths, frame 0 = still
FIRE_FLICKER_SEQ = [0, 0, 0, 1, 1, 0, 0, 2, 2, 2, 0, 0, 1, 1, 1, 0, 2, 2, 0, 0, 0, 1, 0, 2]


def write_strip(ims, path):
    """Frames side by side, cropped to the bounding box of all of them."""
    boxes = [im.getbbox() for im in ims if im.getbbox()]
    bb = (min(b[0] for b in boxes), min(b[1] for b in boxes), max(b[2] for b in boxes), max(b[3] for b in boxes))
    fw, fh = bb[2] - bb[0], bb[3] - bb[1]
    strip = Image.new("RGBA", (fw * len(ims), fh), (0, 0, 0, 0))
    for i, im in enumerate(ims):
        strip.paste(im.crop(bb), (i * fw, 0))
    strip.save(path)
    return bb


def export_room(room, shell, layers, light, outdir, fire=None):
    os.makedirs(os.path.join(outdir, "kit", room), exist_ok=True)
    lv = light.build()
    flv = fire.build() if fire is not None else None
    base = render(shell, lv)
    base_fire = render(shell, lv, fire=flv) if flv else None
    base.convert("RGB").save(os.path.join(outdir, "kit", room, "shell.png"))
    out = []
    if base_fire is not None:
        a, b = base.load(), base_fire.load()
        fl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        f = fl.load()
        for y in range(CROP[1]):              # the phone never shows lower
            for x in range(W):
                if a[x, y] != b[x, y]:
                    f[x, y] = b[x, y]
        # The light steps between three strengths (frame 0 = the still), so
        # the stepped bands on the brick breathe with the fire. Each frame is
        # the shell as the fire lights it, where any frame differs from cold.
        frames = []
        for k, strength in enumerate(FIRE_FLICKER):
            if k == 0:
                bf = base_fire
            else:
                fk = Light(ambient=0.0)
                fk.cones = [(x, y, rx, ry, s * strength) for x, y, rx, ry, s in fire.cones]
                bf = render(shell, lv, fire=fk.build())
            frames.append(bf)
        pa = [f.load() for f in frames]
        lit = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        lp = lit.load()
        for y in range(CROP[1]):              # the phone never shows lower
            for x in range(W):
                if any(p[x, y] != a[x, y] for p in pa):
                    lp[x, y] = (255, 255, 255, 255)
        mask = lit.getbbox()
        ims = []
        for p in pa:
            fl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            f = fl.load()
            for y in range(mask[1], mask[3]):
                for x in range(mask[0], mask[2]):
                    if lp[x, y][3]:
                        f[x, y] = p[x, y]
            ims.append(fl)
        bb = write_strip(ims, os.path.join(outdir, "kit", room, "firelight.png"))
        out.append({"file": f"{room}/firelight.png", "x": bb[0], "y": bb[1], "w": bb[2] - bb[0], "h": bb[3] - bb[1],
                    "note": "kiln firelight on walls and floor (drawn first), flickering in three steps", "state": {"refining": True},
                    "frames": len(FIRE_FLICKER), "seq": FIRE_FLICKER_SEQ})
    expanded = []
    for L in layers:
        if flv is not None and not L.get("fire") and "refining" not in L.get("state", {}) and not L.get("frames"):
            cells = place(None, L["cells"], L["x"], L["y"])
            if render(cells, lv, base=base).tobytes() != render(cells, lv, base=base_fire, fire=flv).tobytes():
                expanded.append({**L, "state": {**L["state"], "refining": False}})
                expanded.append({**L, "name": L["name"] + "-firelit", "state": {**L["state"], "refining": True}, "fire": True})
                continue
        expanded.append(L)
    for L in expanded:
        on_fire = L.get("fire")
        b = base_fire if on_fire else base
        fn = f"{L['name']}.png"
        if L.get("frames"):
            ims = [render(place(None, fc, L["x"], L["y"]), lv, base=b, fire=flv if on_fire else None) for fc in L["frames"]]
            bb = write_strip(ims, os.path.join(outdir, "kit", room, fn))
        else:
            cells = place(None, L["cells"], L["x"], L["y"])
            im = render(cells, lv, base=b, fire=flv if on_fire else None)
            bb = im.getbbox()
            crop = im.crop(bb)
            crop.save(os.path.join(outdir, "kit", room, fn))
        rec = {"file": f"{room}/{fn}", "x": bb[0], "y": bb[1], "w": bb[2] - bb[0], "h": bb[3] - bb[1], "note": L["note"]}
        if L.get("frames"):
            rec["frames"], rec["seq"] = len(L["frames"]), L["seq"]
        for k in ("tiers", "state", "family"):
            if k in L:
                rec[k] = L[k]
        if bb[1] < CROP[0] or bb[3] > CROP[1] + 1:
            rec["outside_crop_rows"] = [bb[1], bb[3]]
        out.append(rec)
    return out


def compose(outdir, room, recs, keep, light_shell="shell.png"):
    im = Image.open(os.path.join(outdir, "kit", room, light_shell)).convert("RGBA")
    for r in recs:
        if keep(r):
            if r["file"].startswith("cat/"):   # shared roomCast.js cat sprite, from the repo
                repo = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
                sp = Image.open(os.path.join(repo, "public", "rooms", "hq", r["file"])).convert("RGBA")
            else:
                sp = Image.open(os.path.join(outdir, "kit", r["file"])).convert("RGBA")
            if r.get("frames"):
                sp = sp.crop((0, 0, r["w"], r["h"]))
            im.alpha_composite(sp, (r["x"], r["y"]))
    return im.convert("RGB")


def main(outdir):
    os.makedirs(outdir, exist_ok=True)
    manifest = {"canvas": [W, H], "crop_rows": [CROP[0], CROP[1] - 1], "rooms": {}}
    b2 = export_room("b2", b2_shell(), b2_layers(), b2_light(), outdir)
    manifest["rooms"]["b2"] = {"shell": "b2/shell.png", "state": "warehouse fill tier 0-3 (0-25, 25-50, 50-75, 75-100%)", "layers": b2}
    if "f1_shell" in globals():
        f1 = export_room("1f", f1_shell(), f1_layers(), f1_light(), outdir, fire=f1_fire())
        manifest["rooms"]["1f"] = {"shell": "1f/shell.png", "state": "refining on/off; sand, coil and glass levels", "layers": f1}
    f4 = export_room("4f", f4_shell(), f4_layers(), f4_light(), outdir)
    manifest["rooms"]["4f"] = {"shell": "4f/shell.png", "state": "family room/rack; density 0-4; led off/green/amber", "layers": f4}
    manifest = apply_cat_scale(manifest, outdir)
    b2 = manifest["rooms"]["b2"]["layers"]
    f4 = manifest["rooms"]["4f"]["layers"]
    with open(os.path.join(outdir, "kit", "manifest.json"), "w") as f:
        json.dump(manifest, f, indent=1)
    # composites straight from the exported PNGs (proves the kit works)
    for t in range(4):
        compose(outdir, "b2", b2, lambda r, t=t: t in r["tiers"]).save(os.path.join(outdir, f"b2-tier{t}.png"))
    if "1f" in manifest["rooms"]:
        f1 = manifest["rooms"]["1f"]["layers"]
        for name, st in F1_MOCK_STATES.items():
            compose(outdir, "1f", f1, lambda r, st=st: f1_shows(r, st)).save(os.path.join(outdir, f"1f-{name}.png"))
    for name, st in F4_MOCK_STATES.items():
        compose(outdir, "4f", f4, lambda r, st=st: f4_shows(r, st)).save(os.path.join(outdir, f"4f-{name}.png"))
    return manifest


def install(repo, outdir="/tmp/hq-rooms-v5"):
    """Write the kit into the game: PNGs under public/rooms/hq/v5/ and the
    layer table as src/lib/hqLayers.js (generated; don't edit by hand)."""
    import shutil
    m = main(outdir)
    dst = os.path.join(repo, "public", "rooms", "hq", "v5")
    shutil.rmtree(dst, ignore_errors=True)
    for room in m["rooms"]:
        shutil.copytree(os.path.join(outdir, "kit", room), os.path.join(dst, room))
    rooms = {}
    for room, info in m["rooms"].items():
        layers = []
        for r in info["layers"]:
            # the 4F cat is the shared sprite in /rooms/hq/cat/, not a v5 kit file
            src = f"/rooms/hq/{r['file']}" if r["file"].startswith("cat/") else f"/rooms/hq/v5/{r['file']}"
            e = {"src": src, "x": r["x"], "y": r["y"], "w": r["w"], "h": r["h"]}
            if "family" in r:
                e["family"] = r["family"]
            if "tiers" in r:
                e["tiers"] = r["tiers"]
            if r.get("state"):
                e["state"] = r["state"]
            if r.get("frames"):
                e["frames"] = r["frames"]
                e["seq"] = r["seq"]
            layers.append(e)
        rooms[room] = {"shell": f"/rooms/hq/v5/{info['shell']}", "layers": layers}
    lines = ["{"]
    for room, info in rooms.items():
        lines.append(f"  {json.dumps(room)}: {{")
        lines.append(f"    shell: {json.dumps(info['shell'])},")
        lines.append("    layers: [")
        for e in info["layers"]:
            lines.append("      " + json.dumps(e, separators=(", ", ": ")) + ",")
        lines.append("    ],")
        lines.append("  },")
    lines.append("}")
    body = "\n".join(lines)
    with open(os.path.join(repo, "src", "lib", "hqLayers.js"), "w") as f:
        f.write("// Generated by scripts/art/hq_rooms_v5.py (v5 SotN room kit, owner\n"
                "// approved Dec 7, 2026). Don't edit by hand: rerun the script.\n"
                "// Each room: one 360x200 shell plus prop layers at fixed x/y (room\n"
                "// pixels), drawn in this order. B2 layers list the warehouse fill tiers\n"
                "// (0-3) that show them; 1F layers list the state they need; 4F layers\n"
                "// list their machine family, density tiers (0-4) and lamp state.\n"
                f"export const HQ_ROOM_LAYERS = {body};\n")




# ---------------------------------------------------------------- cats at the roomCast.js 0.5x scale
# Andrew approved the 4F and B2 cat previews on Dec 23, 2026.
# B2: the sleeping crate cat is redrawn at the shared #294 cat scale (head
# and body match cat-lie.png). The crate keeps its pixels and place; the
# strip grows 4 rows upward (25x26 -> 25x30, y 141 -> 137).
# 4F: the shared sitting cat (public/rooms/hq/cat/cat-sit-blink-strip.png,
# 20x25, frame 0 eyes open) sits beside the operator at x 161, feet row 164.
CAT_PAL = {
    "K": (52, 22, 34), "k": (150, 70, 36), "S": (112, 46, 40), "D": (178, 80, 34),
    "M": (226, 128, 48), "L": (245, 175, 75), "H": (254, 220, 150), "C": (232, 196, 150),
    "W": (250, 236, 206), "E": (28, 30, 20), "N": (220, 118, 112),
}
CAT_DITHER = {"z": ("D", "M"), "x": ("M", "L")}
B2_SLEEP_CAT = [
    "....K...K..............",
    "...kLK.KSK...kkkkkk....",
    "...kLLkMSKkkLLLxLLLk...",
    "..kLLLLLDLkLLxLLxLLLk..",
    ".kLLEELLLLLLxLLxLLMMDk.",
    ".kLLEELLLLLxLLLxLMMDDK.",
    ".kLLLCCLLLMMzMMzMMDDSK.",
    "..kLCCWCMMMzMMMzMDDSDK.",
    "..kKCCWCKMDDDSDDSDDSDK.",
    "...KKCKKKSDDSDDSDDDDS..",
]
B2_SLEEP_TAILS = {
    0: [],
    1: [((20, 5), "D"), ((21, 5), "K"), ((21, 4), "M"), ((22, 4), "K"), ((22, 3), "D"), ((22, 2), "K")],
    2: [((20, 5), "D"), ((21, 5), "K"), ((21, 4), "M"), ((22, 4), "K"), ((22, 3), "M"), ((22, 2), "L"),
        ((22, 1), "K"), ((21, 2), "K"), ((21, 1), "K")],
}
B2_OLD_FUR = {(106, 46, 22), (166, 88, 38), (214, 138, 70), (242, 190, 126), (48, 18, 14), (18, 22, 34)}
F4_CAT_SEQ = [0] * 57 + [1] * 2 + [0] * 61   # the lobby cat's blink timing


def _paint_sleep_cat(tail):
    rows = B2_SLEEP_CAT
    im = Image.new("RGBA", (max(len(r) for r in rows), len(rows)), (0, 0, 0, 0))
    px = im.load()
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch == ".":
                continue
            if ch in CAT_DITHER:
                ch = CAT_DITHER[ch][(x + y) % 2]
            px[x, y] = CAT_PAL[ch] + (255,)
    for (x, y), ch in B2_SLEEP_TAILS[tail]:
        px[x, y] = CAT_PAL[ch] + (255,)
    return im


def b2_cat_crate_05x(path):
    """Rewrite a generated 75x26 cat-crate strip as the 75x30 strip with the
    0.5x sleeping cat. Reads the old strip (3 frames of 25x26)."""
    old = Image.open(path).convert("RGBA")
    if old.size == (75, 30):
        return                      # already the new strip
    assert old.size == (75, 26), old.size
    out = Image.new("RGBA", (75, 30), (0, 0, 0, 0))
    for f in range(3):
        crate = old.crop((f * 25, 0, f * 25 + 25, 26))
        px = crate.load()
        for y in range(0, 8):       # paint out the old small cat
            for x in range(25):
                if px[x, y][3] and px[x, y][:3] in B2_OLD_FUR:
                    px[x, y] = (0, 0, 0, 0)
        for x in range(7, 19):      # crate top edge under the old cat
            px[x, 7] = (54, 30, 22, 255)
        for x in range(8, 18):      # the old cat's dark seam on the crate top
            if px[x, 8][:3] == (48, 18, 14):
                px[x, 8] = (166, 120, 68, 255)
        fr = Image.new("RGBA", (25, 30), (0, 0, 0, 0))
        fr.alpha_composite(crate, (0, 4))
        fr.alpha_composite(_paint_sleep_cat(f), (2, 2))
        out.alpha_composite(fr, (f * 25, 0))
    out.save(path)


def apply_cat_scale(manifest, outdir):
    b2 = manifest["rooms"]["b2"]["layers"]
    for r in b2:
        if r["file"] == "b2/cat-crate.png":
            b2_cat_crate_05x(os.path.join(outdir, "kit", "b2", "cat-crate.png"))
            r["y"], r["h"] = r["y"] - 4, 30
    f4 = manifest["rooms"]["4f"]["layers"]
    if not any(r["file"] == "cat/cat-sit-blink-strip.png" for r in f4):
        f4.append({"file": "cat/cat-sit-blink-strip.png", "x": 161, "y": 140, "w": 20, "h": 25,
                   "tiers": [0, 1, 2, 3, 4], "frames": 2, "seq": F4_CAT_SEQ,
                   "note": "shared 25 px sitting cat beside the operator (roomCast.js 0.5x rule)"})
    return manifest

if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--install":
        install(sys.argv[2])
    else:
        main(sys.argv[1] if len(sys.argv) > 1 else "/tmp/v5")
