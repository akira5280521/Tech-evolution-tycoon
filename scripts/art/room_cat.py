"""The HQ cat, one size in every room (Andrew, Dec 22, 2026).

Rule (src/lib/roomCast.js): a sitting cat is 0.5 x a standing figure
(50 px) = 25 px tall, feet on that room's floor line. One shared sprite set,
hand-placed in the 32-bit console style (docs/game-rules.md, retro-pixel-
sprites): hue-shifted ramps (shadows toward plum, lights toward warm
yellow), checker dither between steps, one top-left key light, selective
outline lighter on the lit side, no anti-aliasing.

  python3 scripts/art/room_cat.py sprites   # writes public/rooms/hq/cat/*
  python3 scripts/art/room_cat.py install   # sprites, then repaints the rooms,
                                            # hats and bench cat (from SOURCE)

Repaints start from the pictures as they were at SOURCE (git), so the
script can run again: each old cat is painted out (its own pixels plus a
2 px margin) and the background behind it rebuilt, then the shared cat goes
in on the same floor line:
  lobby (10 decades)  each masked row is continued from the side whose
                      wall or desk repeats cleanly (its own period), with
                      hand-picked sides where an object sits beside the cat;
                      the 1950s sunburst clock's hidden rays are mirrored
  B1 archives         light wood strip continued down its grain, table top,
                      wainscot and baseboard from the right, floor planks
                      from whichever side meets the far edge best
  5F boardroom        table top and seat by rows, the shadow under the
                      table one flat colour between the chair's arm posts
  2F R&D lab          the cabinet rebuilt by its regions (left face, edge,
                      interior, right panel, floor)
"""
import colorsys
import io
import subprocess
import sys
from collections import Counter

from PIL import Image

OUT = "public/rooms/hq/cat"

PAL = {
    "K": (52, 22, 34),     # outline, shadow side (deep plum-brown)
    "k": (150, 70, 36),    # outline, lit side
    "S": (112, 46, 40),    # deepest fur shadow
    "D": (178, 80, 34),    # dark fur
    "M": (226, 128, 48),   # mid fur
    "L": (245, 175, 75),   # light fur (also the 2F bench lamp glow)
    "H": (254, 220, 150),  # highlight
    "C": (232, 196, 150),  # cream
    "W": (250, 236, 206),  # cream light
    "E": (28, 30, 20),     # eye
    "N": (220, 118, 112),  # nose
    "R": (200, 42, 50),    # hat red
    "r": (132, 22, 44),    # hat red, shadow side
    "w": (204, 198, 214),  # hat fur, shadow side
}
# Two-tone checker dither: (even, odd) by (x + y) parity.
DITHER = {"z": ("D", "M"), "x": ("M", "L")}

SIT = [
    "....K.......K.......",
    "...kLK.....KSK......",
    "...kHLkkkkKMSK......",
    "..kLLxLLLxLMMDK.....",
    "..kLLLxLLLxMMMDK....",
    "..kLEELLLEEMMMDK....",
    "..kLLLCNCLMMMMDK....",
    "..kxLCWWWCMMMDDK....",
    "...kLLCCCMMMDDK.....",
    "....KxMMMMMDSK......",
    "...kLCWWCMMMDDK.....",
    "..kLLCWWCxMMDDDK....",
    "..kLxCWWCMzMDSDK....",
    ".kLLLCWWCMMzDSDDK...",
    ".kLxLCWCMMzDDSDDK...",
    ".kLLLCCMMMMzDSDDK...",
    ".kLxLMMzMMDzDSDDK...",
    ".kLLLMMMzDDDSDSDK...",
    ".kLxCCMMMMzDSDDDK.K.",
    ".kLLCWCMMMDDSDDDKkMK",
    ".kLCWWCKMMDSDDDKkMDK",
    ".kCWWCKCWCDSDDKkMDK.",
    ".kWWWCKWWCKDSDKKMDK.",
    "..KWWKKWWKKKKKMMDK..",
    "...KK..KK..KKKKK....",
]
LIE = [
    "..K...K...................",
    ".kLK.KSK..................",
    ".kHLkMSK..................",
    "kLxLLMMDK....kkkkkk.......",
    "kLEELEEDKkkkkLLxLLLLkk....",
    "kLLCNCMDKLLxLLLxLLLMMDK...",
    "kxCWWCMDLxLLLxLLLMMMMDDK..",
    ".kCCCMDKMMzMMzMMMzMDSDDK..",
    ".kWWCKMMMDzDMMzDDMDSDSDK..",
    ".KWWWKCWWCDDDSDDSDDSDDDK..",
    "..KKKKWWWKSDDSDSDSDDKMMK..",
    "......KKKKKKKKKKKKKKKMDK..",
    "...................KKK....",
]
# Santa hat for the holidays: sits on the sitting cat's head (see HAT_AT).
HAT = [
    "....RRr...",
    "...RRRRr..",
    "..RRRRRrrW",
    ".RRRRRRr..",
    "WWWWWWWww.",
    ".WWWWWwww.",
]
HAT_AT = (2, -3)          # hat top-left, relative to the sitting cat's top-left
SIT_H = 25                # 0.5 x a 50 px standing figure
EYES = {"sit": [(4, 5), (5, 5), (9, 5), (10, 5)], "lie": [(2, 4), (3, 4), (5, 4), (6, 4)]}


def paint(rows, blink=None):
    h, w = len(rows), len(rows[0])
    assert all(len(r) == w for r in rows), "ragged rows"
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    px = im.load()
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch == ".":
                continue
            if ch in DITHER:
                ch = DITHER[ch][(x + y) % 2]
            px[x, y] = PAL[ch] + (255,)
    for (x, y) in blink or []:
        # a closed eye: the fur just above it
        px[x, y] = px[x, y - 1]
    return im


def sprites():
    sit, lie, hat = paint(SIT), paint(LIE), paint(HAT)
    assert sit.height == SIT_H
    sit.save(f"{OUT}/cat-sit.png")
    lie.save(f"{OUT}/cat-lie.png")
    hat.save(f"{OUT}/cat-hat.png")
    # Blink strips: frame 0 eyes open, frame 1 closed.
    for name, rows in (("sit", SIT), ("lie", LIE)):
        a, b = paint(rows), paint(rows, EYES[name])
        strip = Image.new("RGBA", (a.width * 2, a.height), (0, 0, 0, 0))
        strip.paste(a, (0, 0))
        strip.paste(b, (a.width, 0))
        strip.save(f"{OUT}/cat-{name}-blink-strip.png")
    return sit, lie, hat


SOURCE = "81e004f"        # main before the cat pass (Dec 22, 2026)
LOBBY = "public/rooms/hq/lobby"
DECADES = ["1930s", "1940s", "1950s", "1960s", "1970s", "1980s", "1990s", "2000s", "2010s", "2020s"]
# the old cat's head box (top-left) in each lobby picture; all ten are the
# same sprite, so one silhouette (taken from the 1980s) serves them all
OLD_HEAD = {"1930s": (154, 78), "1940s": (154, 78), "1950s": (154, 78), "1960s": (154, 78), "1970s": (162, 81),
            "1980s": (156, 77), "1990s": (158, 77), "2000s": (158, 77), "2010s": (160, 77), "2020s": (162, 77)}
# rows (relative to the head box) filled from a set side: an object beside
# the cat on the other side would otherwise be copied into the gap
LOBBY_SIDE = {"1930s": [(24, 44, "R")], "1950s": [(-4, 16, "R")], "1960s": [(18, 44, "L")], "2020s": [(-4, 27, "L"), (28, 44, "R")]}
CLOCK_1950S = (160, -10, 18, 190)     # centre x, rows (relative), right limit


def source(path):
    data = subprocess.run(["git", "show", f"{SOURCE}:{path}"], check=True, capture_output=True).stdout
    return Image.open(io.BytesIO(data)).convert("RGB")


def d2(a, b):
    return sum((a[i] - b[i]) ** 2 for i in range(3))


def is_fur(c):
    h, s, v = colorsys.rgb_to_hsv(c[0] / 255, c[1] / 255, c[2] / 255)
    return ((h < 0.13 or h > 0.97) and s > 0.42 and v > 0.42) or (v > 0.62 and s < 0.42 and c[0] >= c[2])


def fur_mask(im, box, grow):
    px = im.load()
    x0, y0, x1, y1 = box
    m = set()
    for y in range(y0, y1 + 1):
        xs = [x for x in range(x0, x1 + 1) if is_fur(px[x, y])]
        if xs:
            m.update((x, y) for x in range(min(xs), max(xs) + 1))
    out = set(m)
    for (x, y) in m:
        for dx in range(-grow, grow + 1):
            for dy in range(-grow, grow + 1):
                out.add((x + dx, y + dy))
    return out


def period(px, y, xs, w, side, pmax=24):
    """The row's repeat length beside the gap: the smallest shift that
    matches near-exactly (or the best one)."""
    best = None
    for p in range(1, pmax + 1):
        err = n = 0
        for x in xs:
            q = x - p if side == "L" else x + p
            if 0 <= q < w:
                err += d2(px[x, y], px[q, y])
                n += 1
        if n < 6:
            continue
        e = err / n
        if best is None or e < best[0] - 1e-9:
            best = (e, p)
        if e < 30:
            break
    return best


def side_fill(po, px, w, y, xs, side, m):
    if side == "R":
        near = [x for x in range(max(xs) + 1, min(w, max(xs) + 25)) if (x, y) not in m]
        pr = period(px, y, near, w, "R") if len(near) >= 6 else None
        p = pr[1] if pr else 1
        for x in sorted(xs, reverse=True):
            po[x, y] = po[x + p, y]
    else:
        near = [x for x in range(max(0, min(xs) - 24), min(xs)) if (x, y) not in m]
        pl = period(px, y, near, w, "L") if len(near) >= 6 else None
        p = pl[1] if pl else 1
        for x in sorted(xs):
            po[x, y] = po[x - p, y]


def periodic_fill(im, m, prefer=None):
    """Each masked row from the side with the cleaner repeat (or the side
    `prefer` names for that row)."""
    w, _ = im.size
    out = im.copy()
    po, px = out.load(), im.load()
    for y in sorted({y for _, y in m}):
        xs = sorted(x for x, yy in m if yy == y)
        a, b = xs[0], xs[-1]
        side = prefer(y) if prefer else None
        if side is None:
            left = [x for x in range(max(0, a - 24), a) if (x, y) not in m]
            right = [x for x in range(b + 1, min(w, b + 25)) if (x, y) not in m]
            pl = period(px, y, left, w, "L") if len(left) >= 8 else None
            pr = period(px, y, right, w, "R") if len(right) >= 8 else None
            side = "L" if (pr is None or (pl and pl[0] <= pr[0])) else "R"
        side_fill(po, px, w, y, xs, side, m)
    return out


def best_fill(im, m):
    """Each masked row from the side whose fill meets the far edge best."""
    px = im.load()
    w, _ = im.size
    out = im.copy()
    po = out.load()
    for y in sorted({y for _, y in m}):
        xs = sorted(x for x, yy in m if yy == y)
        best = None
        for side in ("L", "R"):
            t = out.copy()
            pt = t.load()
            side_fill(pt, px, w, y, xs, side, m)
            near, far = (xs[-1], xs[-1] + 1) if side == "L" else (xs[0], xs[0] - 1)
            e = d2(pt[near, y], px[far, y]) if 0 <= far < w else 0
            if best is None or e < best[0]:
                best = (e, [pt[x, y] for x in xs])
        for x, c in zip(xs, best[1]):
            po[x, y] = c
    return out


def rows_mask(rows):
    return {(x, y) for a, b, x0, x1 in rows for y in range(a, b + 1) for x in range(x0, x1 + 1)}


def repaint_lobby(d):
    hx, hy = OLD_HEAD["1980s"]
    ref = fur_mask(source(f"{LOBBY}/lobby-1980s.png"), (hx + 8, hy + 3, hx + 34, hy + 41), 1)
    x0, y0 = OLD_HEAD[d]
    m = set()
    for (x, y) in ref:
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                m.add((x - hx + x0 + dx, y - hy + y0 + dy))
    # the old cat's whiskers and tail tip stand clear of its fur on the right
    m.update((x, y) for y in range(y0 + 2, y0 + 23) for x in range(x0 + 26, x0 + 36))
    rules = LOBBY_SIDE.get(d, [])

    def prefer(y):
        for a, b, s in rules:
            if y0 + a <= y <= y0 + b:
                return s
        return None
    im = source(f"{LOBBY}/lobby-{d}.png")
    out = periodic_fill(im, m, prefer)
    if d == "1950s":
        cx, r0, r1, xmax = CLOCK_1950S
        po = out.load()
        for (x, y) in m:
            if y0 + r0 <= y <= y0 + r1 and cx < x <= xmax and (2 * cx - x, y) not in m:
                po[x, y] = po[2 * cx - x, y]
    return out, (x0 + 9, y0 + 40)          # new cat: left x, feet row


def repaint_b1():
    rows = [(133, 149, 130, 149), (150, 152, 127, 148), (153, 157, 121, 147), (158, 164, 117, 147), (165, 176, 117, 145),
            (177, 179, 108, 145), (180, 181, 108, 145), (182, 187, 108, 131), (188, 188, 112, 128)]
    im = source("public/rooms/hq/1f-archives.png")
    px = im.load()
    w, _ = im.size
    m = rows_mask(rows)
    out = im.copy()
    po = out.load()
    for y in range(133, 170):              # light wood strip: down its grain
        for x in range(118, 131):
            if (x, y) in m:
                po[x, y] = po[x, y - 8]
    # the 8-row copy repeats a knot: lone dark pixels on the strip become
    # the wood around them (the frame line at x 117 and the grain at x 126
    # stay)
    dark = lambda c: sum(c) < 200
    for y in range(133, 170):
        for x in range(118, 131):
            if x != 126 and (x, y) in m and dark(po[x, y]) and not dark(po[x, y - 1]):
                po[x, y] = po[x, y - 1]
    po[120, 157] = po[120, 156]            # a knot by the old cat's back, now in the open
    for y in range(158, 170):              # the strip's dark left frame line
        po[117, y] = px[117, 157] if y <= 163 else po[118, y]
    for y in range(133, 177):              # table top, wainscot, baseboard
        xs = [x for x in range(131, 150) if (x, y) in m] if y < 170 else [x for x in range(100, 150) if (x, y) in m]
        if xs:
            side_fill(po, px, w, y, xs, "R", m)
    floor = {(x, y) for (x, y) in m if y >= 177}
    t = best_fill(out, floor)
    pt = t.load()
    for (x, y) in floor:
        po[x, y] = pt[x, y]
    return out, (124, 180)


def repaint_5f():
    rows = [(121, 123, 174, 191), (124, 135, 170, 194), (136, 140, 164, 192), (141, 163, 163, 189)]
    im = source("public/rooms/hq/4f-boardroom.png")
    px = im.load()
    m = rows_mask(rows)
    out = best_fill(im, m)
    po = out.load()
    for y in range(134, 150):              # under the table: one flat shadow
        mode = Counter(px[x, y] for x in range(161, 196) if (x, y) not in m).most_common(1)[0][0]
        for x in range(160, 195):
            if (x, y) in m:
                po[x, y] = mode
    return out, (167, 160)


def repaint_2f():
    im = source("public/rooms/hq/3f-rd-lab.png")
    px = im.load()
    out = im.copy()
    po = out.load()
    face, edge, inside, panel, shade, floor = px[290, 145], px[298, 140], px[315, 145], px[322, 145], px[323, 163], px[290, 170]
    for y in range(140, 169):
        for x in range(296, 322):
            if y >= 164:
                c = floor
            elif x <= 297:
                c = face
            elif x <= 299:
                c = edge if y <= 162 else inside
            elif x <= 317:
                c = panel if y == 141 else (edge if y == 140 else inside)
            elif x <= 319:
                c = panel if y >= 141 else edge
            else:
                c = (shade if y >= 159 else panel) if y >= 141 else edge
            po[x, y] = c
    return out, (297, 167)


ROOMS = {
    "b1": ("public/rooms/hq/1f-archives.png", repaint_b1),
    "5f": ("public/rooms/hq/4f-boardroom.png", repaint_5f),
    "2f": ("public/rooms/hq/3f-rd-lab.png", repaint_2f),
}


def place(bg, at, sprite):
    x, feet = at
    out = bg.convert("RGBA")
    out.alpha_composite(sprite, (x, feet - sprite.height + 1))
    return out.convert("RGB")


XMAS = "public/rooms/hq/xmas"
# the old cats' Santa hats inside the 2F and B1 holiday overlays (x0, y0, x1, y1 inclusive)
OLD_HAT = {"b1": (126, 130, 141, 139), "2f": (296, 136, 306, 143)}
BENCH = "public/rooms/bench/sprites"
TAIL_UP = {(16, 17): "K", (17, 17): ".", (18, 17): "K", (16, 18): "K", (17, 18): "M", (18, 18): "K", (19, 18): "."}


def hat_at(at):
    x, feet = at
    return (x + HAT_AT[0], feet - SIT_H + 1 + HAT_AT[1])


def hats(where, hat):
    hat.save(f"{XMAS}/xmas-lobby-cat-hat.png")
    for key in ("b1", "2f"):
        for f in "abcd":
            path = f"{XMAS}/xmas-{key}-{f}.png"
            data = subprocess.run(["git", "show", f"{SOURCE}:{path}"], check=True, capture_output=True).stdout
            im = Image.open(io.BytesIO(data)).convert("RGBA")
            px = im.load()
            x0, y0, x1, y1 = OLD_HAT[key]
            for y in range(y0, y1 + 1):
                for x in range(x0, x1 + 1):
                    px[x, y] = (0, 0, 0, 0)
            im.alpha_composite(hat, hat_at(where[key]))
            im.save(path)


def tail_frame(rows, up):
    """The sitting cat with its tail tip lifted one row (a swish frame)."""
    if not up:
        return rows
    g = [list(r) for r in rows]
    for (x, y), ch in TAIL_UP.items():
        g[y][x] = ch
    return ["".join(r) for r in g]


def bench():
    """The 3F bench cat: sitting (later) and lying (at the start), each a
    24-frame strip: a tail swish and a blink."""
    seq_sit = [0] * 8 + [1] * 3 + [0] * 5 + [2] * 2 + [0] * 6
    frames = [paint(SIT), paint(tail_frame(SIT, True)), paint(SIT, EYES["sit"])]
    strip = Image.new("RGBA", (frames[0].width * 24, frames[0].height), (0, 0, 0, 0))
    for i, k in enumerate(seq_sit):
        strip.paste(frames[k], (i * frames[0].width, 0))
    frames[0].save(f"{BENCH}/cat.png")
    strip.save(f"{BENCH}/cat-strip.png")
    lie = [paint(LIE), paint(LIE, EYES["lie"])]
    seq_lie = [0] * 14 + [1] * 3 + [0] * 7
    strip = Image.new("RGBA", (lie[0].width * 24, lie[0].height), (0, 0, 0, 0))
    for i, k in enumerate(seq_lie):
        strip.paste(lie[k], (i * lie[0].width, 0))
    lie[0].save(f"{BENCH}/cat-start.png")
    strip.save(f"{BENCH}/cat-start-strip.png")


def install():
    sit, lie, hat = sprites()
    where = {}
    for d in DECADES:
        bg, at = repaint_lobby(d)
        place(bg, at, sit).save(f"{LOBBY}/lobby-{d}.png")
        where[f"lobby-{d}"] = at
    for key, (path, fn) in ROOMS.items():
        bg, at = fn()
        place(bg, at, sit).save(path)
        where[key] = at
    hats(where, hat)
    bench()
    return where


if __name__ == "__main__":
    if sys.argv[1:] == ["sprites"]:
        s, l, h = sprites()
        print("sit", s.size, "lie", l.size, "hat", h.size)
    elif sys.argv[1:] == ["install"]:
        for k, v in install().items():
            print(k, v)
