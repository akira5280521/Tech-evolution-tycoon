#!/usr/bin/env python3
"""Server-room backdrop clean-up (GD-55 room audit, Dec 4, 2026).

Reads scripts/art/ref/rooms/base-{1950s,raised,datacenter}.png (the backdrops as fix_room_doors.py leaves
them, before this clean-up) and writes public/rooms/servers/. Deterministic, so --check works. If a
backdrop is redrawn, refresh the ref from the new art and re-run.

1. The calendar on a pole. The baked wall also carried a brown notice (x53-69, y45-60) with a black pole,
   a dithered brown smear, a brown strip and stray specks under it; the calendar sprite hangs over the
   notice, so the pair read as a box on an unsupported pole. All of it (x49-73, y44-116) is replaced by
   wallpaper copied from 48 px to the right (the paper repeats every 8 px across), corrected for the
   small left-right brightness gradient.
2. Two faint ring marks on the wall (x85-94, y69-79 and y99-109): same wallpaper fill.
3. Broken wall lines: a brown 2-row line at y28-31 that appears only in pieces (x0-83, x148-152, x226-273,
   x315-358) and a pale dotted row at y21 above the window (x251-344). They are cleared (wall copied
   from 24 rows lower, the paper repeats every 12 rows) except the window frame itself (x262-345).
4. The ceiling pipe stopped at x=219 and started at x=20, ending in mid-air. It now runs the full width
   (two rows: 382a20 over 261e1a), with couplings and drop brackets in the same style as the existing ones.

  python3 scripts/art/fix_room_clutter.py
  python3 scripts/art/fix_room_clutter.py --check
"""
from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
SERVERS = ROOT / "public" / "rooms" / "servers"
REF = ROOT / "scripts" / "art" / "ref" / "rooms"
BASES = ["base-1950s.png", "base-raised.png", "base-datacenter.png"]

SHIFT = 48  # wallpaper repeats every 8 px, so any multiple of 8 lines up
WALL_PATCHES = [
    (49, 44, 73, 116),    # notice, pole, smear, strip, specks
    (85, 69, 94, 79),     # ring mark
    (85, 99, 94, 109),    # ring mark
]
PIPE_TOP, PIPE_BOT = (0x38, 0x2A, 0x20), (0x26, 0x1E, 0x1A)
PIPE_ROWS = (6, 7)
PIPE_COUPLINGS = [3, 4, 251, 252, 299, 300]      # 2 px of the dark colour on the top row, on a beam
PIPE_BRACKETS = [270, 320]                          # drop to the beam below, like x=40/140/190


def clamp(v):
    return max(0, min(255, int(round(v))))


def fix(im: Image.Image) -> Image.Image:
    out = im.convert("RGB").copy()
    px = out.load()
    src = im.convert("RGB").load()
    # brightness delta between the patch side and the source side (clean strips either side of the shift)
    def mean(x0, x1, y0, y1):
        n = (x1 - x0 + 1) * (y1 - y0 + 1)
        return [sum(src[x, y][c] for x in range(x0, x1 + 1) for y in range(y0, y1 + 1)) / n for c in range(3)]
    a = mean(74, 79, 46, 116)
    b = mean(74 + SHIFT, 79 + SHIFT, 46, 116)
    delta = [a[c] - b[c] for c in range(3)]
    for x0, y0, x1, y1 in WALL_PATCHES:
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                s = src[x + SHIFT, y]
                px[x, y] = tuple(clamp(s[c] + delta[c]) for c in range(3))
    # broken brown line at y30-31 (not the window frame, not the lamp) and the pale dotted row at y21
    for y in range(27, 34):
        for x0, x1 in ((0, 136), (216, 261), (346, 359)):
            for x in range(x0, x1 + 1):
                c = src[x, y]
                if c[0] >= c[2] + 8 and 50 < sum(c) < 200:
                    px[x, y] = px[x, y + 24]
    for x in range(248, 347):
        if sum(src[x, 21]) > 330:
            px[x, 21] = src[x, 22]
    # ceiling pipe, full width
    for x in range(im.width):
        px[x, PIPE_ROWS[0]] = PIPE_TOP
        px[x, PIPE_ROWS[1]] = PIPE_BOT
    for x in PIPE_COUPLINGS:
        px[x, PIPE_ROWS[0]] = PIPE_BOT
    for x in PIPE_BRACKETS:
        for y in range(8, 15):
            px[x, y] = PIPE_TOP
    return out


def main():
    check = "--check" in sys.argv
    bad = 0
    for n in BASES:
        p = SERVERS / n
        new = fix(Image.open(REF / n))
        if check:
            if new.tobytes() != Image.open(p).convert("RGB").tobytes():
                print("DIFFERS", p.relative_to(ROOT))
                bad += 1
        else:
            new.save(p, optimize=True)
            print(p.relative_to(ROOT))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
