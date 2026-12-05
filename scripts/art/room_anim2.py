#!/usr/bin/env python3
"""Room animation strips, batch 2 (GD-55, Dec 4, 2026). Hand-scripted, no Retro Diffusion.

Same recipe as room_anim.py: a strip of 24 frames, one sprite wide each, 70 ms a frame,
frame 0 first, and frame 24 would equal frame 0 (the loop closes). Every strip starts from
the sprite's own pixels; only the moving parts change.

Writes (run from the repo root, only Pillow needed):
  public/rooms/servers-storage/<g>/<part>-strip.png   ramac, pack2311, pack3330 (platters + head),
                                                      barracuda2, disk10k, cheetah15, hdd1t, he6 (platter glint)
  public/rooms/servers/sprites/crayex-strip.png       coolant pulses in the blade hoses and the manifold
  public/rooms/servers/sprites/fluorinert-strip.png   bubbles rising in the sight window
  public/rooms/servers/sprites/chiller-strip.png      pulse along the red and blue hose stubs
  public/rooms/servers/sprites/psu400-strip.png       fan blades passing behind the grille holes
  public/rooms/servers/sprites/psuAT-strip.png

  python3 scripts/art/room_anim2.py            # write everything
  python3 scripts/art/room_anim2.py --check    # exit 1 if a file on disk differs
"""
import math, sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
PUB = ROOT / "public" / "rooms"
FR = 24


def lum(p):
    return (p[0] + p[1] + p[2]) // 3


def add(p, k):
    return (max(0, min(255, p[0] + k)), max(0, min(255, p[1] + k)), max(0, min(255, p[2] + k)), p[3])


def mix(a, b, t):
    return tuple(int(round(a[i] * (1 - t) + b[i] * t)) for i in range(3)) + (a[3],)


def strip_of(frames):
    w, h = frames[0].size
    out = Image.new("RGBA", (w * len(frames), h), (0, 0, 0, 0))
    for i, f in enumerate(frames):
        out.paste(f, (i * w, 0))
    return out


def load(p):
    return Image.open(p).convert("RGBA")


# ------------------------------------------------------------- platter shimmer (edge-on disks)
def shimmer(px, rows, spans, f, amp=30):
    """A short bright band sweeps along each light platter row; rows are out of step.
    The band position is floor(2 * f * period / 24), so frame 24 == frame 0."""
    for i, y in enumerate(rows):
        for (x0, x1) in spans:
            period = (x1 - x0 + 1) + 6
            pos = (f * period * 2 // FR + i * 5) % period - 3
            for dx in range(3):
                x = x0 + pos + dx
                if x0 <= x <= x1:
                    px[x, y] = add(px[x, y], amp if dx == 1 else amp // 2)


# ------------------------------------------------------------- RAMAC 350
ARM = [  # (rows down from rest, bar start x) per frame: travel up, read, travel back, read at rest
    (0, 25), (0, 25), (0, 28), (0, 30), (-2, 30), (-4, 30), (-6, 30), (-8, 30),
    (-8, 28), (-8, 25), (-8, 25), (-8, 25), (-8, 25), (-8, 25), (-8, 28), (-8, 30),
    (-6, 30), (-4, 30), (-2, 30), (0, 30), (0, 28), (0, 25), (0, 25), (0, 25),
]


def ramac_frames(im):
    win = im.getpixel((31, 12))
    bar = im.getpixel((28, 23))
    blk = im.getpixel((34, 23))
    bx1 = 34
    while abs(lum(im.getpixel((bx1 + 1, 23))) - lum(blk)) <= 6 and im.getpixel((bx1 + 1, 23))[3] > 0:
        bx1 += 1
    assert lum(bar) > lum(win) + 60, "ramac layout changed"
    clean = im.copy()
    cp = clean.load()
    for y in (23, 24):                       # platter pixels under the arm bar: same stripe, two rows down
        for x in range(25, 31):
            cp[x, y] = cp[x, y + 2]
        for x in range(31, 34):
            cp[x, y] = win
    for y in range(21, 27):
        for x in range(34, bx1 + 1):
            cp[x, y] = win
    frames = []
    light_rows = list(range(14, 35, 2))
    for f in range(FR):
        fr = clean.copy()
        px = fr.load()
        shimmer(px, light_rows, [(14, 19), (22, 29)], f, 22)
        d, xs = ARM[f]
        for y in (23 + d, 24 + d):
            for x in range(xs, 34):
                px[x, y] = bar
        for y in range(21 + d, 27 + d):
            for x in range(34, bx1 + 1):
                px[x, y] = blk
        frames.append(fr)
    return frames


# ------------------------------------------------------------- disk packs 2311 / 3330
HEAD = [(0, 0), (0, 0), (0, 0), (0, 2), (0, 4), (0, 6), (0, 6), (0, 6), (0, 3), (0, 0), (1, 0), (1, 3),
        (1, 6), (1, 6), (1, 6), (1, 3), (1, 0), (1, 0), (2, 0), (2, 3), (2, 6), (2, 6), (2, 3), (2, 0)]


def pack_frames(im, name):
    if name == "pack2311":
        light, gaps, left, right = [8, 10, 12], [9, 11, 13], (5, 11), (14, 20)
    else:
        light, gaps, left, right = [8, 10, 12, 14, 16], [9, 11, 13, 15, 17], (5, 12), (15, 22)
    frames = []
    pick = gaps[: 3] if name == "pack2311" else [gaps[0], gaps[2], gaps[4]]
    for f in range(FR):
        fr = im.copy()
        px = fr.load()
        shimmer(px, light, [left, right], f, 28)
        g, ext = HEAD[f]
        if ext:
            y = pick[g]
            for k in range(ext):
                x = left[0] + k
                px[x, y] = mix(px[x, y], (24, 22, 26, 255), 0.62)
        frames.append(fr)
    return frames


# ------------------------------------------------------------- hard disk platter glint
RPM = {"barracuda2": (1, 1, True), "hdd1t": (1, 1, True), "he6": (1, 1, True),
       "disk10k": (2, 1, False), "cheetah15": (2, 2, False)}   # (glints, turns per loop, dim opposite)


def find_hub(im):
    best = None
    for y in range(3, im.height - 3):
        for x in range(3, im.width - 12):
            c = lum(im.getpixel((x, y)))
            nb = [lum(im.getpixel(p)) for p in [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]]
            if c < 0x75 and all(n > c + 0x50 for n in nb):
                best = (x, y)
    return best


def hdd_frames(im, name):
    glints, turns, dim_opp = RPM[name]
    cx, cy = find_hub(im)
    disc = im.getpixel((cx + 1, cy))
    n = 1
    while abs(lum(im.getpixel((cx + n + 1, cy))) - lum(disc)) <= 0x10:
        n += 1
    disc_px = [(x, y) for y in range(cy - n, cy + n + 1) for x in range(cx - n, cx + n + 1)
               if (x, y) != (cx, cy) and abs(lum(im.getpixel((x, y))) - lum(disc)) <= 0x10
               and math.hypot(x - cx, y - cy) <= n + 0.2]
    frames = []
    for f in range(FR):
        fr = im.copy()
        px = fr.load()
        th = 2 * math.pi * turns * f / FR
        for x, y in disc_px:
            a = (math.atan2(y - cy, x - cx) - th) % (2 * math.pi)
            for k in range(glints):
                d = (a - k * 2 * math.pi / glints) % (2 * math.pi)
                if d < 1.2:                                  # bright wedge, ~70 degrees
                    px[x, y] = add(px[x, y], 46)
                    break
                if dim_opp and abs(d - math.pi) < 1.0:       # dim wedge opposite (single-wedge disks only)
                    px[x, y] = add(px[x, y], -40)
                    break
        frames.append(fr)
    return frames


# ------------------------------------------------------------- coolant
def hose_runs(im, pred, min_len=8):
    px = im.load()
    out = []
    for x in range(im.width):
        y = 0
        while y < im.height:
            if px[x, y][3] > 200 and pred(px[x, y]):
                y0 = y
                while y < im.height and px[x, y][3] > 200 and pred(px[x, y]):
                    y += 1
                if y - y0 >= min_len:
                    out.append((x, y0, y))
            else:
                y += 1
    return out


def is_blue(p):
    return p[2] >= 110 and p[2] - p[0] >= 60 and p[1] < 130


def is_red(p):
    return p[0] >= 110 and p[0] - p[2] >= 60 and p[1] < 100


def crayex_frames(im):
    runs = [(x, y0, y1, "b") for x, y0, y1 in hose_runs(im, is_blue)] + [(x, y0, y1, "r") for x, y0, y1 in hose_runs(im, is_red)]
    base = im.load()
    PER = 6
    frames = []
    for f in range(FR):
        fr = im.copy()
        px = fr.load()
        off = f * PER * 2 // FR          # 12 rows a loop = two periods; one row every 2 frames
        for x, y0, y1, c in runs:
            for y in range(y0, y1):
                # blue goes down (supply), red goes up (return)
                if c == "b":
                    ph = (y - y0 - off + x * 2) % PER
                else:
                    ph = (y - y0 + off + x * 2) % PER
                t = 0.7 if ph == 0 else 0.4 if ph == 1 else 0.0
                if t:
                    tgt = (170, 215, 255, 255) if c == "b" else (255, 170, 150, 255)
                    px[x, y] = mix(base[x, y], tgt, t)
        frames.append(fr)
    return frames


def fluorinert_frames(im):
    base = im.load()
    water = im.getpixel((14, 12))
    x0, x1, y0, y1 = 10, 25, 6, 17
    # (column, start row, turns a loop): bubbles rise one row at a time and wrap inside the window
    bubbles = [(12, 2, 1), (14, 9, 2), (17, 5, 1), (19, 0, 2), (21, 7, 1), (23, 3, 2)]
    hi = mix(water, (150, 205, 240, 255), 0.7)
    lo = mix(water, (95, 165, 215, 255), 0.7)
    frames = []
    for f in range(FR):
        fr = im.copy()
        px = fr.load()
        for col, s, turns in bubbles:
            row = (s - (f * turns * (y1 - y0 + 1)) // FR) % (y1 - y0 + 1)
            y = y0 + row
            px[col, y] = hi
            if y + 1 <= y1:
                px[col, y + 1] = lo
        frames.append(fr)
    return frames


def chiller_frames(im):
    base = im.load()
    stubs = [((4, 5), (255, 140, 120, 255)), ((10, 11), (140, 185, 255, 255))]
    frames = []
    for f in range(FR):
        fr = im.copy()
        px = fr.load()
        for i, ((ya, yb), tgt) in enumerate(stubs):
            step = (f * 8 // FR) % 8       # 8 positions, 3 frames each, 6 px stub, 2 px pulse
            pos = step if i == 0 else 7 - step     # return flows out, supply flows in
            for k in range(2):
                x = 1 + pos - 1 + k
                if 1 <= x <= 6:
                    px[x, ya] = mix(base[x, ya], tgt, 0.6)
                    px[x, yb] = mix(base[x, yb], tgt, 0.35)
        frames.append(fr)
    return frames


# ------------------------------------------------------------- PSU fan behind the grille
def psu_frames(im):
    px0 = im.load()
    # the grille block: the dark rectangle at the left, with holes darker than the block
    ys = range(im.height)
    block = None
    for y in range(3, im.height - 3):
        for x in range(2, 12):
            if lum(px0[x, y]) < 0x30 and px0[x, y][3] > 200:
                block = px0[x, y]
                break
        if block:
            break
    holes = [(x, y) for y in range(im.height) for x in range(im.width // 2)
             if px0[x, y][3] > 200 and lum(px0[x, y]) < lum(block) - 6 and lum(px0[x, y]) < 0x18
             and all(lum(px0[x + dx, y + dy]) >= lum(block) - 3 for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))]
    cx = sum(x for x, _ in holes) / len(holes)
    cy = sum(y for _, y in holes) / len(holes)
    frames = []
    for f in range(FR):
        fr = im.copy()
        px = fr.load()
        th = math.radians(f * 15)
        for x, y in holes:
            ang = math.atan2(y - cy, x - cx)
            r = math.hypot(x - cx, y - cy)
            ph = ((ang - th) % (2 * math.pi / 3)) / (2 * math.pi / 3)
            if r < 0.5:
                continue
            if ph < 0.42:
                px[x, y] = add(block, 62 if ph < 0.2 else 40)
        frames.append(fr)
    return frames, len(holes)


# ------------------------------------------------------------- outputs
STORAGE_STRIPS = ["ramac", "pack2311", "pack3330", "barracuda2", "disk10k", "cheetah15", "hdd1t", "he6"]


def all_outputs():
    outs = []
    for g in ("g1", "g2", "g3", "g4"):
        for n in STORAGE_STRIPS:
            p = PUB / "servers-storage" / g / f"{n}.png"
            if not p.exists():
                continue
            im = load(p)
            if n == "ramac":
                fr = ramac_frames(im)
            elif n.startswith("pack"):
                fr = pack_frames(im, n)
            else:
                fr = hdd_frames(im, n)
            outs.append((PUB / "servers-storage" / g / f"{n}-strip.png", strip_of(fr)))
    S = PUB / "servers" / "sprites"
    outs.append((S / "crayex-strip.png", strip_of(crayex_frames(load(S / "crayex.png")))))
    outs.append((S / "fluorinert-strip.png", strip_of(fluorinert_frames(load(S / "fluorinert.png")))))
    outs.append((S / "chiller-strip.png", strip_of(chiller_frames(load(S / "chiller.png")))))
    for n in ("psu400", "psuAT"):
        fr, _ = psu_frames(load(S / f"{n}.png"))
        outs.append((S / f"{n}-strip.png", strip_of(fr)))
    return outs


def main():
    check = "--check" in sys.argv
    bad = 0
    for path, im in all_outputs():
        if check:
            have = Image.open(path).convert("RGBA") if path.exists() else None
            if have is None or have.tobytes() != im.tobytes() or have.size != im.size:
                print("DIFFERS", path.relative_to(ROOT))
                bad += 1
        else:
            im.save(path, optimize=True)
            print(path.relative_to(ROOT), im.size)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
