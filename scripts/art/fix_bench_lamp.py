#!/usr/bin/env python3
"""Bench backdrop: remove stray artifacts around the desk lamp and rebuild
the wall between the lamp and the PC so it matches the surrounding plaster,
the lamp's lighting gradient and the pegboard's drop-shadow (Dec 4, 2026).

The first pass replaced a flat beige rectangle behind the lamp stem by
copying pixels 24 px to the right. That sampled the pegboard's dark lip and
the dimmer wall under the board, and left a hard-edged darker patch from the
stem to the case — visible on a phone (Andrew, 9:20 PM CT).

This rebuild, from the unfixed original:

1. The beige rectangle (about x50..73, y80..96) is filled with a lighting-
   aware dither of the real wall palette: warm halo colours next to the
   lamp, easing toward the mid-brown already under the pegboard, with the
   pegboard's 1-2 px drop-shadow carried across the top. Stem, shade and
   base pixels are never touched.
2. A floating 3x1 px beige dash at (247..249, 68) in the dark wall by the
   window is removed.
3. A scribble of dark single pixels and a 7 px dash on the desk top under
   the lamp base (x54..78, y101..114) is replaced with the desk wood from
   22 px to the right (the grain runs by row). A soft contact shadow under
   the base is kept.

`python3 scripts/art/fix_bench_lamp.py`          rewrite public/rooms/bench/base.png
`python3 scripts/art/fix_bench_lamp.py --check`  fail if the committed PNG differs
The unfixed original is scripts/art/ref/bench/base-original.png.
"""
import math
import sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
REF = ROOT / "scripts/art/ref/bench/base-original.png"
OUT = ROOT / "public/rooms/bench/base.png"

# Wall colours already used around the lamp and under the pegboard, sorted
# later by luma so a target brightness can pick a dither pair.
WALL = [
    (114, 84, 52),
    (113, 84, 52),
    (110, 82, 52),
    (94, 70, 44),
    (93, 69, 44),
    (90, 68, 44),
    (72, 54, 36),
    (56, 42, 30),
    (40, 38, 36),
]
SHADOW = (40, 38, 36)

# The flat beige rectangle's own colours (not the warmer halo around it).
def is_beige(c):
    r, g, b = c[:3]
    return (
        130 <= r <= 160
        and 108 <= g <= 135
        and 80 <= b <= 105
        and r > g > b
        and (r - b) > 35
        and (r - g) < 30
    )


def luma(c):
    return 0.299 * c[0] + 0.587 * c[1] + 0.114 * c[2]


def is_lamp(c):
    r, g, b = c[:3]
    return g > r + 15 and g > b + 15 and g > 40


WALL_BY_LUMA = sorted(WALL, key=luma)


def pick_wall(target, x, y):
    """Nearest two palette colours around `target` luma, dithered by (x+y)."""
    target = max(luma(WALL_BY_LUMA[0]), min(luma(WALL_BY_LUMA[-1]), target))
    lo = WALL_BY_LUMA[0]
    hi = WALL_BY_LUMA[-1]
    for i, c in enumerate(WALL_BY_LUMA):
        if luma(c) <= target:
            lo = c
        if luma(c) >= target and hi is WALL_BY_LUMA[-1] or (luma(c) >= target and luma(c) < luma(hi)):
            hi = c
            break
    if lo == hi:
        return lo
    span = luma(hi) - luma(lo) or 1
    t = (target - luma(lo)) / span
    # 2x2 Bayer-ish dither so the plaster has the same grain as the sides.
    bayer = (0.25, 0.75, 0.75, 0.25)[(x & 1) + 2 * (y & 1)]
    return hi if t > bayer else lo


def target_luma(x, y):
    """Brightness of the wall at (x, y): lamp halo on the left, pegboard
    shadow along the top, mid-brown toward the right (where the original
    under-board wall already lives)."""
    # Bulb is just under the green shade, about (60, 79).
    d = math.hypot(x - 60, (y - 79) * 1.15)
    light = math.exp(-(d * d) / (2 * 20 * 20))
    # Pegboard spans ~x52..97, lip at y 79; a short drop-shadow under it.
    under = 52 <= x <= 97 and y >= 80
    sh = math.exp(-((y - 80) ** 2) / (2 * 1.5 * 1.5)) if under else 0.0
    # Left (near the lamp) stays closer to the halo; the right meets the
    # mid-brown already under the board (x74+).
    lr = max(0.0, min(1.0, (x - 50) / 26))
    l_lit = luma((114, 84, 52))
    l_mid = luma((90, 68, 44))
    base = l_lit * (1 - 0.65 * lr) + l_mid * (0.65 * lr)
    base = base * (0.62 + 0.38 * light)
    l_sh = luma(SHADOW)
    base = base * (1 - 0.7 * sh) + l_sh * (0.7 * sh)
    return base


def build():
    im = Image.open(REF).convert("RGBA")
    px = im.load()
    out = im.copy()
    po = out.load()
    changed = 0

    # 1. Beige box -> lighting-aware wall. Never touch lamp or stem pixels
    #    (the stem is the non-beige brown / outline already in the original).
    for y in range(80, 98):
        for x in range(50, 77):
            if not is_beige(px[x, y]):
                continue
            if is_lamp(px[x, y]):
                continue
            po[x, y] = pick_wall(target_luma(x, y), x, y) + (px[x, y][3],)
            changed += 1

    # 2. Desk-top specks under the lamp base (never the green base itself).
    for y in range(101, 115):
        for x in range(54, 79):
            r, g, b = px[x, y][:3]
            lum = luma((r, g, b))
            if lum < 78 and not (g > r + 15):
                s = px[x + 22, y]
                if luma(s) < 78:
                    s = px[x + 22, y - 1]
                po[x, y] = s
                changed += 1

    # 3. Floating dash in the dark wall by the window.
    for x in range(247, 250):
        po[x, 68] = px[x, 66]
        changed += 1

    return out, changed


def main():
    out, changed = build()
    if "--check" in sys.argv:
        cur = Image.open(OUT).convert("RGBA")
        same = list(cur.getdata()) == list(out.getdata())
        print("bench lamp fix:", "OK" if same else "DIFFERS", f"({changed} px)")
        sys.exit(0 if same else 1)
    out.save(OUT, optimize=True)
    print(f"bench base fixed: {changed} px changed")


if __name__ == "__main__":
    main()
