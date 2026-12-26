#!/usr/bin/env python3
"""Deterministic animated icon strips for the 9 Space world rows.

Each strip is a vertical stack of 128x128 opaque RGB frames saved under
public/icons/motion/<id>-strip.png. Locked still icons
(public/icons/space/<id>.png) are read-only inputs.

Invariants enforced by --check:
  - 128x128 opaque RGB frames on #0D0E20
  - Palette of every frame is a strict subset of its locked still icon's palette
    (hence <=64 colors, zero #FFFFFF/#000000, brightest < #FDFBF7)
  - Zero pixels changed outside each icon's active motion mask
  - Every consecutive frame step changes pixels, and loops seamlessly
  - 3/3 byte-identical deterministic rebuilds matching the files on disk
"""

from __future__ import annotations

import hashlib
import io
import math
import sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
MOTION_DIR = ROOT / "public" / "icons" / "motion"
GRID = 128
BG = (13, 14, 32)

BAYER4 = (
    (0, 8, 2, 10),
    (12, 4, 14, 6),
    (3, 11, 1, 9),
    (15, 7, 13, 5),
)


def bayer(x: int, y: int) -> float:
    return (BAYER4[y & 3][x & 3] + 0.5) / 16.0


def rgb(h: str) -> tuple[int, int, int]:
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def load_still(rel: str) -> Image.Image:
    im = Image.open(ROOT / rel)
    assert im.mode == "RGB" and im.size == (GRID, GRID), f"unexpected still: {rel}"
    return im


def save_png_bytes(im: Image.Image) -> bytes:
    buf = io.BytesIO()
    im.save(buf, format="PNG", optimize=True, compress_level=9)
    return buf.getvalue()


def stack_frames(frames: list[Image.Image]) -> Image.Image:
    strip = Image.new("RGB", (GRID, GRID * len(frames)))
    for i, fr in enumerate(frames):
        strip.paste(fr, (0, i * GRID))
    return strip


def pick(level: float, x: int, y: int, ramp: list):
    """Stepped ramp with 4x4 Bayer dither between steps; ramp[0] None = keep."""
    if level <= 0.0:
        return None
    steps = len(ramp) - 1
    v = min(1.0, level) * steps
    k = int(math.floor(v))
    frac = v - k
    if frac > bayer(x, y) and k < steps:
        k += 1
    return ramp[min(k, steps)]


def band(dist: float, width: float) -> float:
    return max(0.0, 1.0 - abs(dist) / width)


def wrap(d: float, n: float) -> float:
    d = d % n
    return d - n if d > n / 2 else d


def region(still: Image.Image, box, colors) -> list[tuple[int, int]]:
    px = still.load()
    x0, y0, x1, y1 = box
    cols = set(colors)
    return [(x, y) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1) if px[x, y] in cols]


def wave(t: float, cycles: float = 1.0, phase: float = 0.0) -> float:
    return 0.5 + 0.5 * math.sin(2 * math.pi * (t * cycles + phase))


# ---------------------------------------------------------------------------
# 1. rockets - 12 frames: exhaust plume flicker (hot core shimmer, tip pulse)
# ---------------------------------------------------------------------------
R_FLAME = rgb("f8c85c")
R_ORANGE = rgb("ee942a")
R_HOT = rgb("eae6de")
R_DARK = [rgb("0b0d14"), rgb("070814"), BG]


def build_rockets(still):
    px0 = still.load()
    flame = region(still, (60, 92, 76, 111), [R_FLAME, R_ORANGE])
    mask = set(flame)
    ys = [y for _, y in flame]
    top, bot = min(ys), max(ys)
    cx = 68.0
    frames = []
    n = 12
    for f in range(n):
        t = f / n
        im = still.copy()
        px = im.load()
        # plume length pulses twice per loop: tip recedes 0..3 rows
        cut = bot - 3.0 * (0.55 * wave(t, 2) + 0.45 * wave(t, 3, 0.2))
        sway = 1.2 * math.sin(2 * math.pi * t * 2)
        core_p = wave(t, 3, 0.1)
        for x, y in flame:
            depth = (y - top) / (bot - top)
            if y > cut + 0.5 and depth > 0.55:
                # dying tip: stepped fade to the dark exhaust shadow
                fade = min(1.0, (y - cut) / 2.5)
                px[x, y] = R_ORANGE if fade < 0.45 else (R_DARK[0] if fade < 0.8 else R_DARK[1])
                continue
            lateral = abs((x + 0.5) - cx - sway * depth)
            if depth < 0.5 and lateral < 1.5 + 1.0 * core_p:
                px[x, y] = R_HOT if (core_p > 0.55 or bayer(x, y) < core_p) else R_FLAME
            elif lateral < 2.6 and depth < 0.75:
                px[x, y] = R_HOT if bayer(x, y) < 0.35 + 0.3 * core_p else R_FLAME
            elif depth > 0.6 and lateral > 2.0:
                px[x, y] = R_ORANGE if bayer(x, y) < 0.5 else R_FLAME
        frames.append(im)
    return frames, mask


# ---------------------------------------------------------------------------
# 2. satellites - 12 frames: sun glint sweeps the gold equatorial band;
#    antenna beacon on the mast blinks
# ---------------------------------------------------------------------------
# 2. satellites - 12 frames: sun glint sweeps across the gold equatorial band
#    (cells ahead of / behind it sit one shade deeper); antenna beacon blinks
# ---------------------------------------------------------------------------
def build_satellites(still):
    px0 = still.load()
    gold = []
    for y in range(62, 68):
        for x in range(34, 94):
            c = px0[x, y]
            if c[0] > 150 and 100 < c[1] < 210 and c[2] < 120:
                gold.append((x, y))
    mast = region(still, (57, 23, 67, 35), [rgb("bebcbe"), rgb("a2a2aa"), rgb("848692")])
    mask = set(gold) | set(mast)
    G_HI = rgb("e8bc56")
    G_MID = rgb("e2b854")
    G_DEEP = rgb("c49434")
    G_DEEPER = rgb("c09130")
    M_HI = rgb("dedad4")
    n = 12
    frames = []
    xs = [x for x, _ in gold]
    x_lo, x_hi = min(xs), max(xs)
    for f in range(n):
        t = f / n
        im = still.copy()
        px = im.load()
        gx = x_lo - 4 + (x_hi - x_lo + 8) * t
        for x, y in gold:
            d = abs(x + 0.5 - gx)
            c = px0[x, y]
            if d < 5.5:
                lv = band(d, 5.5)
                px[x, y] = G_HI if (lv > 0.55 or bayer(x, y) < lv) else G_MID
            elif d > 11:
                px[x, y] = G_DEEPER if c[0] < 0xD0 else G_DEEP
        beacon = (f // 3) % 2 == 0
        if beacon:
            for x, y in mast:
                px[x, y] = M_HI
        frames.append(im)
    return frames, mask


# ---------------------------------------------------------------------------
# 3. landers - 12 frames: sunlight sheen across the gold foil descent stage;
#    dish glint on the high-gain antenna
# ---------------------------------------------------------------------------
# 3. landers - 12 frames: sunlight sheen sweeps across the gold foil descent
#    stage; the high-gain dish glints as the sheen passes
# ---------------------------------------------------------------------------
def build_landers(still):
    px0 = still.load()
    foil = []
    for y in range(61, 83):
        for x in range(30, 92):
            c = px0[x, y]
            if c[0] > 140 and 70 < c[1] < 225 and c[2] < 150 and c[0] > c[2] + 60:
                foil.append((x, y))
    dish = region(still, (82, 22, 92, 29), [rgb("bababe"), rgb("7c808c")])
    mask = set(foil) | set(dish)
    F_HI = rgb("f4da8c")
    F_MID = rgb("e6bb59")
    F_LO = rgb("e2b854")
    D_HI = rgb("eae6de")
    n = 12
    frames = []
    for f in range(n):
        t = f / n
        im = still.copy()
        px = im.load()
        s = 62 + 84 * t
        for x, y in foil:
            d = (x + 0.6 * y) - s
            lv = band(d, 8.0)
            if lv <= 0:
                continue
            c = px0[x, y]
            if lv > 0.6:
                tgt = F_HI
            elif lv > 0.3:
                tgt = F_HI if bayer(x, y) < (lv - 0.3) / 0.3 else F_MID
            else:
                tgt = F_MID if bayer(x, y) < lv / 0.3 else F_LO
            if tgt[0] + tgt[1] > c[0] + c[1]:
                px[x, y] = tgt
        dg = wave(t, 2)
        for x, y in dish:
            if dg > 0.5:
                px[x, y] = D_HI
        frames.append(im)
    return frames, mask


# ---------------------------------------------------------------------------
# 4. shuttles - 12 frames: sunlight reflection sweeps across the cockpit
#    windows, then a soft sheen runs down the white fuselage
# ---------------------------------------------------------------------------
# 4. shuttles - 12 frames: sunlight reflection sweeps across the four cockpit
#    windows, then a clean diagonal sheen glides down the white fuselage
# ---------------------------------------------------------------------------
def build_shuttles(still):
    px0 = still.load()
    windows = region(still, (55, 29, 70, 34), [rgb("1c1c28"), rgb("282836"), rgb("0b0d14")])
    body = []
    body_cols = [rgb("bababe"), rgb("d4d2ce"), rgb("b6b7ba"), rgb("9c9ea6"), rgb("a2a2aa"), rgb("bebcbe"),
                 rgb("bab9ba"), rgb("a6a5af"), rgb("9f9da8"), rgb("a0a1ab"), rgb("aca9b1")]
    for y in range(35, 96):
        for x in range(36, 94):
            if px0[x, y] in body_cols:
                body.append((x, y))
    mask = set(windows) | set(body)
    W_HI = rgb("eae6de")
    W_MID = rgb("d4d2ce")
    W_LO = rgb("9c9ea6")
    B_HI = rgb("eae6de")
    B_MID = rgb("d4d2ce")
    n = 12
    frames = []
    for f in range(n):
        im = still.copy()
        px = im.load()
        gx = 53 + f * 3.4
        for x, y in windows:
            lv = band(x + 0.5 - gx, 3.2) if f <= 6 else 0.0
            if lv > 0.6:
                px[x, y] = W_HI
            elif lv > 0.2:
                px[x, y] = W_MID
        sy = 34 + (f - 2) * 7.0
        for x, y in body:
            d = (y + 0.35 * x) - sy
            if abs(d) < 1.6:
                px[x, y] = B_HI
            elif abs(d) < 3.2:
                if px0[x, y] != B_MID:
                    px[x, y] = B_MID
        frames.append(im)
    return frames, mask


# ---------------------------------------------------------------------------
# 5. stations - 12 frames: sunlight glint sweeps across the eight solar wings
# ---------------------------------------------------------------------------
# 5. stations - 12 frames: sunlight glint sweeps left to right across the
#    eight solar wings (upper and lower banks together)
# ---------------------------------------------------------------------------
# 5. stations - 12 frames: sunlight glint band sweeps down all eight solar
#    wings (left and right, upper and lower banks)
# ---------------------------------------------------------------------------
def build_stations(still):
    px0 = still.load()
    panel = []
    for y in range(22, 104):
        for x in range(18, 112):
            if not (x <= 40 or x >= 84):
                continue
            c = px0[x, y]
            if c[0] > 90 and c[0] > c[2] + 50 and c[1] > c[2] + 20:
                panel.append((x, y))
    mask = set(panel)
    P_HI = rgb("daa866")
    P_MID = rgb("bc8648")
    n = 12
    frames = []
    for f in range(n):
        t = f / n
        im = still.copy()
        px = im.load()
        gy = 14 + 98 * t
        for x, y in panel:
            d = (y + 0.25 * (x % 44)) - gy
            lv = band(d, 7.0)
            if lv <= 0:
                continue
            c = px0[x, y]
            if lv > 0.5:
                tgt = P_HI
            else:
                tgt = P_HI if bayer(x, y) < lv / 0.5 else P_MID
            if tgt[0] + tgt[1] > c[0] + c[1]:
                px[x, y] = tgt
        frames.append(im)
    return frames, mask


# ---------------------------------------------------------------------------
# 6. boosters - 12 frames: landing-burn exhaust flicker under the engine
# ---------------------------------------------------------------------------
def build_boosters(still):
    px0 = still.load()
    flame = region(still, (54, 92, 74, 100), [rgb("f8c85c")])
    mask = set(flame)
    F = rgb("f8c85c")
    HOT = rgb("eae6de")
    WARM = rgb("d4d2ce")
    DARK = rgb("1c1c28")
    DARK2 = rgb("12121c")
    ys = [y for _, y in flame]
    top, bot = min(ys), max(ys)
    n = 12
    frames = []
    for f in range(n):
        t = f / n
        im = still.copy()
        px = im.load()
        cut = bot - 2.2 * (0.5 * wave(t, 2) + 0.5 * wave(t, 3, 0.25))
        core_p = wave(t, 3)
        for x, y in flame:
            depth = (y - top) / max(1, bot - top)
            if y > cut + 0.5:
                px[x, y] = DARK if (y - cut) < 1.5 else DARK2
                continue
            lateral = abs((x + 0.5) - 64.5)
            if depth < 0.55 and lateral < 3.0 + 2.0 * core_p:
                px[x, y] = HOT if (core_p > 0.5 or bayer(x, y) < core_p) else WARM
            elif depth < 0.8 and lateral < 5.0 and bayer(x, y) < 0.25 + 0.35 * core_p:
                px[x, y] = WARM
        frames.append(im)
    return frames, mask


# ---------------------------------------------------------------------------
# 7. orbitaldc - 12 frames: server status LEDs chase down the rack, radiator
#    fins shimmer, downlink thruster glow pulses
# ---------------------------------------------------------------------------
# 7. orbitaldc - 12 frames: server status LEDs chase down the rack, a sunlight
#    glint sweeps across both solar wings, radiator fins shimmer and the
#    downlink thruster glow pulses
# ---------------------------------------------------------------------------
def build_orbitaldc(still):
    px0 = still.load()
    leds = [(x, y) for y in range(128) for x in range(128) if px0[x, y] in (rgb("3caa64"), rgb("82dc96"))]
    fins = region(still, (52, 22, 76, 38), [rgb("bababe"), rgb("d4d2ce"), rgb("bebcbe")])
    glow = region(still, (54, 88, 76, 100), [rgb("c49434"), rgb("68461a")])
    panels = []
    cell_cols = [rgb("283e82"), rgb("3e5ca6"), rgb("2c4187"), rgb("283e83"), rgb("1e2b65"), rgb("1a2860"),
                 rgb("202c62"), rgb("1c2e66"), rgb("182b62"), rgb("4668a8"), rgb("6282c4")]
    for y in range(50, 80):
        for x in list(range(18, 46)) + list(range(84, 110)):
            if px0[x, y] in cell_cols:
                panels.append((x, y))
    mask = set(leds) | set(fins) | set(glow) | set(panels)
    ON = rgb("82dc96")
    OFF = rgb("1c1c28")
    FIN_HI = rgb("dedad4")
    G_HI = rgb("f4da8c")
    P_HI = rgb("78aae6")
    P_MID = rgb("6282c4")
    rows = sorted({y for _, y in leds})
    n = 12
    frames = []
    for f in range(n):
        t = f / n
        im = still.copy()
        px = im.load()
        head = (f * len(rows) / n) % len(rows)
        for x, y in leds:
            i = rows.index(y)
            d = (i - head) % len(rows)
            if d < 1.0:
                px[x, y] = ON
            elif d > len(rows) - 3:
                px[x, y] = OFF if bayer(x, y) < 0.7 else px0[x, y]
        # diagonal glint crossing both wings once per loop
        gs = 10 + 130 * t
        for x, y in panels:
            xx = x if x < 64 else x - 38
            lv = band((xx + 0.5 * y) - gs, 6.0)
            if lv <= 0:
                continue
            c = px0[x, y]
            tgt = P_HI if (lv > 0.5 or bayer(x, y) < lv / 0.5) else P_MID
            if tgt[0] + tgt[1] + tgt[2] > c[0] + c[1] + c[2]:
                px[x, y] = tgt
        fy = 21 + 20 * ((t * 2) % 1.0)
        for x, y in fins:
            if band(y - fy, 2.5) > 0.3:
                px[x, y] = FIN_HI
        gp = wave(t, 2)
        for x, y in glow:
            if px0[x, y] == rgb("c49434") and gp > 0.5 and bayer(x, y) < gp:
                px[x, y] = G_HI
            elif px0[x, y] == rgb("68461a") and gp > 0.6:
                px[x, y] = rgb("c49434")
        frames.append(im)
    return frames, mask


# ---------------------------------------------------------------------------
# 8. asteroids - 12 frames: mining laser pulses run down the drill arm into
#    the rock; survey marker dashes on the rock blink in sequence
# ---------------------------------------------------------------------------
# 8. asteroids - 12 frames: mining laser pulses run down the drill arm into
#    the rock; the survey marker dashes on the rock light up in sequence and
#    the impact point sparkles
# ---------------------------------------------------------------------------
def build_asteroids(still):
    px0 = still.load()
    arm = [(x, y) for y in range(41, 52) for x in range(68, 84)
           if px0[x, y] in (rgb("a2a2aa"), rgb("dedad4"), rgb("626674"))]
    marks = [(x, y) for y in range(64, 82) for x in range(46, 66) if px0[x, y] in (rgb("bebcbe"), rgb("dedad4"))]
    drill = [(x, y) for y in range(51, 57) for x in range(66, 74) if px0[x, y] in (rgb("40404c"), rgb("1e1e28"), rgb("747078"))]
    mask = set(arm) | set(marks) | set(drill)
    LASER = rgb("f4da8c")
    LASER2 = rgb("e2b854")
    n = 12
    frames = []
    # arm runs from the miner (top-right) down-left into the rock
    def arm_pos(x, y):
        return ((80 - x) + (y - 42)) / 2.0
    amax = max(arm_pos(x, y) for x, y in arm)
    order = sorted(marks, key=lambda p: (p[0], p[1]))
    for f in range(n):
        im = still.copy()
        px = im.load()
        head = ((f % 4) / 4.0) * (amax + 4.0) - 2.0
        for x, y in arm:
            lv = band(arm_pos(x, y) - head, 2.2)
            if lv > 0.55:
                px[x, y] = LASER
            elif lv > 0.15:
                px[x, y] = LASER2
        # impact sparkle at the drill head, alternating
        if f % 2 == 0:
            for x, y in drill:
                if (x + y) % 2 == 0:
                    px[x, y] = LASER2
        # survey dashes: a bright dash walks along the line, the rest glow dim gold
        k = f % len(order)
        for j, (x, y) in enumerate(order):
            if j == k:
                px[x, y] = LASER
            elif j == (k - 1) % len(order):
                px[x, y] = LASER2
        frames.append(im)
    return frames, mask


# ---------------------------------------------------------------------------
# 9. dyson - 16 frames: stellar core breathes, energy pulse runs clockwise
#    around the collector ring, swarm mirrors glint in turn
# ---------------------------------------------------------------------------
def build_dyson(still):
    px0 = still.load()
    cx, cy = 64.0, 63.5
    sun = []
    ring = []
    mirrors = []
    for y in range(128):
        for x in range(128):
            r = math.hypot(x + 0.5 - cx, y + 0.5 - cy)
            c = px0[x, y]
            if r < 19.5 and c[0] > 150 and c[0] > c[2] + 60:
                sun.append((x, y))
            elif 20.5 <= r <= 31.5 and c != BG:
                ring.append((x, y))
            elif r > 33 and c != BG and c not in (rgb("0b0d14"), rgb("070814")):
                mirrors.append((x, y))
    mask = set(sun) | set(ring) | set(mirrors)
    S_CORE = rgb("fce296")
    S_HI = rgb("fac45a")
    S_MID = rgb("f09c30")
    R_HI = rgb("78aae6")
    R_MID = rgb("6282c4")
    n = 16
    frames = []
    for f in range(n):
        t = f / n
        im = still.copy()
        px = im.load()
        breathe = wave(t, 2)
        for x, y in sun:
            r = math.hypot(x + 0.5 - cx, y + 0.5 - cy)
            # bright core radius grows and shrinks
            rc = 5.0 + 4.5 * breathe
            lv = band(max(0.0, r - rc) , 5.0) if r > rc else 1.0
            c = px0[x, y]
            if lv > 0.66 and c in (S_HI, S_MID):
                px[x, y] = S_CORE if lv > 0.85 or bayer(x, y) < lv else S_HI
            elif lv > 0.33 and c == S_MID:
                px[x, y] = S_HI
            elif breathe < 0.25 and r < 4 and c == S_CORE and bayer(x, y) < 0.5:
                px[x, y] = S_HI
        head = 2 * math.pi * t
        for x, y in ring:
            a = math.atan2(y + 0.5 - cy, x + 0.5 - cx)
            d = abs(wrap(a - head, 2 * math.pi))
            lv = band(d, 0.55)
            c = pick(lv, x, y, [None, R_MID, R_HI])
            if c is not None:
                px[x, y] = c
        # mirrors: each glints when the ring pulse passes its angle
        groups = {}
        for x, y in mirrors:
            a = math.atan2(y + 0.5 - cy, x + 0.5 - cx)
            groups.setdefault(round(a, 1), []).append((x, y))
        for a, pts in groups.items():
            d = abs(wrap(a - head, 2 * math.pi))
            if d < 0.5:
                for x, y in pts:
                    if px0[x, y] != rgb("1a2030"):
                        px[x, y] = R_HI
        frames.append(im)
    return frames, mask


SPECS = [
    ("rockets", "public/icons/space/rockets.png", 12, build_rockets),
    ("satellites", "public/icons/space/satellites.png", 12, build_satellites),
    ("landers", "public/icons/space/landers.png", 12, build_landers),
    ("shuttles", "public/icons/space/shuttles.png", 12, build_shuttles),
    ("stations", "public/icons/space/stations.png", 12, build_stations),
    ("boosters", "public/icons/space/boosters.png", 12, build_boosters),
    ("orbitaldc", "public/icons/space/orbitaldc.png", 12, build_orbitaldc),
    ("asteroids", "public/icons/space/asteroids.png", 12, build_asteroids),
    ("dyson", "public/icons/space/dyson.png", 16, build_dyson),
]


def verify_and_render(name: str, rel: str, expected_frames: int, builder) -> tuple[bytes, dict]:
    still = load_still(rel)
    still_palette = set(still.get_flattened_data()) if hasattr(still, "get_flattened_data") else set(still.getdata())
    still_px = still.load()
    frames, mask = builder(still)
    assert len(frames) == expected_frames, f"{name}: expected {expected_frames} frames, got {len(frames)}"

    max_colors = 0
    max_bright = (0, 0, 0)
    diffs = []
    for i, fr in enumerate(frames):
        assert fr.mode == "RGB" and fr.size == (GRID, GRID), f"{name} frame {i}: bad mode/size"
        fcols = set(fr.get_flattened_data()) if hasattr(fr, "get_flattened_data") else set(fr.getdata())
        extra = fcols - still_palette
        assert not extra, f"{name} frame {i}: invented {len(extra)} colors not in still icon: {list(extra)[:5]}"
        assert (255, 255, 255) not in fcols and (0, 0, 0) not in fcols, f"{name} frame {i}: pure black/white"
        assert len(fcols) <= 64, f"{name} frame {i}: {len(fcols)} > 64 colors"
        max_colors = max(max_colors, len(fcols))
        br = max(fcols, key=lambda c: max(c))
        if max(br) > max(max_bright):
            max_bright = br
        assert max(br) < 0xFD or br < (0xFD, 0xFB, 0xF7), f"{name} frame {i}: brightest {br} >= #FDFBF7"
        assert br < (0xFD, 0xFB, 0xF7) or max(br) < 0xFD, f"{name} frame {i}: brightest {br}"

        fpx = fr.load()
        outside = 0
        for y in range(GRID):
            for x in range(GRID):
                if fpx[x, y] != still_px[x, y] and (x, y) not in mask:
                    outside += 1
        assert outside == 0, f"{name} frame {i}: {outside} pixels changed outside motion mask"
        # background stays background: nothing drawn onto the empty ground
        for y in range(GRID):
            for x in range(GRID):
                if still_px[x, y] == BG and fpx[x, y] != BG:
                    raise AssertionError(f"{name} frame {i}: ground pixel changed at {x},{y}")

    for i in range(len(frames)):
        a = frames[i].tobytes()
        b = frames[(i + 1) % len(frames)].tobytes()
        changed = sum(1 for k in range(0, len(a), 3) if a[k:k + 3] != b[k:k + 3])
        assert changed > 0, f"{name}: zero pixel change between frame {i} and {(i + 1) % len(frames)}"
        diffs.append(changed)

    strip = stack_frames(frames)
    raw = save_png_bytes(strip)
    stats = {
        "frames": len(frames),
        "size": f"{strip.width}x{strip.height}",
        "max_colors": max_colors,
        "still_colors": len(still_palette),
        "brightest": f"#{max_bright[0]:02x}{max_bright[1]:02x}{max_bright[2]:02x}",
        "min_diff": min(diffs),
        "max_diff": max(diffs),
        "seam_diff": diffs[-1],
        "sha256": hashlib.sha256(raw).hexdigest()[:12],
    }
    return raw, stats


def main() -> int:
    check = "--check" in sys.argv
    MOTION_DIR.mkdir(parents=True, exist_ok=True)
    for name, rel, n_frames, builder in SPECS:
        out_path = MOTION_DIR / f"{name}-strip.png"
        raw1, stats = verify_and_render(name, rel, n_frames, builder)
        if check:
            raw2, _ = verify_and_render(name, rel, n_frames, builder)
            raw3, _ = verify_and_render(name, rel, n_frames, builder)
            assert raw1 == raw2 == raw3, f"{name}: non-deterministic rebuild"
            assert out_path.exists(), f"{name}: missing {out_path}"
            on_disk = out_path.read_bytes()
            assert on_disk == raw1, f"{name}: disk file differs from deterministic rebuild"
        else:
            out_path.write_bytes(raw1)
        print(
            f"{name:12s} {stats['frames']:2d}f {stats['size']:9s} "
            f"colors={stats['max_colors']}/{stats['still_colors']} "
            f"brightest={stats['brightest']} diff={stats['min_diff']}..{stats['max_diff']} "
            f"seam={stats['seam_diff']} sha={stats['sha256']}"
        )
    if check:
        print(f"OK: {len(SPECS)} strips verified, 3/3 byte-identical rebuilds")
    else:
        print(f"WROTE {len(SPECS)} strips to {MOTION_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
