"""Icon batch 3, first part (owner, Dec 8, 2026): the nine icons that carried
real product-line text or now carry a renamed product, redrawn from the real
hardware with no text, to the 32-bit PS1 SotN richness benchmark of
docs/game-rules.md (Art). Their names in the game went parody the same day
(Blare, Rayon, Raster Link, WiseMouse).

- bench/s-sb: "Creativox Blare 1.0" (1989): an 8-bit ISA sound card: green
  board, the FM synth chip and the DSP, a volume thumbwheel, two jacks and
  the 15-pin joystick/MIDI port on the bracket.
- bench/s-sbpro: "Creativox Blare Pro" (1991): longer 8-bit card with two FM
  chips side by side and the CD-ROM interface header.
- bench/s-sb16: "Creativox Blare 16" (1992): 16-bit ISA fingers in two runs,
  the FM chip, a big DSP and mixer, the 40-pin CD-ROM header, three jacks.
- bench/a-blaster2: "Creativox 3D Blare V2" (1998): a 3D-only PCI card with
  three big chips and twelve memory chips, no fan, monitor in and out on
  the bracket and the link header on its top edge for a second card.
- bench/v-radeon: "Artix Rayon DDR" (2000): an AGP card with a small fan
  heatsink, four DDR chips, and monitor, digital and video ports.
- parts/l-nvlink: "Raster Link bridge" (2016): a rigid metal bridge spanning
  the tops of two cards.
- parts/xk7: "Chippewa XK7" (2012): tall liquid-cooled cabinets with a
  printed mural on the doors (abstract, no words), cable trays above.
- museum/ms-intellimouse: "Microsquish WiseMouse" (1996): a symmetrical pale
  grey mouse, two buttons, the grey scroll wheel between them, the cord.
- museum/ms-optical: "Microsquish WiseMouse Optical" (1999): a silver top on
  a pale shell, side thumb buttons, the red glow of the sensor underneath.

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


def sound_card(kind):
    ic = Icon()
    floor_shadow(ic, 66, 104, 56, 6)
    if kind == "sb":
        x1, fingers = 104, [(40, 96)]
    elif kind == "sbpro":
        x1, fingers = 118, [(40, 96), (100, 112)]
    else:
        x1, fingers = 118, [(36, 76), (80, 112)]
    card(ic, 26, x1, 40, 88, fingers)
    if kind == "sb":
        chip(ic, 40, 52, 18, 8)                 # FM synth
        chip(ic, 66, 50, 26, 10)                # DSP
        for k in range(4):
            chip(ic, 38 + k * 14, 72, 10, 5)
    elif kind == "sbpro":
        chip(ic, 40, 52, 18, 8)                 # two FM chips
        chip(ic, 62, 52, 18, 8)
        chip(ic, 86, 50, 26, 10)
        for k in range(17):                     # CD-ROM interface header
            ic.put(48 + k * 3, 76, "gold", 4)
            ic.put(48 + k * 3, 78, "gold", 3)
        for x in range(46, 100):
            ic.put(x, 74, "chip", 2)
    else:
        chip(ic, 38, 52, 18, 8)                 # FM
        chip(ic, 60, 48, 22, 14)                # DSP
        chip(ic, 88, 50, 16, 12)                # mixer
        for k in range(20):                     # 40-pin CD-ROM header
            ic.put(42 + k * 3, 74, "gold", 4)
            ic.put(42 + k * 3, 76, "gold", 3)
        for x in range(40, 102):
            ic.put(x, 72, "chip", 2)
            ic.put(x, 78, "chip", 2)
    # capacitors
    for cx in (34, x1 - 10):
        cylinder(ic, cx, 46, 52, 3, 1.5, "pblue", 2)
    # bracket: volume wheel, jacks, the 15-pin joystick/MIDI port
    ellipse(ic, 20, 42, 3, 5, "chip", 3)
    for y in range(39, 46, 2):
        ic.put(21, y, "chip", 1)
    jacks = ["lime", "magenta"] if kind != "sb16" else ["lime", "magenta", "cyan"]
    for k, hue in enumerate(jacks):
        jack(ic, 20, 54 + k * 7, hue)
    port_de15(ic, 20, 76 if kind != "sb16" else 80, "pblue")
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
    ic = Icon()
    floor_shadow(ic, 64, 110, 56, 6)
    # the tops of two cards below
    for k, x0 in enumerate((10, 70)):
        box3(ic, x0, 74, 48, 30, 10, "case", 2)
        for x in range(x0 + 4, x0 + 44, 4):
            ic.put(x, 80, "steel", 3)
    # the bridge: a rigid metal bar spanning both
    box3(ic, 18, 52, 92, 14, 12, "silver", 3)
    for x in range(22, 106, 4):
        ic.put(x, 58, "silver", 2)                # machined grooves
    for x0 in (28, 88):                           # connectors under it
        for y in range(66, 76):
            for x in range(x0, x0 + 14):
                ic.put(x, y, "foam", 2 if x < x0 + 10 else 1)
        for x in range(x0 + 1, x0 + 13, 2):
            ic.put(x, 75, "gold", 4)
    for x in range(24, 104):                      # a plain light strip, no logo
        ic.put(x, 62, "lime", 2 if x % 3 else 3)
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


def mouse(optical):
    ic = Icon()
    floor_shadow(ic, 64, 112, 50, 6)
    # a mouse pad under it (cloth, stitched edge)
    for y in range(84, 112):
        for k in range(y - 84):
            pass
    for y in range(86, 112):
        off = (112 - y) // 2
        for x in range(14 + off, 116 - off // 2):
            ic.put(x, y, "cloth", 2 if y > 87 else 3)
    # the cord curving away to the top
    for i in range(60):
        t = i / 60
        x = 64 + math.sin(t * 3.2) * 10
        y = 30 - t * 26
        ic.put(x, y, "foam", 3)
        ic.put(x + 1, y, "foam", 2)
    # body: a rounded shell seen from above and behind
    top = "silver" if optical else "white"
    for y in range(30, 100):
        t = (y - 30) / 70
        half = 22 + 8 * math.sin(min(1.0, t * 1.4) * math.pi / 2) - (6 * max(0, t - 0.8) / 0.2)
        if optical:
            half += 3 * math.sin(t * math.pi) * (1 if y > 60 else 0.3)
        for x in range(int(64 - half), int(64 + half) + 1):
            u = (x - 64) / half
            s = 3 if u < -0.3 else (2 if u < 0.5 else 1)
            m = top
            if optical and (abs(u) > 0.78 or y > 90):
                m = "white"                            # pale sides under a silver top
            if y < 34:
                s += 1
            ic.put(x, y, m, s)
    # button split and the wheel
    for y in range(32, 58):
        ic.put(64, y, top, 1)
    for y in range(36, 50):
        for x in range(61, 68):
            ic.put(x, y, "case", 3 if (y % 3) else 2)
    ic.put(62, 37, "case", 4)
    if optical:
        for y in range(62, 74):                         # thumb buttons on the left
            ic.put(36, y, "silver", 2)
            ic.put(37, y, "silver", 3)
        for x in range(46, 84):                         # the sensor's red glow underneath
            ic.put(x, 100, "red", 3 if x % 2 else 2)
            ic.put(x, 101, "red", 1)
    return finish(ic)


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
