#!/usr/bin/env python3
"""Graphics card icons, flat face-on, starter pass (owner, Dec 9, 2026).

Starter pass v2 signed off as-is Dec 9. Batches 2 (1982-1990) and 3
(1992-1997) signed off Dec 9 (v-r4000 stays red; v-millennium tinted
toward Matrox blue-teal). Batch 4 (1998-1999) signed off as-is Dec 9.
From Dec 9 the rest go out in 5-category mixed batches, oldest first
(batch A: v-radeon, v-voodoo5; signed off as-is Dec 9). Batch B (9 a
kind): v-gf3 to v-5870 (2001-2009). Dec 9: every card redrawn to sleek
card proportions (see "sleek card proportions" below).

The Scale & Aspect Ratio and Gold Edge-Connector & Pin-Placement rules
(owner, Dec 9) are part of the Master Art Rulebook at the end of this
header.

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

--- Master Art Rulebook v1 (owner, Dec 9, 2026): docs/art-rulebook.md
Every part icon drawn for the bench (CPUs, cards, storage, memory, sound,
networking, cooling, power, cases, boards) follows these rules, whoever
draws it: Claude, Cursor, Grok or a person. `scripts/art/rulebook_check.py`
checks the measurable ones on every top-down icon and that each art
script's header carries this rulebook word for word.

## 1. Canvas, framing and palette
- 128x128 PNG at native size (`save_small`; `shrink_icons.py --check` reports would shrink 0).
- Ground: part icons are drawn on the game's dark ground #0D0E20, as every shipped bench icon is; room layers and sprites are transparent PNG. (Dec 9: the owner's rulebook asked for transparent part icons; held until the owner confirms, because all 238 drawn icons and the game's tiles use the dark ground.)
- Landmarks inside the 17-110 safe zone; only pins, tags, bracket tabs and shadows may bleed to 14-114.
- Planar 90-degree top-down projection; a straight front or rear elevation only for case and PSU front-face icons.
- 48-64 colours per icon, never under 48.
- Highlights #FDFBF7 at most; no pure #FFFFFF anywhere.
- No baked-in text, model numbers, logos or faux lettering: `icon_text_check.py` reports 0 block, 0 warn.
- Every part reads cleanly at 64 px and in the 1.4x bench crop.
- Light: warm key light from the top left, cool rim and bounce on the lower right (SotN style, `retro-pixel-sprites`).

## 2. Scale and aspect ratio
- Expansion cards (graphics, network, sound, capture): about 2.0-2.3 to 1. Full-length cards about 88-93 px wide at y 40-86 (about 46 px tall); two-slot coolers y 38-88 (about 50 px); short or half-length cards about 64-72 px wide by 40-44 px tall.
- Memory sticks (SIMMs and DIMMs): slim horizontal sticks, scaled consistently across generations.
- Storage: 8-inch > 5.25-inch > 3.5-inch > compact. A 3.5-inch drive (d-ro352) stands about 14 px shorter than the 5.25-inch drives (d-st412, d-st225).
- External dongles and adapters: drawn to fill the safe zone so they read at 64 px (n-localtalk at about 84x62 px; owner, Dec 9), never larger than a full-length card.
- Capacity tiers of one family: the short low-capacity board is visibly shorter (m-cpq1 and m-cpq2 about 66 px wide; m-cpq4 and m-cpq8 about 88 px).
- CPUs and sockets: sizes follow the real packages (c-i7920's LGA1366 at about 88x86 is larger than LGA775 and LGA1156); look-alike parts get distinct silhouettes or palettes (c-1800x apart from c-a64, c-3950x apart from c-1100t, c-k6 apart from c-c6).

## 3. Gold edge connectors and pin placement
- Expansion cards: the steel rear I/O bracket on the left with the era's ports; gold bus fingers along the bottom edge laid out for the bus in benchParts.js: 8-bit ISA one coarse strip; 16-bit ISA two segments; VLB the 16-bit strip plus a fine extension; PCI set in from the bracket with its key near the back; AGP set further back with its key near the front; PCI Express x16 a short key tab and a long fine strip; PCI Express x1 the tab and a short strip. Auxiliary power plugs (white 4-pin, black 6- or 8-pin) on the top-right or end edge. S-100 and Apple II cards have no bracket and keep their own finger rows.
- Memory sticks: gold contacts along the bottom edge with the generation's keys: 30-pin SIMM no centre notch; 72-pin SIMM one off-centre notch; 168-pin SDRAM two notches; DDR, DDR2, DDR3 and DDR4 one notch each, placed per generation.
- CPUs: the gold pin-1 triangle in the top-left corner of every new lidded package (batch B on; the approved batch 1-5 and batch A CPUs stay as they are); legs even all round on DIP, PLCC and QFP; the true bare centre or capacitor island on packages shown pin or land side up.

## 4. Rollout and safeguards
- 5-category mixed batches, oldest release year first within each kind, nine of each kind, one 9-row proof sheet per kind, uploaded to Drive and sent for sign-off. Part C boards go in at their release years once CPUs and cards reach them.
- Approved icons are never changed without the owner's word. Re-running an art script must leave every approved icon byte-identical.
- Never re-run `icon_batch3b_cpus.py` over the top-down CPU icons.
- Art work never touches saves, save ids, save migrations, progression, economy, sell-back or offline math, or existing tests.
- No APK, AAB or release builds unless the owner asks.
- Phase 3 stays parked until the owner says "go ahead".

## 5. Reference verification (owner, Dec 9)
- Before drawing any new icon, check its real look against an actual hardware photo (TechPowerUp GPU Database, CPU-World, Wikimedia Commons, archival hardware photos): board and shroud colours, heatsink and spreader shape, bus connector keys and notches, power plug placement.
- Log the checked details (source and what it showed) in the icon's docstring and in the PR notes, and flag every part where retail variants differ or a layout choice had to be made.
- Icons stay pure pixel art drawn by hand in code: 48-64 colours, #FDFBF7 at most, no text, never traced from or downsampled from a photo.

## Known exceptions (approved before this rulebook)
- c-k5 (CPU batch 4, signed off Dec 9) has 44 colours. Left as approved; `rulebook_check.py` lists it.
--- end of rulebook
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from icon_batch0 import R, Icon  # noqa: E402
from icon_batch3b_boards import bevel, cast, chip, crystal, deep, fan_round, fill  # noqa: E402
from icon_cpus_topdown import finish, with_detail  # noqa: E402
from shrink_icons import save_small  # noqa: E402


R.update({
    # Matrox-style blue-teal board (owner, Dec 9)
    "mtxteal": [(4, 18, 24), (8, 34, 44), (14, 56, 68), (24, 82, 96), (44, 114, 126), (84, 152, 160), (140, 192, 192)],
})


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

# ------------------------------------------------- batch 2 (1982-1990)
def fingers16(ic, x0, x1, split, y):
    """16-bit ISA fingers: the 8-bit row, the gap, the extension row."""
    fingers(ic, x0, split, y)
    fingers(ic, split + 4, x1, y)


def big_qfp(ic, x0, y0, s, body="chipb"):
    """A large square chip in a quad flat pack (a gate array or graphics
    controller), with its fine tinned leads and pin-1 dot."""
    cast(ic, x0 - 2, y0 - 2, x0 + s + 2, y0 + s + 2, "mask70", 0, 2)
    for i in range(1, s, 2):
        for d in (1, 2):
            ic.put(x0 + i, y0 - d, "tinned", 4 - d)
            ic.put(x0 + i, y0 + s + d - 1, "tinned", 2)
            ic.put(x0 - d, y0 + i, "tinned", 4 - d)
            ic.put(x0 + s + d - 1, y0 + i, "tinned", 2)
    bevel(ic, x0, y0, x0 + s, y0 + s, body, 3)
    bevel(ic, x0 + 2, y0 + 2, x0 + 5, y0 + 5, body, 0)


def de15(ic, x, y0):
    """A DE-15 VGA port seen edge-on on the bracket: a taller shell with its
    blue insert."""
    bevel(ic, x, y0, x + 7, y0 + 14, "steel", 3)
    fill(ic, x + 2, y0 + 2, x + 5, y0 + 12, "pblue", 2)


def colorplus():
    """Planetronics ColorPlus (1982), full length, 8-bit ISA. Sources:
    Plantronics ColorPlus photos (a CGA-compatible card with double the
    display RAM for 16 colours at 320 x 200; DE-9 and an RCA jack on the
    bracket; a DIP switch block). Landmarks: the long bright-green card, two
    full rows of RAM (double the CGA's), the red DIP switch block, the RCA
    jack. FLAG: board tint."""
    ic = Icon()
    card(ic, 24, 32, 106, 92, "pcbg", 3)
    bracket(ic, 20, 34, 92)
    bevel(ic, 24, 38, 30, 50, "steel", 2)                      # DE-9
    bevel(ic, 23, 58, 32, 67, "steel", 4)                      # RCA
    ic.put(27, 62, "panel", 0)
    fingers(ic, 42, 102, 92, key=(70, 73))
    for r in range(2):                                         # 32 KB of RAM
        dip_row(ic, 36, 38 + r * 16, 10, 5, 12, 1)
    chip(ic, 36, 74, 26, 8, under="pcbg")                      # 6845
    bevel(ic, 70, 74, 92, 82, "pred", 3)                       # DIP switches
    for x in range(72, 91, 3):
        ic.put(x, 76, "offwhite", 3)
    return finish(ic, [], [(25, 33), (26, 33), (21, 29)], sheen_min=150)


def ega():
    """Inland EGA card (1984), full length, 8-bit ISA. Sources: IBM Enhanced
    Graphics Adapter photos (a full-length card; its extra video memory on
    a piggyback daughterboard on standoffs; the DIP switches and DE-9 on
    the bracket). Landmarks: the long card with the smaller memory board
    riding on top of it and its shadow, the switches on the bracket, the
    fingers. FLAG: daughterboard drawn fitted."""
    ic = Icon()
    card(ic, 24, 30, 106, 94)
    bracket(ic, 20, 32, 94)
    bevel(ic, 24, 36, 30, 48, "steel", 2)                      # DE-9
    bevel(ic, 24, 54, 30, 70, "pred", 3)                       # DIP switches
    for y in range(56, 69, 3):
        ic.put(27, y, "offwhite", 3)
    fingers(ic, 42, 102, 94, key=(70, 73))
    dip_row(ic, 36, 76, 10, 5, 10, 1)
    for r in range(2):                                         # chips under the piggyback
        dip_row(ic, 36, 38 + r * 16, 4, 5, 12, 2)
    for y in range(36, 70):                                    # daughterboard's shadow
        for d in range(1, 5):
            ic.put(104 + d - 4, y + d, "mask70", 0)
    card(ic, 66, 34, 104, 68, "mask70", 4)                     # the memory piggyback
    dip_row(ic, 70, 38, 5, 5, 11, 2)
    dip_row(ic, 70, 54, 5, 5, 11, 2)
    for (cx, cy) in ((67, 35), (101, 35), (67, 65), (101, 65)):
        bevel(ic, cx, cy, cx + 3, cy + 3, "gold", 3)           # standoffs
    return finish(ic, [], [(25, 31), (26, 31), (21, 27), (67, 35)], sheen_min=150)


def vga():
    """Inland VGA card (1987), 16-bit ISA. Sources: IBM VGA (256 colours at
    320 x 200; one custom gate array doing most of the work; the DE-15
    analogue port that replaced the digital DE-9). Landmarks: the blue
    card, the 16-bit two-part finger row, the big square gate array, the
    RAMDAC, the eight memory chips, the DE-15 on the bracket.
    FLAG: board tint; IBM's own VGA was on the PS/2 board."""
    ic = Icon()
    card(ic, 24, 32, 102, 92, "pcbb", 2)
    bracket(ic, 20, 34, 92)
    de15(ic, 23, 40)
    fingers16(ic, 40, 100, 72, 92)
    big_qfp(ic, 40, 40, 26, "chipb")                           # gate array
    big_qfp(ic, 76, 42, 12, "chipb")                           # RAMDAC
    for i in range(8):                                         # video memory
        chip(ic, 38 + i * 7, 74, 5, 11, under="pcbb")
    can(ic, 82, 62, 10, 6)
    return finish(ic, [], [(25, 33), (26, 33), (21, 29)], sheen_min=150)


def et4000():
    """Zeng Labs ET4000 (1989), 16-bit ISA. Sources: Tseng Labs ET4000 cards
    (one of the fastest ISA graphics chips; a large square ET4000 QFP, a
    separate RAMDAC, eight DRAM chips, a DE-15 port). Landmarks: the
    shorter black card, the big square ET4000, the RAMDAC, two rows of four
    RAM chips, the DE-15, the two-part fingers. FLAG: board tint."""
    ic = Icon()
    card(ic, 24, 34, 92, 92, "pcbblk", 3)
    bracket(ic, 20, 36, 92)
    de15(ic, 23, 42)
    fingers16(ic, 38, 90, 64, 92)
    big_qfp(ic, 38, 42, 28, "chipb")                           # ET4000
    bevel(ic, 72, 44, 86, 54, "chipb", 3)                      # RAMDAC
    for r in range(2):
        for i in range(2):
            chip(ic, 72 + i * 7, 58 + r * 14, 5, 10, under="pcbblk")
    for i in range(4):
        chip(ic, 38 + i * 7, 76, 5, 10, under="pcbblk")
    can(ic, 74, 82, 10, 5)
    return finish(ic, [], [(25, 35), (26, 35), (21, 31)], sheen_min=150)


def r4000():
    """Zeng Labs ET4000AX (1990), 16-bit ISA SVGA. Sources: ET4000AX cards
    (1024 x 768 SVGA; the AX chip with up to 1 MB of DRAM, often with empty
    sockets to add the second half). Landmarks: the dark red card, the big
    ET4000AX, the filled memory bank beside a row of empty DIP sockets
    waiting for an upgrade, the DE-15, the two-part fingers.
    FLAG: board tint; the empty sockets."""
    ic = Icon()
    card(ic, 24, 32, 100, 92, "pred", 2)
    bracket(ic, 20, 34, 92)
    de15(ic, 23, 40)
    fingers16(ic, 40, 98, 70, 92)
    big_qfp(ic, 38, 40, 26, "chipb")                           # ET4000AX
    bevel(ic, 70, 40, 84, 50, "chipb", 3)                      # RAMDAC
    for i in range(4):                                         # fitted memory
        chip(ic, 38 + i * 7, 74, 5, 12, under="pred")
    for i in range(4):                                         # empty sockets
        x = 68 + i * 7
        bevel(ic, x, 58, x + 5, 86, "panel", 3)
        fill(ic, x + 1, 60, x + 4, 84, "panel", 0)
        for y in range(60, 84, 3):
            ic.put(x + 1, y, "tinned", 3)
            ic.put(x + 3, y, "tinned", 3)
    return finish(ic, [], [(25, 33), (26, 33), (21, 29)], sheen_min=150)

# ------------------------------------------------- batch 3 (1992-1997)
def heatsink_small(ic, x0, y0, s, fan=False):
    """A small chip heatsink, with an optional little fan on top."""
    cast(ic, x0, y0, x0 + s, y0 + s, "mask70", 0, 2)
    bevel(ic, x0, y0, x0 + s, y0 + s, "alu", 3)
    for x in range(x0 + 1, x0 + s - 1, 2):
        for y in range(y0 + 1, y0 + s - 1):
            ic.put(x, y, "alu", 5 if y < y0 + 3 else 4)
            ic.put(x + 1, y, "alu", 1)
    if fan:
        fan_round(ic, x0 + s // 2, y0 + s // 2, s // 2 - 2, "black")


def s3_928():
    """S-Squared 928 (1992), a VL-Bus card. Sources: S3 86C928 VLB cards (a
    long card with the extra VESA Local Bus fingers behind the ISA ones;
    the 928 in a big QFP; VRAM chips; a DE-15). Landmarks: the longest
    card of the batch, its two finger rows (ISA plus the separate VLB
    extension), the big 928 chip, the VRAM rows. FLAG: board tint."""
    ic = Icon()
    card(ic, 24, 34, 106, 86, "mask70", 3)
    bracket(ic, 20, 36, 86)
    de15(ic, 23, 42)
    fingers16(ic, 36, 74, 60, 86)                              # ISA 16-bit
    fingers(ic, 80, 104, 86)                                   # VLB extension
    bevel(ic, 76, 86, 80, 90, "mask70", 1)                     # the gap
    big_qfp(ic, 36, 42, 24, "chipb")                           # 86C928
    for r in range(2):                                         # VRAM
        for i in range(4):
            chip(ic, 66 + i * 9, 42 + r * 16, 6, 12)
    can(ic, 38, 72, 12, 6)
    return finish(ic, [], [(25, 35), (26, 35), (21, 31)], sheen_min=150)


def virge():
    """S-Squared ViRGE (1995), a short PCI card. Sources: S3 ViRGE cards (the
    first mass-market 3D chip; a small PCI board; four EDO DRAM chips; the
    ViRGE in a square QFP). Landmarks: the small card, the PCI fingers with
    their key near the bracket end, one square chip and four RAM chips
    beside it, the DE-15."""
    ic = Icon()
    card(ic, 24, 40, 84, 90, "pcbg", 3)
    bracket(ic, 20, 42, 90)
    de15(ic, 23, 48)
    fingers(ic, 34, 80, 90, key=(40, 43))
    big_qfp(ic, 40, 50, 22, "chipb")                           # ViRGE
    for i in range(4):
        chip(ic, 68, 46 + i * 10, 12, 7, under="pcbg")         # EDO DRAM
    return finish(ic, [], [(25, 41), (26, 41), (21, 37)], sheen_min=150)


def millennium():
    """Matrocks Millennium (1995), PCI. Sources: Matrox Millennium photos
    (the MGA-2064W, WRAM chips, a memory upgrade connector for more WRAM,
    a big RAMDAC). Landmarks: the long dark-green card, the big MGA chip,
    the row of WRAM, the long upgrade connector waiting for a module, the
    RAMDAC, on a blue-teal board (owner, Dec 9: toward Matrox's colour).
    FLAG: exact tint."""
    ic = Icon()
    card(ic, 24, 34, 106, 92, "mtxteal", 2)
    bracket(ic, 20, 36, 92)
    de15(ic, 23, 42)
    fingers(ic, 40, 96, 92, key=(46, 49))
    big_qfp(ic, 38, 42, 26, "chipb")                           # MGA-2064W
    for i in range(4):                                         # WRAM
        chip(ic, 70 + i * 9, 42, 6, 14)
    bevel(ic, 68, 64, 104, 70, "panel", 3)                     # upgrade connector
    for x in range(70, 103, 2):
        ic.put(x, 67, "gold", 3)
    big_qfp(ic, 40, 74, 12, "chipb")                           # RAMDAC
    return finish(ic, [], [(25, 35), (26, 35), (21, 31)], sheen_min=150)


def verite():
    """Rendezvous V1000 (1996), PCI. Sources: Rendition Verite V1000 cards
    (a programmable 3D chip, often under a small heatsink; four memory
    chips). Landmarks: the purple-tinted card, the chip under its finned
    heatsink, the four RAM chips in a square, the PCI fingers.
    FLAG: board tint (chosen to tell it apart); heatsink."""
    ic = Icon()
    card(ic, 24, 38, 92, 90, "magenta", 0)
    bracket(ic, 20, 40, 90)
    de15(ic, 23, 46)
    fingers(ic, 36, 88, 90, key=(42, 45))
    heatsink_small(ic, 40, 46, 24)                             # V1000 under its sink
    for i in range(4):
        chip(ic, 70 + (i % 2) * 10, 46 + (i // 2) * 16, 7, 12)
    return finish(ic, [], [(25, 39), (26, 39), (21, 35)], sheen_min=150)


def riva128():
    """Raster 128 (1997), AGP. Sources: NVIDIA RIVA 128 cards (an AGP card,
    the RIVA chip under a heatsink with a small fan on many boards, SGRAM
    chips). Landmarks: the AGP fingers with their offset key, the fan-topped
    heatsink, the SGRAM in two pairs, the blue card. FLAG: board tint; the
    fan."""
    ic = Icon()
    card(ic, 24, 36, 96, 90, "pcbb", 2)
    bracket(ic, 20, 38, 90)
    de15(ic, 23, 44)
    fingers(ic, 44, 92, 90, key=(68, 71))
    heatsink_small(ic, 38, 44, 26, fan=True)                   # RIVA 128
    for i in range(4):
        chip(ic, 72 + (i % 2) * 10, 44 + (i // 2) * 18, 7, 14, under="pcbb")
    return finish(ic, [], [(25, 37), (26, 37), (21, 33)], sheen_min=150)


def ragepro():
    """Artix Rage Pro (1997), AGP. Sources: ATI Rage Pro cards (the Rage Pro
    chip bare, without a heatsink; SGRAM; many with a round S-video TV-out
    jack on the bracket). Landmarks: the bare square chip, the round black
    S-video jack under the DE-15, the SGRAM row, the AGP fingers, the red
    card. FLAG: board tint; TV-out."""
    ic = Icon()
    card(ic, 24, 36, 96, 90, "pred", 2)
    bracket(ic, 20, 38, 90)
    de15(ic, 23, 42)
    bevel(ic, 22, 62, 31, 71, "chipb", 3)                      # S-video jack
    ic.put(26, 66, "steel", 4)
    fingers(ic, 44, 92, 90, key=(68, 71))
    big_qfp(ic, 38, 44, 24, "chipb")                           # Rage Pro, bare
    for i in range(4):
        chip(ic, 68 + i * 7, 44, 5, 14, under="pred")
    can(ic, 70, 70, 12, 6)
    return finish(ic, [], [(25, 37), (26, 37), (21, 33)], sheen_min=150)

# ------------------------------------------------- batch 4 (1998-1999)
def tnt():
    """Raster TNT (1998), AGP. Sources: NVIDIA RIVA TNT cards (the TNT under a
    small heatsink with a fan, 16 MB of SDRAM in eight chips, AGP).
    Landmarks: the green card, the small fan-topped heatsink, eight memory
    chips in two rows of four, the AGP fingers, the DE-15. FLAG: board
    tint."""
    ic = Icon()
    card(ic, 24, 34, 100, 92, "mask70", 3)
    bracket(ic, 20, 36, 92)
    de15(ic, 23, 42)
    fingers(ic, 44, 96, 92, key=(68, 71))
    heatsink_small(ic, 36, 44, 24, fan=True)                   # TNT
    for r in range(2):
        for i in range(4):
            chip(ic, 66 + i * 8, 44 + r * 20, 6, 14)
    return finish(ic, [], [(25, 35), (26, 35), (21, 31)], sheen_min=150)


def voodoo3():
    """Threefold 3000 (1999), AGP. Sources: 3dfx Voodoo3 3000 cards (a big
    black finned heatsink spanning the chip, no fan; SDRAM round it; a TV-out
    jack on many). Landmarks: the wide black heatsink across the card, the
    memory chips below it, the AGP fingers, the round TV-out jack.
    FLAG: board tint; heatsink size."""
    ic = Icon()
    card(ic, 24, 32, 104, 92, "pcbb", 2)
    bracket(ic, 20, 34, 92)
    de15(ic, 23, 38)
    bevel(ic, 22, 60, 31, 69, "chipb", 3)                      # TV-out
    ic.put(26, 64, "steel", 4)
    fingers(ic, 44, 100, 92, key=(68, 71))
    cast(ic, 36, 38, 100, 66, "mask70", 0, 3)
    bevel(ic, 36, 38, 100, 66, "black", 3)                     # the big black heatsink
    for x in range(38, 99, 3):
        for y in range(39, 65):
            ic.put(x, y, "black", 5 if y < 42 else 4)
            ic.put(x + 1, y, "black", 0)
    for i in range(8):
        chip(ic, 38 + i * 8, 72, 6, 12, under="pcbb")
    return finish(ic, [], [(25, 33), (26, 33), (37, 39)], sheen_min=150)


def gf256():
    """Raster 256 (1999), AGP, the first chip sold as a GPU. Sources: NVIDIA
    GeForce 256 reference cards (a large silver heatsink with a fan; memory
    in an L round the chip). Landmarks: the big square silver fan heatsink,
    the memory chips in an L round it, the AGP fingers, the dark green card.
    FLAG: board tint."""
    ic = Icon()
    card(ic, 24, 32, 104, 92, "mask70", 2)
    bracket(ic, 20, 34, 92)
    de15(ic, 23, 40)
    fingers(ic, 44, 100, 92, key=(68, 71))
    heatsink_small(ic, 36, 38, 34, fan=True)                   # GeForce 256
    for i in range(4):                                         # memory, the L
        chip(ic, 76, 38 + i * 10, 12, 7)
    for i in range(4):
        chip(ic, 36 + i * 9, 78, 7, 10)
    return finish(ic, [], [(25, 33), (26, 33), (37, 39)], sheen_min=150)

# ------------------------------------------ 5-category batch A (2000 cards)
def radeon():
    """Artix Rayon DDR (2000), AGP. Sources: ATI Radeon 32/64 MB DDR photos
    (a small black fan heatsink on the chip, DDR chips in a row beside it,
    and on VIVO boards a video in/out breakout next to the VGA plug).
    Landmarks: the green card, the black heatsink with its round fan, the
    tall column of four DDR chips at the right, the two round video jacks
    on the bracket. FLAG: board tint; heatsink colour."""
    ic = Icon()
    card(ic, 24, 32, 104, 92, "pcbg", 2)
    bracket(ic, 20, 34, 92)
    de15(ic, 23, 38)
    for cy in (64, 76):                                        # video in/out
        bevel(ic, 22, cy - 4, 31, cy + 4, "chipb", 3)
        ic.put(26, cy, "gold", 4)
        ic.put(27, cy, "gold", 2)
    fingers(ic, 44, 100, 92, key=(68, 71))
    cast(ic, 38, 40, 72, 74, "mask70", 0, 3)
    bevel(ic, 38, 40, 72, 74, "black", 2)                      # black heatsink
    for x in range(39, 72, 3):
        ic.put(x, 41, "black", 5)
        ic.put(x, 73, "black", 4)
    fan_round(ic, 55, 57, 14)
    for i in range(4):                                         # DDR column
        chip(ic, 80, 38 + i * 12, 16, 8)
    for i in range(3):
        chip(ic, 40 + i * 9, 78, 6, 9)
    return finish(ic, [], [(25, 33), (26, 33), (39, 41)], sheen_min=150)


def voodoo5():
    """Threefold 5500 (2000), AGP, two chips and its own power plug.
    Sources: 3dfx Voodoo5 5500 photos (a long card with two VSA-100 chips
    side by side, each under its own fan heatsink, memory round both, and a
    drive power plug at the far end). Landmarks: the long card, the two fan
    heatsinks in a row, the white four-pin power plug at the end, the
    memory chips above and below. FLAG: board tint."""
    ic = Icon()
    card(ic, 24, 36, 106, 90, "pcbb", 2)
    bracket(ic, 20, 38, 90)
    de15(ic, 23, 42)
    fingers(ic, 36, 84, 90, key=(56, 59))
    for cx in (47, 78):
        cast(ic, cx - 13, 48, cx + 13, 74, "mask70", 0, 3)
        bevel(ic, cx - 13, 48, cx + 13, 74, "alu", 3)
        for x in range(cx - 12, cx + 12, 3):
            ic.put(x, 49, "alu", 5)
        fan_round(ic, cx, 61, 11)
        for i in range(2):
            chip(ic, cx - 12 + i * 14, 40, 10, 5, under="pcbb")
            chip(ic, cx - 12 + i * 14, 78, 10, 5, under="pcbb")
    bevel(ic, 96, 48, 104, 72, "offwhite", 3)                  # power plug
    for y in (52, 57, 62, 67):
        fill(ic, 99, y, 101, y + 2, "gold", 2)
    return finish(ic, [], [(25, 37), (26, 37), (35, 49)], sheen_min=150)

# ------------------------------------- 5-category batch B (2001-2009 cards)
def pcie_fingers(ic, x0, x1, y):
    """PCI Express x16 fingers: a short run, the key gap, the long run."""
    fingers(ic, x0, x1, y, key=(x0 + 10, x0 + 13))


def pwr_plug(ic, x, y, cols, rows=2, m="black"):
    """A PCI Express power socket on the card's back end, seen from above."""
    w, h = cols * 3 + 2, rows * 3 + 2
    bevel(ic, x, y, x + w, y + h, m, 3)
    for c in range(cols):
        for r in range(rows):
            ic.put(x + 2 + c * 3, y + 2 + r * 3, m, 0)


def molex(ic, x, y):
    """A white four-pin drive power plug on the card."""
    bevel(ic, x, y, x + 8, y + 20, "offwhite", 3)
    for k in range(4):
        fill(ic, x + 3, y + 3 + k * 4, x + 5, y + 5 + k * 4, "gold", 2)


def shroud(ic, x0, y0, x1, y1, m, base=2):
    """A cooler shroud over the card: its body, a lit top edge and the
    shadow it throws on the board."""
    cast(ic, x0, y0, x1, y1, "mask70", 0, 3)
    bevel(ic, x0, y0, x1, y1, m, base)


def gf3():
    """Raster 3 (2001), AGP. Sources: NVIDIA GeForce3 reference photos (a
    green card, a gold-anodised fan heatsink over the chip, BGA memory
    chips round it). Landmarks: the gold square fan heatsink in the middle,
    the small square BGA memory chips at its four sides, the AGP fingers.
    FLAG: heatsink colour varied by maker."""
    ic = Icon()
    card(ic, 24, 32, 104, 92, "mask70", 2)
    bracket(ic, 20, 34, 92)
    de15(ic, 23, 40)
    fingers(ic, 44, 100, 92, key=(68, 71))
    cast(ic, 44, 42, 76, 74, "mask70", 0, 3)
    bevel(ic, 44, 42, 76, 74, "gold", 2)
    for x in range(45, 76, 3):
        ic.put(x, 43, "gold", 4)
    fan_round(ic, 60, 58, 13)
    for (cx, cy) in ((84, 44), (84, 64), (34, 78), (52, 78), (70, 78), (88, 80)):
        bevel(ic, cx, cy, cx + 9, cy + 9, "chipb", 3)          # BGA memory
        ic.put(cx + 2, cy + 2, "chipb", 5)
    return finish(ic, [((44, 42, 76, 74), lambda p: p[0] > 150 and p[2] < 140, 1, 8)], [(25, 33), (26, 33), (45, 43)], sheen_min=150)


def r9700():
    """Artix 9700 Pro (2002), AGP. Sources: ATI Radeon 9700 Pro reference
    photos (a red board, a small round fan heatsink, memory round the chip,
    a four-pin drive power plug at the back). Landmarks: the red card, the
    small black fan heatsink, the memory chips round it, the white power
    plug at the far end."""
    ic = Icon()
    card(ic, 24, 32, 104, 92, "pred", 2)
    bracket(ic, 20, 34, 92)
    de15(ic, 23, 40)
    fingers(ic, 44, 96, 92, key=(68, 71))
    cast(ic, 44, 44, 70, 70, "mask70", 0, 3)
    bevel(ic, 44, 44, 70, 70, "black", 2)
    fan_round(ic, 57, 57, 11)
    for i in range(4):
        chip(ic, 42 + i * 8, 76, 6, 11, under="pred")
        chip(ic, 76, 40 + i * 8, 11, 6, under="pred")
    molex(ic, 93, 54)
    return finish(ic, [], [(25, 33), (26, 33), (45, 45)], sheen_min=150)


def ti4600():
    """Raster 4 Ti 4600 (2002), AGP. Sources: NVIDIA GeForce4 Ti 4600
    reference photos (a long green card, a wide aluminium heatsink with its
    fan over the chip and heat spreaders over the memory). Landmarks: the
    wide silver heatsink across most of the card with the fan at its left,
    the long finned memory spreader below it, the AGP fingers."""
    ic = Icon()
    card(ic, 24, 32, 106, 92, "mask70", 2)
    bracket(ic, 20, 34, 92)
    de15(ic, 23, 40)
    fingers(ic, 44, 100, 92, key=(68, 71))
    shroud(ic, 34, 38, 102, 66, "alu", 3)
    for x in range(56, 101, 3):
        for y in range(39, 65):
            ic.put(x, y, "alu", 4 if y < 42 else 3)
            ic.put(x + 1, y, "alu", 1)
    fan_round(ic, 46, 52, 11)
    shroud(ic, 34, 72, 102, 84, "alu", 3)                      # memory spreader
    for x in range(36, 101, 4):
        ic.put(x, 74, "alu", 5)
        ic.put(x, 82, "alu", 1)
    return finish(ic, [], [(25, 33), (26, 33), (35, 39)], sheen_min=150)


def gf6800():
    """Raster 6800 Ultra (2004), PCI Express. Sources: the reference sheet
    (a sweeping copper heat-pipe cooler, blower fan) and NVIDIA GeForce 6800
    Ultra reference photos (green board, a two-slot cooler: copper fin block
    under a silver cover with the fan set in its back half, a power plug at
    the end). Landmarks: the green board showing along the bottom, the
    silver cover over the top half only, the copper fins and two copper
    heat pipes sweeping across, the fan inside the cover's back half, the
    plug at the top-right. FLAG: the sheet lists AGP; the game's part is
    PCI Express."""
    ic = Icon()
    card(ic, 24, 36, 106, 88, "mask70", 3)
    bracket(ic, 20, 38, 88)
    de15(ic, 23, 42)
    pcie_fingers(ic, 32, 94, 88)
    for i in range(4):
        chip(ic, 36 + i * 12, 72, 8, 8)
    shroud(ic, 30, 38, 102, 68, "silver", 3)
    fill(ic, 34, 42, 66, 64, "cu", 1)
    for x in range(35, 66, 3):
        for y in range(43, 64):
            ic.put(x, y, "cu", 4 if y < 46 else 3)
    for y in (48, 58):                                         # sweeping pipes
        for x in range(34, 92):
            ic.put(x, y + (x - 34) // 12, "cu", 4)
    fan_round(ic, 84, 53, 12, "case_g")
    pwr_plug(ic, 96, 30, 3)
    return finish(ic, [((30, 38, 102, 68), lambda p: sum(p) > 400, 2, 10)], [(25, 37), (26, 37), (31, 39)], sheen_min=150)


def x1800():
    """Artix X1800 XT (2005), PCI Express. Sources: the reference sheet (a
    two-slot red card under a large clear red acrylic shroud over a copper
    fin block, 6-pin plug). Landmarks: the red board, the see-through red
    shroud with the copper fins showing through it, the fan in a round
    opening near the back end, the rounded back corner of the shroud, the
    6-pin at the end."""
    ic = Icon()
    card(ic, 24, 36, 106, 88, "pred", 2)
    bracket(ic, 20, 38, 88)
    de15(ic, 23, 42)
    pcie_fingers(ic, 32, 94, 88)
    shroud(ic, 30, 40, 100, 80, "red", 2)
    for x in range(34, 72, 3):                                 # copper fins through the acrylic
        for y in range(44, 76):
            ic.put(x, y, "cu", 3 if y < 47 else 2)
    for y in range(40, 52):                                    # rounded back corner
        for x in range(92, 100):
            if (x - 92) ** 2 + (y - 52) ** 2 > 64:
                ic.put(x, y, "pred", 2)
    fan_round(ic, 84, 62, 13, "case_g")
    pwr_plug(ic, 99, 50, 2, 3)
    return finish(ic, [], [(25, 37), (26, 37), (35, 45)], sheen_min=150)


def gf8800():
    """Raster 8800 GTX (2006), PCI Express. Sources: NVIDIA GeForce 8800 GTX
    reference photos (a long black board, a black shroud along it with a
    clear section over the aluminium fins and heat pipes, the blower at the
    back end, two 6-pin plugs on the top edge). Landmarks: the very long
    black card, the silver fins and copper heat pipes under the clear
    window, the blower, the two 6-pin plugs side by side."""
    ic = Icon()
    card(ic, 24, 38, 106, 84, "pcbblk", 2)
    bracket(ic, 20, 40, 84)
    pcie_fingers(ic, 30, 90, 84)
    shroud(ic, 28, 42, 104, 78, "black", 2)
    fill(ic, 32, 46, 74, 74, "alu", 1)                         # clear window
    for x in range(33, 74, 3):
        for y in range(47, 74):
            ic.put(x, y, "alu", 4 if y < 50 else 3)
    for y in (52, 66):                                         # heat pipes
        for x in range(32, 74):
            ic.put(x, y, "cu", 3)
            ic.put(x, y + 1, "cu", 1)
    fan_round(ic, 90, 60, 14)
    pwr_plug(ic, 76, 32, 3)
    pwr_plug(ic, 90, 32, 3)
    return finish(ic, [], [(25, 39), (26, 39), (33, 47)], sheen_min=150)


def gtx280():
    """Raster GTX 280 (2008), PCI Express. Sources: NVIDIA GeForce GTX 280
    reference photos (a fully enclosed glossy black box with a grey trim
    band, the board hidden, the round fan intake near the back end, an
    exhaust grille at the bracket end, a 6-pin and an 8-pin plug on the top
    edge). Landmarks: the closed black box, the grey trim, the slotted
    exhaust grille by the bracket, the fan, two plugs of different sizes."""
    ic = Icon()
    shroud(ic, 24, 40, 106, 84, "black", 3)
    bracket(ic, 20, 42, 86)
    pcie_fingers(ic, 32, 92, 84)
    bevel(ic, 24, 40, 106, 45, "steel", 3)                     # trim band
    for x in range(28, 46, 3):                                 # exhaust grille
        fill(ic, x, 50, x + 1, 78, "steel", 2)
    bevel(ic, 50, 52, 74, 78, "black", 4)
    fan_round(ic, 88, 63, 14, "case_g")
    pwr_plug(ic, 72, 33, 3)
    pwr_plug(ic, 86, 33, 4)
    return finish(ic, [], [(25, 41), (26, 41), (51, 53)], sheen_min=150)


def hd4870():
    """Artix HD 4870 (2008), PCI Express. Sources: ATI Radeon HD 4870
    reference photos (a red translucent two-slot shroud over the whole card,
    a black panel at the bracket end, the fan set high near the back, two
    6-pin plugs). Landmarks: the red shroud, the black panel with its vent
    slots, the fan high and to the right, two plugs."""
    ic = Icon()
    card(ic, 24, 36, 106, 88, "pred", 2)
    bracket(ic, 20, 38, 88)
    pcie_fingers(ic, 32, 94, 88)
    shroud(ic, 28, 40, 104, 82, "red", 3)
    bevel(ic, 30, 44, 62, 78, "black", 3)
    for y in range(48, 76, 4):                                 # vent slots
        fill(ic, 34, y, 58, y + 1, "black", 0)
    fan_round(ic, 84, 56, 14, "black")
    pwr_plug(ic, 74, 30, 3)
    pwr_plug(ic, 88, 30, 3)
    return finish(ic, [], [(25, 37), (26, 37), (31, 45)], sheen_min=150)


def hd5870():
    """Artix 5870 (2009), PCI Express. Sources: ATI Radeon HD 5870 reference
    photos (a long fully enclosed black shroud reaching past the board with
    red stripes along it and two red-rimmed vents at the far end, the fan
    nearer the middle, two 6-pin plugs at the end). Landmarks: the long
    black box, the red stripes, the two red-rimmed vents at the end, the
    fan near the middle."""
    ic = Icon()
    shroud(ic, 24, 40, 106, 84, "black", 3)
    bracket(ic, 20, 42, 84)
    pcie_fingers(ic, 32, 92, 84)
    for y in (44, 79):                                         # red stripes
        for x in range(26, 104):
            ic.put(x, y, "red", 3)
            ic.put(x, y + 1, "red", 1)
    fan_round(ic, 62, 62, 14, "case_g")
    for cy in (54, 70):                                        # the two vents
        bevel(ic, 88, cy - 5, 102, cy + 5, "red", 2)
        fill(ic, 90, cy - 3, 100, cy + 3, "black", 0)
    pwr_plug(ic, 104, 48, 1, 3)
    pwr_plug(ic, 104, 64, 1, 3)
    return finish(ic, [], [(25, 41), (26, 41), (89, 50)], sheen_min=150)


# ------------------------------------- 5-category batch C (2010-2019 cards)
def blower_end(ic, cx, cy, r):
    """A blower fan near the shroud's back end, with its intake ring."""
    fan_round(ic, cx, cy, r)


def gtx480():
    """Raster GTX 480 (2010), PCI Express. Sources: bit-tech, HotHardware
    and Tom's Hardware reviews of the reference card (a black shroud with a bare finned metal grille plate
    on top and four nickel heat pipes standing out of the top edge, a 6-pin
    and an 8-pin plug). Landmarks: the grey finned grille plate, the four
    heat pipes poking over the top edge, the blower at the back end, the two
    plugs."""
    ic = Icon()
    shroud(ic, 24, 40, 106, 86, "black", 2)
    bracket(ic, 20, 42, 86)
    pcie_fingers(ic, 32, 92, 86)
    bevel(ic, 30, 46, 76, 80, "steel", 2)                      # grille plate
    for x in range(32, 75, 3):
        for y in range(47, 79):
            ic.put(x, y, "steel", 4 if y < 50 else 3)
            ic.put(x + 1, y, "steel", 1)
    for x in (36, 44, 52, 60):                                 # heat pipes
        bevel(ic, x, 32, x + 4, 42, "silver", 4)
    blower_end(ic, 90, 63, 13)
    pwr_plug(ic, 72, 32, 3)
    pwr_plug(ic, 86, 32, 4)
    return finish(ic, [((30, 46, 76, 80), lambda p: sum(p) > 380, 2, 10)], [(25, 41), (26, 41), (37, 33)], sheen_min=150)


def hd7970():
    """Alder 7970 (2012), PCI Express. Sources: HotHardware, LanOC and
    TechPowerUp (a curved black blower shroud with red plastic accents along
    its contours and a tapered back end, a 6-pin and an 8-pin plug on the
    top at the far end). Landmarks: the black shroud with its tapered,
    cut-away back end, the red sweep, the fan set in the middle, the two
    plugs. FLAG: the red contour drawn as one sweep."""
    ic = Icon()
    shroud(ic, 24, 40, 106, 86, "black", 3)
    bracket(ic, 20, 42, 86)
    pcie_fingers(ic, 32, 92, 86)
    for y in range(40, 87):                                    # tapered back end
        for x in range(96, 107):
            if x - 96 > (y - 40) * 0.25:
                ic.put(x, y, "pcbblk", 2)
    for d in range(34):                                        # red sweep
        for w in range(3):
            ic.put(32 + d + w, 80 - d // 2, "red", 3 - w)
    fan_round(ic, 68, 60, 14, "case_g")
    pwr_plug(ic, 84, 32, 3)
    pwr_plug(ic, 96, 32, 4)
    return finish(ic, [], [(25, 41), (26, 41), (33, 79)], sheen_min=150)


def gtx680():
    """Raster GTX 680 (2012), PCI Express. Sources: bit-tech, Hexus and PC
    Perspective reviews of the reference card (a black plastic blower shroud
    with angled faces and green trim; the fan set well in from the end; two
    6-pin plugs stacked facing each other on the top edge). Landmarks: the
    angled facets meeting in a ridge, the green trim, the fan set inward,
    the stacked plugs. FLAG: the sheet calls it matte with foam inserts;
    reviews say glossy."""
    ic = Icon()
    shroud(ic, 24, 40, 106, 86, "black", 3)
    bracket(ic, 20, 42, 86)
    pcie_fingers(ic, 32, 92, 86)
    for x in range(26, 104):
        ic.put(x, 42, "lime", 2)
    for y in range(44, 84):                                    # the faceted ridge
        k = abs(y - 63)
        for x in range(28, 46 - k // 2):
            ic.put(x, y, "black", 5 if y < 63 else 1)
    fan_round(ic, 76, 63, 15, "case_g")
    pwr_plug(ic, 52, 31, 3)                                    # stacked plugs
    pwr_plug(ic, 56, 35, 3)
    return finish(ic, [], [(25, 41), (26, 41), (29, 45)], sheen_min=150)


def r290x():
    """Alder 290X (2013), PCI Express. Sources: KitGuru, bit-tech and
    TechPowerUp (a black plastic blower shroud with red indented accents and
    an angular outline, a black board, a 6-pin and an 8-pin plug; no
    CrossFire bridge fingers). Landmarks: the angular shroud with its
    chamfered corners, the dot field, the red indents in the chamfers, the
    small fan right at the back end."""
    ic = Icon()
    shroud(ic, 24, 40, 106, 86, "black", 3)
    bracket(ic, 20, 42, 86)
    pcie_fingers(ic, 32, 92, 86)
    for d in range(10):                                        # chamfers with red indents
        for k in range(10 - d):
            ic.put(24 + d + 0, 40 + k, "pcbblk", 1)
            ic.put(105 - d, 85 - k, "pcbblk", 1)
        ic.put(24 + d, 50 - d, "red", 3)
        ic.put(105 - d, 75 + d, "red", 3)
    for y in range(48, 80, 3):
        for x in range(34, 78, 3):
            ic.put(x, y, "black", 5)
            ic.put(x + 1, y + 1, "black", 0)
    fan_round(ic, 92, 58, 11, "case_g")
    pwr_plug(ic, 72, 32, 3)
    pwr_plug(ic, 86, 32, 4)
    return finish(ic, [], [(25, 51), (26, 51), (35, 49)], sheen_min=150)


def gtx980():
    """Raster GTX 980 (2014), PCI Express. Sources: NVIDIA GeForce GTX 980
    reference photos (a silver aluminium shroud with a clear window over the
    fin stack, the blower at the back end, two 6-pin plugs). Landmarks: the
    bright silver shroud, the dark window with fins under it, the blower."""
    ic = Icon()
    shroud(ic, 24, 40, 106, 86, "silver", 3)
    bracket(ic, 20, 42, 86)
    pcie_fingers(ic, 32, 92, 86)
    bevel(ic, 30, 48, 70, 78, "glassb", 1)                     # window
    for x in range(32, 69, 3):
        for y in range(50, 77):
            ic.put(x, y, "alu", 3 if y < 53 else 2)
    fan_round(ic, 88, 63, 14)
    pwr_plug(ic, 74, 32, 3)
    pwr_plug(ic, 88, 32, 3)
    return finish(ic, [((24, 40, 106, 86), lambda p: sum(p) > 400, 2, 12)], [(25, 41), (26, 41), (31, 49)], sheen_min=150)


def gtx1080():
    """Raster 1080 (2016), PCI Express. Sources: the reference sheet (a
    faceted silver and black die-cast shroud, radial blower, one 8-pin).
    Landmarks: the big triangular silver facets meeting at a point under
    the fan, the black between them, the fan set high, the single plug."""
    ic = Icon()
    shroud(ic, 24, 40, 106, 86, "black", 3)
    bracket(ic, 20, 42, 86)
    pcie_fingers(ic, 32, 92, 86)
    for y in range(41, 85):                                    # facets
        for x in range(25, 105):
            if x - 25 < (y - 41) * 0.9 or 104 - x < (84 - y) * 0.6:
                ic.put(x, y, "silver", 4 if x + y < 120 else 2)
    for d in range(20):
        ic.put(44 + d, 80 - d, "silver", 5)
    fan_round(ic, 82, 56, 13, "black")
    pwr_plug(ic, 90, 32, 4)
    return finish(ic, [], [(25, 41), (26, 41), (27, 43)], sheen_min=150)


def vega64():
    """Alder Vega 64 (2017), PCI Express. Sources: the reference sheet (the
    Limited Edition: a brushed silver anodised aluminium box, a red corner
    cube, one blower fan) and PCWorld/bit-tech (two 8-pin plugs). Landmarks:
    the boxy brushed-silver shroud with its fine horizontal grain, the red
    cube at the corner, the fan, two 8-pin plugs. FLAG: the Limited Edition
    finish, per the sheet; the basic card was black."""
    ic = Icon()
    shroud(ic, 24, 40, 106, 86, "silver", 3)
    bracket(ic, 20, 42, 86)
    pcie_fingers(ic, 32, 92, 86)
    for y in range(43, 84, 2):                                 # brushed grain
        for x in range(26, 104):
            if (x * 7 + y * 3) % 5 == 0:
                ic.put(x, y, "silver", 4 if y < 60 else 2)
    bevel(ic, 98, 44, 104, 50, "red", 3)                       # the cube
    fan_round(ic, 84, 66, 13, "black")
    pwr_plug(ic, 70, 32, 4)
    pwr_plug(ic, 86, 32, 4)
    return finish(ic, [((24, 40, 106, 86), lambda p: sum(p) > 420, 2, 12)], [(25, 41), (26, 41), (99, 45)], sheen_min=150)


def rtx2080():
    """Raster 2080 (2018), PCI Express. Sources: NVIDIA GeForce RTX 2080
    Founders Edition photos (a full silver aluminium frame round a black
    centre with two big axial fans, one 8-pin and one 6-pin plug).
    Landmarks: the silver frame, the two big fans side by side, the black
    centre between them."""
    ic = Icon()
    shroud(ic, 24, 40, 106, 86, "silver", 3)
    bracket(ic, 20, 42, 86)
    pcie_fingers(ic, 32, 92, 86)
    bevel(ic, 28, 44, 102, 82, "black", 2)
    fan_round(ic, 46, 63, 16)
    fan_round(ic, 84, 63, 16)
    pwr_plug(ic, 76, 32, 4)
    pwr_plug(ic, 90, 32, 3)
    return finish(ic, [((24, 40, 106, 86), lambda p: sum(p) > 400, 2, 12)], [(25, 41), (26, 41), (29, 45)], sheen_min=150)


def rx5700xt():
    """Alder 5700 XT (2019), PCI Express. Sources: KitGuru, bit-tech and
    LanOC (a dark grey aluminium blower shroud with grooves cut into it and
    the "contour" dent, red accent lines per the reference sheet, the fan at
    the back end, an 8-pin and a 6-pin plug). Landmarks: the grey shroud
    with its long grooves, the dent's lit and shaded faces, the red accent
    line, the fan."""
    ic = Icon()
    shroud(ic, 24, 40, 106, 86, "case_g", 3)
    bracket(ic, 20, 42, 86)
    pcie_fingers(ic, 32, 92, 86)
    for y in (46, 80):                                         # grooves
        fill(ic, 28, y, 70, y + 1, "case_g", 1)
    for d in range(36):                                        # the dent
        ic.put(30 + d, 52 + d // 2, "case_g", 6)
        ic.put(30 + d, 53 + d // 2, "case_g", 5)
        ic.put(30 + d, 55 + d // 2, "case_g", 0)
        ic.put(30 + d, 56 + d // 2, "case_g", 1)
    for x in range(26, 104):                                   # red accent line
        ic.put(x, 84, "red", 3)
    fan_round(ic, 88, 63, 13, "black")
    pwr_plug(ic, 72, 32, 4)
    pwr_plug(ic, 88, 32, 3)
    return finish(ic, [], [(25, 41), (26, 41), (31, 53)], sheen_min=150)


def fins(ic, x0, y0, x1, y1, m="black"):
    """An exposed fin stack seen from above: fine vertical blades."""
    bevel(ic, x0, y0, x1, y1, m, 0)
    for x in range(x0 + 1, x1 - 1, 2):
        for y in range(y0 + 1, y1 - 1):
            ic.put(x, y, m, 3 if y < (y0 + y1) // 2 else 2)


def rtx3080():
    """Raster 3080 (2020), PCI Express. Sources: NVIDIA GeForce RTX 3080
    Founders Edition photos (a dark gunmetal die-cast frame in an X, one
    axial fan at the bracket end on this side, the flow-through fin stack
    showing at the far end, the angled 12-pin plug in the middle of the top
    edge). Landmarks: the dark frame with its silver V bars, the single
    fan, the exposed fins at the far end, the small plug."""
    ic = Icon()
    shroud(ic, 24, 40, 106, 86, "case_g", 2)
    bracket(ic, 20, 42, 86)
    pcie_fingers(ic, 32, 92, 86)
    fins(ic, 74, 44, 102, 82)
    for d in range(22):                                        # the silver V bars
        ic.put(64 + d // 3, 42 + d, "silver", 4)
        ic.put(64 + d // 3, 84 - d, "silver", 3)
    fan_round(ic, 44, 63, 17)
    pwr_plug(ic, 60, 33, 3, 2)
    return finish(ic, [], [(25, 41), (26, 41), (64, 43)], sheen_min=150)


def rtx4090():
    """Raster 4090 (2022), PCI Express. Sources: NVIDIA GeForce RTX 4090
    Founders Edition photos (the same X frame family as the 3080 but
    lighter dark-silver, a bigger fan at the bracket end, the flow-through
    fins at the far end, the 16-pin plug). Landmarks: the silver frame
    round a black core, the bigger fan, the fins, a wider plug. Same
    family as v-3080; the lighter frame and bigger fan tell it apart."""
    ic = Icon()
    shroud(ic, 24, 40, 106, 86, "silver", 2)
    bracket(ic, 20, 42, 86)
    pcie_fingers(ic, 32, 92, 86)
    bevel(ic, 27, 43, 103, 83, "black", 2)
    fins(ic, 76, 45, 101, 81)
    for d in range(20):
        ic.put(66 + d // 3, 44 + d, "silver", 4)
        ic.put(66 + d // 3, 82 - d, "silver", 3)
    fan_round(ic, 46, 63, 19)
    pwr_plug(ic, 60, 33, 4, 2)
    return finish(ic, [((24, 40, 106, 86), lambda p: sum(p) > 420, 2, 12)], [(25, 41), (26, 41), (66, 45)], sheen_min=150)


def rx6800xt():
    """Alder 6800 XT (2020), PCI Express. Sources: AMD Radeon RX 6800 XT
    reference photos (three axial fans in a row on a dark grey shroud, a
    brushed silver plate between them, a thin red stripe along the top
    edge, two 8-pin plugs). Landmarks: the three fans, the silver plates
    between them, the red stripe."""
    ic = Icon()
    shroud(ic, 24, 40, 106, 86, "case_g", 3)
    bracket(ic, 20, 42, 86)
    pcie_fingers(ic, 32, 92, 86)
    bevel(ic, 26, 44, 104, 82, "silver", 3)
    for x in range(26, 104):
        ic.put(x, 41, "red", 3)
    for cx in (40, 65, 90):
        fan_round(ic, cx, 63, 12)
    pwr_plug(ic, 78, 32, 4)
    pwr_plug(ic, 92, 32, 4)
    return finish(ic, [((26, 44, 104, 82), lambda p: sum(p) > 420, 2, 12)], [(25, 41), (27, 45), (28, 45)], sheen_min=150)


def rx7900xtx():
    """Alder 7900 XTX (2022), PCI Express. Sources: AMD Radeon RX 7900 XTX
    reference photos (three fans on an angular black shroud, three short
    red stripes at the far end, two 8-pin plugs). Landmarks: the black
    shroud with its angled facets, the three fans, the three red bars at
    the far end. Kept apart from v-6800xt by the black body and the bars."""
    ic = Icon()
    shroud(ic, 24, 40, 106, 86, "black", 3)
    bracket(ic, 20, 42, 86)
    pcie_fingers(ic, 32, 92, 86)
    for d in range(10):                                        # angled facets
        fill(ic, 26 + d, 42 + d, 104 - d, 43 + d, "black", 4 if d < 3 else 3)
    for k in range(3):
        fill(ic, 98, 50 + k * 10, 104, 55 + k * 10, "red", 3)
    for cx in (38, 61, 84):
        fan_round(ic, cx, 64, 11, "case_g")
    pwr_plug(ic, 78, 32, 4)
    pwr_plug(ic, 92, 32, 4)
    return finish(ic, [], [(25, 41), (26, 41), (27, 43)], sheen_min=150)


def arc_a770():
    """Chipwright A770 (2022), PCI Express. Sources: Intel Arc A770 Limited
    Edition photos (a matte black shroud, two fans, a diffused light strip
    running diagonally between them, an 8-pin and a 6-pin plug).
    Landmarks: the matte black body, the two fans, the glowing diagonal
    strip between them."""
    ic = Icon()
    shroud(ic, 24, 40, 106, 86, "black", 2)
    bracket(ic, 20, 42, 86)
    pcie_fingers(ic, 32, 92, 86)
    for d in range(38):                                        # the light strip
        for w in range(3):
            ic.put(56 + d // 2 + w, 44 + d, "blueglow", 4 - w)
    fan_round(ic, 42, 63, 15, "case_g")
    fan_round(ic, 88, 63, 15, "case_g")
    pwr_plug(ic, 76, 32, 4)
    pwr_plug(ic, 90, 32, 3)
    return finish(ic, [], [(25, 41), (57, 45), (58, 45)], sheen_min=150)


def arc_b580():
    """Chipwright B580 (2024), PCI Express. Sources: Intel Arc B580 Limited
    Edition photos (a two-fan dark grey shroud with a flat centre plate, a
    pale edge strip along the top, one 8-pin plug). Landmarks: the two
    fans set far apart, the flat raised plate between them, the pale top
    strip. Same Arc family as v-a770; no diagonal light, a flat plate."""
    ic = Icon()
    shroud(ic, 24, 40, 106, 86, "case_g", 2)
    bracket(ic, 20, 42, 86)
    pcie_fingers(ic, 32, 92, 86)
    fill(ic, 26, 41, 104, 43, "offwhite", 3)
    bevel(ic, 54, 48, 76, 80, "case_g", 4)                     # centre plate
    fan_round(ic, 40, 64, 13, "black")
    fan_round(ic, 90, 64, 13, "black")
    pwr_plug(ic, 84, 32, 4)
    return finish(ic, [((54, 48, 76, 80), lambda p: sum(p) > 300, 2, 10)], [(27, 41), (28, 41), (55, 49)], sheen_min=150)


ICONS = {
    "bench/v-vdm1": vdm1, "bench/v-dazzler": dazzler, "bench/v-videoterm": videoterm,
    "bench/v-mda": mda, "bench/v-cga": cga, "bench/v-herc": hercules,
    # batch 2 (1982-1990), oldest first
    "bench/v-colorplus": colorplus, "bench/v-ega": ega, "bench/v-vga": vga,
    "bench/v-et4000": et4000, "bench/v-r4000": r4000,
    # batch 3 (1992-1997), oldest first
    "bench/v-928": s3_928, "bench/v-virge": virge, "bench/v-millennium": millennium,
    "bench/v-verite": verite, "bench/v-riva128": riva128, "bench/v-ragepro": ragepro,
    # batch 4 (1998-1999), oldest first
    "bench/v-tnt": tnt, "bench/v-voodoo3": voodoo3, "bench/v-gf256": gf256,
    # 5-category batch A (2000)
    "bench/v-radeon": radeon, "bench/v-voodoo5": voodoo5,
    # 5-category batch B (2001-2009)
    "bench/v-gf3": gf3, "bench/v-9700": r9700, "bench/v-ti4600": ti4600,
    "bench/v-6800": gf6800, "bench/v-x1800": x1800, "bench/v-8800": gf8800,
    "bench/v-gtx280": gtx280, "bench/v-4870": hd4870, "bench/v-5870": hd5870,
    # 5-category batch C (2010-2019)
    "bench/v-gtx480": gtx480, "bench/v-7970": hd7970, "bench/v-gtx680": gtx680,
    "bench/v-290x": r290x, "bench/v-gtx980": gtx980, "bench/v-1080": gtx1080,
    "bench/v-vega64": vega64, "bench/v-2080": rtx2080, "bench/v-5700xt": rx5700xt,
    # 5-category batch D (2020-2024, the last of the cards)
    "bench/v-3080": rtx3080, "bench/v-6800xt": rx6800xt, "bench/v-a770": arc_a770,
    "bench/v-4090": rtx4090, "bench/v-7900xtx": rx7900xtx, "bench/v-b580": arc_b580,
}
# ---------------------------------------- the edge-connector rule (Dec 9)
def contacts(ic, x0, x1, y, pitch, width=1):
    """A run of gold contacts from x0 to x1 along the bottom edge."""
    for x in range(x0, x1, pitch):
        for w in range(width):
            for d in range(4):
                ic.put(x + w, y + d, "gold", 4 if d == 0 else 3 - d // 2)


def bus_fingers(ic, bus, cx0, cx1, y):
    """The bus's own gold finger layout along a card's bottom edge. cx0 is
    the card's bracket end, cx1 its far end; y the finger row's top."""
    end = cx1 - 5
    if bus == "isa8":                                    # one coarse strip
        contacts(ic, cx0 + 12, min(end, cx0 + 66), y, 3, 2)
    elif bus in ("isa16", "vlb"):                        # 8-bit strip, gap, 16-bit segment
        contacts(ic, cx0 + 12, min(end, cx0 + 54), y, 3, 2)
        contacts(ic, cx0 + 58, min(end, cx0 + 76), y, 3, 2)
        if bus == "vlb":                                 # the fine VLB extension behind it
            contacts(ic, cx0 + 80, end, y, 2)
    elif bus == "pci":                                   # set in, fine, key near the back
        a, b = cx0 + 20, min(end, cx0 + 74)
        contacts(ic, a, b - 12, y, 2)
        contacts(ic, b - 9, b, y, 2)
    elif bus == "agp":                                   # set further back, key near the front
        a, b = cx0 + 28, min(end, cx0 + 84)
        contacts(ic, a, a + 8, y, 2)
        contacts(ic, a + 11, b, y, 2)
    elif bus in ("pcie", "pcie16"):                      # short key tab, long fine strip
        contacts(ic, cx0 + 10, cx0 + 18, y, 2)
        contacts(ic, cx0 + 21, min(end, cx0 + 80), y, 2)
    elif bus == "pcie1":
        contacts(ic, cx0 + 10, cx0 + 18, y, 2)
        contacts(ic, cx0 + 21, cx0 + 33, y, 2)


def bus_rule(fn, bus):
    """Draw a bracket card's fingers to its bus's real layout: the card's
    own finger calls are set aside and the bus layout is drawn in their
    place, on the same row, just before the card is finished."""
    g = fn.__globals__

    def draw():
        seen = {}
        names = ("fingers", "pcie_fingers", "pci_fingers", "bracket", "card", "shroud", "finish")
        saved = {k: g.get(k) for k in names}

        def rec_fingers(ic, x0, x1, y, *a, **k):
            seen.setdefault("y", y)

        def rec_bracket(ic, x, y0, y1):
            seen.setdefault("bx", x)
            return saved["bracket"](ic, x, y0, y1)

        def rec_box(name):
            def f(ic, x0, y0, x1, y1, *a, **k):
                seen.setdefault("x1", x1)
                return saved[name](ic, x0, y0, x1, y1, *a, **k)
            return f

        def rec_finish(ic, *a, **k):
            if "y" in seen and "bx" in seen:
                bus_fingers(ic, bus, seen["bx"] + 4, seen.get("x1", 106), seen["y"])
            return saved["finish"](ic, *a, **k)

        g["fingers"] = rec_fingers
        for k in ("pcie_fingers", "pci_fingers"):
            if saved[k]:
                g[k] = rec_fingers
        g["bracket"] = rec_bracket
        g["card"] = rec_box("card")
        if saved["shroud"]:
            g["shroud"] = rec_box("shroud")
        g["finish"] = rec_finish
        try:
            return fn()
        finally:
            for k, v in saved.items():
                if v is not None:
                    g[k] = v
    draw.__name__ = fn.__name__
    draw.draw_globals = g
    return draw


# ------------------------------------------------ sleek card proportions
# Owner, Dec 9: cards were drawn too tall for their length (about 1.2-1.4
# to 1). Each card is drawn as before, then mapped onto a band of real
# expansion-card proportions (about 2-2.3 to 1): full-length cards keep
# their length and go 40-86 (single slot) or 38-88 (two-slot coolers);
# half-length cards go about 64-74 wide by 42 tall. Fans and other round
# parts are redrawn round at the mapped size, not squashed.
BANDS = {"single": (40, 86), "dual": (38, 88), "short": (43, 85)}
SHORT_W = 72
_Base = Icon


class Sleek(_Base):
    """An icon that maps every drawn pixel from the drawing's own box onto
    the target box."""

    def __init__(self, src, dst):
        super().__init__()
        (self.sx0, self.sy0, self.sx1, self.sy1), (self.dx0, self.dy0, self.dx1, self.dy1) = src, dst

    def mx(self, x):
        return self.dx0 + (x - self.sx0) * (self.dx1 - self.dx0) / max(1, self.sx1 - self.sx0)

    def my(self, y):
        return self.dy0 + (y - self.sy0) * (self.dy1 - self.dy0) / max(1, self.sy1 - self.sy0)

    def map_pt(self, x, y):
        return int(self.mx(x) + 0.5), int(self.my(y) + 0.5)

    def put(self, x, y, m, s):
        _Base.put(self, *self.map_pt(x, y), m, s)



class _Direct:
    """Draws straight onto a Sleek icon's pixels, unmapped."""

    def __init__(self, ic):
        self.ic = ic

    def put(self, x, y, m, s):
        _Base.put(self.ic, x, y, m, s)


def sleek(fn, kind):
    def draw():
        g = getattr(fn, "draw_globals", fn.__globals__)
        saved = g["Icon"], g.get("fan_round")
        made = []

        class Probe(_Base):
            def __init__(self):
                super().__init__()
                made.append(self)

        g["Icon"] = Probe
        try:
            fn()
        finally:
            g["Icon"] = saved[0]
        xs = [p[0] for p in made[0].p]
        ys = [p[1] for p in made[0].p]
        src = (min(xs), min(ys), max(xs), max(ys))
        y0, y1 = BANDS[kind]
        x1 = src[2] if kind != "short" or src[2] - src[0] <= SHORT_W else src[0] + SHORT_W
        dst = (src[0], y0, x1, y1)

        def fan(ic, cx, cy, r, m="black"):
            if not isinstance(ic, Sleek):
                return saved[1](ic, cx, cy, r, m)
            k = min((ic.dy1 - ic.dy0) / max(1, ic.sy1 - ic.sy0), (ic.dx1 - ic.dx0) / max(1, ic.sx1 - ic.sx0))
            saved[1](_Direct(ic), *ic.map_pt(cx, cy), max(5, int(r * k + 0.5)), m)

        g["Icon"] = lambda: Sleek(src, dst)
        if saved[1]:
            g["fan_round"] = fan
        try:
            return fn()
        finally:
            g["Icon"] = saved[0]
            if saved[1]:
                g["fan_round"] = saved[1]
    draw.__name__ = fn.__name__
    return draw


CARD_KIND = {
    "dual": ["v-dazzler", "v-voodoo5", "v-6800", "v-x1800", "v-8800", "v-gtx280", "v-4870", "v-5870",
             "v-gtx480", "v-7970", "v-gtx680", "v-290x", "v-gtx980", "v-1080", "v-vega64", "v-2080",
             "v-5700xt", "v-3080", "v-6800xt", "v-a770", "v-4090", "v-7900xtx", "v-b580"],
    "short": ["v-herc", "v-virge"],
}
# each bracket card's bus (benchParts.js); S-100 and Apple II cards keep theirs
BUS = {
    "v-mda": "isa8", "v-cga": "isa8", "v-herc": "isa8", "v-colorplus": "isa8", "v-ega": "isa8",
    "v-vga": "isa16", "v-et4000": "isa16", "v-r4000": "isa16", "v-928": "vlb",
    "v-virge": "pci", "v-millennium": "pci", "v-verite": "pci",
    "v-riva128": "agp", "v-ragepro": "agp", "v-tnt": "agp", "v-voodoo3": "agp", "v-gf256": "agp",
    "v-radeon": "agp", "v-voodoo5": "agp", "v-gf3": "agp", "v-9700": "agp", "v-ti4600": "agp",
    "v-6800": "pcie", "v-x1800": "pcie", "v-8800": "pcie", "v-gtx280": "pcie", "v-4870": "pcie",
    "v-5870": "pcie",
    "v-gtx480": "pcie", "v-7970": "pcie", "v-gtx680": "pcie", "v-290x": "pcie", "v-gtx980": "pcie",
    "v-1080": "pcie", "v-vega64": "pcie", "v-2080": "pcie", "v-5700xt": "pcie",
    "v-3080": "pcie", "v-6800xt": "pcie", "v-a770": "pcie", "v-4090": "pcie", "v-7900xtx": "pcie",
    "v-b580": "pcie",
}
for _name in list(ICONS):
    _id = _name.split("/")[1]
    _kind = next((k for k, ids in CARD_KIND.items() if _id in ids), "single")
    _fn = bus_rule(ICONS[_name], BUS[_id]) if _id in BUS else ICONS[_name]
    ICONS[_name] = sleek(_fn, _kind)



# --------------------------- batch D craft layer (owner, Dec 9: Dark Hero depth)
def fan_groove(ic, cx, cy, r, m="black"):
    """The dark recess round a fan and a lit hub cap, matched to the round
    fan a sleek card draws (same centre and scaled radius)."""
    put = ic.put
    if isinstance(ic, Sleek):
        k = min((ic.dy1 - ic.dy0) / max(1, ic.sy1 - ic.sy0), (ic.dx1 - ic.dx0) / max(1, ic.sx1 - ic.sx0))
        cx, cy = ic.map_pt(cx, cy)
        r = max(5, int(r * k + 0.5))

        def put(x, y, mm, s):
            _Base.put(ic, x, y, mm, s)
    for y in range(cy - r - 3, cy + r + 4):
        for x in range(cx - r - 3, cx + r + 4):
            d = ((x - cx) ** 2 + (y - cy) ** 2) ** 0.5
            if r + 1.4 < d < r + 2.6:
                put(x, y, m, 0)
            elif d < 1.2:
                put(x, y, "silver", 5)


def shroud_edges(ic, x0, y0, x1, y1, m):
    """A crisp lit top edge and a dark lower lip on a cooler shroud, and
    four corner screws."""
    for x in range(x0 + 2, x1 - 1):
        ic.put(x, y0 + 1, m, 5 if len(R[m]) > 5 else 4)
        ic.put(x, y1 - 1, m, 0)
    for (sx, sy) in ((x0 + 2, y0 + 3), (x1 - 4, y0 + 3), (x0 + 2, y1 - 4), (x1 - 4, y1 - 4)):
        ic.put(sx, sy, "steel", 5)
        ic.put(sx + 1, sy + 1, "steel", 1)


def bracket_vents(ic):
    for y in range(46, 82, 4):
        ic.put(21, y, "steel", 0)
        ic.put(21, y + 1, "steel", 0)


def _card(m, fans):
    def detail(ic):
        shroud_edges(ic, 24, 40, 106, 86, m)
        bracket_vents(ic)
        for (cx, cy, r) in fans:
            fan_groove(ic, cx, cy, r)
    return detail


GPU_DETAIL = {
    "v-3080": _card("case_g", [(44, 63, 17)]),
    "v-4090": _card("silver", [(46, 63, 19)]),
    "v-6800xt": _card("case_g", [(40, 63, 12), (65, 63, 12), (90, 63, 12)]),
    "v-7900xtx": _card("black", [(38, 64, 11), (61, 64, 11), (84, 64, 11)]),
    "v-a770": _card("black", [(42, 63, 15), (88, 63, 15)]),
    "v-b580": _card("case_g", [(40, 64, 13), (90, 64, 13)]),
}
for _id, _fn in GPU_DETAIL.items():
    ICONS["bench/" + _id] = deep(with_detail(ICONS["bench/" + _id], _fn))


def main(root, only=None):
    for name, fn in ICONS.items():
        if only and name not in only:
            continue
        save_small(fn(), os.path.join(root, f"{name}.png"))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "public", "icons"))
