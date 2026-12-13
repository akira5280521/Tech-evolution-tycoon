#!/usr/bin/env python3
"""Cut a flat front view of each bench case out of its part icon.

The icons in public/icons/bench/k-*.png show the case in three-quarter view
on a flat backdrop with a name label. This keeps only the front face, drops
the top and side strips and the label, and shrinks it to its room size, so the
PC Build Bench room can show the case the player built with (Dec 4, 2026).
Run from the repo root: python3 scripts/art/bench_case_fronts.py
Prints the CASE_FRONTS table for src/lib/rooms/benchCases.js.
"""
import glob, os
import numpy as np
from PIL import Image

BG = (13, 14, 32)
OUT = "public/rooms/bench/sprites/cases"
# Height in room units (the room is 360x200; the old AT tower is 64 tall).
HEIGHT = {
    "xt": 34, "itx": 36, "m1": 36, "nr200": 36, "torture": 44,
    "matx": 48, "babyat": 48,
    "atxmid": 56, "pc60": 56, "sonata": 56, "p180": 56, "airflow": 56, "r4": 56, "h440": 56, "meshifyc": 56,
    "lancool": 56, "north": 56, "y60": 56, "o11v": 56, "o11": 58, "btx": 56, "xaser": 58, "stacker": 58,
    "atxfull": 66, "cosmos": 66, "haf932": 66, "800d": 66, "900d": 66, "phantom": 66, "defines": 62,
    "570x": 62, "mesh": 66, "o11xl": 66, "northxl": 66, "attower": 64, "atdesk": 34,
}
# Cases already drawn as a flat box (no top or side strip to cut off).
FLAT = {"xt", "torture"}


def body(a):
    bg = (a[..., 0] == BG[0]) & (a[..., 1] == BG[1]) & (a[..., 2] == BG[2])
    nb = ~bg
    # The name label: white glyphs with a dark shadow, in the top rows.
    txt = ((a[..., 0] == 240) & (a[..., 1] == 240) & (a[..., 2] == 240)) | ((a[..., 0] == 6) & (a[..., 1] == 6) & (a[..., 2] == 14))
    txt[14:] = False
    txt[:4] = False
    nb &= ~txt
    rows = nb.any(axis=1)
    runs, s = [], None
    for y, v in enumerate(rows):
        if v and s is None:
            s = y
        if not v and s is not None:
            runs.append((s, y - 1))
            s = None
    if s is not None:
        runs.append((s, len(rows) - 1))
    if len(runs) > 1 and runs[0][1] - runs[0][0] <= 10:
        nb[runs[0][0]:runs[0][1] + 1] = False
    if len(runs) > 1 and runs[-1][1] - runs[-1][0] <= 10 and runs[-1][0] > 100:
        nb[runs[-1][0]:runs[-1][1] + 1] = False
    return nb


def contig_top(nb, x):
    col = nb[:, x]
    ys = np.where(col)[0]
    y = ys.max()
    while y > 0 and col[y - 1]:
        y -= 1
    return y


def main():
    os.makedirs(OUT, exist_ok=True)
    table = {}
    for f in sorted(glob.glob("public/icons/bench/k-*.png")):
        cid = os.path.basename(f)[2:-4]
        a = np.array(Image.open(f).convert("RGBA"))
        nb = body(a)
        ys, xs = np.where(nb)
        x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
        if cid in FLAT:
            fx1, fy0 = x1, y0
        else:
            y_left, y_right = contig_top(nb, x0 + 1), contig_top(nb, x1)
            d = max(0, y_left - y_right)
            fx1, fy0 = x1 - d, y_left
        crop = a[fy0:y1 + 1, x0:fx1 + 1].copy()
        crop[..., 3] = np.where(nb[fy0:y1 + 1, x0:fx1 + 1], 255, 0)
        im = Image.fromarray(crop)
        h = HEIGHT[cid]
        w = max(1, round(im.size[0] * h / im.size[1]))
        im = im.resize((w, h), Image.LANCZOS)
        im.save(f"{OUT}/{cid}.png", optimize=True)
        table[cid] = (w, h)
    for cid, (w, h) in table.items():
        print(f'  "k-{cid}": [{w}, {h}],')


if __name__ == "__main__":
    # The bench room sprites are cut from the part icons. Since the v5 hardware wiring (PR #244, Dec 13, 2026) the
    # icons are v5 SotN art, so a re-run would rewrite every sprite in public/rooms/bench/sprites/cases/.
    # Room art changes need Andrew's OK first: set ALLOW_ROOM_REGEN=1 to run on purpose.
    if os.environ.get("ALLOW_ROOM_REGEN") != "1":
        raise SystemExit("bench_case_fronts.py: refusing to rewrite the bench room sprites; set ALLOW_ROOM_REGEN=1 to run on purpose.")
    main()
