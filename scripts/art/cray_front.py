"""Cray-1 and Cray X-MP redrawn as flat, straight-on front elevations ($0, hand-drawn in Python).
References (Wikimedia Commons: File:Cray-1-deutsches-museum.jpg, File:CRAY X-MP IMG 9135-white.jpg): Cray-1 at the Deutsches Museum (copper panels, white-silver edge strips, black plinth,
brown padded bench, open C facing out with a glass panel of blue wiring), Cray-1A at the CHM (black variant), Cray X-MP/48 at EPFL
(blue + yellow vertical panels, blue padded ring bench).  Real proportions: tower ~196 cm tall on a ~45 cm bench, ~270 cm across the bench.
Writes public/rooms/servers/sprites/cray1.png and xmp.png (run from the repo root)."""
from pathlib import Path
from PIL import Image, ImageDraw
OUT = Path("public/rooms/servers/sprites")
OL = (16, 14, 22, 255)

def mk(w, h): im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); return im, ImageDraw.Draw(im)
def R(d, x0, y0, x1, y1, c): d.rectangle([x0, y0, x1, y1], fill=c + (255,) if len(c) == 3 else c)
def sh(c, k): return tuple(max(0, min(255, int(v * k))) for v in c)
def mix(a, b, t): return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))

def outline(im):
    base = im.copy(); bp = base.load(); out = Image.new("RGBA", (im.width + 2, im.height + 2), (0, 0, 0, 0)); out.paste(im, (1, 1), im)
    op = out.load(); b2 = out.copy().load()
    for y in range(out.height):
        for x in range(out.width):
            if b2[x, y][3] == 0 and any(0 <= x + dx < out.width and 0 <= y + dy < out.height and b2[x + dx, y + dy][3] for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                op[x, y] = OL
    return out

def padded_bench(d, x0, x1, y0, y1, base, seam_every, round_l=True, round_r=True):
    hi, lo, seam, kick = sh(base, 1.28), sh(base, 0.72), sh(base, 0.5), sh(base, 0.36)
    R(d, x0, y0, x1, y1 - 3, base)
    R(d, x0, y0, x1, y0 + 1, hi)                     # padded top highlight
    R(d, x0, y1 - 5, x1, y1 - 3, lo)                 # shaded lower pad
    R(d, x0 + 2, y1 - 2, x1 - 2, y1, kick)           # plinth under the pad
    for sx in range(x0 + seam_every, x1 - 3, seam_every):
        R(d, sx, y0 + 2, sx, y1 - 3, seam); R(d, sx + 1, y0 + 2, sx + 1, y0 + 5, hi)
    if round_l:
        for i in range(3): R(d, x0, y0 + i, x0 + 2 - i, y0 + i, (0, 0, 0, 0))
    if round_r:
        for i in range(3): R(d, x1 - 2 + i, y0 + i, x1, y0 + i, (0, 0, 0, 0))

def cray1():
    W, H = 104, 82
    im, d = mk(W, H)
    CU, CU_H, CU_D = (176, 100, 60), (210, 138, 90), (122, 66, 40)
    SIL, SIL_D, BLK, BLK2 = (226, 228, 230), (148, 152, 160), (26, 26, 32), (46, 46, 56)
    BEN = (140, 84, 52)
    TOP, PLY = 0, 52
    def block(x0, x1, mirror):
        # three columns, widest inside (cylinder foreshortening), white-silver strips between, black plinth
        widths = [7, 10, 13]
        xs = []
        x = x0
        order = widths if not mirror else widths[::-1]
        for i, w in enumerate(order):
            xs.append((x, x + w - 1)); x += w + 1
        for i, (a, b) in enumerate(xs):
            dist = abs(((a + b) / 2) - 52) / 52                       # darker toward the outer edge
            col = sh(CU, 1.06 - 0.38 * dist)
            R(d, a, TOP + 3, b, PLY - 1, col)
            R(d, a, TOP + 3, a, PLY - 1, sh(CU_H, 1.04 - 0.3 * dist))    # lit left edge of each panel
            R(d, b, TOP + 3, b, PLY - 1, sh(CU_D, 1.0 - 0.2 * dist))     # shaded right edge
            R(d, a, TOP + 3, b, TOP + 4, sh(col, 1.18))                  # top light
            if i < 2 or True:
                sx = b + 1 if not mirror else a - 1
                if (not mirror and i < 2) or (mirror and i > 0):
                    R(d, sx, TOP + 3, sx, PLY - 1, SIL)                  # white-silver edge strip between panels
        lo, hi = xs[0][0], xs[-1][1]
        R(d, lo - 1, TOP, hi + 1, TOP + 2, BLK2); R(d, lo - 1, TOP, hi + 1, TOP, SIL_D)    # black cap + silver rim
        R(d, lo - 1, TOP + 3, lo - 1, PLY - 1, BLK2); R(d, hi + 1, TOP + 3, hi + 1, PLY - 1, BLK2)
        R(d, lo - 1, PLY, hi + 1, PLY + 8, BLK)                          # black plinth
        for sx in range(lo + 2, hi - 1, 4): R(d, sx, PLY + 3, sx + 1, PLY + 3, BLK2)    # vent slits
        # nameplate on the inner column
        a, b = xs[-1] if not mirror else xs[0]
        R(d, a + 3, TOP + 7, b - 3, TOP + 9, BLK2); R(d, a + 4, TOP + 8, b - 4, TOP + 8, SIL_D)
    block(6, 41, False)
    block(62, 97, True)
    # open centre of the C: inner jambs, glass panel of blue wiring
    R(d, 42, TOP + 3, 61, PLY + 8, (36, 38, 50))
    R(d, 44, TOP + 5, 59, PLY - 1, SIL_D); R(d, 45, TOP + 6, 58, PLY - 2, (24, 32, 52))
    wires = [(60, 110, 200), (96, 150, 232), (220, 232, 246), (208, 72, 62)]
    import random; rng = random.Random(7)
    for wx in range(46, 58, 2):
        y = TOP + 7; col = wires[(wx // 2) % 4]
        while y < PLY - 3:
            ln = rng.randint(3, 7); R(d, wx, y, wx, min(PLY - 3, y + ln), col); y += ln + rng.randint(1, 3)
            if rng.random() < .4: R(d, wx, y, wx + 1, y, col)
    R(d, 45, TOP + 6, 58, TOP + 6, (70, 78, 98)); R(d, 45, PLY - 2, 58, PLY - 2, (14, 18, 30))
    # padded bench: left and right seats, open in the middle
    padded_bench(d, 0, 46, 62, 81, BEN, 11, True, False)
    padded_bench(d, 57, 103, 62, 81, BEN, 11, False, True)
    R(d, 47, 70, 56, 81, BLK2); R(d, 47, 70, 56, 70, (14, 14, 18))
    return outline(im)

def xmp():
    """X-MP/48 (EPFL photo): a drum of blue + yellow vertical panels (~58% of the ring's width, ~2x the ring's height)
    on a wide, continuous blue padded ring seat."""
    W, H = 104, 78
    im, d = mk(W, H)
    BLUE, YEL, BLK, BLK2, SIL = (40, 78, 164), (240, 198, 40), (24, 24, 30), (44, 44, 54), (210, 214, 220)
    TOP, BASE = 0, 47
    widths = [5, 7, 9, 12, 9, 7, 5]            # cylinder: narrower panels toward the edges
    cols = [BLUE, YEL, BLUE, YEL, BLUE, YEL, BLUE]
    tot = sum(widths) + 6
    x0 = (W - tot) // 2; x1 = x0 + tot - 1
    x = x0
    for i, (w, c) in enumerate(zip(widths, cols)):
        dist = abs((x + w / 2) - W / 2) / (tot / 2)
        col = sh(c, 1.05 - 0.30 * dist)
        R(d, x, TOP + 3, x + w - 1, BASE - 1, col)
        R(d, x, TOP + 3, x, BASE - 1, sh(c, 1.2 - 0.2 * dist))
        R(d, x + w - 1, TOP + 3, x + w - 1, BASE - 1, sh(c, 0.7))
        R(d, x, TOP + 3, x + w - 1, TOP + 4, sh(col, 1.18))
        if i < len(widths) - 1: R(d, x + w, TOP + 3, x + w, BASE - 1, BLK2)
        x += w + 1
    R(d, x0 - 1, TOP, x1 + 1, TOP + 2, BLK2); R(d, x0 - 1, TOP, x1 + 1, TOP, SIL)
    R(d, x0 - 1, TOP + 3, x0 - 1, BASE - 1, BLK2); R(d, x1 + 1, TOP + 3, x1 + 1, BASE - 1, BLK2)
    R(d, x0 - 1, BASE, x1 + 1, BASE + 2, BLK)
    padded_bench(d, 0, 103, 49, 77, (44, 80, 160), 13, True, True)
    return outline(im)

def main():
    # Run from the repo root: python3 scripts/art/cray_front.py
    cray1().save(OUT / "cray1.png", optimize=True)
    xmp().save(OUT / "xmp.png", optimize=True)

if __name__ == "__main__":
    main()
