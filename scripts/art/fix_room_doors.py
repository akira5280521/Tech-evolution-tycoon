#!/usr/bin/env python3
"""Restore full-height room doors (Dec 4, 2026).

Cause: the research-servers 1950s door (y=57..146, 80-inch, knob ~36 in off
the sill) was reused on the raised-floor and datacenter bases, then the raised
floor tiles were painted over the bottom ~24 px. The knob was left at its
1950s y, so it sits on the new sill and the door reads as cut in half.

This script pastes the missing lower door back (the raised base is
pixel-identical to the 1950s door in the overlap; the datacenter door is the
same drawing with a 1-2 value grade) and puts a dark threshold under it (the 3-step stair of
the first fix led to nothing and was removed).

Storage-room doors (g1-g4) were drawn only 66 px tall (~62 in). They are
extended up to 85 px with the knob 38 px above the floor. The rest of each
backdrop is left byte-identical.

  python3 scripts/art/fix_room_doors.py
  python3 scripts/art/fix_room_doors.py --check
"""
from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[2]
PUB = ROOT / "public" / "rooms"
REF = ROOT / "scripts" / "art" / "ref" / "doors"  # unfixed raised/datacenter backdrops

# The approved 1950s door, including the frame and the 2-row threshold.
# Measured from base-1950s.png (1.06 px/in: 90 px ~ 85 in, knob 37 px ~ 35 in).
DOOR = (6, 57, 45, 146)          # x0, y0, x1, y1 inclusive
THRESHOLD = (6, 147, 45, 148)
# Raised-floor walking surface (top of the tile face) on raised / datacenter.
FLOOR_TOP = 122
PX_PER_IN = 85 / 80
KNOB_FROM_SILL = round(36 * PX_PER_IN)  # 38
STEPS = 0


def sh(c, k):
    return tuple(max(0, min(255, int(v * k + 0.5))) for v in c)


def paste_lower_door(src, dst, grade=None):
    """Copy the 1950s door (and its 2-row threshold) onto dst. Only the
    pixels of the door rectangle that dst no longer shares with src are
    written, plus a recolour grade for the datacenter."""
    sx0, sy0, sx1, sy1 = DOOR
    out = dst.copy()
    sp, dp, op = src.load(), dst.load(), out.load()
    for y in range(sy0, THRESHOLD[3] + 1):
        for x in range(sx0, sx1 + 1):
            # In the overlap, raised is already identical; datacenter almost is.
            # Always restore from the 1950s door so stubby lower panels and the
            # covered foot come back.
            c = sp[x, y]
            if grade:
                c = tuple(max(0, min(255, int(c[i] * grade[i] + 0.5))) for i in range(3))
            op[x, y] = c
    return out


def door_grade(src, dst):
    """Mean per-channel ratio of dst/src in the shared door body, or None if ~1."""
    x0, y0, x1, y1 = DOOR
    sr, sg, sb, n = 0, 0, 0, 0
    dr, dg, db = 0, 0, 0
    sp, dp = src.load(), dst.load()
    for y in range(y0, min(y1, FLOOR_TOP)):
        for x in range(x0, x1 + 1):
            s, d = sp[x, y], dp[x, y]
            if s[0] + s[1] + s[2] < 30:
                continue
            sr += s[0]; sg += s[1]; sb += s[2]
            dr += d[0]; dg += d[1]; db += d[2]
            n += 1
    if n == 0:
        return None
    g = (dr / sr, dg / sg, db / sb)
    if all(abs(v - 1) < 0.015 for v in g):
        return None
    return g


def sample_tiles(im, x0=80, x1=160, y0=124, y1=180):
    """Pick grout and face colours from an undisturbed tile patch."""
    px = im.load()
    counts = {}
    for y in range(y0, y1):
        for x in range(x0, x1):
            c = px[x, y]
            counts[c] = counts.get(c, 0) + 1
    # grout is the darker mid-count colour; faces are the lighter ones
    ordered = sorted(counts, key=lambda c: -(counts[c]))
    # darkest frequent colour = grout
    grout = min(ordered[:8], key=lambda c: c[0] + c[1] + c[2])
    faces = [c for c in ordered if c != grout][:3]
    return grout, faces


def draw_steps(im, src_tiles, door_left, door_right, floor_top, sill):
    """3 even metal steps from the door landing up to the raised floor.
    A short dark landing sits under the door so it clearly stands on a floor;
    the stair is a machine-room step, not a broken tile."""
    px = im.load()
    sp = src_tiles.load()
    W, H = im.size
    grout = sp[96, 130]
    # A cool metal ramp: mid and hi sampled toward the tile greys, then flattened.
    metal = tuple(min(255, int((grout[i] + sp[100, 128][i]) / 2 * 0.9 + 18)) for i in range(3))
    metal_hi = tuple(min(255, int(c * 1.18 + 8)) for c in metal)
    metal_lo = tuple(max(0, int(c * 0.65)) for c in metal)
    nose = tuple(max(0, int(c * 0.45)) for c in metal)
    # Dec 4, 2026 (GD-55 audit): no steps. A 24 px stair up to the wall-base line led to nothing on
    # the room's raised floor; the door now just stands on a dark threshold. STEPS=3 brings them back.
    n, step_h, tread = STEPS, 8, 11
    x0 = door_right + 1
    # Stamp original tiles back over the work area (including the old sill stub
    # just above floor_top), then carve the landing and steps.
    for y in range(floor_top - 2, min(sill + 6, H)):
        for x in range(max(0, door_left - 1), min(x0 + n * tread + 3, W)):
            if x <= door_right and y <= sill:
                continue  # keep the restored door
            if x < src_tiles.width and y < src_tiles.height:
                px[x, y] = sp[x, y]
    # Old sill stub left of the wainscot end (x 46..49, just above the floor):
    # copy the wainscot column to its right so no fragment floats there.
    for y in range(floor_top - 6, floor_top + 1):
        for x in range(door_right + 1, door_right + 5):
            px[x, y] = px[door_right + 5, y]
    # Dark landing under the door, slightly wider than the frame.
    for y in range(sill + 1, min(sill + 4, H)):
        for x in range(max(0, door_left - 1), min(door_right + 2, W)):
            px[x, y] = nose if y == sill + 1 else metal_lo
    ground = sill + 1
    # Highest step first so the lower ones overlap it: every step is a solid
    # block down to the ground line (a stair profile, not floating plates).
    for i in reversed(range(n)):
        y_top = ground - (i + 1) * step_h
        x_l = x0 + i * tread
        x_r = x0 + (i + 1) * tread
        for y in range(max(0, y_top), min(ground, H)):
            for x in range(x_l, min(x_r, W)):
                if y == y_top:
                    px[x, y] = nose                    # tread edge line
                elif y == y_top + 1:
                    px[x, y] = metal_hi                # lit tread
                elif x == x_l:
                    px[x, y] = metal_lo                # riser edge
                elif y >= ground - 2:
                    px[x, y] = metal_lo                # shadow at the foot
                else:
                    px[x, y] = metal                   # riser face
    return im


def fix_servers_raised(src_1950s, dst):
    grade = door_grade(src_1950s, dst)
    # dst is the unmodified era base (tiles still cover the lower door).
    out = paste_lower_door(src_1950s, dst, grade)
    return draw_steps(out, dst, DOOR[0], DOOR[2], FLOOR_TOP, DOOR[3])


# ---- storage-room doors ------------------------------------------------
# Original DOOR = (16, 66, 46, 132). New door is 85 px tall, same sill.
STO_X0, STO_X1, STO_Y1 = 16, 46, 132
STO_H = 85
STO_Y0 = STO_Y1 - STO_H  # 47
STO_KNOB_Y = STO_Y1 - KNOB_FROM_SILL  # 94


def _fill(px, x, y, w, h, c, W, H):
    for yy in range(y, min(y + h, H)):
        for xx in range(x, min(x + w, W)):
            if 0 <= xx < W and 0 <= yy < H:
                px[xx, yy] = c


def restore_storage_wall(im, old_y0, new_y0, x0, x1):
    """Fill the wall/dado that the taller door no longer covers, using the
    columns just outside the door frame, then the door is drawn on top."""
    px = im.load()
    W, H = im.size
    # The door frame is 2 px wider than (x0,x1)
    left, right = x0 - 2, x1 + 1
    for y in range(new_y0 - 2, old_y0):
        # sample wall from 6 px to the right of the frame
        srcx = min(W - 1, right + 6)
        c = px[srcx, y]
        for x in range(max(0, left), min(W, right + 1)):
            px[x, y] = c


def draw_storage_door(im, door_color):
    px = im.load()
    W, H = im.size
    x0, y0, x1, y1 = STO_X0, STO_Y0, STO_X1, STO_Y1
    frame = sh(door_color, 0.5)
    body = door_color
    panel = sh(door_color, 0.8)
    hi = sh(door_color, 1.25)
    hi2 = sh(door_color, 1.2)
    # frame (2 px border)
    _fill(px, x0 - 2, y0 - 2, x1 - x0 + 4, y1 - y0 + 2, frame, W, H)
    _fill(px, x0, y0, x1 - x0, y1 - y0, body, W, H)
    # four panels, scaled to 85 px (top pair 36, bottom pair 31, 5 px rails)
    pw, gap = 10, 2
    top_h, bot_h = 36, 31
    panels = (
        (x0 + 3, y0 + 4, pw, top_h),
        (x0 + 3 + pw + gap, y0 + 4, pw, top_h),
        (x0 + 3, y0 + 4 + top_h + 5, pw, bot_h),
        (x0 + 3 + pw + gap, y0 + 4 + top_h + 5, pw, bot_h),
    )
    for (a, b, c, d_) in panels:
        _fill(px, a, b, c, d_, panel, W, H)
        for x in range(a, a + c):
            if 0 <= x < W and 0 <= b < H:
                px[x, b] = hi
        for y in range(b, b + d_):
            if 0 <= a < W and 0 <= y < H:
                px[a, y] = hi2
    # knob, 3x3 gold, 38 px above the sill
    _fill(px, x1 - 5, STO_KNOB_Y, 3, 3, (226, 190, 90), W, H)
    return im


def door_color_of(im):
    px = im.load()
    # mid body of the (old or new) door
    return px[(STO_X0 + STO_X1) // 2, 90]


def fix_storage(im):
    out = im.copy()
    restore_storage_wall(out, 66, STO_Y0, STO_X0, STO_X1)
    return draw_storage_door(out, door_color_of(im))


def all_outputs():
    src = Image.open(PUB / "servers/base-1950s.png").convert("RGB")
    outs = []
    for name in ("base-raised.png", "base-datacenter.png"):
        dst = Image.open(REF / name).convert("RGB")
        outs.append((PUB / "servers" / name, fix_servers_raised(src, dst)))
    for g in ("g1", "g2", "g3", "g4"):
        p = PUB / "servers-storage" / f"base-{g}.png"
        outs.append((p, fix_storage(Image.open(p).convert("RGB"))))
    return outs


def main():
    check = "--check" in sys.argv
    bad = 0
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import fix_room_clutter  # the raised / datacenter backdrops get the wall clean-up on top
    for path, im in all_outputs():
        if path.name in ("base-raised.png", "base-datacenter.png") and path.parent.name == "servers":
            im = fix_room_clutter.fix(im)
        if check:
            have = Image.open(path).convert("RGB") if path.exists() else None
            if have is None or have.tobytes() != im.tobytes() or have.size != im.size:
                print("DIFFERS", path.relative_to(ROOT))
                bad += 1
        else:
            im.save(path, optimize=True)
            print(path.relative_to(ROOT), im.size)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
