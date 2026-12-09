#!/usr/bin/env python3
"""Graphics card icons, flat face-on, starter pass (owner, Dec 9, 2026).

v2 (owner, Dec 9): each card made recognisable at 64 px without text:
VDM-1 on tan phenolic with a bright regulator, Dazzler's red-striped
ribbon in view, the Videoterm's ceramic 6845 and crystal can, and MDA,
CGA and Hercules told apart by length, board tint and landmark.

The first run of the boards' SotN pipeline on video cards, oldest first:
the six earliest cards in the game. A card is drawn lying flat with its
component side up, so the camera is the same straight-on view as the
boards (docs/game-rules.md, "Camera and framing", which also names GPUs a
front elevation: for a card the component face is both). The card sits
inside x/y 18-110 with its edge connector along the bottom; landmarks are
the edge fingers and key, the bracket and its connectors, the big chips,
the crystal, the memory and any regulators or heatsinks. 48-64 colours,
warm key light from the top left, cool rim and bounce on the lower right,
highlights at warm white #FDFBF7 at most, no text or logos.

Usage: python3 scripts/art/icon_gpus_topdown.py [public/icons root]
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from icon_batch0 import Icon  # noqa: E402
from icon_batch3b_boards import bevel, cast, chip, crystal  # noqa: E402
from icon_cpus_topdown import finish  # noqa: E402
from shrink_icons import save_small  # noqa: E402


def card(ic, x0, y0, x1, y1, m="mask70", base=3):
    """The card's board, lying flat."""
    cast(ic, x0, y0, x1, y1, "mask70", 0, 3)
    bevel(ic, x0, y0, x1, y1, m, base)


def can(ic, x0, y0, w, h):
    """A silver crystal or oscillator can: a rounded metal box with a lit
    top edge and a bright glint."""
    cast(ic, x0, y0, x0 + w, y0 + h, "mask70", 0, 2)
    bevel(ic, x0, y0, x0 + w, y0 + h, "alu", 4)
    for (cx, cy) in ((0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)):
        ic.put(x0 + cx, y0 + cy, "alu", 1)
    ic.put(x0 + 2, y0 + 1, "alu", 5)
    ic.put(x0 + 3, y0 + 1, "alu", 5)


def ceramic_chip(ic, x0, y0, w, h):
    """A white ceramic DIP with a gold lid, lying flat."""
    cast(ic, x0, y0, x0 + w, y0 + h, "mask70", 0, 2)
    for x in range(x0 + 1, x0 + w - 1, 2):
        ic.put(x, y0 - 1, "gold", 3)
        ic.put(x, y0 + h, "gold", 2)
    bevel(ic, x0, y0, x0 + w, y0 + h, "offwhite", 3)
    bevel(ic, x0 + w // 3, y0 + 2, x0 + w - w // 3, y0 + h - 2, "gold", 3)


def fingers(ic, x0, x1, y, key=None, pitch=2):
    """Gold edge fingers along the bottom edge, with an optional key gap."""
    for x in range(x0, x1, pitch):
        if key and key[0] <= x < key[1]:
            continue
        for d in range(4):
            ic.put(x, y + d, "gold", 4 if d == 0 else 3 - d // 2)


def bracket(ic, x, y0, y1):
    """The steel mounting bracket along the card's left end, seen from the
    component side: a narrow plated strip with its tab at the top."""
    bevel(ic, x, y0 - 4, x + 4, y1, "steel", 4)
    bevel(ic, x - 2, y0 - 6, x + 6, y0 - 3, "steel", 3)


def dip_row(ic, x0, y0, n, w=4, h=9, gap=2):
    for i in range(n):
        chip(ic, x0 + i * (w + gap), y0, w, h)


def regulator(ic, x, y, big=False):
    """A TO-220 regulator on its finned heatsink (S-100 cards ran their own
    5 V regulators off the bus's unregulated 8 V). big: the v2 size, with
    bright silver fins and dark gaps for contrast at 64 px."""
    w, h = (16, 12) if big else (10, 8)
    cast(ic, x, y, x + w, y + h, "mask70", 0, 2)
    bevel(ic, x, y, x + w, y + h, "alu", 4)
    for xx in range(x + 1, x + w, 2):
        for yy in range(y + 1, y + h - 1):
            ic.put(xx, yy, "alu", 5 if yy < y + 3 else 4)
            ic.put(xx + 1, yy, "alu", 0)
    bevel(ic, x + w // 2 - 2, y + h, x + w // 2 + 2, y + h + 4, "chipb", 3)


def vdm1():
    """Processed Technology VDM-1 (1975), the S-100 video card (v2). Sources:
    the S-100 card size (10 x 5.3 in) and its 100-pin edge connector, 50
    fingers a side; Processor Technology VDM-1 photos (rows of TTL and the
    2102 video RAM, the character ROM, the regulator heatsink at the top
    edge). Landmarks: the warm tan phenolic S-100 board, the long finger
    row and key, the big bright finned regulator at the top corner, the
    rows of DIPs. FLAG: board material (phenolic read as tan here)."""
    ic = Icon()
    card(ic, 19, 28, 105, 96, "phenolic", 4)
    fingers(ic, 23, 101, 96, key=(58, 62))
    regulator(ic, 82, 30, big=True)
    dip_row(ic, 23, 34, 9, 5, 10, 3)                          # 2102 video RAM
    dip_row(ic, 23, 52, 7, 5, 10, 3)                          # TTL
    dip_row(ic, 23, 70, 7, 5, 10, 3)
    chip(ic, 80, 52, 16, 18, under="phenolic")                # character ROM
    can(ic, 84, 76, 10, 6)
    return finish(ic, [], [(20, 29), (21, 29), (83, 31)], sheen_min=150)


def dazzler():
    """Cromemco Dazzler (1976), colour graphics on two S-100 boards (v2).
    Sources: Cromemco Dazzler photos (two boards joined by a ribbon cable;
    the first colour graphics for the Altair class). Landmarks: the two
    S-100 boards, offset, with the wide grey ribbon (red pin-1 stripe)
    running between them in clear view, the finger rows, the regulators.
    FLAG: board colour; chip layout."""
    ic = Icon()
    card(ic, 34, 18, 106, 52)                                  # back board
    fingers(ic, 38, 102, 52, key=(66, 70))
    dip_row(ic, 38, 24, 7, 5, 10, 3)
    regulator(ic, 90, 20)
    card(ic, 20, 70, 92, 104)                                  # front board
    fingers(ic, 24, 88, 104, key=(52, 56))
    dip_row(ic, 24, 80, 7, 5, 10, 3)
    regulator(ic, 76, 72)
    bevel(ic, 50, 46, 74, 51, "chipb", 2)                      # ribbon connectors
    bevel(ic, 40, 70, 64, 75, "chipb", 2)
    for y in range(52, 71):                                    # the ribbon, slanting
        off = (y - 52) * 10 // 18
        for x in range(51 - off, 73 - off):
            k = x - (51 - off)
            if k < 2:
                ic.put(x, y, "red", 2 if k == 0 else 3)        # red pin-1 stripe
            else:
                ic.put(x, y, "ribbon", 3 if k % 2 else 1)
    return finish(ic, [], [(35, 19), (21, 71), (22, 71)], sheen_min=150)


def videoterm():
    """Videx Videoterm (1980), the 80-column card for the Apple II (v2).
    Sources: Videx Videoterm photos (a short Apple II peripheral card, the
    6845 CRT controller, 2 KB of display RAM, the character ROMs, the
    crystal; the card edge offset to one side). Landmarks: the short card,
    its offset finger tab, the white ceramic 6845 with its gold lid, the
    silver crystal can, the RAM and ROMs. FLAG: the 6845 drawn in ceramic."""
    ic = Icon()
    card(ic, 26, 26, 102, 90)
    bevel(ic, 46, 90, 90, 96, "mask70", 3)                     # the finger tab
    fingers(ic, 48, 88, 96, pitch=2)
    ceramic_chip(ic, 32, 34, 36, 12)                           # 6845 CRTC, ceramic
    dip_row(ic, 32, 56, 5, 5, 12, 3)                           # display RAM
    chip(ic, 72, 56, 22, 8)                                    # character ROMs
    chip(ic, 72, 70, 22, 8)
    can(ic, 76, 32, 16, 10)                                    # the crystal
    return finish(ic, [], [(27, 27), (28, 27), (33, 35)], sheen_min=150)


def mda():
    """Inland Monochrome Display Adapter (1981), full length, 8-bit ISA (v2).
    Sources: IBM MDA photos (a full-length card; the 6845; 4 KB of display
    RAM; the character ROM; the 16.257 MHz oscillator; a DE-9 video port
    and a DB-25 printer port on its bracket). Landmarks: the longest card,
    darker green, two long rows of DIPs, the big silver oscillator can, the
    bracket with two connectors, the fingers and key."""
    ic = Icon()
    card(ic, 24, 32, 106, 92, "mask70", 2)
    bracket(ic, 20, 34, 92)
    bevel(ic, 24, 38, 30, 50, "steel", 2)                      # DE-9
    bevel(ic, 24, 58, 30, 86, "steel", 2)                      # DB-25 printer
    fingers(ic, 42, 104, 92, key=(70, 73))
    dip_row(ic, 36, 40, 11, 5, 11, 1)                          # two long rows
    dip_row(ic, 36, 58, 11, 5, 11, 1)
    chip(ic, 36, 76, 20, 8)                                    # character ROM
    can(ic, 84, 74, 18, 12)                                    # oscillator can
    return finish(ic, [], [(25, 33), (26, 33), (21, 29), (86, 75)], sheen_min=150)


def cga():
    """Inland CGA card (1981), 8-bit ISA (v2). Sources: IBM Color Graphics
    Adapter photos (the 6845; 16 KB of display RAM; a DE-9 RGB port and an
    RCA composite jack on the bracket; the light pen header). Landmarks: a
    medium-length card, the bright yellow RCA jack on the bracket, the
    light ceramic 6845, the 16 KB RAM block, the fingers. FLAG: the card is
    drawn shorter than the MDA to tell them apart (IBM's CGA was also full
    length)."""
    ic = Icon()
    card(ic, 24, 32, 96, 92)
    bracket(ic, 20, 34, 92)
    bevel(ic, 24, 38, 30, 50, "steel", 2)                      # DE-9 RGB
    cast(ic, 22, 58, 34, 70, "mask70", 0, 2)
    bevel(ic, 22, 58, 34, 70, "uvy", 3)                        # RCA composite, bright yellow
    bevel(ic, 26, 62, 30, 66, "steel", 4)
    ic.put(28, 64, "panel", 0)
    fingers(ic, 42, 92, 92, key=(64, 67))
    ceramic_chip(ic, 38, 38, 26, 10)                           # light 6845
    for r in range(2):                                         # 16 KB of RAM
        dip_row(ic, 68, 38 + r * 16, 4, 5, 12, 2)
    dip_row(ic, 38, 58, 4, 5, 10, 2)
    bevel(ic, 40, 78, 52, 83, "panel", 2)                      # light pen header
    return finish(ic, [], [(25, 33), (26, 33), (21, 29), (23, 59)], sheen_min=150)


def hercules():
    """Herculean Graphics Card (1982), 8-bit ISA (v2). Sources: Hercules
    Graphics Card photos (720 x 348 graphics; 64 KB of RAM in eight 4164
    chips; a DE-9 video port and a printer port on the bracket).
    Landmarks: the short card on a teal board, the tight 2 x 4 block of
    RAM chips, the 6845, the bracket with its DE-9 and DB-25. FLAG: card
    length and the teal tint (chosen to tell it from MDA and CGA)."""
    ic = Icon()
    card(ic, 24, 32, 76, 92, "teal", 2)
    bracket(ic, 20, 34, 92)
    bevel(ic, 24, 38, 30, 50, "steel", 2)                      # DE-9
    bevel(ic, 24, 58, 30, 86, "steel", 2)                      # DB-25 printer
    fingers(ic, 38, 72, 92, key=(54, 57))
    chip(ic, 36, 38, 30, 9, under="teal")                      # 6845
    for r in range(2):                                         # 2 x 4 RAM block
        for i in range(4):
            chip(ic, 36 + i * 8, 54 + r * 16, 6, 13, under="teal")
    can(ic, 68, 40, 6, 10)
    return finish(ic, [], [(25, 33), (26, 33), (21, 29)], sheen_min=150)


ICONS = {
    "bench/v-vdm1": vdm1, "bench/v-dazzler": dazzler, "bench/v-videoterm": videoterm,
    "bench/v-mda": mda, "bench/v-cga": cga, "bench/v-herc": hercules,
}


def main(root, only=None):
    for name, fn in ICONS.items():
        if only and name not in only:
            continue
        save_small(fn(), os.path.join(root, f"{name}.png"))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "public", "icons"))
