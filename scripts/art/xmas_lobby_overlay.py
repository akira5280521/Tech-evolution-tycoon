#!/usr/bin/env python3
"""Shared HQ Lobby December overlay, xmas-lobby-a..d.png (360x240).

The generator that drew the approved 0.0.40 Lobby overlay (Option B
mini-lights, stockings, 4-frame staggered twinkle), kept here so the Lobby
overlay can be rebuilt byte for byte. Dec 23, 2026 (Andrew, 9:31 PM MT): the
foreground Christmas tree read a bit short, so it is redrawn taller and a
little wider (TREE_SCALE_Y 1.35, TREE_SCALE_X 1.10) on the same base line
(stand bottom y228), in every frame. Only the Lobby frames are written; the
2F / B1 overlays and the cat hat are untouched.

  python3 scripts/art/xmas_lobby_overlay.py          # write the 4 Lobby PNGs
  python3 scripts/art/xmas_lobby_overlay.py --check  # fail if any PNG differs
"""
import io, os, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "..", "public", "rooms", "hq", "xmas")

def C(h):
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), 255)

P = {
    "ink": C("14101f"),
    "cord": C("1f3a24"),
    "cord_hi": C("34593a"),
    "a_dk": C("8a4e14"), "a_md": C("d98c2b"), "a_lt": C("f6c45a"), "a_hi": C("fbe6a0"),
    "r_dk": C("5e1a22"), "r_md": C("a8323a"), "r_lt": C("d4564e"), "r_hi": C("ee8a72"),
    "g_dk": C("173f2a"), "g_md": C("2c7a45"), "g_lt": C("4fae62"), "g_hi": C("93d88a"),
    "c_dk": C("1d4a5c"), "c_md": C("3a8aa0"), "c_lt": C("6cc2cf"), "c_hi": C("b6e8ea"),
    "socket": C("4a3a2a"),
    "glow_w": C("a8702c"), "glow_w2": C("6e4a22"),
    "glow_g": C("2f6a40"), "glow_c": C("2f6e80"),
    "sr_dk": C("5a1620"), "sr_md": C("8e2430"), "sr_lt": C("b83a3e"), "sr_hi": C("d9605a"),
    "sr_out": C("2c0f1a"),
    "sg_dk": C("143a26"), "sg_md": C("245c38"), "sg_lt": C("3a7e4a"), "sg_hi": C("5aa262"),
    "sg_out": C("0e1e1a"),
    "cr_dk": C("9a8662"), "cr_md": C("c9b58c"), "cr_lt": C("e6d6ae"), "cr_hi": C("f4e8c8"),
    "hook": C("8a7040"),
    "shadow": C("1a1220"),
    "t_dk": C("10281c"), "t_md": C("1d4a2c"), "t_lt": C("2f6e3c"), "t_hi": C("4f9a52"), "t_rim": C("7cc06a"),
    "t_out": C("0b1a14"),
    "garland": C("c9a24a"), "garland_dk": C("8a6a2a"),
    "star": C("e8b84a"), "star_hi": C("fbe6a0"), "star_dk": C("9a6e22"),
    "wood_dk": C("3a2414"), "wood_md": C("6a4424"), "wood_lt": C("94642f"),
    "sk_dk": C("6e1f28"), "sk_md": C("9c2f36"), "sk_lt": C("c24a44"),
    # resting (unlit-warm) bulb states for the 4-frame staggered twinkle
    "a_off": C("5a3410"), "r_off": C("43141a"), "g_off": C("102c1d"), "c_off": C("143442"),
    "a_dim": C("a8661e"), "r_dim": C("7e262c"), "g_dim": C("215e35"), "c_dim": C("2c6a7c"),
}
BULB = {
    "a": ("a_dk", "a_md", "a_lt", "a_hi", "glow_w"),
    "r": ("r_dk", "r_md", "r_lt", "r_hi", "glow_w2"),
    "g": ("g_dk", "g_md", "g_lt", "g_hi", "glow_g"),
    "c": ("c_dk", "c_md", "c_lt", "c_hi", "glow_c"),
}

class Canvas:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        self.px = self.im.load()
    def put(self, x, y, key):
        x, y = int(x), int(y)
        if 0 <= x < self.w and 0 <= y < self.h:
            self.px[x, y] = P[key] if isinstance(key, str) else key
    def get(self, x, y):
        if 0 <= x < self.w and 0 <= y < self.h:
            return self.px[x, y]
        return (0, 0, 0, 0)
    def empty(self, x, y):
        return self.get(x, y)[3] == 0

def curve_y(x, x0, x1, y_end, sag):
    t = (x - x0) / max(1, (x1 - x0))
    return y_end + sag * 4 * t * (1 - t)

FRAMES = (0, 1, 2, 3)
FRAME_TAGS = {0: "frameA", 1: "frameB", 2: "frameC", 3: "frameD"}
# Colour-subset phases: string lights brighten amber -> red -> green -> cyan
# on frames A -> B -> C -> D; the Lobby tree bulbs run one step behind so the
# tree and the strings never peak together (staggered, cozy, not strobing).
STRING_PHASE = {"a": 0, "r": 1, "g": 2, "c": 3}
TREE_PHASE = {"a": 1, "r": 2, "g": 3, "c": 0}

def bulb_state(kind, frame, phases):
    """'peak' on the subset's own frame, 'fade' on the frame after, else 'rest'."""
    if frame is None:
        return "peak"
    d = (frame - phases[kind]) % 4
    return "peak" if d == 0 else ("fade" if d == 1 else "rest")

def string_lights(cv, spans, frame, step=7, phase=0):
    cord_pts = {}
    for (x0, x1, ye, sag) in spans:
        prev = None
        for x in range(x0, x1 + 1):
            y = int(round(curve_y(x, x0, x1, ye, sag)))
            cord_pts[x] = y
            cv.put(x, y, "cord")
            if prev is not None and abs(y - prev) > 1:
                for yy in range(min(y, prev) + 1, max(y, prev)):
                    cv.put(x, yy, "cord")
            prev = y
        for xa in (x0, x1):
            cv.put(xa, cord_pts[xa] - 1, "hook")
    bulbs = []
    idx = 0
    for (x0, x1, ye, sag) in spans:
        x = x0 + 3 + phase
        while x <= x1 - 3:
            bulbs.append((x, cord_pts[x], idx))
            idx += 1
            x += step
    order = ["a", "r", "a", "g", "a", "c"]
    for (x, cy, i) in bulbs:
        kind = order[i % len(order)]
        dk, md, lt, hi, glow = BULB[kind]
        st = bulb_state(kind, frame, STRING_PHASE)
        cv.put(x, cy + 1, "socket")
        top = cy + 2
        if st == "peak":
            rows = [
                [md, lt, dk],
                [lt, hi, lt],
                [md, hi, md],
                [dk, md, dk],
            ]
        elif st == "fade":
            rows = [
                [dk, md, dk],
                [md, lt, md],
                [md, md, dk],
                [dk, dk, dk],
            ]
        else:
            off, dim = kind + "_off", kind + "_dim"
            rows = [
                [off, dk, off],
                [dk, dim, dk],
                [dk, dk, off],
                [off, dk, off],
            ]
        for r, row in enumerate(rows):
            for c, k in enumerate(row):
                cv.put(x - 1 + c, top + r, k)
        if st == "peak":
            cv.put(x - 1, top + 1, hi)
            # crisp 1 px pixel glow: sides + below, plus diagonal sparks
            for gx, gy in ((x - 2, top + 1), (x + 2, top + 1), (x, top + 4),
                           (x - 2, top), (x + 2, top + 3)):
                if cv.empty(gx, gy):
                    cv.put(gx, gy, glow)
        elif st == "fade":
            cv.put(x - 1, top + 1, lt)
    return bulbs

STOCK_W, STOCK_H = 8, 13
def stocking(cv, x, y, tone="r", flip=False):
    dk, md, lt, hi, out = (("sr_dk", "sr_md", "sr_lt", "sr_hi", "sr_out") if tone == "r"
                          else ("sg_dk", "sg_md", "sg_lt", "sg_hi", "sg_out"))
    mask = [
        ".######.",
        ".######.",
        ".######.",
        "..####..",
        "..####..",
        "..####..",
        "..####..",
        "..####..",
        "..#####.",
        "..######",
        "..######",
        "...#####",
        "....###.",
    ]
    W = 8
    cells = set()
    for r, row in enumerate(mask):
        for c, ch in enumerate(row):
            if ch == "#":
                cells.add(((W - 1 - c) if flip else c, r))
    for (c, r) in cells:
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            if (c + dx, r + dy) not in cells:
                cv.put(x + c + dx, y + r + dy, out)
    for (c, r) in sorted(cells, key=lambda p: (p[1], p[0])):
        cc = (W - 1 - c) if flip else c
        if r <= 2:
            if r == 0:
                k = "cr_lt"
            elif r == 1:
                k = "cr_md" if cc % 2 == 0 else "cr_lt"
            else:
                k = "cr_dk"
            if cc >= 5:
                k = {"cr_lt": "cr_md", "cr_md": "cr_dk", "cr_dk": "cr_dk"}[k]
            if cc == 1 and r == 0:
                k = "cr_hi"
        else:
            if cc <= 2:
                k = lt
            elif cc <= 4:
                k = md
            else:
                k = dk
            if r >= 9:
                if r == 9 and cc <= 4:
                    k = lt
                if r >= 11:
                    k = dk if cc >= 4 else md
            if r in (4, 6) and 2 <= cc <= 4:
                if (cc + r) % 2 == 0:
                    k = lt if k == md else md
            if cc == 2 and r == 3:
                k = hi
        cv.put(x + c, y + r, k)
    cv.put(x + (5 if flip else 2), y - 2, out)
    cv.put(x + (5 if flip else 2), y - 1, "hook")

def stocking_shadow(cv, x, y):
    for r in range(3, STOCK_H + 1):
        sx = x + STOCK_W + 1
        if cv.empty(sx, y + r):
            cv.put(sx, y + r, "shadow")

def tree_lights(cv, lights, frame):
    """2x2 tree bulbs with 3 states: peak (bright core + 1 px glow), fade
    (mid), rest (dark unlit-warm). Only these pixels change between frames."""
    for (x, y, kind) in lights:
        dk, md, lt, hi, glow = BULB[kind]
        st = bulb_state(kind, frame, TREE_PHASE)
        if st == "peak":
            cv.put(x, y, hi); cv.put(x + 1, y, lt)
            cv.put(x, y + 1, lt); cv.put(x + 1, y + 1, md)
            for gx, gy in ((x - 1, y), (x + 2, y + 1), (x, y - 1), (x + 1, y + 2)):
                if cv.empty(gx, gy):
                    cv.put(gx, gy, glow)
        elif st == "fade":
            cv.put(x, y, lt); cv.put(x + 1, y, md)
            cv.put(x, y + 1, md); cv.put(x + 1, y + 1, dk)
        else:
            off, dim = kind + "_off", kind + "_dim"
            cv.put(x, y, dim); cv.put(x + 1, y, dk)
            cv.put(x, y + 1, dk); cv.put(x + 1, y + 1, off)

# Dec 23, 2026 (Andrew, 9:31 PM MT): the Lobby tree read a bit short. Same
# drawing, stretched vertically by TREE_SCALE_Y about the stand and widened by
# TREE_SCALE_X about the trunk; stand, tree skirt and base line stay put.
TREE_SCALE_Y = 1.35
TREE_SCALE_X = 1.10


def tree(cv, cx, base_y, frame=None):
    sy, sx = TREE_SCALE_Y, TREE_SCALE_X

    def Y(off):
        return base_y - int(round(off * sy))

    def X(dx):
        return cx + int(round(dx * sx))

    stand_top = base_y - 3
    skirt_top = stand_top - 3
    tiers = [
        (Y(42), Y(32), int(round(7 * sx))),
        (Y(34), Y(22), int(round(11 * sx))),
        (Y(25), Y(12), int(round(15 * sx))),
        (Y(15), skirt_top + 1, int(round(18 * sx))),
    ]
    body = {}
    for ti, (yt, yb, hw) in enumerate(tiers):
        hgt = yb - yt
        for y in range(yt, yb + 1):
            t = (y - yt) / hgt
            half = 1 + t * (hw - 1)
            lo = int(round(cx - half)); hr = int(round(cx + half))
            for x in range(lo, hr + 1):
                body[(x, y)] = ti
        for x in range(int(round(cx - hw)), int(round(cx + hw)) + 1, 3):
            body[(x, yb + 1)] = ti
    for (x, y) in body:
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (-1, -1), (1, -1)):
            if (x + dx, y + dy) not in body:
                if cv.empty(x + dx, y + dy):
                    cv.put(x + dx, y + dy, "t_out")
    bayer = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]
    for (x, y), ti in sorted(body.items(), key=lambda p: (p[0][1], p[0][0])):
        yt, yb, hw = tiers[ti]
        t = (y - yt) / max(1, (yb - yt))
        rel = (x - cx) / max(1.0, hw)
        v = 0.55 - 0.35 * rel - 0.25 * t + 0.15 * (1 - ti / 3)
        if v > 0.72:
            k = "t_rim"
        elif v > 0.55:
            k = "t_hi"
        elif v > 0.38:
            k = "t_lt"
        elif v > 0.22:
            k = "t_md"
        else:
            k = "t_dk"
        bth = (bayer[y % 4][x % 4] + 0.5) / 16
        for edge, up, dn in ((0.72, "t_rim", "t_hi"), (0.55, "t_hi", "t_lt"), (0.38, "t_lt", "t_md"), (0.22, "t_md", "t_dk")):
            if abs(v - edge) < 0.05:
                k = up if (v - edge) / 0.1 + 0.5 > bth else dn
        if ti > 0:
            pyt, pyb, phw = tiers[ti - 1]
            # shadow cast by the tier above: a thin band along that tier's
            # drooping lower edge, deepest right under its middle
            if y == pyb + 1 and abs(x - cx) <= phw:
                k = "t_dk" if abs(x - cx) < phw * 0.55 else "t_md"
            elif y == pyb + 2 and abs(x - cx) <= phw * 0.8 and (x % 2 == 0):
                k = "t_md" if k not in ("t_dk",) else k
            elif y == pyb + 3 and abs(x - cx) <= phw * 0.7 and (x + y) % 2 == 0:
                k = "t_md" if k not in ("t_dk",) else k
        if k in ("t_lt", "t_md") and (x * 7 + y * 3) % 11 == 0:
            k = "t_md" if k == "t_lt" else "t_dk"
        cv.put(x, y, k)
    for (off, hw, ph) in ((27, 9, 0), (18, 13, 1)):
        yy = Y(off)
        hw = int(round(hw * sx))
        for x in range(cx - hw, cx + hw + 1):
            y = yy + (1 if (x - cx + ph) % 4 in (0, 1) else 0) + (2 if (x - cx + ph) % 4 == 2 else 0)
            if (x, y) in body:
                cv.put(x, y, "garland" if (x % 2 == 0) else "garland_dk")
    lights0 = [(cx - 2, 37, "a"), (cx + 3, 35, "r"),
               (cx - 6, 29, "c"), (cx + 1, 30, "a"), (cx + 6, 27, "g"),
               (cx - 9, 21, "r"), (cx - 3, 22, "a"), (cx + 4, 20, "c"), (cx + 10, 22, "a"),
               (cx - 13, 13, "a"), (cx - 7, 11, "g"), (cx, 13, "r"), (cx + 7, 12, "a"), (cx + 13, 11, "c")]
    lights = [(X(x - cx), Y(off), kind) for (x, off, kind) in lights0]
    tree_lights(cv, lights, frame)
    sy0 = Y(42)
    star = [
        "....#....",
        "...###...",
        ".#######.",
        "#########",
        "..#####..",
        "..##.##..",
        ".##...##.",
    ]
    for r, row in enumerate(star):
        for c, ch in enumerate(row):
            if ch == "#":
                k = "star"
                if c <= 3 and r <= 3:
                    k = "star_hi" if (c == 3 or r == 2) else "star"
                if c > 4 or r >= 5:
                    k = "star_dk"
                cv.put(cx - 4 + c, sy0 - 7 + r, k)
    for y in range(skirt_top, stand_top):
        half = 9 + (y - skirt_top)
        for x in range(cx - half, cx + half + 1):
            k = "sk_md"
            if y == skirt_top:
                k = "sk_lt"
            if x > cx + half - 3:
                k = "sk_dk"
            if (x - cx) % 5 == 0:
                k = "sk_dk" if k != "sk_lt" else "sk_md"
            cv.put(x, y, k)
    for y in range(stand_top, base_y + 1):
        half = 4 if y < base_y else 6
        for x in range(cx - half, cx + half + 1):
            k = "wood_md"
            if y == stand_top:
                k = "wood_lt"
            if x > cx + half - 2 or y == base_y:
                k = "wood_dk"
            cv.put(x, y, k)
    for x in range(cx - 8, cx + 10):
        if cv.empty(x, base_y + 1):
            cv.put(x, base_y + 1, "shadow")
    for x in range(cx - 5, cx + 8):
        if cv.empty(x, base_y + 2):
            cv.put(x, base_y + 2, "shadow")


# ---------------------------------------------------------- Option B mini-lights
# Subtle mini-light strands inside the phone-strip crop (rows 76-167) so the
# lights show on the cropped 2F / B1 cards (Andrew, Dec 21, 2026: Option B).
# Smaller than the upper-wall bulbs: 1 px cord, 1 px socket, 3x3 bulb, no
# side glow (keeps a 1 px gap to stockings, props and lamps). Same 4-frame
# staggered palette as the string lights: amber -> red -> green -> cyan peak
# on frames A -> B -> C -> D.
MINI_STEP = 6

def mini_lights(cv, spans, frame, step=MINI_STEP, phase=0, hooks=True, bulb_h=3):
    cord_pts = {}
    for (x0, x1, ye, sag) in spans:
        prev = None
        for x in range(x0, x1 + 1):
            y = int(round(curve_y(x, x0, x1, ye, sag)))
            cord_pts[x] = y
            cv.put(x, y, "cord")
            if prev is not None and abs(y - prev) > 1:
                for yy in range(min(y, prev) + 1, max(y, prev)):
                    cv.put(x, yy, "cord")
            prev = y
        if hooks:
            for xa in (x0, x1):
                cv.put(xa, cord_pts[xa] - 1, "hook")
    bulbs = []
    idx = 0
    for (x0, x1, ye, sag) in spans:
        x = x0 + 3 + phase
        while x <= x1 - 3:
            bulbs.append((x, cord_pts[x], idx))
            idx += 1
            x += step
    order = ["a", "r", "a", "g", "a", "c"]
    for (x, cy, i) in bulbs:
        kind = order[i % len(order)]
        dk, md, lt, hi, glow = BULB[kind]
        st = bulb_state(kind, frame, STRING_PHASE)
        cv.put(x, cy + 1, "socket")
        top = cy + 2
        if bulb_h == 3:
            if st == "peak":
                rows = [[md, hi, dk], [lt, hi, md], [dk, md, dk]]
            elif st == "fade":
                rows = [[dk, lt, dk], [md, lt, dk], [dk, dk, dk]]
            else:
                off, dim = kind + "_off", kind + "_dim"
                rows = [[off, dk, off], [dk, dim, dk], [off, dk, off]]
        else:
            # 2-row mini bulb (B1: keeps a clear row above the decade lamps)
            if st == "peak":
                rows = [[lt, hi, md], [dk, md, dk]]
            elif st == "fade":
                rows = [[md, lt, dk], [dk, dk, dk]]
            else:
                off, dim = kind + "_off", kind + "_dim"
                rows = [[dk, dim, dk], [off, dk, off]]
        for r, row in enumerate(rows):
            for c, k in enumerate(row):
                cv.put(x - 1 + c, top + r, k)
    return bulbs

# ---------------------------------------------------------------- Santa hats
# Tiny pixel Santa hats, stockings palette: red wool ramp sr_* + sr_out outline,
# muted off-white trim/pom cr_*. Legend: o outline, d/m/l/h red dark..highlight,
# 1/2/3/4 trim dark..highlight, '.' transparent.
HAT_KEYS = {"o": "sr_out", "d": "sr_dk", "m": "sr_md", "l": "sr_lt", "h": "sr_hi",
            "1": "cr_dk", "2": "cr_md", "3": "cr_lt", "4": "cr_hi"}
# Lobby desk cat (front view, ~15 px head): 13x8, tip flopping to the right.
HAT_LOBBY = [
    "........oo...",
    ".....oooh3o..",
    "...oollll3o..",
    "..olhhmmmdo..",
    ".olhhmmmddo..",
    ".olhmmmmdddo.",
    "o4333333321o.",
    ".o2111111oo..",
]
# 2F R&D cat (small, ~9 px head, faces left): 9x6, tip flopping to the left.
HAT_2F = [
    "...oo....",
    "..o3hoo..",
    "..o3lllo.",
    ".odmmmho.",
    "odddmmhlo",
    "o1233334o",
]
# B1 Archives cat (larger, ~12 px head, front view): 12x8, tip to the right.
HAT_B1 = [
    ".......oo...",
    ".....oooh3o.",
    "...oollll3o.",
    "..olhhmmmdo.",
    ".olhhmmmddo.",
    ".olhmmmmddo.",
    "o4333333321o",
    ".o211111oo..",
]
# Lobby cat offset per decade relative to the 1930s cat (template-matched on
# the head/ears box x166-184, y81-89; the blink strip positions agree).
LOBBY_CAT_OFFSET = {1930: (0, 0), 1940: (0, 0), 1950: (0, 0), 1960: (0, 0),
                    1970: (8, 3), 1980: (2, -1), 1990: (4, -1), 2000: (4, -1),
                    2010: (6, -1), 2020: (8, -1)}
LOBBY_HAT_XY = (168, 77)   # 1930s-1960s anchor (top-left of HAT_LOBBY)

def santa_hat(cv, x, y, art):
    for r, row in enumerate(art):
        for c, ch in enumerate(row):
            if ch != ".":
                cv.put(x + c, y + r, HAT_KEYS[ch])

def hat_mask_box(art):
    return len(art[0]), len(art)

MINI_2F = [(74, 142, 133, 1), (176, 218, 133, 1), (274, 292, 133, 1)]
MINI_B1 = [(138, 192, 123, 0)]

LAYOUT = {
    "lobby": {
        "size": (360, 240),
        "spans": [(4, 124, 43, 8), (236, 309, 43, 8)],
        "step": 7,
        "stockings": [(127, 131, "r", False), (145, 131, "g", False), (163, 131, "r", True)],
        "tree": (22, 228),
    },
    "2f": {
        "size": (360, 200),
        # moved up (Dec 21 QA): upper wall band, below the ceiling fluorescents
        # (bottom ~y16) and above the whiteboard top border (y42); right end
        # stops before the window's left jamb (x326)
        "spans": [(62, 150, 24, 4), (154, 244, 24, 4), (248, 322, 24, 4)],
        "step": 7,
        "stockings": [(146, 133, "r", False), (163, 133, "g", False), (262, 133, "r", True)],
        "tree": None,
        "hat": (297, 137, "HAT_2F"),
        # Option B mini-lights along the lab bench front lip (y131-132), in the
        # gaps beside the stockings (x146-154, x163-171, x261-269)
        "mini": MINI_2F,
        "mini_hooks": False,
    },
    "b1": {
        "size": (360, 200),
        # moved up (Dec 21 QA): wall just under the top beam (beam ends ~y6),
        # above the door frame (top y31), between the left trim (x5) and the
        # wood column (x88-111); the framed circuit board (top y12, x130-192)
        # and tape reels (right reel top y6) leave no clear upper wall on the right
        "spans": [(12, 86, 10, 3)],
        "step": 7,
        "stockings": [(166, 133, "r", False), (187, 133, "g", True)],
        "tree": None,
        "hat": (128, 131, "HAT_B1"),
        # Option B mini-lights along the upper display-case edge (lit lip y126)
        "mini": MINI_B1,
        "mini_hooks": False,
        "mini_bulb_h": 2,
    },
}

def build(name, frame, decade=None, hat=True, mini=True):
    L = LAYOUT[name]
    cv = Canvas(*L["size"])
    if L["tree"]:
        tree(cv, *L["tree"], frame)
    for (x, y, tone, flip) in L["stockings"]:
        stocking(cv, x, y, tone, flip)
    string_lights(cv, L["spans"], frame, L["step"])
    if mini and L.get("mini"):
        mini_lights(cv, L["mini"], frame, L.get("mini_step", MINI_STEP),
                    hooks=L.get("mini_hooks", True), bulb_h=L.get("mini_bulb_h", 3))
    if not hat:
        return cv.im
    if name == "lobby":
        dx, dy = LOBBY_CAT_OFFSET[decade or 1970]
        santa_hat(cv, LOBBY_HAT_XY[0] + dx, LOBBY_HAT_XY[1] + dy, HAT_LOBBY)
    elif L.get("hat"):
        x, y, art = L["hat"]
        santa_hat(cv, x, y, globals()[art])
    return cv.im

DECADES = tuple(range(1930, 2030, 10))

import sys
TAGS = {0: "a", 1: "b", 2: "c", 3: "d"}

def png_bytes(im):
    b = io.BytesIO()
    im.save(b, format="PNG", optimize=False)
    return b.getvalue()


def emit(outdir, check=False):
    bad = 0
    for fr in FRAMES:
        # Lobby: no cat hat baked in (the hat is its own sprite, placed per decade)
        im = build("lobby", fr, hat=False)
        path = os.path.join(outdir, f"xmas-lobby-{TAGS[fr]}.png")
        if check:
            if not os.path.exists(path) or Image.open(path).convert("RGBA").tobytes() != im.convert("RGBA").tobytes():
                print("differs:", path)
                bad += 1
        else:
            with open(path, "wb") as f:
                f.write(png_bytes(im))
    if check:
        print("xmas_lobby_overlay: %d differ" % bad)
        sys.exit(1 if bad else 0)
    print("xmas_lobby_overlay: wrote 4 Lobby PNGs to", outdir)


if __name__ == "__main__":
    emit(OUT, check="--check" in sys.argv)
