"""Icon batch 3, first part (owner, Dec 8, 2026): the nine icons that carried
real product-line text or now carry a renamed product, redrawn from the real
hardware with no text, to the 32-bit PS1 SotN richness benchmark of
docs/game-rules.md (Art). Their names in the game went parody the same day
(Blare, Rayon, Raster Link, WiseMouse).

Rework (owner, Dec 8): s-sb, s-sbpro, s-sb16, l-nvlink and both mice redrawn
so they read apart at tile size.
- bench/s-sb: "Creativox Blare 1.0" (1989): a short 8-bit ISA card: one
  synth chip, a short run of edge fingers, volume wheel, one jack and the
  15-pin joystick/MIDI port on a plain bracket.
- bench/s-sbpro: "Creativox Blare Pro" (1991): full-length 8-bit card, two
  FM chips and the mixer, the CD-ROM interface header, the white 4-pin
  CD-audio header, three jacks on a fuller bracket.
- bench/s-sb16: "Creativox Blare 16" (1992): full-length card with 16-bit
  ISA fingers in two runs, a big square QFP DSP, the wavetable daughterboard
  header along the top, the shrouded IDE block, three jacks.
- bench/a-blaster2: "Creativox 3D Blare V2" (1998): a 3D-only PCI card with
  three big chips and twelve memory chips, no fan, monitor in and out on
  the bracket and the link header on its top edge for a second card.
- bench/v-radeon: "Artix Rayon DDR" (2000): an AGP card with a small fan
  heatsink, four DDR chips, and monitor, digital and video ports.
- parts/l-nvlink: "Raster Link bridge" (2016): the rigid bridge alone, three-
  quarter view: brushed metal shroud on a PCB, two connectors with gold
  contacts underneath.
- parts/xk7: "Chippewa XK7" (2012): tall liquid-cooled cabinets with a
  printed mural on the doors (abstract, no words), cable trays above.
- museum/ms-intellimouse: "Microsquish WiseMouse" (1996): off-white shell,
  two broad buttons, grey wheel, the ball's shadow, no glow. The standard
  for museum ball mice.
- museum/ms-optical: "Microsquish WiseMouse Optical": white symmetrical
  shell with silver detailing, a side button each side, the red tail light
  and the red sensor glow cast on the ground. The standard for optical mice.
Photo colour check (Dec 8): sound-card jacks are plain black in chrome rings
(colour-coded jacks came with PC 99, 1999); the bridge is dark metal with
silver edges and a green light.

Usage: python3 scripts/art/icon_batch3.py [public/icons]
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from icon_batch0 import R, Icon  # noqa: E402
from icon_batch1 import box3, cap_colours, cylinder, ellipse, finish, floor_shadow, ROUGH  # noqa: E402
import icon_batch2  # noqa: E402,F401  (its ramps: white, pblue, foam, lcd ...)
from shrink_icons import save_small  # noqa: E402

R.update({
    "silver": [(40, 42, 52), (76, 80, 94), (118, 122, 134), (160, 164, 172), (200, 202, 206), (234, 234, 232)],
    "cloth": [(14, 18, 34), (24, 32, 56), (36, 48, 78), (52, 66, 100)],
    "mural": [(10, 30, 40), (16, 60, 74), (24, 98, 104), (60, 140, 120), (130, 190, 150)],
    "offwhite": [(62, 60, 70), (112, 110, 116), (160, 158, 160), (198, 196, 192), (224, 222, 214), (244, 242, 234)],
    "ruby": [(44, 6, 24), (104, 14, 40), (172, 30, 54), (228, 84, 92), (255, 176, 168)],
})
ROUGH.update({"cloth"})
PARTS_GROUND = (18, 16, 20)


# ---------------------------------------------------------------- shared card
def card(ic, x0, x1, y0, y1, fingers, pcb="pcbg", bracket=True):
    """An expansion card face on: board, traces, edge fingers, bracket."""
    for y in range(y0, y1):
        for x in range(x0, x1):
            s = 2
            if y == y0:
                s = 4
            elif y == y0 + 1:
                s = 3
            elif y >= y1 - 2 or x >= x1 - 2:
                s = 1
            ic.put(x, y, pcb, s)
    for k in range((y1 - y0) // 9):
        y = y0 + 5 + k * 9
        for x in range(x0 + 4, x1 - 4):
            if (x * 5 + k * 3) % 13 < 6:
                ic.put(x, y, pcb, 3)
    for (a, b) in fingers:                       # gold edge fingers
        for x in range(a, b):
            for y in range(y1, y1 + 6):
                ic.put(x, y, "gold", 3 if x % 2 else 2)
    if bracket:
        for y in range(y0 - 10, y1 + 10):
            for x in range(x0 - 12, x0):
                ic.put(x, y, "steel", 5 if y == y0 - 10 else (4 if x < x0 - 9 else (3 if x < x0 - 3 else 2)))


def chip(ic, cx, cy, w, h, legs=True):
    for y in range(cy, cy + h):
        for x in range(cx, cx + w):
            ic.put(x, y, "chip", 3 if y == cy else (2 if x == cx else 1))
    if legs:
        for x in range(cx + 1, cx + w - 1, 2):
            ic.put(x, cy - 1, "steel", 4)
            ic.put(x, cy + h, "steel", 3)


def port_de15(ic, x, y, ramp="pblue"):
    for yy in range(y, y + 12):
        w = 3 if yy in (y, y + 11) else 4
        for xx in range(x - w, x + w + 1):
            ic.put(xx, yy, ramp, 2 if (xx + yy) % 3 else 1)
    for yy in range(y + 3, y + 10, 3):
        for xx in range(x - 2, x + 3, 2):
            ic.put(xx, yy, "ink", 0)


def jack(ic, x, y, ramp):
    ellipse(ic, x, y, 2.5, 2.5, ramp, 3, shade=False)
    ic.put(x, y, "ink", 0)


def plain_jack(ic, x, y):
    """A pre-1999 jack: chrome ring, black socket, no colour code (colour
    codes came with PC 99)."""
    ellipse(ic, x, y, 2.5, 2.5, "steel", 4, shade=False)
    ic.put(x, y, "ink", 0)
    ic.put(x + 1, y, "case", 0)


def qfp(ic, cx, cy, w, h):
    """A square quad flat pack: legs on all four sides."""
    chip(ic, cx, cy, w, h, legs=False)
    for x in range(cx + 2, cx + w - 2, 2):
        ic.put(x, cy - 1, "steel", 4)
        ic.put(x, cy + h, "steel", 3)
    for y in range(cy + 2, cy + h - 2, 2):
        ic.put(cx - 1, y, "steel", 4)
        ic.put(cx + w, y, "steel", 3)
    ic.put(cx + 3, cy + 3, "chip", 3)            # pin-1 dot


def pin_header(ic, x0, y0, cols, rows, shroud=True):
    """Black plastic header block with gold pins in rows."""
    w, h = cols * 3 + 2, rows * 3 + 2
    for y in range(y0, y0 + h):
        for x in range(x0, x0 + w):
            edge = shroud and (y in (y0, y0 + h - 1) or x in (x0, x0 + w - 1))
            ic.put(x, y, "chip", 3 if (edge and y == y0) else (2 if edge else 0))
    for r in range(rows):
        for c in range(cols):
            ic.put(x0 + 2 + c * 3, y0 + 2 + r * 3, "gold", 4 if r == 0 else 3)


def sound_card(kind):
    """Three silhouettes that read apart at tile size (owner, Dec 8):
    sb = short 8-bit card, one synth chip, plain bracket;
    sbpro = full length 8-bit, two FM chips + mixer, CD-audio header, fuller bracket;
    sb16 = full length 16-bit (split fingers), big square DSP, wavetable header, IDE block."""
    ic = Icon()
    if kind == "sb":
        x0, x1, y0, y1, fingers = 34, 88, 46, 84, [(44, 80)]
        floor_shadow(ic, 60, 100, 40, 5)
    elif kind == "sbpro":
        x0, x1, y0, y1, fingers = 24, 122, 40, 88, [(36, 112)]
        floor_shadow(ic, 70, 104, 56, 6)
    else:
        x0, x1, y0, y1, fingers = 24, 122, 34, 88, [(32, 70), (76, 116)]
        floor_shadow(ic, 70, 104, 56, 6)
    card(ic, x0, x1, y0, y1, fingers)
    bx = x0 - 6                                   # bracket centre line
    if kind == "sb":
        chip(ic, 46, 56, 24, 12)                  # the one synth chip
        chip(ic, 44, 74, 10, 5)
        chip(ic, 60, 74, 10, 5)
        cylinder(ic, 78, 54, 60, 3, 1.5, "pblue", 2)
        ellipse(ic, bx, y0 - 2, 3, 5, "chip", 3)  # volume wheel
        for y in range(y0 - 5, y0 + 2, 2):
            ic.put(bx + 1, y, "chip", 1)
        plain_jack(ic, bx, y0 + 10)
        port_de15(ic, bx, y0 + 18, "steel")
    elif kind == "sbpro":
        chip(ic, 36, 52, 18, 9)                   # FM 1
        chip(ic, 58, 52, 18, 9)                   # FM 2
        chip(ic, 82, 50, 22, 12)                  # mixer
        for k in range(4):                        # CD-audio in: white 4-pin header at the top edge
            for y in (42, 43):
                ic.put(108 + k * 3, y, "white", 4 if y == 42 else 3)
        for x in range(106, 119):
            ic.put(x, 45, "white", 2)
        pin_header(ic, 40, 70, 17, 2)             # CD-ROM interface header
        for k in range(3):
            chip(ic, 36 + k * 16, 80, 10, 4)
        cylinder(ic, 112, 60, 68, 3, 1.5, "pblue", 2)
        cylinder(ic, 112, 72, 80, 3, 1.5, "pblue", 2)
        ellipse(ic, bx, y0 - 3, 3, 5, "chip", 3)
        for y in range(y0 - 6, y0 + 1, 2):
            ic.put(bx + 1, y, "chip", 1)
        for k in range(3):
            plain_jack(ic, bx, y0 + 8 + k * 7)
        port_de15(ic, bx, y0 + 30, "steel")
    else:
        pin_header(ic, 34, 37, 13, 2)             # wavetable daughterboard header
        qfp(ic, 58, 48, 24, 24)                   # the big square DSP
        chip(ic, 36, 52, 14, 8)                   # FM
        chip(ic, 90, 46, 18, 10)                  # mixer
        pin_header(ic, 34, 76, 20, 2)             # IDE connector block, shrouded
        cylinder(ic, 100, 62, 70, 3, 1.5, "pblue", 2)
        cylinder(ic, 110, 62, 70, 3, 1.5, "pblue", 2)
        ellipse(ic, bx, y0 - 3, 3, 5, "chip", 3)
        for y in range(y0 - 6, y0 + 1, 2):
            ic.put(bx + 1, y, "chip", 1)
        for k in range(3):
            plain_jack(ic, bx, y0 + 10 + k * 7)
        port_de15(ic, bx, y0 + 34, "steel")
    return finish(ic)


def blaster2():
    ic = Icon()
    floor_shadow(ic, 66, 104, 56, 6)
    card(ic, 26, 118, 36, 88, [(46, 60), (64, 108)])
    for k, cx in enumerate((36, 62, 88)):       # three big chips, no fan
        for y in range(50, 70):
            for x in range(cx, cx + 20):
                s = 2 if y > 51 else 3
                if x == cx:
                    s = 3
                ic.put(x, y, "chip", s)
        for x in range(cx + 2, cx + 18, 2):
            ic.put(x, 49, "steel", 4)
            ic.put(x, 70, "steel", 3)
        ic.put(cx + 3, 53, "chip", 3)
        for j in range(4):                      # memory per chip
            mx = cx + (j % 2) * 10
            my = 40 if j < 2 else 74
            for y in range(my, my + 7):
                for x in range(mx, mx + 8):
                    ic.put(x, y, "chip", 1 if y > my else 2)
    for x in range(60, 92):                     # the link header on the top edge
        ic.put(x, 34, "foam", 3)
        ic.put(x, 35, "foam", 2)
        if x % 2:
            ic.put(x, 33, "gold", 4)
    port_de15(ic, 20, 44)
    port_de15(ic, 20, 66)
    return finish(ic)


def radeon():
    ic = Icon()
    floor_shadow(ic, 66, 104, 56, 6)
    card(ic, 26, 116, 38, 88, [(48, 108)])
    for (mx, my) in ((40, 44), (40, 74), (98, 44), (98, 74)):   # DDR chips
        for y in range(my, my + 9):
            for x in range(mx - 5, mx + 6):
                ic.put(x, y, "chip", 2 if y == my else 1)
    for y in range(48, 82):                      # small heatsink and fan
        for x in range(54, 88):
            ic.put(x, y, "steel", 3 if (x - 54) % 4 < 2 else 2)
    for y in range(51, 79):
        for x in range(57, 85):
            d = math.hypot(x + 0.5 - 71, y + 0.5 - 65)
            if d <= 12:
                a = math.atan2(y - 65, x - 71)
                blade = int((a + math.pi + d * 0.07) * 7 / math.pi) % 2
                s = 1 if d > 11 else (2 if blade else 3)
                if d < 3:
                    s = 4
                ic.put(x, y, "case", s + (1 if (x < 71 and y < 65) else 0))
    port_de15(ic, 20, 44)                        # monitor
    for y in range(60, 74):                      # digital port
        for x in range(17, 24):
            ic.put(x, y, "white", 3 if (x + y) % 3 else 2)
    jack(ic, 20, 80, "case")                     # video out
    ellipse(ic, 20, 80, 3.5, 3.5, "foam", 2, shade=False)
    return finish(ic)


def nvlink_bridge():
    """The bridge alone as the hero, three-quarter view. Colours from photos
    of the 2016 reference high-bandwidth bridge: a dark metal shroud with
    machined silver edges and a green light that comes on with two cards
    linked, on a PCB with the two connectors and their gold contacts."""
    ic = Icon()
    floor_shadow(ic, 66, 112, 58, 6)
    x, y, w, h, d = 4, 56, 96, 22, 26
    box3(ic, x, y, w, h, d, "case", 2)
    for yy in range(y + 2, y + h - 2):            # brushed lines on the front face
        for xx in range(x + 2, x + w - 2):
            if (yy % 3 == 0 and (xx * 7 + yy) % 11 < 7):
                ic.put(xx, yy, "case", 3 if yy < y + h // 2 else 1)
    for k in range(1, d - 1):                     # brushed grain along the top face
        for xx in range(x + k + 1, x + w + k - 1):
            if k % 3 == 1 and (xx * 5 + k) % 9 < 5:
                ic.put(xx, y - 1 - k, "case", 5)
            elif k % 3 == 2 and (xx * 3 + k) % 13 < 3:
                ic.put(xx, y - 1 - k, "case", 3)
    for xx in range(x, x + w):                    # machined silver chamfer on the front-top edge
        ic.put(xx, y, "silver", 5)
        ic.put(xx, y + 1, "silver", 3)
    for k in range(d):                            # and up the front-right corner
        ic.put(x + w + k, y - k, "silver", 4)
    for k in range(d - 2):                        # specular band across the top face
        for t in (0, 1):
            ic.put(x + 34 + k + t, y - 1 - k, "silver", 2)
    for yy in range(y + 6, y + 15):               # recessed plain centre plate (no logo)
        for xx in range(x + 22, x + w - 22):
            ic.put(xx, yy, "case", 0 if yy == y + 6 else 1)
    for xx in range(x + 24, x + w - 24):          # thin light strip in the plate
        ic.put(xx, y + 10, "lime", 3 if xx % 2 else 2)
    for sx in (x + 6, x + w - 8):                 # corner screws
        for sy in (y + 4, y + h - 6):
            ic.put(sx, sy, "steel", 5)
            ic.put(sx + 1, sy + 1, "steel", 1)
    for yy in range(y + h, y + h + 5):            # the PCB the shroud sits on
        for xx in range(x + 2, x + w + 2):
            ic.put(xx, yy, "pcbg", 2 if yy < y + h + 4 else 1)
    for cx0 in (x + 6, x + w - 30):               # the two connectors under it
        for yy in range(y + h + 5, y + h + 18):
            for xx in range(cx0, cx0 + 26):
                ic.put(xx, yy, "chip", 2 if xx < cx0 + 2 else (1 if xx > cx0 + 23 else 0))
        for xx in range(cx0 + 2, cx0 + 24):       # gold contacts
            for yy in range(y + h + 18, y + h + 23):
                ic.put(xx, yy, "gold", 4 if xx % 2 else 2)
    return finish(ic, ground=PARTS_GROUND)


def xk7():
    ic = Icon()
    floor_shadow(ic, 64, 114, 60, 6)
    for x0, w in ((6, 54), (64, 54)):
        box3(ic, x0, 26, w, 84, 8, "case", 2)
        # door mural: abstract waves, no words or marks
        for y in range(32, 104):
            for x in range(x0 + 4, x0 + w - 4):
                v = math.sin(x * 0.11 + y * 0.05) + math.sin(y * 0.09 - x * 0.03)
                st = 0 if v < -0.8 else (1 if v < 0 else (2 if v < 0.7 else (3 if v < 1.3 else 4)))
                ic.put(x, y, "mural", st)
        for y in range(32, 104, 12):
            ic.put(x0 + w - 6, y, "steel", 4)     # door latches
        for x in range(x0 + 4, x0 + w - 4, 3):    # vents at the foot
            ic.put(x, 106, "foam", 1)
    for x in range(4, 126):                       # cable trays and coolant lines above
        ic.put(x, 12, "steel", 4)
        ic.put(x, 13, "steel", 2)
        ic.put(x, 16, "teal", 3)
        ic.put(x, 17, "teal", 2)
    for x0 in (30, 90):
        for y in range(14, 26):
            ic.put(x0, y, "teal", 3)
    return finish(ic, ground=PARTS_GROUND)


def underglow(im, cx, cy, rx, ry, body, colour=(240, 36, 48)):
    """Red sensor light cast on the ground and pad round the mouse's base,
    stepped with a 4x4 Bayer dither (body pixels are left alone)."""
    bayer = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]
    px = im.load()
    for y in range(int(cy - ry), int(cy + ry) + 1):
        for x in range(int(cx - rx), int(cx + rx) + 1):
            if not (0 <= x < im.width and 0 <= y < im.height) or (x, y) in body:
                continue
            d = ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2
            if d >= 1:
                continue
            f = (1 - d) ** 1.6 * 0.8
            q = math.floor(f * 4 + (bayer[y % 4][x % 4] + 0.5) / 16) / 4
            if q <= 0:
                continue
            r, g, b = px[x, y]
            px[x, y] = tuple(round(c + (t - c) * q) for c, t in zip((r, g, b), colour))


def mouse(optical):
    """Colours from photos and the maker's notes:
    ms-intellimouse (1996): off-white shell (pale warm grey), two broad
    buttons, grey wheel, grey cord, the ball's shadow under it, no glow.
    ms-optical: white symmetrical shell with silver detailing, a side button
    on each flank, the red tail light and the red glow of the sensor
    underneath (the maker's Jan 2000 launch notes)."""
    ic = Icon()
    floor_shadow(ic, 64, 104, 46, 7)
    for y in range(86, 112):                       # mouse pad (cloth)
        off = (112 - y) // 2
        for x in range(14 + off, 116 - off // 2):
            ic.put(x, y, "cloth", 2 if y > 87 else 3)
    if not optical:                                 # the ball's shadow on the pad
        ellipse(ic, 64, 101, 9, 3, "cloth", 0, shade=False)
    for i in range(60):                             # the cord curving away
        t = i / 60
        cx = 64 + math.sin(t * 3.2) * 10
        cy = 30 - t * 26
        ic.put(cx, cy, "white" if optical else "offwhite", 1)
        ic.put(cx + 1, cy, "white" if optical else "offwhite", 0)
    body = set()
    for y in range(30, 100):
        t = (y - 30) / 70
        if optical:                                 # narrow nose, waist, wide flared tail
            half = 18 + 8 * math.sin(min(1.0, t * 1.2) * math.pi / 2) + 3 * max(0, t - 0.45) - 6 * max(0, t - 0.85) / 0.15
            lean = 0                                # symmetrical, for either hand
        else:                                       # fuller, slightly asymmetric hump
            half = 23 + 8 * math.sin(min(1.0, t * 1.4) * math.pi / 2) - 6 * max(0, t - 0.8) / 0.2
            lean = 2 * math.sin(t * math.pi)
        c = 64 + lean
        for x in range(int(c - half), int(c + half) + 1):
            u = (x - c) / half
            s = 4 if u < -0.45 else (3 if u < 0.1 else (2 if u < 0.6 else 1))
            if optical:
                m = "white"                         # white shell, silver band down the top
                if abs(u) < 0.22 and 58 < y < 86:
                    m = "silver"
                if y >= 86 and abs(u) < 0.5:
                    m, s = "ruby", 3 if u < -0.15 else (2 if u < 0.2 else 1)
                    if y == 86:
                        s = 4
            else:
                m = "offwhite"
            if y < 34:
                s += 1
            ic.put(x, y, m, s)
            body.add((x, y))
    top = "white" if optical else "offwhite"
    for y in range(32, 60):                         # button split
        ic.put(64, y, top, 0)
    for x in range(40, 90):                         # rear edge of the two broad buttons
        yb = 60 + int(((x - 64) / 26) ** 2 * 4)
        ic.put(x, yb, top, 1)
    for y in range(36, 52):                         # dark grey wheel
        for x in range(61, 68):
            ic.put(x, y, "case", 3 if y % 3 else 1)
    ic.put(62, 37, "case", 5)
    if optical:
        for y in range(62, 76):                     # a side button on each flank
            ic.put(42, y, "silver", 4)
            ic.put(43, y, "silver", 2)
            ic.put(85, y, "silver", 3)
            ic.put(86, y, "silver", 1)
        for x in range(56, 72):                     # glint on the ruby tail
            ic.put(x, 88, "ruby", 4)
    im = finish(ic)
    if optical:
        underglow(im, 64, 101, 48, 9, body)
    return im


ICONS = {
    "bench/s-sb": lambda: sound_card("sb"),
    "bench/s-sbpro": lambda: sound_card("sbpro"),
    "bench/s-sb16": lambda: sound_card("sb16"),
    "bench/a-blaster2": blaster2,
    "bench/v-radeon": radeon,
    "parts/l-nvlink": nvlink_bridge,
    "parts/xk7": xk7,
    "museum/ms-intellimouse": lambda: mouse(False),
    "museum/ms-optical": lambda: mouse(True),
}


def main(root):
    for name, fn in ICONS.items():
        save_small(cap_colours(fn()), os.path.join(root, f"{name}.png"))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "public", "icons"))
