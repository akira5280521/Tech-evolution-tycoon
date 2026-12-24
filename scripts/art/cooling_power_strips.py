#!/usr/bin/env python3
"""Machine-room cooling / power strips for the five static sprites (Draft PR B).

Hand-scripted, deterministic, no Retro Diffusion. 24 frames, one sprite wide
each, 70 ms a frame, on the shared room clock (lib/roomClock.js).

  labfan-strip.png        rack fan: 4 blades turn behind the fixed cross guard
  roomac-strip.png        room air conditioner: 3 fan blades turn behind the
  roomac-floor-strip.png  fixed fan guard (tall and floor-standing sprites)
  mgset-strip.png         motor-generator set: the two run lamps breathe
  freon-strip.png         Freon cooling unit: cool shimmer in the fixed louvres

Every moving pixel stays in its own slot: nothing slides, scrolls or pans.
Reduced motion holds frame 0 (roomFrame.js / stripFrame). Frame 0 of the
motor-generator and Freon strips is the sprite's own still, pixel for pixel.
The three fan strips draw their blades on frame 0 too, at the start pose, so
the loop never pops between frame 23 and frame 0; everything outside the fan
disc is still the still. Fans have 3- or 4-fold symmetry and turn a whole
number of blade pitches per loop, so the frame after 23 is frame 0 again.
Every colour used is already in the sprite's own palette, except the three
stepped dim greens of the motor-generator's 1 px run lamps.

  python3 scripts/art/cooling_power_strips.py            # write the strips
  python3 scripts/art/cooling_power_strips.py --check    # exit 1 if disk differs
"""
import math
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
SPR = ROOT / "public" / "rooms" / "servers" / "sprites"
FR = 24

LAB_BLADE = (80, 84, 90, 255)        # 50545a, the lab fan hub colour
LAB_BLADE_EDGE = (30, 32, 36, 255)   # 1e2024, the disc's own darker checker tone, trailing edge
LAB_DISC = {(50, 54, 60, 255), (30, 32, 36, 255)}
AC_BLADE = (104, 122, 148, 255)      # 687a94, the cabinet's own steel-blue
AC_BLADE_EDGE = (80, 96, 138, 255)   # 50608a, one step down
AC_DARK = {(46, 48, 58, 255), (60, 68, 80, 255), (42, 48, 58, 255), (32, 34, 42, 255)}


def strip(frames):
    w, h = frames[0].size
    out = Image.new("RGBA", (w * len(frames), h))
    for i, fr in enumerate(frames):
        out.paste(fr, (i * w, 0))
    return out


def blade_level(x, y, cx, cy, th, blades, halfw, sweep, r_in):
    """Pixel-space swept blade test. 1 = blade body, 2 = trailing edge.

    The blade centre line leaves the hub at angle th and curves back by
    `sweep` radians per pixel of radius (a real fan blade is swept). The
    test is a distance in pixels, so blades keep an even width instead of
    widening into filled quadrants.
    """
    dx, dy = x - cx, y - cy
    r = math.hypot(dx, dy)
    ang = math.atan2(dy, dx)
    pitch = 2 * math.pi / blades
    best = None
    for k in range(blades):
        a = th + k * pitch + sweep * max(0.0, r - r_in)
        d = (ang - a + math.pi) % (2 * math.pi) - math.pi
        dist = r * math.sin(d)          # perpendicular pixel distance to the centre line
        along = r * math.cos(d)
        if along < r_in - 0.5:
            continue
        if best is None or abs(dist) < abs(best):
            best = dist
    if best is None:
        return 0
    if abs(best) <= halfw:
        return 1
    if halfw < abs(best) <= halfw + 0.9:
        return 2
    return 0


def labfan_frames(im):
    cx, cy = 18.0, 14.0
    base = im.load()
    frames = []
    for f in range(FR):
        fr = im.copy()
        px = fr.load()
        th = (2 * math.pi / 4) * f / FR  # starts on the guard arms; one blade pitch per loop
        # blades on every frame, frame 0 included, so the loop never pops at the seam
        for y in range(im.height):
            for x in range(im.width):
                p = base[x, y]
                if p not in LAB_DISC:
                    continue
                r = math.hypot(x - cx, y - cy)
                if r < 2.6 or r > 9.8:
                    continue
                lv = blade_level(x, y, cx, cy, th, 4, 0.85, 0.0, 2.6)
                if lv == 1:
                    px[x, y] = LAB_BLADE
                elif lv == 2:
                    px[x, y] = LAB_BLADE_EDGE
        frames.append(fr)
    return frames


def ac_fan_frames(im):
    # the round fan guard sits in the lower front; hub around (26, 44.5)
    cx, cy = 25.5, 44.5
    base = im.load()
    frames = []
    for f in range(FR):
        fr = im.copy()
        px = fr.load()
        th = -math.pi / 2 + (2 * math.pi / 3) * f / FR
        # blades on every frame, frame 0 included, so the loop never pops at the seam
        for y in range(im.height):
            for x in range(im.width):
                p = base[x, y]
                if p not in AC_DARK:
                    continue
                dx, dy = x - cx, y - cy
                r = math.hypot(dx, dy)
                if r < 2.4 or r > 8.6:
                    continue
                lv = blade_level(x, y, cx, cy, th, 3, 1.0, 0.08, 2.4)
                if lv == 1:
                    px[x, y] = AC_BLADE
                elif lv == 2:
                    px[x, y] = AC_BLADE_EDGE
        frames.append(fr)
    return frames



# ------------------------------------------------------------- motor-generator set
# A motor-generator seen from the side shows no turning part, so only its two
# run lamps move: they breathe down through 4 stepped greens and back, both in
# step (one machine). Frame 0 is the lit still.
MG_LAMP = (60, 200, 80, 255)         # 3cc850, the two run lamps drawn on the set
MG_LAMPS = [(19, 2), (43, 2)]
MG_STEPS = [MG_LAMP, (50, 164, 68, 255), (42, 128, 56, 255), (36, 100, 48, 255)]
MG_LEVEL = [0, 0, 0, 1, 1, 1, 2, 2, 2, 3, 3, 3, 3, 3, 3, 2, 2, 2, 1, 1, 1, 0, 0, 0]


def mgset_frames(im):
    frames = []
    for f in range(FR):
        fr = im.copy()
        px = fr.load()
        for x, y in MG_LAMPS:
            assert im.getpixel((x, y)) == MG_LAMP
            px[x, y] = MG_STEPS[MG_LEVEL[f]]
        frames.append(fr)
    return frames


# ------------------------------------------------------------- Freon cooling unit
# The dark louvre slots (464a4e) are rows 9, 13, 17 and 21. A cool shimmer
# brightens fixed pixels inside the slots, each on its own stepped cycle
# (6 frames lit out of 24, staggered), so nothing travels along a slot.
FREON_SLOT = (70, 74, 78, 255)
FREON_ROWS = [9, 13, 17, 21]
FREON_COOL = (150, 150, 156, 255)     # 96969c, the louvre highlight grey, peak
FREON_COOL_DIM = (112, 116, 120, 255)  # 707478, the louvre face grey, rise / fall
FREON_SITES = [(r, x, (x * 5 + r * 7) % FR) for r in range(4) for x in range(8, 40, 3)]


def freon_level(f, phase):
    k = (f - phase) % FR
    return {0: 1, 1: 2, 2: 2, 3: 1}.get(k, 0)


def freon_frames(im):
    frames = []
    for f in range(FR):
        fr = im.copy()
        px = fr.load()
        if f:
            for r, x, ph in FREON_SITES:
                y = FREON_ROWS[r]
                if im.getpixel((x, y)) != FREON_SLOT:
                    continue
                lv = freon_level(f, ph)
                if lv == 2:
                    px[x, y] = FREON_COOL
                elif lv == 1:
                    px[x, y] = FREON_COOL_DIM
        frames.append(fr)
    return frames


def outputs():
    lab = Image.open(SPR / "labfan.png").convert("RGBA")
    yield SPR / "labfan-strip.png", strip(labfan_frames(lab))
    mg = Image.open(SPR / "mgset.png").convert("RGBA")
    yield SPR / "mgset-strip.png", strip(mgset_frames(mg))
    fe = Image.open(SPR / "freon.png").convert("RGBA")
    yield SPR / "freon-strip.png", strip(freon_frames(fe))
    for n in ("roomac", "roomac-floor"):
        im = Image.open(SPR / f"{n}.png").convert("RGBA")
        yield SPR / f"{n}-strip.png", strip(ac_fan_frames(im))


def main():
    check = "--check" in sys.argv
    bad = 0
    for path, im in outputs():
        if check:
            have = Image.open(path).convert("RGBA") if path.exists() else None
            if have is None or have.size != im.size or have.tobytes() != im.tobytes():
                print("DIFFERS", path.relative_to(ROOT))
                bad += 1
        else:
            im.save(path, optimize=True)
            print(path.relative_to(ROOT), im.size)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
