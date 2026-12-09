#!/usr/bin/env python3
"""Mixed hardware icons (storage, memory, sound, networking), flat top-down,
oldest first in each category (owner, Dec 9, 2026).

Same pipeline as the boards, CPUs and cards: straight top-down, the part
inside x/y 18-110, 48-64 colours, warm key light from the top left with a
cool rim and bounce on the lower right, highlights at #FDFBF7 at most, no
text or logos (the old icons for these had their names baked in). Drives
lie flat seen from above, with the front bezel as a strip along the bottom
edge; memory sets are their chips laid out as a bank; cards lie component
side up.

Mixed batch 1: r-8inch, r-sa400, d-st506 (storage); m-2102, m-2107,
m-tms4030 (memory); n-80103a, n-micromodem, s-typetalk (networking and
sound).

Mixed batch 2 (with CPU batch 5 and card batch 4): the six oldest coolers,
h-systemsaver to h-pal8045 (1981-2000). Mixed batches 1 and 2 signed off
as-is Dec 9 (h-systemsaver's red switch, h-pal8045's black fan and h-clip
at 49 colours kept).

5-category batch A (with c-mii, c-mp6, v-radeon, v-voodoo5): r-datasette,
r-ctr41 (storage); m-4096, m-4mcd (memory); s-echo2, s-mockingboard
(sound).

Usage: python3 scripts/art/icon_mixed_topdown.py [public/icons root]
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from icon_batch0 import R, Icon  # noqa: E402
from icon_batch3b_boards import bevel, cast, chip, fan_round, fill  # noqa: E402
from icon_cpus_topdown import finish  # noqa: E402
from icon_gpus_topdown import can, card, fingers, regulator  # noqa: E402
from shrink_icons import save_small  # noqa: E402

R.update({
    # the cast-aluminium of early drive chassis
    "cast": [(30, 32, 40), (62, 64, 72), (100, 102, 106), (140, 140, 140), (180, 178, 172), (214, 210, 200)],
    # the beige-grey sheet metal of 1970s drive frames and boxes
    "drvbeige": [(40, 34, 28), (78, 68, 54), (118, 104, 84), (160, 144, 116), (198, 182, 150), (228, 216, 186)],
})


def drive_frame(ic, x0, y0, x1, y1, m="drvbeige"):
    """A drive's chassis seen from above, with its drop shadow."""
    cast(ic, x0, y0, x1, y1, "mask70", 0, 3)
    bevel(ic, x0, y0, x1, y1, m, 3)


def bezel(ic, x0, x1, y, m="chipb", h=5):
    """The front bezel, seen from above as a strip along the front edge."""
    bevel(ic, x0, y, x1, y + h, m, 2)


def logic_board(ic, x0, y0, x1, y1, rows):
    """The drive's logic board on top of the frame, with rows of DIPs."""
    cast(ic, x0, y0, x1, y1, "drvbeige", 0, 2)
    bevel(ic, x0, y0, x1, y1, "mask70", 3)
    for r, (n, w, h) in enumerate(rows):
        y = y0 + 4 + r * (h + 5)
        for i in range(n):
            chip(ic, x0 + 4 + i * (w + 3), y, w, h)


def pulley(ic, cx, cy, r):
    """The spindle motor's drive pulley, a flat disc with a hub."""
    for y in range(cy - r, cy + r + 1):
        for x in range(cx - r, cx + r + 1):
            d = ((x - cx) ** 2 + (y - cy) ** 2) ** 0.5
            if d <= r:
                st = 1 if d > r - 1.2 else 4 if x + y < cx + cy else 3
                if d < 2.5:
                    st = 0
                ic.put(x, y, "cast", st)


def r8inch():
    """Inland 8-inch floppy drive (1971 class), top-down. Sources: Shugart
    SA-800/801 and IBM 33FD photos (a big open sheet-metal frame, the logic
    board bolted on top, the spindle pulley and belt at the back, the wide
    front bezel with its door). Landmarks: the widest drive, the green
    logic board over most of the top, the big pulley at the back, the dark
    bezel strip with its door latch. FLAG: frame colour."""
    ic = Icon()
    drive_frame(ic, 19, 20, 106, 104)
    logic_board(ic, 22, 46, 102, 96, [(9, 6, 10), (9, 6, 10), (6, 6, 10)])
    pulley(ic, 90, 32, 10)
    for x in range(30, 84):                                  # the belt
        ic.put(x, 24, "chipb", 2)
        ic.put(x, 40, "chipb", 2)
    pulley(ic, 28, 32, 4)
    bezel(ic, 19, 106, 104, h=5)
    bevel(ic, 56, 104, 72, 108, "steel", 4)                  # door latch
    return finish(ic, [], [(19, 21), (20, 21), (85, 25)], sheen_min=150)


def sa400():
    """Shoegart SA-400 (1976), the first 5.25-inch floppy drive, top-down.
    Sources: Shugart SA-400 photos (a compact cast frame; the logic board on
    top; the stepper motor at the back; a black front bezel with a lever
    door). Landmarks: a smaller, squarer drive than the 8-inch, the logic
    board, the round stepper motor at the back corner, the black bezel and
    its lever. FLAG: frame colour."""
    ic = Icon()
    drive_frame(ic, 28, 28, 100, 100, "cast")
    logic_board(ic, 32, 52, 96, 92, [(7, 6, 10), (7, 6, 10)])
    pulley(ic, 84, 40, 8)                                    # stepper motor
    bevel(ic, 34, 34, 62, 46, "chipb", 3)                    # head carriage rail
    bezel(ic, 28, 100, 100, h=6)
    bevel(ic, 46, 101, 60, 108, "panel", 4)                  # the lever
    ic.put(92, 102, "ledred", 2)                             # activity lamp
    ic.put(93, 102, "ledred", 3)
    return finish(ic, [], [(29, 29), (30, 29), (77, 34)], sheen_min=150)


def st506():
    """Seabird ST-506 (1980), the first 5.25-inch hard disk, top-down.
    Sources: Seagate ST-506 photos (full height; a cast-aluminium base with
    the sealed head-disk assembly under a black cover; the round platter
    housing showing as a raised circle; the black bezel with a red lamp).
    Landmarks: the cast frame, the black sealed cover with the raised round
    platter housing, the breather filter, the bezel and red lamp."""
    ic = Icon()
    drive_frame(ic, 26, 20, 102, 104, "cast")
    cast(ic, 30, 24, 98, 96, "cast", 0, 2)
    bevel(ic, 30, 24, 98, 96, "black", 3)                    # sealed cover
    for y in range(28, 92):                                  # raised platter housing
        for x in range(34, 94):
            d = ((x - 64) ** 2 + (y - 60) ** 2) ** 0.5
            if 28 < d < 30.5:
                ic.put(x, y, "black", 5 if x + y < 124 else 1)
    bevel(ic, 80, 82, 90, 90, "offwhite", 2)                 # breather filter
    bezel(ic, 26, 102, 99, h=6)
    ic.put(92, 101, "ledred", 3)
    ic.put(93, 101, "ledred", 4)
    return finish(ic, [], [(27, 21), (28, 21), (35, 30)], sheen_min=40)


def chip_bank(ic, n, w, h, m, legs, lid=None, cols=4, foam=None):
    """A bank of memory chips laid out in two rows, pressed into a pad of
    conductive foam (how loose chips were kept and shipped)."""
    rows = (n + cols - 1) // cols
    gx, gy = w + 8, h + 10
    x0 = 64 - (cols * gx - 8) // 2
    y0 = 64 - (rows * gy - 10) // 2
    if foam:
        fx0, fy0 = x0 - 8, y0 - 7
        fx1, fy1 = x0 + cols * gx - 3, y0 + rows * gy - 3
        cast(ic, fx0, fy0, fx1, fy1, "mask70", 0, 3)
        bevel(ic, fx0, fy0, fx1, fy1, foam, 2)
        for y in range(fy0 + 1, fy1 - 1):
            for x in range(fx0 + 1, fx1 - 1):
                if (x * 7 + y * 13) % 11 == 0:
                    ic.put(x, y, foam, 1)
                elif (x * 5 + y * 3) % 17 == 0:
                    ic.put(x, y, foam, 3)
    for i in range(n):
        x = x0 + (i % cols) * gx
        y = y0 + (i // cols) * gy
        cast(ic, x - 2, y, x + w + 2, y + h, "mask70", 0, 3)
        for k in range(y + 2, y + h - 1, 3):
            ic.put(x - 1, k, legs, 4)
            ic.put(x - 2, k, legs, 3)
            ic.put(x + w, k, legs, 3)
            ic.put(x + w + 1, k, legs, 2)
        bevel(ic, x, y, x + w, y + h, m, 3)
        for d in range(-1, 2):
            ic.put(x + w // 2 + d, y, "mask70", 0)           # pin-1 notch
        if lid:
            bevel(ic, x + 2, y + h // 3, x + w - 2, y + h - h // 3, lid, 3)


def m2102():
    """1 KB of 2102 chips (1972): eight 1 Kbit static RAMs, top-down.
    Sources: Intel 2102 photos (a 16-pin DIP; the Altair's first memory
    cards used them). Landmarks: eight short 16-pin chips in two rows of
    four, white ceramic with tinned legs, pressed into black conductive
    foam. FLAG: package (plastic also)."""
    ic = Icon()
    chip_bank(ic, 8, 12, 22, "offwhite", "tinned", foam="black")
    return finish(ic, [], [(30, 43), (31, 43)])


def m2107():
    """4 KB of 2107 chips (1972): eight 4 Kbit dynamic RAMs, top-down.
    Sources: Intel 2107 photos (a 22-pin ceramic DIP with a gold lid).
    Landmarks: eight longer 22-pin chips, purple-grey ceramic with gold
    lids and gold legs. FLAG: package tint."""
    ic = Icon()
    chip_bank(ic, 8, 12, 30, "cerpur", "gold", lid="gold")
    return finish(ic, [((20, 20, 108, 108), lambda p: p[0] > 150 and p[2] < 150, 1, 6)], [(30, 35), (31, 35)])


def mtms4030():
    """4 KB of TMS4030 chips (1973): eight 4 Kbit dynamic RAMs, top-down.
    Sources: TI TMS4030 photos (a 22-pin plastic DIP; the chip on the
    Altair 4K card). Landmarks: eight 22-pin black plastic chips with
    tinned legs, ejector-pin dimples, on a pink anti-static foam pad; black
    where the 2107s are ceramic. FLAG: foam colour."""
    ic = Icon()
    chip_bank(ic, 8, 12, 30, "chipb", "tinned", foam="magenta")
    for i in range(8):                                       # moulding dimples
        x = 64 - (4 * 20 - 8) // 2 + (i % 4) * 20 + 4
        y = 64 - (2 * 40 - 10) // 2 + (i // 4) * 40 + 20
        bevel(ic, x, y, x + 4, y + 4, "chipb", 1)
    return finish(ic, [], [(30, 35), (31, 35)], sheen_min=150)


def n80103a():
    """Hayseed 80-103A (1977), a 300 bit/s modem on an S-100 card, top-down.
    Sources: Hayes 80-103A photos (an S-100 card with the modem chips, the
    phone-line coupling transformer and relay, and the regulator heatsink).
    Landmarks: the S-100 card with its long finger row, the big yellow
    line transformer, the relay can, the regulator, the phone cable header.
    FLAG: board tint."""
    ic = Icon()
    card(ic, 19, 30, 105, 94)
    fingers(ic, 23, 101, 94, key=(58, 62))
    regulator(ic, 84, 32, big=True)
    cast(ic, 24, 36, 46, 56, "mask70", 0, 2)
    bevel(ic, 24, 36, 46, 56, "uvy", 3)                      # line transformer
    for y in range(39, 54, 3):
        ic.put(35, y, "uvy", 1)
    can(ic, 52, 38, 14, 12)                                  # relay
    for r in range(2):
        for i in range(7):
            chip(ic, 24 + i * 9, 62 + r * 14, 6, 10)
    bevel(ic, 88, 62, 100, 70, "panel", 3)                   # phone cable header
    for x in range(90, 99, 2):
        ic.put(x, 66, "gold", 3)
    return finish(ic, [], [(20, 31), (21, 31), (25, 37)], sheen_min=150)


def micromodem():
    """Hayseed Micromodem II (1979), the Apple II modem card with its line
    box, top-down. Sources: Hayes Micromodem II photos (a short Apple II card
    and a separate small Microcoupler box that plugged into the phone line,
    joined by a cable). Landmarks: the short card with its offset finger
    tab, the cable running off it, the small cream coupler box with its
    phone jack. FLAG: box colour."""
    ic = Icon()
    card(ic, 20, 40, 72, 86)
    bevel(ic, 34, 86, 66, 92, "mask70", 3)
    fingers(ic, 36, 64, 92)
    for i in range(4):
        chip(ic, 26 + i * 11, 48, 7, 12)
    chip(ic, 26, 68, 30, 8)
    can(ic, 60, 66, 8, 6)
    for x in range(72, 84):                                  # the cable
        ic.put(x, 60, "ribbon", 1)
        ic.put(x, 61, "ribbon", 3)
    drive_frame(ic, 84, 46, 105, 76, "ivory")                # the coupler box
    bevel(ic, 89, 66, 99, 73, "chipb", 3)                    # phone jack
    fill(ic, 92, 68, 96, 71, "gold", 2)
    return finish(ic, [], [(21, 41), (22, 41), (87, 47)], sheen_min=150)


def typetalk():
    """Vocalbox Type 'N Talk (1981), a speech box on the serial port,
    top-down. Sources: Votrax Type 'N Talk photos (a small desktop box with
    a speaker grille on top, volume and pitch knobs, a serial connector at
    the back). Landmarks: the dark box, its round speaker grille of holes,
    the two knobs, the DB-25 at the back edge. FLAG: case colour."""
    ic = Icon()
    drive_frame(ic, 22, 30, 106, 98, "panel")
    bevel(ic, 22, 30, 106, 36, "drvbeige", 3)                # beige top trim at the back
    bevel(ic, 54, 24, 74, 30, "steel", 3)                    # DB-25 at the back
    for y in range(44, 92):                                  # speaker grille
        for x in range(30, 78):
            d = ((x - 54) ** 2 + (y - 68) ** 2) ** 0.5
            if d < 22 and x % 3 == 0 and y % 3 == 0:
                ic.put(x, y, "panel", 0)
                ic.put(x + 1, y + 1, "panel", 4)
    for cy in (52, 76):                                      # volume and pitch knobs
        for y in range(cy - 6, cy + 7):
            for x in range(86, 99):
                d = ((x - 92) ** 2 + (y - cy) ** 2) ** 0.5
                if d < 6.2:
                    ic.put(x, y, "alu", 5 if d < 2 else 4 if x + y < 92 + cy else 2)
    ic.put(92, 88, "ledred", 3)                              # power lamp
    return finish(ic, [], [(23, 37), (24, 37), (88, 48)], sheen_min=150)

# ----------------------------------------------- mixed batch 2: cooling
def fins(ic, x0, y0, x1, y1, m="alu", step=3, vertical=True):
    """A block of heatsink fins seen from above: bright fin tops, dark gaps."""
    cast(ic, x0, y0, x1, y1, "mask70", 0, 3)
    bevel(ic, x0, y0, x1, y1, m, 3)
    if vertical:
        for x in range(x0 + 1, x1 - 1, step):
            for y in range(y0 + 1, y1 - 1):
                ic.put(x, y, m, 5 if y < y0 + 3 else 4)
                ic.put(x + 1, y, m, 0)
    else:
        for y in range(y0 + 1, y1 - 1, step):
            for x in range(x0 + 1, x1 - 1):
                ic.put(x, y, m, 5 if x < x0 + 3 else 4)
                ic.put(x, y + 1, m, 0)


def systemsaver():
    """Kenwick System Saver (1981), the fan that clipped onto the Apple II's
    side, top-down. Sources: Kensington System Saver photos (a beige plastic
    housing hooked over the Apple II case, a fan grille, a power switch and
    surge-protected outlets at the back). Landmarks: the long beige housing,
    its round fan grille, the rocker switch with its red lamp, the hook lip
    along the edge. FLAG: switch colour."""
    ic = Icon()
    cast(ic, 22, 34, 106, 94, "mask70", 0, 3)
    bevel(ic, 22, 34, 106, 94, "beige", 3)
    bevel(ic, 22, 34, 106, 40, "beige", 1)                     # the hook lip
    for y in range(44, 90):                                    # fan grille
        for x in range(30, 76):
            d = ((x - 52) ** 2 + (y - 67) ** 2) ** 0.5
            if d < 21:
                if int(d) % 4 == 0:
                    ic.put(x, y, "beige", 0)
                elif d < 6:
                    ic.put(x, y, "beige", 1)
    bevel(ic, 84, 50, 98, 66, "chipb", 3)                      # rocker switch
    fill(ic, 87, 53, 95, 58, "ledred", 2)
    fill(ic, 87, 59, 95, 60, "ledred", 4)
    for oy in (72, 82):                                        # outlets
        bevel(ic, 82, oy, 100, oy + 8, "drvbeige", 2)
        fill(ic, 86, oy + 3, 87, oy + 5, "chipb", 0)
        fill(ic, 95, oy + 3, 96, oy + 5, "chipb", 0)
    return finish(ic, [], [(23, 41), (24, 41), (85, 51), (31, 46)], sheen_min=150)


def clipsink():
    """Clip-on heatsink (1989), top-down. Sources: clip-on 386/486 heatsinks
    (a small square of aluminium fins held to the chip by a spring-wire
    clip). Landmarks: the small silver fin block, the steel wire clip over
    it, its two hooked ends."""
    ic = Icon()
    fins(ic, 38, 38, 90, 90, step=4)
    for x in range(32, 97):                                    # wire clip
        ic.put(x, 63, "steel", 5)
        ic.put(x, 64, "steel", 2)
    for y in range(56, 72):
        ic.put(32, y, "steel", 4)
        ic.put(96, y, "steel", 3)
    return finish(ic, [], [(39, 39), (40, 39), (33, 63)])


def fan586():
    """586 heatsink and fan (1993), top-down. Sources: Socket 4/5/7 coolers (a
    square aluminium sink with a small black fan screwed on top, its power
    lead). Landmarks: the silver fin rim, the black fan frame and its round
    fan, the four screws, the power lead."""
    ic = Icon()
    fins(ic, 30, 30, 98, 98, step=3)
    bevel(ic, 36, 36, 92, 92, "black", 2)                      # fan frame
    fan_round(ic, 64, 64, 24)
    for (cx, cy) in ((38, 38), (88, 38), (38, 88), (88, 88)):
        bevel(ic, cx, cy, cx + 3, cy + 3, "steel", 4)
    for x in range(98, 108):                                   # power lead
        ic.put(x, 50, "red", 2)
        ic.put(x, 52, "black", 2)
    return finish(ic, [], [(31, 31), (32, 31), (39, 39)], sheen_min=150)


def slotcooler():
    """Slot cartridge cooler (1997), top-down. Sources: Slot 1 and Slot A
    coolers (a long finned aluminium sink matching the cartridge, two small
    fans along it). Landmarks: the long silver fin block, two black fans
    side by side, the clip rails at each end."""
    ic = Icon()
    fins(ic, 20, 40, 104, 88, step=3)
    for cx in (43, 81):
        bevel(ic, cx - 17, 47, cx + 17, 81, "black", 2)
        fan_round(ic, cx, 64, 15)
    for x0 in (20, 99):                                        # clip rails
        bevel(ic, x0, 36, x0 + 5, 92, "panel", 3)
    return finish(ic, [], [(21, 41), (22, 41), (28, 48)], sheen_min=150)


def orb():
    """Thermalbake Golden Orb (1999), top-down. Sources: Thermaltake Golden
    Orb photos (a round gold-anodised cooler, radial fins round a central
    fan). Landmarks: the round gold disc of radial fins, the fan in its
    middle, the square base plate peeking out at the corners."""
    ic = Icon()
    import math
    cast(ic, 30, 30, 98, 98, "mask70", 0, 3)
    bevel(ic, 34, 34, 94, 94, "alu", 2)                        # base plate
    cx, cy, r = 64, 64, 38
    for y in range(cy - r - 2, cy + r + 3):
        for x in range(cx - r - 2, cx + r + 3):
            d = ((x - cx) ** 2 + (y - cy) ** 2) ** 0.5
            if d > r + 0.5:
                continue
            if d > r - 1:
                ic.put(x, y, "gold", 1)
                continue
            a = math.atan2(y - cy, x - cx)
            fin = int((a + math.pi) / (2 * math.pi) * 48) % 2
            lit = x + y < cx + cy
            ic.put(x, y, "gold", (4 if lit else 3) if fin else (1 if lit else 0))
    fan_round(ic, cx, cy, 16)
    return finish(ic, [((26, 26, 102, 102), lambda p: p[0] > 150 and p[2] < 150, 1, 9)], [(48, 34), (49, 34), (64, 50)], sheen_min=150)


def pal8045():
    """Beta Nova PAL8045 (2000), top-down. Sources: Alpha PAL8045 photos (a
    tall copper-based aluminium sink with cross-cut pin fins and an 80 mm
    fan on top). Landmarks: the big square 80 mm fan with its frame and four
    corner holes, the grid of pin fins round its edge, the copper base
    showing at the bottom. FLAG: fan colour."""
    ic = Icon()
    cast(ic, 22, 22, 106, 106, "mask70", 0, 3)
    bevel(ic, 22, 22, 106, 106, "cu", 2)                       # copper base
    bevel(ic, 25, 25, 103, 103, "alu", 3)                      # pin-fin block
    for y in range(26, 102, 3):
        for x in range(26, 102, 3):
            ic.put(x, y, "alu", 5)
            ic.put(x + 1, y + 1, "alu", 0)
    bevel(ic, 30, 30, 98, 98, "black", 2)                      # 80 mm fan frame
    for (cx, cy) in ((32, 32), (92, 32), (32, 92), (92, 92)):
        bevel(ic, cx, cy, cx + 4, cy + 4, "black", 0)
    fan_round(ic, 64, 64, 30)
    return finish(ic, [], [(23, 23), (24, 23), (26, 26)], sheen_min=150)

# ------------------------------------------ 5-category batch A (oldest)
def tape_window(ic, x0, y0, x1, y1):
    """A cassette seen through its door: the tape between two reels."""
    bevel(ic, x0, y0, x1, y1, "glassb", 1)
    for cx in (x0 + (x1 - x0) // 4, x1 - (x1 - x0) // 4):
        cy = (y0 + y1) // 2
        for y in range(cy - 7, cy + 8):
            for x in range(cx - 7, cx + 8):
                d = ((x - cx) ** 2 + (y - cy) ** 2) ** 0.5
                if d < 7:
                    ic.put(x, y, "brown", 1 if d > 5 else 2)
                if d < 3:
                    ic.put(x, y, "offwhite", 4 if d < 1.5 else 2)
    for x in range(x0 + 4, x1 - 4):
        ic.put(x, y1 - 3, "brown", 1)


def keys_row(ic, x0, y, n, w, m, lit=None):
    """A row of piano keys along an edge, seen from above."""
    for i in range(n):
        x = x0 + i * (w + 2)
        bevel(ic, x, y, x + w, y + 8, lit if (lit and i == 0) else m, 3)


def datasette():
    """Commodious Datasette (1977), top-down. Sources: Commodore C2N cassette
    unit photos (a beige-grey box, the cassette door with its window on top,
    six dark piano keys along the front, the cable from the back). Landmarks:
    the pale box, the cassette window with two reels, the row of six black
    keys, the cable. FLAG: case tint (first PET units were lighter)."""
    ic = Icon()
    drive_frame(ic, 24, 26, 104, 100, "drvbeige")
    bevel(ic, 28, 30, 100, 66, "drvbeige", 4)                  # cassette door
    tape_window(ic, 36, 36, 92, 60)
    keys_row(ic, 30, 78, 6, 9, "chipb")
    for y in range(18, 26):                                    # the cable
        ic.put(82, y, "chipb", 2)
        ic.put(83, y, "chipb", 0)
    return finish(ic, [], [(25, 27), (26, 27), (37, 37), (31, 79)], sheen_min=150)


def ctr41():
    """Radio Shed CTR-41 (1977), the Model I's cassette recorder, top-down.
    Sources: Realistic CTR-41 photos (a black portable recorder with a
    brushed-silver top plate, the cassette door, a round speaker grille,
    keys along the end and a carry handle). Landmarks: the black body, the
    silver top plate, the cassette window, the round speaker grille, the
    keys with one red (record), the handle strap. FLAG: key colours."""
    ic = Icon()
    drive_frame(ic, 22, 30, 106, 98, "panel")
    bevel(ic, 26, 34, 102, 94, "silver", 3)                    # top plate
    tape_window(ic, 30, 40, 72, 62)
    for y in range(68, 92):                                    # speaker grille
        for x in range(30, 72):
            d = ((x - 51) ** 2 + (y - 80) ** 2) ** 0.5
            if d < 11 and (x + y) % 2 == 0:
                ic.put(x, y, "panel", 0 if d < 10 else 1)
    for i in range(5):
        bevel(ic, 80, 40 + i * 10, 98, 47 + i * 10, "red" if i == 0 else "panel", 3)
    bevel(ic, 40, 22, 88, 26, "panel", 1)                      # handle
    return finish(ic, [((26, 34, 102, 94), lambda p: sum(p) > 380, 2, 12)], [(23, 31), (24, 31), (31, 41), (81, 41)], sheen_min=150)


def m4096():
    """4 KB of 4096 chips (1973), the Orchard II's 4 KB row, top-down.
    Sources: Mostek MK4096 and Apple II photos (16-pin chips; the Apple II's
    RAM was three rows of eight sockets, 4 KB to a row). Landmarks: a strip
    of green board with one long row of eight black 16-pin chips standing
    in tan sockets, the empty row of sockets above it. FLAG: packaging."""
    ic = Icon()
    cast(ic, 18, 34, 106, 94, "mask70", 0, 3)
    bevel(ic, 18, 34, 106, 92, "pcbg", 3)
    for i in range(8):
        x = 21 + i * 11
        bevel(ic, x, 40, x + 8, 58, "drvbeige", 2)             # empty socket
        for k in range(42, 57, 3):
            ic.put(x + 1, k, "gold", 2)
            ic.put(x + 6, k, "gold", 2)
        bevel(ic, x, 64, x + 8, 86, "drvbeige", 2)             # filled socket
        chip(ic, x + 1, 66, 6, 18)
    for x in range(21, 104, 4):
        ic.put(x, 61, "pcbg", 5)
    return finish(ic, [], [(19, 35), (20, 35), (23, 41)], sheen_min=150)


def m4mcd():
    """Mighty Systems 88-4MCD 4K board (1975), S-100, top-down. Sources:
    MITS 88-4MCD photos (an S-100 card with its RAM chips in a block and the
    refresh logic beside them, regulators along the top edge). Landmarks:
    the S-100 card with its long finger row, the block of eight purple-grey
    22-pin RAM chips, the smaller logic chips, two regulator heatsinks.
    FLAG: board tint."""
    ic = Icon()
    card(ic, 19, 30, 105, 94, "pcbg", 3)
    fingers(ic, 23, 101, 94, key=(58, 62))
    regulator(ic, 26, 32, big=True)
    regulator(ic, 84, 32, big=True)
    for r in range(2):
        for i in range(4):
            x, y = 24 + i * 12, 52 + r * 20
            cast(ic, x, y, x + 8, y + 16, "mask70", 0, 2)
            bevel(ic, x, y, x + 8, y + 16, "cerpur", 3)
            fill(ic, x + 2, y + 5, x + 6, y + 11, "gold", 3)
    for r in range(3):
        for i in range(3):
            chip(ic, 76 + i * 9, 52 + r * 13, 6, 9)
    return finish(ic, [], [(20, 31), (21, 31), (25, 53)], sheen_min=150)


def echo2():
    """Avenue Electronics Echo II (1982), Apple II speech card, top-down.
    Sources: Street Electronics Echo II photos (a short Apple II card with
    the big TMS5220 speech chip and a cable to a small external speaker).
    Landmarks: the short card with its offset finger tab, the big 28-pin
    speech chip, the volume pot, the cable to a round black speaker.
    FLAG: speaker shape."""
    ic = Icon()
    card(ic, 20, 34, 70, 84)
    bevel(ic, 30, 84, 62, 90, "mask70", 3)
    fingers(ic, 32, 60, 90)
    cast(ic, 26, 42, 40, 76, "mask70", 0, 2)
    bevel(ic, 26, 42, 40, 76, "chipb", 3)                      # TMS5220
    for k in range(44, 75, 3):
        ic.put(25, k, "tinned", 4)
        ic.put(40, k, "tinned", 3)
    for i in range(3):
        chip(ic, 46 + i * 7, 44, 5, 10)
    bevel(ic, 48, 64, 60, 76, "uvy", 3)                        # volume pot
    ic.put(54, 70, "alu", 5)
    for x in range(70, 84):                                    # cable
        ic.put(x, 50, "chipb", 2)
        ic.put(x, 51, "chipb", 0)
    cx, cy, r = 94, 56, 13
    for y in range(cy - r - 1, cy + r + 2):                    # round speaker
        for x in range(cx - r - 1, cx + r + 2):
            d = ((x - cx) ** 2 + (y - cy) ** 2) ** 0.5
            if d < r:
                v = 3 if x + y < cx + cy else 1
                ic.put(x, y, "panel", 0 if (d < r - 3 and (x + y) % 3 == 0) else v)
            elif d < r + 1:
                ic.put(x, y, "panel", 4 if x + y < cx + cy else 0)
    return finish(ic, [], [(21, 35), (22, 35), (27, 43), (87, 47)], sheen_min=150)


def mockingboard():
    """Sugar Micro Mockingboard (1983), Apple II sound card, top-down.
    Sources: Sweet Micro Systems Mockingboard photos (a full-length Apple II
    card with two AY-3-8910 sound chips and two 6522 interface chips, all
    40-pin, and the speaker header). Landmarks: four long 40-pin chips side
    by side, the offset finger tab, the speaker header at the back.
    FLAG: board tint."""
    ic = Icon()
    card(ic, 18, 30, 104, 88, "pcbg", 3)
    bevel(ic, 30, 88, 62, 94, "pcbg", 3)
    fingers(ic, 32, 60, 94)
    for i in range(4):
        x = 24 + i * 17
        cast(ic, x, 40, x + 11, 82, "mask70", 0, 2)
        bevel(ic, x, 40, x + 11, 82, "chipb", 4)
        fill(ic, x + 3, 56, x + 8, 66, "chipb", 2)
        for k in range(42, 81, 2):
            ic.put(x - 1, k, "tinned", 4)
            ic.put(x + 11, k, "tinned", 3)
        for d in range(-1, 2):
            ic.put(x + 5 + d, 40, "mask70", 0)
    for i in range(3):
        chip(ic, 94, 40 + i * 12, 6, 8)
    bevel(ic, 90, 76, 100, 81, "offwhite", 3)                  # speaker header
    for x in range(92, 99, 2):
        ic.put(x, 78, "gold", 4)
    for y in range(81, 98):                                    # speaker leads
        ic.put(93 + (y > 90), y, "red", 3)
        ic.put(96 + (y > 90), y, "chipb", 4)
    return finish(ic, [], [(19, 31), (20, 31), (25, 41)], sheen_min=150)


ICONS = {
    "bench/r-8inch": r8inch, "bench/r-sa400": sa400, "bench/d-st506": st506,
    "bench/m-2102": m2102, "bench/m-2107": m2107, "bench/m-tms4030": mtms4030,
    "bench/n-80103a": n80103a, "bench/n-micromodem": micromodem, "bench/s-typetalk": typetalk,
    # mixed batch 2: cooling, oldest first
    "bench/h-systemsaver": systemsaver, "bench/h-clip": clipsink, "bench/h-586fan": fan586,
    "bench/h-slot": slotcooler, "bench/h-orb": orb, "bench/h-pal8045": pal8045,
    # 5-category batch A: storage, memory and sound, oldest first
    "bench/r-datasette": datasette, "bench/r-ctr41": ctr41,
    "bench/m-4096": m4096, "bench/m-4mcd": m4mcd,
    "bench/s-echo2": echo2, "bench/s-mockingboard": mockingboard,
}


def main(root, only=None):
    for name, fn in ICONS.items():
        if only and name not in only:
            continue
        save_small(fn(), os.path.join(root, f"{name}.png"))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "public", "icons"))
