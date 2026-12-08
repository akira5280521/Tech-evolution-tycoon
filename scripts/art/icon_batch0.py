"""Icon batch 0 (owner, Dec 8, 2026): four bench icons redrawn without the
real or near-copy company names they carried ("ATARI 800", "ATARI 410",
"SINCLARE", "OSBOURNE 1"), in the pure 32-bit SotN style of docs/game-rules.md (Art).

- b-atari800: "Atomari 800" board (1979). The real 800's board took its CPU,
  ROM and three 16 KB RAM cards as separate modules in metal cases standing in
  a row, with four joystick ports on the front edge.
- r-atari410: "Atomari 410 Program Recorder" (1979), a cassette recorder:
  tape window, piano keys, speaker grille, tape counter.
- b-zx80: "Sunclare ZX80" board (1980): a small board with a Z80, a ROM, two
  small RAM chips, a row of logic chips, a TV modulator box and the keyboard
  ribbon.
- b-osborne: "Osbird 1" board (1981): its picture read "OSBOURNE 1", found by
  scripts/art/icon_text_check.py. A Z80 and ROM, two rows of eight 16-kilobit
  RAM chips for the 64 KB, and a shielded can, on a green board.

128 x 128 on the bench's dark ground (#0D0E20), like the icons around them.
Hand-picked hue-shifted ramps; key light from the top left, a cold rim light
on the lower-right edges, a cast shadow down-right. No text, no logos.

Usage: python3 scripts/art/icon_batch0.py [outdir]   (default public/icons/bench)
"""
import os
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shrink_icons import save_small  # noqa: E402

N = 128
GROUND = (13, 14, 32)
SHADOW = (7, 8, 20)
RIM = [(70, 104, 168), (120, 170, 230)]

R = {
    "ink": [(11, 13, 20), (18, 22, 34), (26, 32, 48)],
    "pcbg": [(8, 26, 20), (16, 48, 34), (28, 78, 48), (46, 110, 62), (82, 148, 84), (140, 196, 122)],
    "pcbb": [(10, 14, 38), (18, 30, 72), (30, 52, 108), (48, 80, 144), (84, 120, 178), (140, 168, 208)],
    "alu": [(28, 30, 44), (58, 62, 80), (96, 100, 116), (138, 142, 150), (184, 184, 182), (228, 224, 210)],
    "chip": [(14, 14, 22), (28, 28, 40), (46, 46, 60), (74, 72, 86)],
    "gold": [(70, 36, 18), (126, 80, 26), (184, 136, 44), (228, 196, 96), (252, 238, 176)],
    "brown": [(26, 16, 16), (52, 32, 26), (84, 54, 38), (118, 80, 56), (152, 112, 80), (186, 150, 112)],
    "beige": [(56, 48, 46), (104, 92, 80), (150, 136, 114), (190, 178, 150), (220, 210, 184), (242, 236, 214)],
    "copper": [(56, 22, 16), (110, 52, 28), (164, 92, 48), (208, 140, 84), (240, 192, 140)],
    "teal": [(10, 30, 34), (22, 60, 60), (40, 96, 88), (70, 136, 118), (120, 180, 150)],
    "amber": [(84, 36, 12), (160, 80, 20), (226, 142, 40), (250, 200, 96)],
    "tape": [(20, 12, 10), (44, 26, 20), (70, 44, 30)],
}


class Icon:
    def __init__(self):
        self.p = {}

    def put(self, x, y, m, s):
        if 0 <= x < N and 0 <= y < N:
            r = R[m]
            self.p[(int(x), int(y))] = r[max(0, min(len(r) - 1, int(s)))]

    def raw(self, x, y, color):
        if 0 <= x < N and 0 <= y < N:
            self.p[(int(x), int(y))] = color

    def box(self, x0, y0, x1, y1, m, face=2):
        """Bevelled block: lit top/left edge, dark bottom/right, rim on the
        lower-right corner run."""
        for y in range(y0, y1):
            for x in range(x0, x1):
                s = face
                if y == y0:
                    s = face + 2
                elif x == x0 or y == y0 + 1:
                    s = face + 1
                elif x == x1 - 1 or y == y1 - 1:
                    s = face - 1
                self.put(x, y, m, s)

    def dither(self, x0, y0, x1, y1, m, a, b):
        """Checker step between two ramp steps (light falloff on big faces)."""
        for y in range(y0, y1):
            for x in range(x0, x1):
                self.put(x, y, m, a if (x + y) % 2 else b)

    def outline(self):
        out = {}
        dark = R["ink"][0]
        for (x, y) in list(self.p):
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                q = (x + dx, y + dy)
                if q not in self.p and 0 <= q[0] < N and 0 <= q[1] < N:
                    out[q] = dark if (dx > 0 or dy > 0) else R["ink"][2]
        self.p.update(out)

    def rim(self, cells):
        """Cold rim light on the lower-right edge of the shape, just inside the outline."""
        cells = list(cells)
        for i, (x, y) in enumerate(cells):
            self.raw(x, y, RIM[0])

    def image(self, shadow=None):
        im = Image.new("RGB", (N, N), GROUND)
        px = im.load()
        if shadow:
            for (x, y) in shadow:
                if 0 <= x < N and 0 <= y < N and (x + y) % 2 == 0 or (x, y) in shadow and (x + y) % 4 == 1:
                    px[x, y] = SHADOW
        for (x, y), c in self.p.items():
            px[x, y] = c
        return im


def dip(ic, x0, y0, w, h, pins=True, notch=True):
    """A DIP chip seen from above: dark body, lit top edge, gold legs."""
    for y in range(y0, y0 + h):
        for x in range(x0, x0 + w):
            s = 2 if y == y0 else (1 if y < y0 + h - 1 else 0)
            if x == x0:
                s = min(3, s + 1)
            ic.put(x, y, "chip", s)
    if notch:
        ic.put(x0 + 1, y0 + h // 2, "chip", 0)
    if pins:
        for x in range(x0 + 1, x0 + w - 1, 2):
            ic.put(x, y0 - 1, "gold", 3)
            ic.put(x, y0 + h, "gold", 2)


def shadow_rect(x0, y0, x1, y1, dx=4, dy=4):
    return {(x, y) for y in range(y0 + dy, y1 + dy) for x in range(x0 + dx, x1 + dx)}


# ---------------------------------------------------------------- b-atari800
def atari800():
    ic = Icon()
    # main board, seen from the front and a little above: a deep top face
    bx0, bx1, by0, by1 = 8, 120, 78, 104
    for y in range(by0, by1):
        for x in range(bx0, bx1):
            s = 3 if y < by0 + 2 else 2
            if x == bx0:
                s += 1
            if x == bx1 - 1 or y == by1 - 1:
                s = 1
            ic.put(x, y, "pcbg", s)
    for y in range(by0 + 3, by1 - 2, 4):           # traces
        for x in range(bx0 + 3, bx1 - 3):
            if (x // 5 + y) % 3 == 0:
                ic.put(x, y, "copper", 1)
    for i in range(6):                              # chips along the front
        dip(ic, 14 + i * 17, 95, 12, 5)
    # front edge with four joystick ports
    for y in range(104, 112):
        for x in range(bx0, bx1):
            ic.put(x, y, "beige", 3 if y == 104 else (2 if y < 110 else 1))
    for k in range(4):
        x0 = 16 + k * 26
        for y in range(106, 110):
            for x in range(x0, x0 + 14):
                inner = 1 <= x - x0 <= 12 and y in (107, 108)
                ic.put(x, y, "ink" if inner else "alu", 1 if inner else (4 if y == 106 else 2))
        for x in range(x0 + 2, x0 + 12, 2):
            ic.put(x, 107, "gold", 3)
    # five modules standing in their slots: CPU, ROM, then three RAM cards
    mods = [(14, 18, 38, "copper"), (36, 18, 38, "teal"), (58, 18, 56, "amber"), (80, 18, 56, "amber"), (102, 14, 56, "amber")]
    rim_cells = []
    for x0, w, h, mark in mods:
        top = by0 + 2 - h
        for y in range(top, by0 + 2):
            for x in range(x0, x0 + w):
                u = x - x0
                s = 3 if u < w * 0.35 else (2 if u < w * 0.75 else 1)
                if y == top:
                    s = 5
                elif y == top + 1 or u == 0:
                    s = 4
                if u in (w // 2 - 3, w // 2 + 3) and y > top + 3:
                    s = max(1, s - 1)              # pressed ribs in the case
                ic.put(x, y, "alu", s)
            rim_cells.append((x0 + w - 2, y))
        ic.dither(x0 + int(w * 0.35), top + 6, x0 + int(w * 0.75), by0 - 4, "alu", 2, 3)
        for x in range(x0 + 3, x0 + w - 3):        # colour band instead of a label
            ic.put(x, top + 5, mark, 2)
            ic.put(x, top + 6, mark, 1)
        ic.put(x0 + 3, top + 5, mark, 3)
        for ry in (top + 3, by0 - 3):              # rivets
            ic.put(x0 + 2, ry, "alu", 5)
            ic.put(x0 + w - 3, ry, "alu", 1)
        for x in range(x0 + 1, x0 + w - 1):        # slot under it
            ic.put(x, by0 + 2, "ink", 1)
    ic.outline()
    ic.rim(rim_cells)
    ic.rim([(x, 111) for x in range(bx0 + 30, bx1 - 1)])
    return ic.image(shadow_rect(bx0, by0 - 10, bx1, 112, 4, 3))


# ---------------------------------------------------------------- r-atari410
def atari410():
    ic = Icon()
    x0, x1, y0, y1 = 10, 118, 44, 100
    # top face (seen from a little above), then the front
    for y in range(y0, y0 + 10):
        for x in range(x0 + (y0 + 10 - y) // 2, x1 - (y0 + 10 - y) // 2):
            ic.put(x, y, "brown", 4 if y < y0 + 2 else 3)
    for y in range(y0 + 10, y1):
        for x in range(x0, x1):
            s = 2
            if x == x0:
                s = 3
            if x >= x1 - 2 or y == y1 - 1:
                s = 1
            ic.put(x, y, "brown", s)
    ic.dither(x0 + 60, y0 + 12, x1 - 4, y1 - 2, "brown", 1, 2)
    # cassette door: smoked window with two reels and tape
    wx0, wx1, wy0, wy1 = 18, 70, y0 + 14, y0 + 40
    for y in range(wy0, wy1):
        for x in range(wx0, wx1):
            fr = y in (wy0, wy1 - 1) or x in (wx0, wx1 - 1)
            if fr:
                ic.put(x, y, "beige", 4 if (y == wy0 or x == wx0) else 1)
            else:
                ic.put(x, y, "ink", 1 if (x + y) % 5 else 2)
    for cx in (32, 56):
        for y in range(wy0 + 4, wy1 - 4):
            for x in range(cx - 9, cx + 10):
                d = ((x - cx) ** 2 + (y - (wy0 + 13)) ** 2) ** 0.5
                if d <= 8.5:
                    if d <= 3.2:
                        ic.put(x, y, "beige", 4 if (x < cx and y < wy0 + 13) else 2)
                        if d <= 1.2:
                            ic.put(x, y, "ink", 0)
                    else:
                        ic.put(x, y, "tape", 1 + (1 if (x - cx) < -2 else 0))
    for x in range(30, 59):                         # tape run across the head
        ic.put(x, wy1 - 5, "tape", 2)
    for y in range(wy0 + 2, wy1 - 2, 6):            # glint on the window
        ic.put(wx0 + 3 + (y - wy0) // 3, y, "beige", 5)
    # tape counter: three wheels, no digits
    for k in range(3):
        for y in range(y0 + 16, y0 + 22):
            for x in range(78 + k * 6, 83 + k * 6):
                ic.put(x, y, "beige", 4 if y == y0 + 16 else 3)
        ic.put(80 + k * 6, y0 + 19, "chip", 1)
    # speaker grille: slots lit on top
    for y in range(y0 + 26, y1 - 6, 3):
        for x in range(78, 112):
            ic.put(x, y, "ink", 1)
            ic.put(x, y - 1, "brown", 3)
    # five piano keys along the front, the second one pressed
    for k in range(5):
        kx = 18 + k * 11
        down = 1 if k == 1 else 0
        for y in range(y1 - 12 + down, y1 - 3):
            for x in range(kx, kx + 9):
                s = 4 if y == y1 - 12 + down else (3 if x < kx + 3 else 2)
                ic.put(x, y, "alu", s - down)
    ic.put(104, y0 + 18, "amber", 3)               # level lamp (dim)
    ic.outline()
    ic.rim([(x1 - 2, y) for y in range(y0 + 12, y1)] + [(x, y1 - 1) for x in range(x0 + 40, x1)])
    return ic.image(shadow_rect(x0, y0 + 10, x1, y1, 5, 4))


# ---------------------------------------------------------------- b-zx80
def zx80():
    ic = Icon()
    x0, x1, y0, y1 = 12, 116, 26, 104
    for y in range(y0, y1):
        for x in range(x0, x1):
            s = 2
            if y == y0 or x == x0:
                s = 4
            elif y == y0 + 1 or x == x0 + 1:
                s = 3
            elif x >= x1 - 2 or y >= y1 - 2:
                s = 1
            ic.put(x, y, "pcbb", s)
    ic.dither(x0 + 60, y0 + 40, x1 - 3, y1 - 3, "pcbb", 1, 2)
    for k in range(9):                              # traces
        y = y0 + 6 + k * 8
        for x in range(x0 + 4, x1 - 4):
            if (x * 3 + k * 7) % 11 < 6:
                ic.put(x, y, "pcbb", 3)
    for y in range(y0 + 4, y1 - 4):
        if y % 9 < 5:
            ic.put(x0 + 56, y, "pcbb", 3)
    # the CPU, the ROM, two RAM chips, then a row of logic chips
    dip(ic, 20, 40, 34, 8)
    dip(ic, 62, 40, 26, 7)
    dip(ic, 20, 58, 14, 6)
    dip(ic, 38, 58, 14, 6)
    for k in range(5):
        dip(ic, 20 + k * 15, 76, 12, 5)
    for k in range(3):
        dip(ic, 62 + k * 15, 58, 12, 5)
    # TV modulator box, back right
    for y in range(y0 + 4, y0 + 22):
        for x in range(92, 112):
            s = 3 if x < 98 else 2
            if y == y0 + 4:
                s = 5
            elif x == 92:
                s = 4
            elif x == 111 or y == y0 + 21:
                s = 1
            ic.put(x, y, "alu", s)
    ic.dither(100, y0 + 7, 110, y0 + 20, "alu", 2, 3)
    for y in range(y0 + 8, y0 + 12):                # its socket
        for x in range(102, 107):
            ic.put(x, y, "alu", 1 if 103 <= x <= 105 else 4)
    # keyboard ribbons along the front edge, and the power jack
    for k in range(2):
        for y in range(y1 - 10, y1 + 4):
            for x in range(26 + k * 40, 50 + k * 40):
                band = (x - 26 - k * 40) % 3
                ic.put(x, y, "beige", 4 - band if y < y1 else 2 - (band == 2))
    for y in range(y0 + 26, y0 + 34):
        for x in range(104, 113):
            ic.put(x, y, "chip", 1 if x > 105 else 3)
    for y in range(y0 + 30, y0 + 37):              # a capacitor
        for x in range(92, 98):
            ic.put(x, y, "teal", 3 if x < 94 else 2)
    ic.put(92, y0 + 30, "teal", 4)
    ic.outline()
    ic.rim([(x1 - 1, y) for y in range(y0 + 10, y1)] + [(x, y1 - 1) for x in range(x0 + 30, x1) if not (26 <= x < 50 or 66 <= x < 90)])
    return ic.image(shadow_rect(x0, y0, x1, y1, 5, 5))


# ---------------------------------------------------------------- b-osborne
def osborne():
    ic = Icon()
    x0, x1, y0, y1 = 10, 118, 22, 106
    for y in range(y0, y1):
        for x in range(x0, x1):
            s = 2
            if y == y0 or x == x0:
                s = 4
            elif y == y0 + 1 or x == x0 + 1:
                s = 3
            elif x >= x1 - 2 or y >= y1 - 2:
                s = 1
            ic.put(x, y, "pcbg", s)
    ic.dither(x0 + 64, y0 + 48, x1 - 3, y1 - 3, "pcbg", 1, 2)
    for k in range(10):                             # traces
        y = y0 + 5 + k * 8
        for x in range(x0 + 4, x1 - 4):
            if (x * 5 + k * 3) % 13 < 7:
                ic.put(x, y, "pcbg", 3)
    dip(ic, 18, 34, 34, 8)                          # the Z80
    dip(ic, 18, 52, 24, 7)                          # ROM
    for r in range(2):                              # 2 x 8 RAM chips
        for k in range(8):
            dip(ic, 18 + k * 12, 70 + r * 12, 9, 6)
    for y in range(y0 + 6, y0 + 40):                # shielded can over the video
        for x in range(70, 110):
            s = 3 if x < 80 else 2
            if y == y0 + 6:
                s = 5
            elif x == 70:
                s = 4
            elif x == 109 or y == y0 + 39:
                s = 1
            ic.put(x, y, "alu", s)
    ic.dither(84, y0 + 10, 108, y0 + 38, "alu", 2, 3)
    for y in (y0 + 14, y0 + 30):
        for x in range(74, 106, 4):
            ic.put(x, y, "alu", 5)
    for x in range(x0 + 20, x1 - 20):               # edge connector along the bottom
        if x % 2 == 0:
            ic.put(x, y1 - 3, "gold", 3)
            ic.put(x, y1 - 2, "gold", 1)
    ic.outline()
    ic.rim([(x1 - 1, y) for y in range(y0 + 10, y1)] + [(x, y1 - 1) for x in range(x0 + 30, x1)])
    return ic.image(shadow_rect(x0, y0, x1, y1, 5, 5))


def main(outdir):
    for name, fn in (("b-atari800", atari800), ("r-atari410", atari410), ("b-zx80", zx80), ("b-osborne", osborne)):
        save_small(fn(), os.path.join(outdir, f"{name}.png"))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "public", "icons", "bench"))
