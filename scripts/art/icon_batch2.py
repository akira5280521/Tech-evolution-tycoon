"""Icon batch 2 (owner, Dec 8, 2026): the eleven era icons redrawn from the real
hardware of each era, to the 32-bit PS1 SotN richness benchmark of
docs/game-rules.md (Art): about 48-64 colours, form shading, specular, rim
and bounce light, texture, a dithered floor shadow. No text, no logos.

Each follows the real object its row names (the game shows parody makers):
- radios (c. 1920): a 1925 battery set of the Model 20 kind: a long mahogany
  cabinet, black panel with three large tuning dials, the valves glowing
  through the open lid, and a gooseneck horn loudspeaker.
- supercomputers (1982): the X-MP's ring of tall cabinets, open at the front
  like a "C", with the padded bench round its base (the power supplies).
- workstations (1985): a desk-side UNIX workstation of the Sun-3 kind: big
  bitmapped monochrome screen showing windows, low keyboard, a mouse, the
  pedestal box beside it.
- multimedia (1993): the upgrade kit: a beige CD-ROM drive with its caddy
  out and a disc, a sound card with its jacks, a pair of beige speakers.
- accel3d (1996): a 3D-only PCI card of the Voodoo kind: no fan, three
  chips in a row with their memory, two monitor ports on the bracket and
  the short pass-through cable looping between them.
- laptops (1988): an SLT/286-style clamshell: grey case, a pale backlit
  monochrome LCD, the separate keyboard, a carry handle.
- phones (2007): a 3.5-inch full-touch slab of 2007: black glass front,
  metal bezel, one round button below the screen, a grid of app tiles.
- tablets (2010): a 9.7-inch slab with a wide black bezel, metal edge and
  one round button, leaning on a stand.
- vr (2020): a standalone headset: white front with four tracking cameras
  at its corners, grey strap, and a ringed motion controller.
- chatbots (2022): a slim laptop showing a chat: alternating message
  bubbles and a typing box (blocks only, no letters).
- supercluster (2024): a row of GPU racks receding into the hall: black
  cabinets, lit server trays and the cable bundles over the top.

Usage: python3 scripts/art/icon_batch2.py [outdir]   (default public/icons/eras)
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from icon_batch0 import R, Icon  # noqa: E402
from icon_batch1 import box3, cap_colours, cylinder, ellipse, finish, floor_shadow, ROUGH, METAL, BOUNCE  # noqa: E402
from shrink_icons import save_small  # noqa: E402

R.update({
    "mahog": [(30, 12, 12), (60, 24, 20), (96, 40, 28), (134, 62, 38), (170, 92, 56), (204, 130, 84)],
    "pblue": [(10, 14, 36), (18, 30, 70), (30, 50, 110), (50, 80, 150), (84, 120, 190), (140, 170, 220)],
    "pred": [(40, 10, 14), (84, 20, 24), (134, 34, 34), (180, 60, 50), (220, 100, 80)],
    "pad": [(70, 54, 40), (112, 90, 66), (152, 126, 92), (188, 162, 122), (216, 196, 156)],
    "lcd": [(36, 46, 64), (60, 76, 98), (94, 112, 132), (130, 150, 164), (170, 188, 196)],
    "white": [(70, 72, 84), (120, 122, 132), (166, 168, 176), (204, 206, 210), (230, 230, 232), (248, 248, 246)],
    "foam": [(14, 14, 18), (26, 26, 32), (40, 40, 48), (58, 58, 68)],
    "disc": [(80, 80, 96), (130, 130, 150), (180, 180, 196), (220, 222, 232)],
})
ROUGH.update({"mahog", "pad", "foam"})
METAL.update({"alu"})
BOUNCE.update({"white", "pblue", "pred"})


def lit(ic, x, y, m, s):
    """Emitters and screens: fixed colours the richness pass leaves alone."""
    ic.put(x, y, m, s)


# ---------------------------------------------------------------- radios 1920s
def radios():
    ic = Icon()
    floor_shadow(ic, 60, 104, 54, 7)
    # long mahogany cabinet, lid open showing valves
    box3(ic, 6, 70, 86, 30, 10, "mahog", 3)
    for x in range(8, 92, 3):                      # wood grain on the front
        for y in range(72, 98):
            if (x * 7 + y) % 11 == 0:
                ic.put(x, y, "mahog", 2)
    # black panel with three big tuning dials (tick marks only)
    for y in range(74, 96):
        for x in range(12, 86):
            ic.put(x, y, "bake", 2 if y > 75 else 3)
    for cx in (26, 49, 72):
        ellipse(ic, cx, 85, 8, 8, "bake", 3)
        ellipse(ic, cx, 85, 5, 5, "bake", 1, shade=False)
        for k in range(12):
            a = math.pi * (1.1 + k / 11 * 0.8)
            ic.put(cx + math.cos(a) * 9.5, 85 + math.sin(a) * 9.5, "gold", 3)
        ic.put(cx - 2, 82, "gold", 4)
        ic.put(cx - 1, 82, "gold", 3)
    # open lid behind, and three valves glowing inside
    for k in range(18):
        for x in range(10 + k // 2, 94 + k // 2):
            ic.put(x, 60 - k, "mahog", 4 if k < 2 else 3)
    for vx in (36, 52, 68):
        for y in range(52, 61):
            for x in range(vx - 3, vx + 4):
                ic.put(x, y, "glassb", 2 if abs(x - vx) < 2 else 1)
        ellipse(ic, vx, 51, 3, 2, "glassb", 3, shade=False)
        for y in range(54, 60):
            ic.put(vx, y, "glow", 3 if y > 56 else 2)
        ic.put(vx - 2, 53, "glassb", 5)
    # gooseneck horn loudspeaker on the right
    for i in range(40):
        t = i / 40
        x = 104 + math.sin(t * 2.4) * 8
        y = 100 - t * 62
        r = 2 + t * 2
        for dx in range(-int(r), int(r) + 1):
            ic.put(x + dx, y, "bake", 3 if dx < 0 else 2)
    for y in range(26, 54):
        w = (54 - y) * 0.55 + 3
        for x in range(int(110 - w), int(110 + w)):
            ic.put(x - (54 - y) // 3, y, "bake", 3 if x < 110 else 2)
    ellipse(ic, 100, 28, 15, 6, "bake", 1, shade=False)
    ellipse(ic, 100, 28, 11, 4, "bake", 0, shade=False)
    cylinder(ic, 106, 98, 104, 10, 3, "bake", 2)
    return finish(ic)


# ---------------------------------------------------------------- supercomputers 1982
def supercomputers():
    ic = Icon()
    floor_shadow(ic, 64, 110, 58, 9)
    cx, cy, rx, ry = 64, 96, 42, 11
    top = 28
    seg = 2 * math.pi / 14

    def ramp_at(a):
        k = int((a % (2 * math.pi)) / seg)
        return "pred" if k % 5 == 2 else "pblue"

    def opening(a):
        a %= 2 * math.pi
        return 0.42 * math.pi < a < 0.86 * math.pi     # the front-left gap of the "C"

    # back half first (inside wall seen through the gap), then the front half
    for half in ("back", "front"):
        for x in range(cx - rx, cx + rx + 1):
            u = max(-1.0, min(1.0, (x + 0.5 - cx) / rx))
            a = math.acos(u)
            a = -a if half == "back" else a             # back: angles in (-pi, 0)
            if half == "front" and opening(a):
                continue
            yo = math.sin(a) * ry
            edge = int((a % (2 * math.pi)) / seg * 1000) % 1000 < 70
            if half == "back":
                shade = 1
            else:
                shade = 3 if u < -0.35 else (2 if u < 0.45 else 1)
            m = ramp_at(a)
            for y in range(int(top + yo), int(cy + yo)):
                st = shade + (1 if edge else 0)
                if (y - top) % 9 == 0:
                    st -= 1                                 # panel seams
                ic.put(x, y, m, st)
            # the padded bench round the base
            bo = math.sin(a) * (ry + 4)
            if half == "front" or opening(-a):
                for y in range(int(cy + bo - 10), int(cy + bo + 1)):
                    ic.put(x + (6 if u > 0 else -6) * abs(u) ** 3, y, "pad", 3 if y < cy + bo - 8 else (2 if u < 0.4 else 1))
    # the lit top rim
    for i in range(300):
        a = i / 300 * 2 * math.pi
        if opening(a):
            continue
        ic.put(cx + math.cos(a) * rx, top + math.sin(a) * ry, "pblue", 4)
    return finish(ic)


# ---------------------------------------------------------------- workstations 1985
def workstations():
    ic = Icon()
    floor_shadow(ic, 64, 112, 58, 7)
    # pedestal box on the right
    box3(ic, 94, 46, 22, 62, 8, "case", 3)
    for y in range(52, 100, 6):
        for x in range(97, 113):
            ic.put(x, y, "case", 2)
    ic.put(98, 50, "phos", 3)
    # big monochrome monitor on the left
    box3(ic, 6, 18, 80, 64, 8, "white", 3)
    for y in range(24, 76):
        for x in range(12, 80):
            ic.put(x, y, "foam", 1)
    for y in range(27, 73):                          # the bitmapped desktop: windows
        for x in range(15, 77):
            ic.put(x, y, "lcd", 1 if (x + y) % 2 else 2)
    for (wx, wy, ww, wh) in ((18, 30, 34, 24), (40, 44, 32, 24), (22, 58, 16, 10)):
        for y in range(wy, wy + wh):
            for x in range(wx, wx + ww):
                ic.put(x, y, "white", 4 if y == wy + 1 else 5)
        for x in range(wx, wx + ww):
            ic.put(x, wy, "foam", 2)
            ic.put(x, wy + 2, "foam", 3)
        for r in range(wy + 5, wy + wh - 2, 3):
            for x in range(wx + 3, wx + ww - 3):
                if (x // 4 + r) % 3:
                    ic.put(x, r, "lcd", 2)
    for y in range(82, 92):                          # neck and foot
        for x in range(38, 54):
            ic.put(x, y, "white", 2 if x > 48 else 3)
    # keyboard and mouse in front
    box3(ic, 10, 98, 70, 8, 5, "white", 3)
    for r in range(2):
        for k in range(16):
            ic.put(13 + k * 4, 94 - r * 2, "white", 1)
    ellipse(ic, 86, 104, 4, 3, "white", 3)
    return finish(ic)


# ---------------------------------------------------------------- multimedia 1993
def multimedia():
    ic = Icon()
    floor_shadow(ic, 64, 110, 58, 7)
    # two small beige speakers
    for sx in (6, 98):
        box3(ic, sx, 50, 22, 56, 6, "beige", 3)
        ellipse(ic, sx + 11, 66, 7, 7, "foam", 2)
        ellipse(ic, sx + 11, 66, 3, 3, "foam", 1, shade=False)
        ellipse(ic, sx + 11, 90, 5, 5, "foam", 2)
    # CD-ROM drive, caddy out, disc on it
    box3(ic, 34, 70, 58, 18, 8, "beige", 3)
    for x in range(38, 88):
        ic.put(x, 76, "beige", 1)
    ic.put(84, 82, "lime", 3)
    for k in range(10):                              # the open tray
        for x in range(40 - k, 86 - k):
            ic.put(x, 70 + k // 3 - 10 + k, "case", 2)
    for y in range(52, 66):
        for x in range(36, 90):
            u, v = (x - 63) / 22, (y - 59) / 7
            d = u * u + v * v
            if d <= 1:
                a = math.atan2(v, u)
                hue = ["magenta", "cyan", "lime", "blue"][int((a + math.pi) * 2 / math.pi) % 4]
                if d < 0.06:
                    ic.put(x, y, "case", 1)
                elif (x + y) % 3 == 0 and d > 0.3:
                    lit(ic, x, y, hue, 3)
                else:
                    ic.put(x, y, "disc", 3 if u < 0 else 2)
    # the sound card lying in front, jacks along its bracket
    for y in range(94, 104):
        for x in range(36, 88):
            ic.put(x, y, "pcbg", 2 if y > 94 else 3)
    for x in range(40, 84, 9):
        for y in range(96, 101):
            for xx in range(x, x + 6):
                ic.put(xx, y, "chip", 1)
    for x in range(36, 88):
        ic.put(x, 104, "gold", 3 if x % 2 else 2)
    for k, hue in enumerate(("lime", "magenta", "blue")):
        ellipse(ic, 33, 96 + k * 4, 1.5, 1.5, hue, 3, shade=False)
    return finish(ic)


# ---------------------------------------------------------------- accel3d 1996
def accel3d():
    ic = Icon()
    floor_shadow(ic, 64, 104, 56, 6)
    bx0, bx1, by0, by1 = 22, 116, 40, 88
    for y in range(by0, by1):
        for x in range(bx0, bx1):
            s = 2
            if y == by0:
                s = 4
            elif y == by0 + 1:
                s = 3
            elif y >= by1 - 2 or x >= bx1 - 2:
                s = 1
            ic.put(x, y, "pcbg", s)
    for k in range(5):
        y = by0 + 5 + k * 9
        for x in range(bx0 + 4, bx1 - 4):
            if (x * 5 + k * 3) % 13 < 6:
                ic.put(x, y, "pcbg", 3)
    # PCI fingers (two runs, the short key gap)
    for x in range(40, 108):
        if 54 <= x <= 56:
            continue
        for y in range(by1, by1 + 6):
            ic.put(x, y, "gold", 3 if x % 2 else 2)
    # three big chips in a row, no heatsinks, with memory chips round them
    for cx in (44, 70, 96):
        for y in range(54, 72):
            for x in range(cx - 9, cx + 10):
                s = 2 if y > 55 else 3
                if x == cx - 9:
                    s = 3
                ic.put(x, y, "chip", s)
        ic.put(cx - 6, 57, "chip", 3)
        for mx in (cx - 8, cx + 2):
            for y in range(45, 51):
                for x in range(mx, mx + 6):
                    ic.put(x, y, "chip", 1 if y > 45 else 2)
            for y in range(76, 82):
                for x in range(mx, mx + 6):
                    ic.put(x, y, "chip", 1 if y > 76 else 2)
    # the bracket with two monitor ports and the loop-back cable
    for y in range(30, 98):
        for x in range(10, 22):
            ic.put(x, y, "steel", 5 if y == 30 else (4 if x < 13 else (3 if x < 19 else 2)))
    for py in (46, 70):
        for y in range(py, py + 12):
            for x in range(13, 20):
                ic.put(x, y, "pblue", 2 if (x + y) % 3 else 1)
    for i in range(60):
        a = i / 60 * math.pi
        x = 8 - math.sin(a) * 10
        y = 52 + i * 0.42
        ic.put(x, y, "foam", 3)
        ic.put(x - 1, y, "foam", 2)
    return finish(ic)


# ---------------------------------------------------------------- laptops 1988
def laptops():
    ic = Icon()
    floor_shadow(ic, 62, 110, 58, 7)
    # base with the keyboard, in a three-quarter view
    for k in range(26):
        for x in range(10 + k, 98 + k):
            ic.put(x, 104 - k, "case", 4 if k > 23 else 3)
    for y in range(104, 110):
        for x in range(10, 98):
            ic.put(x, y, "case", 2)
    for r in range(5):
        for c in range(17):
            kx = 16 + c * 5 + (4 - r) * 1 + r * 4
            ky = 100 - r * 5
            for x in range(kx, kx + 4):
                ic.put(x, ky, "foam", 3)
                ic.put(x, ky - 1, "foam", 2)
    # the lid, upright, with the pale backlit LCD
    for y in range(18, 78):
        for x in range(30, 122):
            s = 3
            if y < 20:
                s = 4
            elif x > 118:
                s = 2
            ic.put(x, y, "case", s)
    for y in range(24, 72):
        for x in range(36, 116):
            ic.put(x, y, "lcd", 3 if (x + y) % 9 else 4)
    for r in range(6):                               # text-like dark rows, no letters
        for x in range(40, 40 + [60, 44, 70, 30, 52, 12][r]):
            if (x // 3 + r) % 5:
                ic.put(x, 30 + r * 6, "lcd", 1)
    # carry handle at the back of the base
    for x in range(56, 84):
        ic.put(x + 26, 76, "steel", 4)
    return finish(ic)


# ---------------------------------------------------------------- phones 2007
def slab(ic, x0, y0, w, h, bezel, button=True, tiles=(4, 5)):
    """A touch-screen slab face on, a little turned: metal edge, black glass,
    tiles on the screen, one round button."""
    for y in range(y0, y0 + h):
        for x in range(x0, x0 + w):
            corner = min(x - x0, x0 + w - 1 - x, y - y0, y0 + h - 1 - y)
            if corner < 0:
                continue
            ic.put(x, y, "alu", 4 if x < x0 + 2 else (3 if x < x0 + w - 3 else 2))
    for y in range(y0 + 2, y0 + h - 2):
        for x in range(x0 + 2, x0 + w - 2):
            ic.put(x, y, "foam", 1)
    sx0, sy0, sx1, sy1 = x0 + bezel, y0 + bezel * 2, x0 + w - bezel, y0 + h - bezel * 2 - 4
    for y in range(sy0, sy1):
        for x in range(sx0, sx1):
            ic.put(x, y, "pblue", 1 if (y - sy0) < (sy1 - sy0) * 0.6 else 0)
    cols, rows = tiles
    tw = (sx1 - sx0 - 4) // cols
    th = (sy1 - sy0 - 6) // rows
    hues = ["lime", "cyan", "magenta", "amber", "blue", "red"]
    for r in range(rows):
        for c in range(cols):
            hx, hy = sx0 + 3 + c * tw, sy0 + 4 + r * th
            hue = hues[(r * cols + c) % len(hues)]
            for y in range(hy, hy + th - 3):
                for x in range(hx, hx + tw - 3):
                    lit(ic, x, y, hue, 3 if y == hy else 2)
    if button:
        ellipse(ic, x0 + w // 2, y0 + h - bezel - 2, bezel * 0.7, bezel * 0.7, "foam", 2, shade=False)
        ellipse(ic, x0 + w // 2, y0 + h - bezel - 2, bezel * 0.45, bezel * 0.45, "foam", 0, shade=False)
    for x in range(x0 + w // 2 - 5, x0 + w // 2 + 5):     # speaker slot
        ic.put(x, y0 + bezel, "foam", 3)
    for i in range(5):                                     # a short glass glint
        ic.put(sx0 + 1 + i, sy0 + 1 + i, "white", 4)


def phones():
    ic = Icon()
    floor_shadow(ic, 64, 116, 34, 5)
    slab(ic, 40, 8, 48, 104, 5, tiles=(4, 5))
    return finish(ic)


def tablets():
    ic = Icon()
    floor_shadow(ic, 64, 112, 56, 7)
    slab(ic, 14, 16, 96, 90, 8, tiles=(5, 4))
    return finish(ic)


# ---------------------------------------------------------------- vr 2020
def vr():
    ic = Icon()
    floor_shadow(ic, 64, 112, 56, 7)
    # strap loop behind
    for i in range(120):
        a = i / 120 * math.pi
        x = 64 + math.cos(a) * 46
        y = 52 - math.sin(a) * 26
        for t in range(3):
            ic.put(x, y + t, "foam", 3 if t == 0 else 2)
    # the visor: rounded white front, three-quarter view
    for y in range(40, 84):
        for x in range(18, 110):
            u, v = (x - 64) / 46, (y - 62) / 22
            if u ** 4 + v ** 4 <= 1:
                ic.put(x, y, "white", 4 if v < -0.6 else (3 if u < 0.6 else 2))
    for y in range(80, 90):                          # face foam under it
        for x in range(30, 98):
            if ((x - 64) / 34) ** 2 + ((y - 80) / 10) ** 2 <= 1:
                ic.put(x, y, "foam", 2)
    for cx, cy in ((30, 48), (98, 48), (28, 76), (100, 76)):   # four cameras
        ellipse(ic, cx, cy, 3.5, 3.5, "foam", 1, shade=False)
        ic.put(cx - 1, cy - 1, "white", 5)
    for y in range(46, 80):                          # the visor's seam and side vents
        ic.put(64, y, "white", 2)
    for vy in range(54, 72, 3):
        for x in range(104, 109):
            ic.put(x, vy, "case", 2)
    for sx in (14, 110):                             # strap arms into the visor
        for y in range(50, 62):
            for x in range(sx - 3, sx + 3):
                ic.put(x, y, "case", 3 if x < sx else 2)
    # the controller with its tracking ring, in front
    for i in range(80):
        a = i / 80 * 2 * math.pi
        ic.put(92 + math.cos(a) * 13, 100 + math.sin(a) * 6, "white", 3 if math.sin(a) < 0 else 2)
    for y in range(92, 114):
        for x in range(86, 96):
            ic.put(x, y, "white", 3 if x < 90 else 2)
    ellipse(ic, 91, 96, 3, 2, "foam", 2, shade=False)
    ellipse(ic, 90, 95, 1.5, 1.5, "case", 4, shade=False)
    return finish(ic)


# ---------------------------------------------------------------- chatbots 2022
def chatbots():
    ic = Icon()
    floor_shadow(ic, 62, 112, 58, 6)
    # thin base
    for k in range(18):
        for x in range(8 + k, 104 + k):
            ic.put(x, 108 - k, "alu", 4 if k > 15 else 3)
    for x in range(8, 104):
        ic.put(x, 109, "alu", 2)
    for r in range(4):
        for c in range(14):
            for x in range(22 + c * 6 + r * 3, 26 + c * 6 + r * 3):
                ic.put(x, 104 - r * 4, "foam", 2)
    # the lid with a chat on screen
    for y in range(14, 92):
        for x in range(26, 122):
            ic.put(x, y, "alu", 3 if x < 119 else 2)
    for y in range(18, 88):
        for x in range(30, 118):
            ic.put(x, y, "foam", 1)
    bubbles = [(34, 24, 50, "case", False), (66, 38, 46, "lime", True), (34, 52, 58, "case", False), (70, 66, 42, "lime", True)]
    for bx, by, bw, ramp, mine in bubbles:
        for y in range(by, by + 10):
            for x in range(bx, bx + bw):
                if (x in (bx, bx + bw - 1)) and y in (by, by + 9):
                    continue
                if ramp == "lime":
                    lit(ic, x, y, "lime", 1 if y > by else 2)
                else:
                    ic.put(x, y, "case", 3 if y > by else 4)
        for r in (by + 3, by + 6):
            for x in range(bx + 3, bx + bw - 6):
                if (x // 4 + r) % 4:
                    if ramp == "lime":
                        lit(ic, x, r, "lime", 3)
                    else:
                        ic.put(x, r, "case", 5)
    for y in range(78, 85):                          # the typing box
        for x in range(34, 114):
            ic.put(x, y, "case", 3 if y in (78, 84) else 2)
    lit(ic, 38, 81, "lime", 4)
    return finish(ic)


# ---------------------------------------------------------------- supercluster 2024
def supercluster():
    ic = Icon()
    floor_shadow(ic, 64, 112, 60, 8)
    # a row of racks receding to the right, back ones first
    racks = [(96, 30, 14, 62), (78, 26, 17, 70), (56, 22, 20, 80), (30, 18, 24, 92), (4, 14, 26, 100)]
    for x0, y0, w, h in racks:
        d = max(3, w // 4)
        box3(ic, x0, y0, w, h, d, "case", 2)
        for t in range(y0 + 4, y0 + h - 4, 6):        # server trays, lit
            for x in range(x0 + 2, x0 + w - 2):
                ic.put(x, t, "case", 4 if x == x0 + 2 else 3)
            for x in range(x0 + 3, x0 + w - 3, 3):
                lit(ic, x, t + 2, "lime", 3 if (x + t) % 4 else 4)
        for x in range(x0 + 1, x0 + w - 1):            # cable bundle over the top
            ic.put(x, y0 - 2 - d, "pblue", 3)
            ic.put(x, y0 - 3 - d, "pblue", 2)
    for x in range(4, 112):                           # overhead cable tray
        ic.put(x, 8, "steel", 4)
        ic.put(x, 9, "steel", 2)
    return finish(ic)


ICONS = {
    "radios": radios, "supercomputers": supercomputers, "workstations": workstations, "multimedia": multimedia,
    "accel3d": accel3d, "laptops": laptops, "phones": phones, "tablets": tablets, "vr": vr, "chatbots": chatbots,
    "supercluster": supercluster,
}


def main(outdir):
    for name, fn in ICONS.items():
        save_small(cap_colours(fn()), os.path.join(outdir, f"{name}.png"))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "public", "icons", "eras"))
