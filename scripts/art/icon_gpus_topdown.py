#!/usr/bin/env python3
"""Graphics card icons, flat face-on, starter pass (owner, Dec 9, 2026).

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


def card(ic, x0, y0, x1, y1, m="mask70"):
    """The card's board, lying flat."""
    cast(ic, x0, y0, x1, y1, "mask70", 0, 3)
    bevel(ic, x0, y0, x1, y1, m, 3)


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


def regulator(ic, x, y):
    """A TO-220 regulator on its finned heatsink (S-100 cards ran their own
    5 V regulators off the bus's unregulated 8 V)."""
    bevel(ic, x, y, x + 10, y + 8, "alu", 3)
    for xx in range(x + 1, x + 10, 2):
        ic.put(xx, y + 1, "alu", 5)
        ic.put(xx, y + 6, "alu", 1)
    bevel(ic, x + 3, y + 8, x + 7, y + 12, "chipb", 3)


def vdm1():
    """Processed Technology VDM-1 (1975), the S-100 video card. Sources: the
    S-100 card size (10 x 5.3 in) and its 100-pin edge connector, 50 fingers
    a side; Processor Technology VDM-1 photos (rows of TTL and the 1 KB of
    video RAM in 2102 chips, the character ROM, the regulator heatsink at
    the top edge). Landmarks: the wide S-100 card with its long finger row
    and key, the finned regulator at the top, the rows of DIPs.
    FLAG: chip count simplified."""
    ic = Icon()
    card(ic, 19, 28, 105, 96)
    fingers(ic, 23, 101, 96, key=(58, 62))
    regulator(ic, 88, 30)
    dip_row(ic, 23, 34, 9, 5, 10, 3)                          # 2102 video RAM
    dip_row(ic, 23, 52, 7, 5, 10, 3)                          # TTL
    dip_row(ic, 23, 70, 7, 5, 10, 3)
    chip(ic, 80, 50, 16, 18)                                  # character ROM
    crystal(ic, 86, 76)
    return finish(ic, [], [(20, 29), (21, 29)], sheen_min=150)


def dazzler():
    """Cromemco Dazzler (1976), colour graphics on two S-100 boards.
    Sources: Cromemco Dazzler photos (two boards joined by a ribbon cable;
    the first colour graphics for the Altair class). Landmarks: two
    S-100 cards, the back one offset and dimmer, the ribbon cable between
    them, the finger rows, the regulators. FLAG: board colour; chip layout."""
    ic = Icon()
    card(ic, 30, 20, 106, 64)                                  # back board
    fingers(ic, 34, 102, 64, key=(64, 68))
    dip_row(ic, 34, 28, 8)
    regulator(ic, 90, 22)
    card(ic, 19, 50, 95, 100)                                  # front board
    fingers(ic, 23, 91, 100, key=(54, 58))
    dip_row(ic, 23, 58, 8, 5, 10, 3)
    dip_row(ic, 23, 76, 8, 5, 10, 3)
    regulator(ic, 80, 52)
    for x in range(66, 82):                                   # the ribbon
        ic.put(x, 50, "ribbon", 3 if x % 2 else 1)
        ic.put(x, 51, "ribbon", 2)
    bevel(ic, 64, 46, 84, 49, "chipb", 2)                      # its connector
    return finish(ic, [], [(31, 21), (20, 51), (21, 51)], sheen_min=150)


def videoterm():
    """Videx Videoterm (1980), the 80-column card for the Apple II.
    Sources: Videx Videoterm photos (a short Apple II peripheral card, the
    6845 CRT controller, 2 KB of display RAM, the character ROMs; the card
    edge offset to one side). Landmarks: the short card, its offset finger
    tab, the big 40-pin 6845, the RAM and ROM chips, the crystal.
    FLAG: board colour."""
    ic = Icon()
    card(ic, 26, 26, 102, 90)
    bevel(ic, 46, 90, 90, 96, "mask70", 3)                     # the finger tab
    fingers(ic, 48, 88, 96, pitch=2)
    chip(ic, 32, 34, 34, 10)                                   # 6845 CRTC (40-pin)
    dip_row(ic, 32, 54, 5, 5, 12, 3)                           # display RAM
    chip(ic, 72, 54, 22, 8)                                    # character ROMs
    chip(ic, 72, 68, 22, 8)
    crystal(ic, 78, 34)
    return finish(ic, [], [(27, 27), (28, 27)], sheen_min=150)


def mda():
    """Inland Monochrome Display Adapter (1981), full length, 8-bit ISA.
    Sources: IBM MDA photos (a full-length card; the 6845 CRT controller;
    4 KB of display RAM; the character ROM; a DE-9 video port and a DB-25
    printer port on its bracket). Landmarks: the long card, the bracket
    with its two connectors, the 8-bit ISA fingers and key, the 6845, the
    RAM row, the crystal."""
    ic = Icon()
    card(ic, 24, 30, 106, 92)
    bracket(ic, 20, 32, 92)
    bevel(ic, 24, 36, 30, 48, "steel", 2)                      # DE-9
    bevel(ic, 24, 56, 30, 84, "steel", 2)                      # DB-25 printer
    fingers(ic, 42, 102, 92, key=(70, 73))
    chip(ic, 36, 36, 30, 10)                                   # 6845
    dip_row(ic, 70, 36, 5, 5, 11, 2)                           # display RAM
    dip_row(ic, 36, 56, 9, 5, 10, 2)                           # TTL
    chip(ic, 36, 74, 20, 8)                                    # character ROM
    crystal(ic, 92, 74)
    return finish(ic, [], [(25, 31), (26, 31), (21, 27)], sheen_min=150)


def cga():
    """Inland CGA card (1981), full length, 8-bit ISA. Sources: IBM Color
    Graphics Adapter photos (full length; the 6845; 16 KB of display RAM; a
    DE-9 RGB port and an RCA composite jack on the bracket; the light pen
    header). Landmarks: the bracket with the DE-9 and the round yellow RCA
    jack, the 16 KB RAM block, the 6845, the fingers and key, the crystal."""
    ic = Icon()
    card(ic, 24, 30, 106, 92)
    bracket(ic, 20, 32, 92)
    bevel(ic, 24, 36, 30, 48, "steel", 2)                      # DE-9 RGB
    bevel(ic, 22, 64, 30, 72, "amber", 3)                      # RCA composite
    ic.put(26, 68, "panel", 0)
    fingers(ic, 42, 102, 92, key=(70, 73))
    chip(ic, 38, 36, 28, 10)                                   # 6845
    for r in range(2):                                         # 16 KB of RAM
        dip_row(ic, 70, 36 + r * 16, 5, 5, 12, 2)
    dip_row(ic, 38, 56, 5, 5, 10, 2)
    chip(ic, 38, 74, 20, 8)                                    # character ROM
    crystal(ic, 92, 78)
    bevel(ic, 64, 76, 76, 81, "panel", 2)                      # light pen header
    return finish(ic, [], [(25, 31), (26, 31), (21, 27)], sheen_min=150)


def hercules():
    """Herculean Graphics Card (1982), 8-bit ISA. Sources: Hercules Graphics
    Card photos (monochrome text plus 720 x 348 graphics; 64 KB of RAM; a
    DE-9 video port and a printer port on the bracket; a shorter card than
    IBM's MDA). Landmarks: the shorter card, the bracket with its DE-9 and
    DB-25, the 64 KB RAM block in two rows, the 6845, the fingers.
    FLAG: card length."""
    ic = Icon()
    card(ic, 24, 30, 92, 92)
    bracket(ic, 20, 32, 92)
    bevel(ic, 24, 36, 30, 48, "steel", 2)                      # DE-9
    bevel(ic, 24, 56, 30, 84, "steel", 2)                      # DB-25 printer
    fingers(ic, 40, 88, 92, key=(62, 65))
    chip(ic, 36, 36, 28, 10)                                   # 6845
    for r in range(2):                                         # 64 KB in 4164s
        dip_row(ic, 36, 54 + r * 16, 6, 5, 12, 2)
    crystal(ic, 74, 36)
    chip(ic, 78, 54, 8, 16)                                    # PAL
    return finish(ic, [], [(25, 31), (26, 31), (21, 27)], sheen_min=150)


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
