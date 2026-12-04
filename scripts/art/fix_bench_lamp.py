#!/usr/bin/env python3
"""Bench backdrop: remove two stray artifacts around the desk lamp (Dec 4, 2026 audit).

1. A flat beige rectangle (about 22x16 px, x52..73 y80..96) painted behind the
   lamp's stem, with the stem drawn over it. It read as a pasted note and made
   the desk lamp look cut out. It is replaced by the dark wall that surrounds it
   (texture copied from 24 px to the right, where the same wall continues; the
   pegboard's shadow band is carried across the top two rows). Stem, shade and
   base pixels are never touched.
2. A floating 3x1 px beige dash at (247..249, 68) in the dark wall by the window.
3. A scatter of dark single pixels and a 7 px dash on the desk top just under the
   lamp base (x54..78, y101..114) that read as a dropped, scribbled cord. They are
   replaced with the desk wood from 22 px to the right (the grain runs by row).

`python3 scripts/art/fix_bench_lamp.py`          rewrite public/rooms/bench/base.png
`python3 scripts/art/fix_bench_lamp.py --check`  fail if the committed PNG differs
The unfixed original is scripts/art/ref/bench/base-original.png.
"""
import sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
REF = ROOT / "scripts/art/ref/bench/base-original.png"
OUT = ROOT / "public/rooms/bench/base.png"

BEIGE = (146, 124, 94)


def near(c, ref, tol):
    return sum((a - b) ** 2 for a, b in zip(c[:3], ref)) <= tol * tol


def build():
    im = Image.open(REF).convert("RGBA")
    px = im.load()
    out = im.copy()
    po = out.load()
    changed = 0
    for y in range(80, 98):
        for x in range(50, 77):
            if not near(px[x, y], BEIGE, 30):
                continue
            if y <= 81:
                src = px[x + 24, y]  # shadow band under the pegboard
            else:
                src = px[x + 24, y]
            po[x, y] = src
            changed += 1
    # desk-top specks under the lamp base (never the green base itself)
    for y in range(101, 115):
        for x in range(54, 79):
            r, g, b = px[x, y][:3]
            lum = 0.299 * r + 0.587 * g + 0.114 * b
            if lum < 78 and not (g > r + 15):
                s = px[x + 22, y]
                if 0.299 * s[0] + 0.587 * s[1] + 0.114 * s[2] < 78:
                    s = px[x + 22, y - 1]
                po[x, y] = s
                changed += 1
    # floating dash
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
