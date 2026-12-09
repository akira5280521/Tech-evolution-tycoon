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
(sound). Signed off as-is Dec 9.

The card, memory-stick and storage rules (owner, Dec 9) are part of the
Master Art Rulebook at the end of this header.

5-category batch B (owner, Dec 9: nine of each kind): r-disk2 to r-12mb
(storage, 1978-1984), m-4027 to m-cpq8 (memory, 1976-1986), n-3c501 to
n-wmp54g (networking, 1982-2003); with CPUs c-dual to c-1100t, cards
v-gf3 to v-5870 and the three 2009 Part C boards.

Usage: python3 scripts/art/icon_mixed_topdown.py [public/icons root]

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
from icon_batch3b_boards import bevel, cast, chip, deep, fan_round, fill  # noqa: E402
from icon_cpus_topdown import finish, with_detail  # noqa: E402
from icon_gpus_topdown import bracket, bus_rule, can, card, de15, fingers, regulator, sleek  # noqa: E402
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
    """Hayseed Micromodem II (1979), the Apple II modem card, top-down.
    Sources: Hayes Micromodem II photos (a short Apple II card with the
    modem chips, a crystal, the relay and the header for the line cable).
    Landmarks: the short card with its offset finger tab, the big modem
    chip, the relay can, the line header. The Microcoupler box is left out
    (owner, Dec 9: standalone pieces only)."""
    ic = Icon()
    card(ic, 26, 34, 100, 86, "mask70", 4)
    bevel(ic, 44, 86, 80, 92, "mask70", 4)
    fingers(ic, 46, 78, 92)
    bevel(ic, 32, 42, 46, 76, "chipb", 4)
    for k in range(44, 75, 3):
        ic.put(31, k, "tinned", 4)
        ic.put(46, k, "tinned", 3)
    for i in range(3):
        chip(ic, 52 + i * 10, 42, 6, 14)
    can(ic, 52, 64, 12, 10)                                    # relay
    can(ic, 70, 66, 8, 6)                                      # crystal
    bevel(ic, 84, 62, 96, 70, "offwhite", 3)                   # line header
    for x in range(86, 95, 2):
        ic.put(x, 66, "gold", 4)
    return finish(ic, [], [(27, 35), (28, 35), (33, 43)], sheen_min=150)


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
    the S-100 card, two big regulator heatsinks, eight purple-grey ceramic
    RAM chips with gold lids lying across the card in a block, two logic
    chips."""
    ic = Icon()
    card(ic, 19, 30, 105, 94, "pcbg", 4)
    fingers(ic, 23, 101, 94, key=(58, 62))
    regulator(ic, 26, 32, big=True)
    regulator(ic, 84, 32, big=True)
    for r in range(2):
        for i in range(4):
            x, y = 24 + i * 14, 52 + r * 20
            cast(ic, x, y, x + 10, y + 16, "mask70", 0, 2)
            bevel(ic, x, y, x + 10, y + 16, "cerpur", 4)
            fill(ic, x + 2, y + 5, x + 8, y + 11, "gold", 3)
    for i in range(2):
        chip(ic, 84 + i * 10, 56, 6, 22)
    return finish(ic, [], [(20, 31), (21, 31), (25, 53)], sheen_min=150)


def echo2():
    """Avenue Electronics Echo II (1982), Apple II speech card, top-down.
    Sources: Street Electronics Echo II photos (a short Apple II card with
    the big TMS5220 speech chip, a volume pot and the speaker header).
    Landmarks: the short bright green card with its offset finger tab, the
    big 28-pin speech chip, the yellow pot, the white speaker header. The
    speaker and its cable are left out (owner, Dec 9: standalone pieces)."""
    ic = Icon()
    card(ic, 26, 34, 100, 84, "pcbg", 4)
    bevel(ic, 46, 84, 80, 90, "pcbg", 4)
    fingers(ic, 48, 78, 90)
    cast(ic, 34, 42, 50, 78, "mask70", 0, 2)
    bevel(ic, 34, 42, 50, 78, "chipb", 4)                      # TMS5220
    for k in range(44, 77, 3):
        ic.put(33, k, "tinned", 5)
        ic.put(50, k, "tinned", 3)
    for i in range(3):
        chip(ic, 58 + i * 9, 42, 6, 12, under="pcbg")
    bevel(ic, 60, 62, 74, 76, "uvy", 4)                        # volume pot
    ic.put(67, 69, "alu", 5)
    bevel(ic, 82, 64, 94, 70, "offwhite", 4)                   # speaker header
    for x in range(84, 93, 2):
        ic.put(x, 67, "gold", 4)
    return finish(ic, [], [(27, 35), (28, 35), (35, 43), (61, 63)], sheen_min=150)


def mockingboard():
    """Sugar Micro Mockingboard (1983), Apple II sound card, top-down.
    Sources: Sweet Micro Systems Mockingboard photos (a full-length Apple II
    card with two AY-3-8910 sound chips and two 6522 interface chips, all
    40-pin, and the speaker header). Landmarks: four long 40-pin chips side
    by side on a bright green card, the offset finger tab, the white
    speaker header."""
    ic = Icon()
    card(ic, 18, 30, 104, 88, "pcbg", 4)
    bevel(ic, 30, 88, 62, 94, "pcbg", 4)
    fingers(ic, 32, 60, 94)
    for i in range(4):
        x = 24 + i * 17
        cast(ic, x, 40, x + 11, 82, "mask70", 0, 2)
        bevel(ic, x, 40, x + 11, 82, "chipb", 4)
        for y in range(42, 81, 2):
            ic.put(x - 1, y, "tinned", 5)
            ic.put(x + 11, y, "tinned", 3)
        fill(ic, x + 3, 56, x + 8, 66, "chipb", 2)
        for d in range(-1, 2):
            ic.put(x + 5 + d, 40, "mask70", 0)
    for i in range(3):
        chip(ic, 94, 40 + i * 12, 6, 8, under="pcbg")
    bevel(ic, 90, 76, 100, 81, "offwhite", 4)
    for x in range(92, 99, 2):
        ic.put(x, 78, "gold", 4)
    return finish(ic, [], [(19, 31), (20, 31), (25, 41)], sheen_min=150)


# ------------------------------------------- 5-category batch B: storage
R.update({
    # Atari's brown-black trim of the 400/800 years
    "atbrown": [(14, 8, 6), (34, 22, 16), (58, 40, 28), (86, 62, 44), (118, 90, 66), (156, 126, 96)],
})


def door_slot(ic, x0, x1, y, m="chipb"):
    """A floppy drive's front seen from above: the bezel strip with the
    dark disk slot and the lever."""
    bevel(ic, x0, y, x1, y + 8, m, 2)
    fill(ic, x0 + 6, y + 3, x1 - 18, y + 5, "mask70", 0)
    bevel(ic, x1 - 14, y + 1, x1 - 6, y + 7, "alu", 3)


def vents(ic, x0, y0, x1, y1, m, step=4):
    """A row of vent slots in a lid."""
    for y in range(y0, y1, step):
        for x in range(x0, x1):
            ic.put(x, y, m, 0)
            ic.put(x, y + 1, m, 4)


def led(ic, x, y, m="ledred"):
    fill(ic, x, y, x + 3, y + 2, m, 2)
    ic.put(x, y, m, 4)


def disk2():
    """Orchard Disk II (1978), top-down. Sources: Apple Disk II photos (a
    beige metal case with rounded sides, a plain lid, the black front with
    its slot and the door lever, the IN USE lamp). Landmarks: the beige box,
    its plain lid with the four lid screws, the black front strip with the
    slot, lever and red lamp. FLAG: lid tint."""
    ic = Icon()
    drive_frame(ic, 24, 22, 104, 100, "beige")
    bevel(ic, 28, 26, 100, 88, "beige", 4)
    for (cx, cy) in ((30, 28), (96, 28), (30, 84), (96, 84)):
        bevel(ic, cx, cy, cx + 3, cy + 3, "steel", 3)
    for y in range(40, 76, 6):                                 # lid ribs
        for x in range(36, 92):
            ic.put(x, y, "beige", 2)
            ic.put(x, y + 1, "beige", 5)
    door_slot(ic, 24, 104, 90)
    led(ic, 30, 93)
    for y in range(18, 22):                                    # ribbon to the controller
        for x in range(54, 74):
            ic.put(x, y, "ribbon", 3 if x % 2 else 1)
    return finish(ic, [], [(25, 23), (26, 23), (29, 27), (31, 29)], sheen_min=150)


def atari410():
    """Atomari 410 Program Recorder (1979), top-down. Sources: Atari 410
    photos (a cream recorder with a brown top deck, the cassette door with
    its window, the piano keys down the side, the SIO cable). Landmarks:
    the cream body, the brown deck, the cassette window, the column of
    brown keys at the right, the cable. FLAG: key arrangement."""
    ic = Icon()
    drive_frame(ic, 22, 26, 106, 98, "ivory")
    bevel(ic, 26, 30, 82, 94, "atbrown", 2)                    # top deck
    tape_window(ic, 30, 42, 78, 70)
    for i in range(5):
        bevel(ic, 86, 32 + i * 12, 102, 41 + i * 12, "atbrown", 3)
    vents(ic, 30, 78, 78, 92, "atbrown", 3)
    for y in range(18, 26):
        ic.put(40, y, "chipb", 2)
        ic.put(41, y, "chipb", 0)
    return finish(ic, [], [(23, 27), (24, 27), (31, 43), (87, 33)], sheen_min=150)


def atari810():
    """Atomari 810 (1979), top-down. Sources: Atari 810 photos (a big cream
    case with a brown-black front, the drive door with its pull handle, a
    vent grille in the lid, two SIO sockets at the back). Landmarks: the
    cream lid with its long vent grille, the dark brown front with the door
    handle, the two SIO sockets at the back."""
    ic = Icon()
    drive_frame(ic, 22, 24, 106, 102, "ivory")
    vents(ic, 30, 32, 98, 58, "ivory", 4)
    bevel(ic, 22, 84, 106, 102, "atbrown", 3)                  # front
    bevel(ic, 40, 89, 88, 97, "atbrown", 1)                    # door
    bevel(ic, 58, 91, 70, 95, "alu", 3)                        # handle
    led(ic, 96, 92)
    for x0 in (36, 74):
        bevel(ic, x0, 18, x0 + 16, 24, "chipb", 3)             # SIO sockets
        for x in range(x0 + 2, x0 + 15, 2):
            ic.put(x, 21, "gold", 3)
    return finish(ic, [], [(23, 25), (24, 25), (59, 92)], sheen_min=150)


def hda_cover(ic, x0, y0, x1, y1, m):
    """A hard disk's sealed head-disk cover with its screws."""
    cast(ic, x0, y0, x1, y1, "mask70", 0, 2)
    bevel(ic, x0, y0, x1, y1, m, 3)
    for (cx, cy) in ((x0 + 2, y0 + 2), (x1 - 5, y0 + 2), (x0 + 2, y1 - 5), (x1 - 5, y1 - 5)):
        bevel(ic, cx, cy, cx + 3, cy + 3, "steel", 4)


def st412():
    """Seabird ST-412 (1981), 10 MB full height, top-down. Sources: Seagate
    ST-412 photos (a cast frame, the silver sealed cover with a round
    platter bulge and a paper label, the black front bezel with its red
    lamp). Landmarks: the cast frame, the silver cover with its pale label
    and bulge, the black bezel. FLAG: label (left blank)."""
    ic = Icon()
    drive_frame(ic, 22, 20, 106, 100, "cast")
    hda_cover(ic, 26, 24, 102, 90, "alu")
    for y in range(30, 86):
        for x in range(32, 96):
            d = ((x - 64) ** 2 + (y - 56) ** 2) ** 0.5
            if 28 < d < 30:
                ic.put(x, y, "alu", 5 if x + y < 120 else 1)
    bevel(ic, 40, 46, 70, 62, "offwhite", 4)                   # label
    bezel(ic, 22, 106, 92, "chipb", 8)
    led(ic, 94, 95)
    return finish(ic, [((26, 24, 102, 90), lambda p: sum(p) > 380, 2, 12)], [(23, 21), (24, 21), (27, 25), (41, 47)], sheen_min=150)


def bare_floppy(ic, y0, y1, board):
    """A bare half-height floppy drive from above: steel frame, the logic
    board on top, the stepper and the front bezel."""
    drive_frame(ic, 22, y0, 106, y1, "steel")
    logic_board(ic, 28, y0 + 4, 100, y1 - 18, board)
    bevel(ic, 88, y0 + 6, 98, y0 + 16, "alu", 3)               # stepper


def f360k():
    """5.25-inch 360 KB drive (1982), half height, top-down. Sources: Tandon
    and TEAC half-height drive photos (a steel frame, a green logic board
    over it, the beige bezel with its twist lever). Landmarks: the steel
    frame, the green board with two rows of chips, the beige bezel with the
    slot and the turn lever, the green lamp. FLAG: maker."""
    ic = Icon()
    bare_floppy(ic, 26, 96, [(5, 5, 9), (5, 5, 9)])
    bevel(ic, 22, 88, 106, 96, "beige", 3)
    fill(ic, 28, 91, 84, 93, "mask70", 0)
    bevel(ic, 88, 89, 98, 95, "beige", 5)
    led(ic, 26, 91, "lime")
    return finish(ic, [], [(23, 27), (24, 27), (29, 31)], sheen_min=150)


def c1541():
    """Commodious 1541 (1982), top-down. Sources: Commodore 1541 photos (a
    cream case with a vent grille in the lid, the brown front with the slot,
    lever and two lamps, green and red). Landmarks: the cream box with the
    big vent block, the brown front, the lever, the green and red lamps.
    FLAG: case tint."""
    ic = Icon()
    drive_frame(ic, 22, 24, 106, 100, "drvbeige")
    bevel(ic, 26, 28, 102, 84, "drvbeige", 4)
    vents(ic, 60, 34, 98, 66, "drvbeige", 4)
    bevel(ic, 22, 84, 106, 100, "atbrown", 3)
    fill(ic, 30, 90, 74, 92, "mask70", 0)
    bevel(ic, 78, 87, 88, 97, "atbrown", 5)                    # lever
    led(ic, 92, 90, "lime")
    led(ic, 98, 90)
    return finish(ic, [], [(23, 25), (24, 25), (27, 29)], sheen_min=150)


def ro352():
    """Rodeo Drives RO352 (1983), the first 3.5-inch hard disk, top-down.
    Sources: the reference sheet (thick black shock-mounted side rails, a
    bare metal top plate, the stepper cam). Landmarks: the bright bare metal
    top with its platter bulge, the thick black rails down both sides, the
    stepper corner; 3.5-inch, clearly smaller than the 5.25-inch drives."""
    ic = Icon()
    drive_frame(ic, 36, 40, 92, 96, "black")
    bevel(ic, 36, 40, 42, 96, "black", 3)                      # side rails
    bevel(ic, 86, 40, 92, 96, "black", 3)
    hda_cover(ic, 43, 44, 85, 92, "alu")
    for y in range(48, 90):
        for x in range(46, 83):
            d = ((x - 64) ** 2 + (y - 69) ** 2) ** 0.5
            if 14 < d < 16:
                ic.put(x, y, "alu", 5 if x + y < 133 else 1)
    bevel(ic, 72, 46, 82, 54, "chipb", 3)                      # stepper cam
    return finish(ic, [((43, 44, 85, 92), lambda p: sum(p) > 420, 2, 10)], [(37, 41), (38, 41), (44, 45)], sheen_min=150)


def st225():
    """Seabird ST-225 (1984), 20 MB half height, top-down. Sources: the
    reference sheet (black front bezel, bare metal top case, amber lamp).
    Landmarks: the bare metal top with its pressed rim and a white label,
    the black bezel with its amber lamp; 5.25-inch size."""
    ic = Icon()
    drive_frame(ic, 22, 26, 106, 98, "cast")
    hda_cover(ic, 26, 30, 102, 86, "alu")
    bevel(ic, 30, 34, 98, 82, "alu", 5)
    bevel(ic, 34, 40, 74, 58, "offwhite", 4)
    bezel(ic, 22, 106, 88, "chipb", 8)
    led(ic, 94, 91, "amber")
    return finish(ic, [((30, 34, 98, 82), lambda p: sum(p) > 420, 2, 12)], [(23, 27), (24, 27), (35, 41)], sheen_min=150)


def f12mb():
    """Inland 1.2 MB drive (1984), half height, top-down. Sources: IBM PC/AT
    1.2 MB drive photos (a half-height drive with a silver-grey steel top
    cover rather than a bare board, a black bezel and lever). Landmarks: the
    silver top cover with its pressed ribs and screws, the stepper corner,
    the black bezel with its flip lever and red lamp. No disk (owner,
    Dec 9: standalone pieces)."""
    ic = Icon()
    drive_frame(ic, 22, 26, 106, 96, "steel")
    bevel(ic, 26, 30, 102, 84, "alu", 4)
    for y in range(38, 80, 8):
        fill(ic, 32, y, 96, y + 1, "alu", 2)
        fill(ic, 32, y + 1, 96, y + 2, "alu", 5)
    for (cx, cy) in ((28, 32), (97, 32), (28, 79), (97, 79)):
        bevel(ic, cx, cy, cx + 3, cy + 3, "steel", 2)
    door_slot(ic, 22, 106, 86)
    led(ic, 26, 89)
    return finish(ic, [((26, 30, 102, 84), lambda p: sum(p) > 420, 2, 12)], [(23, 27), (24, 27), (27, 31)], sheen_min=150)


# -------------------------------------------- 5-category batch B: memory
def loose(ic, x, y, w, h, m="chipb", lid=None, legs="tinned"):
    """A loose DIP lying on the ground: its body, both rows of legs, the
    pin-1 notch, an optional lid, its own shadow."""
    cast(ic, x - 2, y, x + w + 2, y + h, "mask70", 0, 3)
    for k in range(y + 2, y + h - 1, 3):
        ic.put(x - 1, k, legs, 4)
        ic.put(x - 2, k, legs, 3)
        ic.put(x + w, k, legs, 3)
        ic.put(x + w + 1, k, legs, 2)
    bevel(ic, x, y, x + w, y + h, m, 3)
    for d in range(-1, 2):
        ic.put(x + w // 2 + d, y, "mask70", 0)
    if w >= 6 and h >= 12:                                     # pin-1 dimple and a blank stamp
        ic.put(x + 2, y + 3, m, 1)
        ic.put(x + 2, y + 2, m, 5)
        fill(ic, x + 2, y + h // 2 - 2, x + w - 2, y + h // 2 + 2, m, 4)
        ic.put(x + 2, y + h // 2 - 2, m, 5)
    if lid:
        bevel(ic, x + 2, y + h // 3, x + w - 2, y + h - h // 3, lid, 3)


def m4027():
    """4 KB of 4027 chips (1976), top-down. Sources: Mostek MK4027 photos
    (16-pin DIPs, grey plastic or ceramic). Landmarks: eight grey 16-pin
    chips side by side in one long row, as a bank is laid out. Loose chips
    only (owner, Dec 9: no tubes, foam or packaging)."""
    ic = Icon()
    for i in range(8):
        loose(ic, 20 + i * 11, 44, 7, 34, "case_g" if i % 3 else "keycap")
    return finish(ic, [], [(23, 45), (24, 45)], sheen_min=150)


def m16mcs():
    """Mighty Systems 88-16MCS 16K board (1976), S-100, top-down. Sources:
    MITS 88-16MCS photos (an S-100 card filled edge to edge with small white
    static RAM chips, regulators along the top). Landmarks: the S-100 card
    with its three regulators in a row, the dense field of small white
    ceramic chips in five long rows (the 4K card has eight purple ones in a
    block). FLAG: chip count drawn (fewer than real)."""
    ic = Icon()
    card(ic, 19, 30, 105, 94, "mask70", 3)
    fingers(ic, 23, 101, 94, key=(58, 62))
    for x in (24, 56, 86):
        regulator(ic, x, 32)
    for r in range(5):
        for i in range(12):
            x, y = 23 + i * 7, 48 + r * 9
            bevel(ic, x, y, x + 5, y + 6, "offwhite", 4)
            ic.put(x + 2, y, "mask70", 0)
    return finish(ic, [], [(20, 31), (21, 31), (25, 33)], sheen_min=150)


def m4116():
    """16 KB of 4116 chips (1977), top-down. Sources: 4116 photos (black
    plastic 16-pin DIPs). Landmarks: eight black chips lying sideways in a
    block of two columns of four, legs up and down. Loose chips only."""
    ic = Icon()
    for c in range(2):
        for r in range(4):
            x, y = 30 + c * 38, 28 + r * 19
            cast(ic, x, y - 2, x + 30, y + 10, "mask70", 0, 3)
            for k in range(x + 2, x + 29, 3):
                ic.put(k, y - 1, "tinned", 4)
                ic.put(k, y + 10, "tinned", 2)
            m = "chipb" if (c + r) % 2 else "plastic"
            bevel(ic, x, y, x + 30, y + 10, m, 4)
            ic.put(x, y + 5, "mask70", 0)
            fill(ic, x + 8, y + 3, x + 24, y + 7, m, 3)       # blank stamp
            ic.put(x + 3, y + 3, m, 1)
            ic.put(x + 3, y + 2, m, 5)
    return finish(ic, [], [(31, 29), (32, 29)], sheen_min=150)


def m4164():
    """64 KB of 4164 chips (1980), top-down. Sources: 4164 photos (16-pin
    DIPs; a 64 KB bank on PC-class boards was eight chips plus a ninth for
    parity). Landmarks: nine chips in a three-by-three square, the parity
    chip tan in the middle. Loose chips only."""
    ic = Icon()
    for r in range(3):
        for i in range(3):
            m = "vlbrown" if (r, i) == (1, 1) else "chipb"
            loose(ic, 32 + i * 24, 28 + r * 26, 12, 20, m)
    return finish(ic, [], [(33, 29), (34, 29)], sheen_min=150)


def m41256():
    """256 KB of 41256 chips (1984), top-down. Sources: 41256 photos (16-pin
    DIPs, a 256 KB bank of nine with parity). Landmarks: nine black chips
    lying sideways in one tall column, the parity chip at the bottom set a
    little apart. Loose chips only."""
    ic = Icon()
    for i in range(9):
        x, y = 40, 20 + i * 9 + (4 if i == 8 else 0)
        cast(ic, x, y, x + 46, y + 6, "mask70", 0, 2)
        for k in range(x + 2, x + 45, 3):
            ic.put(k, y - 1, "tinned", 4)
            ic.put(k, y + 6, "tinned", 2)
        m = "vlbrown" if i == 8 else ("chipb" if i % 2 else "plastic")
        bevel(ic, x, y, x + 46, y + 6, m, 4)
        ic.put(x, y + 3, "mask70", 0)
        fill(ic, x + 12, y + 2, x + 34, y + 4, m, 2)           # blank stamp
        ic.put(x + 3, y + 2, m, 5)
    return finish(ic, [], [(41, 21), (42, 21)], sheen_min=150)


def cpq_board(ic, x0, x1, layout, stiffener):
    """A Compass 32-bit memory board: the card, its edge connector and the
    chips in the board's own layout; a steel stiffener on the expansion
    board."""
    card(ic, x0, 28, x1, 96, "pcbg", 3)
    fingers(ic, x0 + 6, x1 - 6, 96, key=((x0 + x1) // 2, (x0 + x1) // 2 + 3))
    if stiffener:
        bevel(ic, x0, 28, x1, 34, "steel", 4)
    layout(ic)


def cpq1():
    """Compass 1 MB 32-bit memory board (1986), top-down. Sources: Compaq
    Deskpro 386 photos (the short system memory board; 1 MB fills half).
    Landmarks: the short card, one row of nine large chips lying across its
    top half, two rows of empty sockets below, the buffer chips at the end."""
    ic = Icon()

    def lay(ic):
        for i in range(9):
            chip(ic, 30 + i * 7, 36, 5, 18, under="pcbg")
        for r in range(2):
            for i in range(9):
                x, y = 30 + i * 7, 62 + r * 14
                bevel(ic, x, y, x + 5, y + 10, "drvbeige", 2)
                ic.put(x + 2, y + 2, "mask70", 0)
        chip(ic, 94, 40, 6, 12, under="pcbg")
    cpq_board(ic, 26, 102, lay, False)
    return finish(ic, [], [(27, 29), (28, 29), (31, 37)], sheen_min=150)


def cpq2():
    """Compass 2 MB 32-bit memory board (1986), top-down. Sources: Compaq
    Deskpro 386 photos (the same short board, full). Landmarks: the short
    card packed with chips lying sideways in three columns, no empty
    sockets."""
    ic = Icon()

    def lay(ic):
        for c in range(3):
            for r in range(6):
                chip(ic, 30 + c * 22, 34 + r * 9, 18, 5, under="pcbg")
        chip(ic, 96, 40, 4, 40, under="pcbg")
    cpq_board(ic, 26, 102, lay, False)
    return finish(ic, [], [(27, 29), (28, 29), (31, 35)], sheen_min=150)


def cpq4():
    """Compass 4 MB 32-bit memory board (1986), top-down. Sources: Compaq
    Deskpro 386 photos (the long expansion board with its steel stiffener;
    4 MB fills half its banks). Landmarks: the long card, the stiffener, a
    block of chips at the left half and empty sockets at the right."""
    ic = Icon()

    def lay(ic):
        for r in range(4):
            for i in range(6):
                chip(ic, 24 + i * 7, 38 + r * 13, 5, 10, under="pcbg")
                x, y = 68 + i * 6, 38 + r * 13
                bevel(ic, x, y, x + 4, y + 10, "drvbeige", 2)
    cpq_board(ic, 18, 106, lay, True)
    return finish(ic, [], [(19, 29), (20, 29), (25, 39)], sheen_min=150)


def cpq8():
    """Compass 8 MB 32-bit memory board (1986), top-down. Sources: Compaq
    Deskpro 386 photos (the expansion board, full). Landmarks: the long card,
    the stiffener, chips in tall columns edge to edge with a row of buffer
    chips along the bottom."""
    ic = Icon()

    def lay(ic):
        for i in range(12):
            for r in range(2):
                chip(ic, 23 + i * 7, 38 + r * 20, 5, 17, under="pcbg")
        for i in range(5):
            chip(ic, 26 + i * 16, 80, 12, 6, under="pcbg")
    cpq_board(ic, 18, 106, lay, True)
    return finish(ic, [], [(19, 29), (20, 29), (24, 39)], sheen_min=150)


# ---------------------------------------- 5-category batch B: networking
def bnc(ic, x, y):
    """A round BNC jack on the bracket, seen from above."""
    for yy in range(y - 5, y + 6):
        for xx in range(x - 5, x + 6):
            d = ((xx - x) ** 2 + (yy - y) ** 2) ** 0.5
            if d < 5:
                ic.put(xx, yy, "alu", 5 if d < 1.5 else (4 if xx + yy < x + y else 2) if d > 3 else 1)


def rj45(ic, x, y):
    bevel(ic, x, y, x + 9, y + 10, "alu", 3)
    fill(ic, x + 2, y + 2, x + 7, y + 8, "mask70", 0)
    for k in range(x + 2, x + 7):
        ic.put(k, y + 2, "gold", 3)


def aui(ic, x, y):
    """A 15-pin AUI socket on the bracket."""
    bevel(ic, x, y, x + 8, y + 22, "steel", 3)
    fill(ic, x + 2, y + 3, x + 6, y + 19, "chipb", 1)
    for k in range(y + 4, y + 19, 2):
        ic.put(x + 4, k, "gold", 3)


def n3c501():
    """Tricycle Networks EtherLink (1982), 8-bit ISA, top-down. Sources:
    3Com 3C501 photos and the reference sheet (a full-length 8-bit card, a
    field of discrete TTL chips, a round silver BNC and a 15-pin AUI on the
    bracket). Landmarks: the long dark card, the TTL chips standing in
    columns, the ceramic controller, the BNC and AUI."""
    ic = Icon()
    card(ic, 24, 30, 106, 90, "subgrn", 3)
    bracket(ic, 20, 32, 90)
    bnc(ic, 26, 42)
    aui(ic, 21, 58)
    fingers(ic, 40, 86, 90)
    cast(ic, 36, 38, 52, 72, "mask70", 0, 2)
    bevel(ic, 36, 38, 52, 72, "cerpur", 4)
    fill(ic, 41, 50, 47, 60, "gold", 3)
    for c in range(6):
        for r in range(2):
            chip(ic, 58 + c * 8, 36 + r * 24, 5, 20, under="subgrn")
    can(ic, 38, 78, 10, 6)
    return finish(ic, [], [(25, 31), (26, 31), (37, 39)], sheen_min=150)


def tokenring():
    """Inland Token Ring card (1985), 8-bit ISA, top-down. Sources: IBM
    Token-Ring adapter photos (a short card, two big square protocol chips,
    the transformer block, a DB-9 on the bracket). Landmarks: the short card,
    the two square chips, the silver transformer block, the DB-9. The lobe
    cable and data connector are left out."""
    ic = Icon()
    card(ic, 24, 36, 92, 88, "mask70", 3)
    bracket(ic, 20, 38, 88)
    bevel(ic, 21, 50, 28, 66, "steel", 3)                      # DB-9
    fill(ic, 23, 53, 26, 63, "chipb", 1)
    fingers(ic, 36, 70, 88)
    for (cx, cy) in ((34, 44), (56, 44)):
        bevel(ic, cx, cy, cx + 16, cy + 16, "chipb", 4)
        for k in range(cx + 1, cx + 16, 2):
            ic.put(k, cy - 1, "tinned", 3)
            ic.put(k, cy + 16, "tinned", 2)
    bevel(ic, 76, 44, 88, 60, "steel", 4)                      # transformer block
    for i in range(5):
        chip(ic, 34 + i * 10, 68, 6, 10)
    return finish(ic, [], [(25, 37), (26, 37), (35, 45), (77, 45)], sheen_min=150)


def localtalk():
    """Orchard LocalTalk (1985), the connector box, top-down. Sources: Apple
    LocalTalk Connector photos (a small beige box with two round mini-DIN
    ports and its seam). Landmarks: the beige box, its two round ports with
    their pin rings, the corner screws, the seam. Drawn to fill the safe
    zone so it reads at 64 px (owner, Dec 9); its cable and plug are left
    out (standalone pieces)."""
    ic = Icon()
    drive_frame(ic, 22, 34, 106, 96, "beige")
    bevel(ic, 26, 38, 102, 92, "beige", 4)
    for (cx, cy) in ((28, 40), (97, 40), (28, 87), (97, 87)):
        bevel(ic, cx, cy, cx + 4, cy + 4, "steel", 4)
    fill(ic, 34, 84, 94, 86, "beige", 1)                       # seam
    fill(ic, 34, 42, 94, 43, "beige", 5)
    for cx in (46, 82):
        for y in range(48, 80):
            for x in range(cx - 15, cx + 16):
                d = ((x - cx) ** 2 + (y - 63) ** 2) ** 0.5
                if d < 13:
                    ic.put(x, y, "chipb", 1 if d > 10.5 else 0)
                    if 10.5 <= d < 11.5:
                        ic.put(x, y, "chipb", 3)
                    if d < 7 and (x + y) % 3 == 0:
                        ic.put(x, y, "gold", 4 if x + y < cx + 63 else 2)
                elif d < 14:
                    ic.put(x, y, "beige", 2)
    bevel(ic, 58, 88, 70, 92, "drvbeige", 3)                   # cable boot socket, empty
    return finish(ic, [], [(23, 35), (24, 35), (28, 40)], sheen_min=150)


def ne2000():
    """Novella NE2000 (1987), 16-bit ISA, top-down. Sources: Novell NE2000
    photos and the reference sheet (the DP8390 controller, 16 KB of buffer
    SRAM, BNC and AUI). Landmarks: the bright green card, the square
    controller in its socket at the centre, the two buffer SRAMs beside it,
    the PROM, a short row of support chips, the BNC and AUI."""
    ic = Icon()
    card(ic, 24, 32, 106, 90, "pcbg", 4)
    bracket(ic, 20, 34, 90)
    bnc(ic, 26, 44)
    aui(ic, 21, 60)
    fingers(ic, 36, 70, 90)
    bevel(ic, 46, 44, 70, 68, "drvbeige", 2)
    bevel(ic, 49, 47, 67, 65, "chipb", 4)                      # DP8390
    for x in (76, 88):
        chip(ic, x, 42, 8, 26, under="pcbg")                   # buffer SRAMs
    chip(ic, 34, 44, 6, 18, under="pcbg")
    for i in range(6):
        chip(ic, 36 + i * 11, 74, 8, 6, under="pcbg")
    return finish(ic, [], [(25, 33), (26, 33), (47, 45)], sheen_min=150)


def n3c509():
    """Tricycle Networks EtherLink III (1994), 16-bit ISA, top-down. Sources:
    3Com 3C509 photos (a short 16-bit card with one big controller chip, the
    boot ROM socket, and RJ-45, BNC and AUI on the bracket). Landmarks: the
    short card, the single big square chip, RJ-45 plus BNC plus AUI, the
    16-bit fingers running past the card's end."""
    ic = Icon()
    card(ic, 26, 36, 88, 86, "mask70", 3)
    bracket(ic, 22, 38, 86)
    rj45(ic, 23, 42)
    bnc(ic, 28, 60)
    aui(ic, 23, 66)
    fingers(ic, 38, 62, 86)
    fingers(ic, 66, 84, 86)
    qx, qy, s = 46, 44, 22
    cast(ic, qx, qy, qx + s, qy + s, "mask70", 0, 2)
    bevel(ic, qx, qy, qx + s, qy + s, "chipb", 3)
    for k in range(qx + 1, qx + s, 2):
        ic.put(k, qy - 1, "tinned", 3)
        ic.put(k, qy + s, "tinned", 2)
        ic.put(qx - 1, k - qx + qy, "tinned", 3)
        ic.put(qx + s, k - qx + qy, "tinned", 2)
    bevel(ic, 74, 44, 84, 62, "drvbeige", 2)                   # empty ROM socket
    can(ic, 74, 70, 8, 6)
    return finish(ic, [], [(27, 37), (28, 37), (47, 45)], sheen_min=150)


def pci_fingers(ic, x0, x1, y):
    fingers(ic, x0, x1, y, key=(x0 + 12, x0 + 15))


def n3c595():
    """Tricycle Networks Fast EtherLink (1995), PCI, top-down. Sources: 3Com
    3C595 photos (a short PCI card with one controller, a magnetics block,
    a single RJ-45 and link lamps on the bracket). Landmarks: the short PCI
    card, the big square controller, the magnetics block, the RJ-45 and its
    green and amber lamps."""
    ic = Icon()
    card(ic, 26, 38, 96, 86, "mask70", 3)
    bracket(ic, 22, 40, 86)
    rj45(ic, 23, 52)
    led(ic, 24, 66, "lime")
    led(ic, 24, 71, "amber")
    pci_fingers(ic, 44, 90, 86)
    bevel(ic, 50, 46, 74, 70, "chipb", 3)
    for k in range(51, 74, 2):
        ic.put(k, 45, "tinned", 3)
        ic.put(k, 70, "tinned", 2)
    bevel(ic, 34, 48, 44, 64, "chipb", 4)                      # magnetics
    chip(ic, 80, 48, 8, 14)
    return finish(ic, [], [(27, 39), (28, 39), (51, 47)], sheen_min=150)


def pro1000():
    """Chipwright PRO/1000 (1998), gigabit over fibre, PCI, top-down. Sources:
    Intel PRO/1000 F photos (a PCI card with the controller under a small
    heatsink, the blue-and-beige SC duplex fibre transceiver at the bracket,
    lamps). Landmarks: the transceiver block with its two square fibre
    ports at the bracket, the finned heatsink, the PCI fingers. FLAG:
    transceiver colours."""
    ic = Icon()
    card(ic, 26, 34, 104, 88, "mask70", 3)
    bracket(ic, 22, 36, 88)
    pci_fingers(ic, 44, 96, 88)
    cast(ic, 26, 44, 54, 76, "mask70", 0, 2)
    bevel(ic, 26, 44, 54, 76, "steel", 3)                      # transceiver
    for cy in (48, 62):
        bevel(ic, 22, cy, 34, cy + 10, "pblue", 3)             # SC ports
        fill(ic, 25, cy + 3, 31, cy + 7, "mask70", 0)
    bevel(ic, 36, 48, 52, 72, "offwhite", 3)
    cast(ic, 62, 46, 86, 70, "mask70", 0, 2)
    bevel(ic, 62, 46, 86, 70, "alu", 3)                        # heatsink
    for x in range(63, 86, 3):
        for y in range(47, 69):
            ic.put(x, y, "alu", 4 if y < 50 else 3)
            ic.put(x + 1, y, "alu", 1)
    led(ic, 92, 50, "lime")
    return finish(ic, [], [(27, 35), (28, 35), (37, 49)], sheen_min=150)


def orinoco():
    """Lucid Orinoco (1999), PCI, top-down. Sources: the game's catalog (a
    PCI part) and Lucent/Agere Orinoco PCI photos (sold as one PCI card: a
    short green bridge board whose bracket opening holds the silver PC Card
    radio, its dark grey antenna cap standing out past the bracket). The
    reference sheet's row shows the bare PC Card; the catalog's PCI form is
    drawn (owner, Dec 9). Landmarks: the short green PCI card with its PCI
    fingers, the silver PC Card seated along it, the grey antenna cap at the
    bracket, the bridge chip."""
    ic = Icon()
    card(ic, 30, 36, 100, 88, "mask70", 4)
    bracket(ic, 26, 38, 88)
    pci_fingers(ic, 46, 96, 88)
    cast(ic, 34, 44, 80, 78, "mask70", 0, 3)
    bevel(ic, 34, 44, 80, 78, "silver", 3)                     # the PC Card
    bevel(ic, 38, 48, 76, 74, "silver", 4)
    bevel(ic, 44, 54, 66, 68, "silver", 2)                     # blank label recess
    cast(ic, 18, 46, 30, 76, "mask70", 0, 3)
    bevel(ic, 18, 46, 30, 76, "keycap", 3)                     # antenna cap
    for y in range(50, 74, 4):
        fill(ic, 20, y, 28, y + 1, "keycap", 1)
    chip(ic, 84, 44, 12, 12)                                   # PCI bridge
    can(ic, 86, 62, 8, 6)
    return finish(ic, [((38, 48, 76, 74), lambda p: sum(p) > 400, 2, 10)], [(19, 47), (20, 47), (39, 49)], sheen_min=150)


def wmp54g():
    """Blinksys WMP54G (2003), 54 Mbit/s Wi-Fi, PCI, top-down. Sources: the
    reference sheet and Linksys WMP54G photos (a short blue PCI card, a metal
    RF shield over the radio, the antenna's SMA socket on the bracket).
    Landmarks: the short blue card, the bright metal shield, the gold SMA
    socket on the bracket, the lamp. The screw-on antenna is left out
    (owner, Dec 9: standalone pieces)."""
    ic = Icon()
    card(ic, 34, 38, 104, 86, "pblue", 3)
    bracket(ic, 30, 40, 86)
    pci_fingers(ic, 48, 98, 86)
    bevel(ic, 28, 54, 34, 62, "gold", 3)                       # SMA socket
    cast(ic, 44, 44, 78, 74, "mask70", 0, 2)
    bevel(ic, 44, 44, 78, 74, "steel", 4)
    for x in range(46, 77, 4):
        ic.put(x, 46, "steel", 6)
    chip(ic, 84, 48, 12, 12, under="pblue")
    led(ic, 88, 72, "lime")
    return finish(ic, [], [(35, 39), (36, 39), (45, 45)], sheen_min=150)


# ------------------------------------------- 5-category batch C: storage
def drive35(ic, x0, y0, x1, y1, lid, label=True):
    """A bare 3.5-inch hard disk from above: the cast base, the sealed lid
    with its screws and a blank label, the board edge at the back."""
    drive_frame(ic, x0, y0, x1, y1, "cast")
    hda_cover(ic, x0 + 3, y0 + 3, x1 - 3, y1 - 6, lid)
    if label:
        bevel(ic, x0 + 10, y0 + 10, x0 + (x1 - x0) // 2 + 4, y0 + 24, "offwhite", 4)
    bevel(ic, x0 + 2, y1 - 5, x1 - 2, y1, "pcbg", 2)


def hardcard():
    """Plus Developmint Hardcard (1985), a 10 MB disk on an 8-bit ISA card,
    top-down. Sources: Plus Development Hardcard photos (a full-length card
    carrying a small sealed 3.5-inch drive at its far end and its controller
    board, a plain bracket). Landmarks: the full-length card, the silver
    drive on it, the controller chips, the 8-bit fingers. FLAG: lid colour."""
    ic = Icon()
    card(ic, 24, 30, 106, 92, "mask70", 3)
    bracket(ic, 20, 32, 92)
    fingers(ic, 40, 86, 92)
    drive35(ic, 60, 34, 104, 88, "alu", label=False)
    bevel(ic, 66, 42, 90, 54, "offwhite", 4)
    for r in range(3):
        for i in range(3):
            chip(ic, 28 + i * 10, 38 + r * 16, 6, 11)
    return finish(ic, [((63, 37, 101, 82), lambda p: sum(p) > 400, 2, 10)], [(25, 31), (26, 31), (64, 38)], sheen_min=150)


def f144():
    """3.5-inch 1.44 MB drive (1987), top-down. Sources: 3.5-inch floppy
    drive photos (a slim steel-topped drive, the beige or black bezel with
    the slot, its eject button and green or amber lamp). Landmarks: the
    small steel body with its pressed ribs, the beige bezel, the eject
    button, the lamp; 3.5-inch size. FLAG: bezel colour (beige or black)."""
    ic = Icon()
    drive_frame(ic, 36, 40, 92, 96, "steel")
    for y in range(46, 84, 6):
        fill(ic, 42, y, 86, y + 1, "steel", 2)
        fill(ic, 42, y + 1, 86, y + 2, "steel", 5)
    bevel(ic, 36, 86, 92, 96, "beige", 3)
    fill(ic, 42, 90, 76, 92, "mask70", 0)
    bevel(ic, 78, 88, 86, 94, "beige", 1)                      # eject button
    led(ic, 40, 93, "lime")
    return finish(ic, [], [(37, 41), (38, 41), (43, 47)], sheen_min=150)


def cp3044():
    """Corner CP-3044 (1989), 40 MB 3.5-inch IDE, top-down. Sources: the
    reference sheet (low-profile 3.5-inch IDE drive, stamped steel top
    cover, 40-pin header) and Conner CP3044 photos. Landmarks: the bright
    stamped steel cover with its pressed rim, the white label, the 40-pin
    header at the back; 3.5-inch size."""
    ic = Icon()
    drive35(ic, 36, 38, 92, 98, "steel", label=False)
    bevel(ic, 43, 45, 85, 87, "steel", 5)                      # pressed rim
    bevel(ic, 46, 48, 70, 62, "offwhite", 4)
    bevel(ic, 48, 30, 82, 38, "chipb", 3)                      # 40-pin header
    for x in range(50, 81, 2):
        ic.put(x, 33, "gold", 4)
        ic.put(x, 35, "gold", 2)
    return finish(ic, [((40, 42, 88, 92), lambda p: sum(p) > 420, 2, 12)], [(37, 39), (38, 39), (47, 49)], sheen_min=150)


def cd2x():
    """Creativox CD-ROM 2x (1993), top-down. Sources: early double-speed
    CD-ROM drive photos (a 5.25-inch half-height drive, steel top, the beige
    front with the disc tray, the headphone jack, volume wheel and eject
    button). Landmarks: the steel top with its round disc dome, the beige
    front with the tray line, the jack, wheel and button. FLAG: tray or
    caddy (both were sold)."""
    ic = Icon()
    drive_frame(ic, 22, 26, 106, 96, "steel")
    for y in range(32, 82):
        for x in range(34, 96):
            d = ((x - 64) ** 2 + (y - 56) ** 2) ** 0.5
            if 21 < d < 23:
                ic.put(x, y, "steel", 5 if x + y < 120 else 2)
    bevel(ic, 22, 84, 106, 98, "beige", 3)
    fill(ic, 30, 88, 84, 89, "beige", 1)                       # tray line
    bevel(ic, 26, 92, 31, 96, "chipb", 2)                      # jack
    bevel(ic, 34, 92, 40, 96, "beige", 1)                      # volume wheel
    bevel(ic, 92, 90, 102, 95, "beige", 1)                     # eject
    led(ic, 86, 92, "amber")
    return finish(ic, [], [(23, 27), (24, 27), (42, 35)], sheen_min=150)


def lps540():
    """Quantumble ProDrive LPS 540 (1994), 3.5-inch IDE, top-down. Sources:
    Quantum ProDrive LPS photos (a 3.5-inch low-profile drive with a bare
    aluminium lid and a large white label). Landmarks: the bright aluminium
    lid with its big label, the cast base, the board edge; 3.5-inch size."""
    ic = Icon()
    drive35(ic, 36, 38, 92, 98, "alu", label=False)
    bevel(ic, 44, 46, 84, 72, "offwhite", 4)
    return finish(ic, [((39, 41, 89, 92), lambda p: sum(p) > 420, 2, 10)], [(37, 39), (38, 39), (45, 47)], sheen_min=150)


def zip100():
    """Ioalpha Zip 100 (1995), the external drive, top-down. Sources: Iomega
    Zip 100 photos (a dark blue rounded box with a small window showing the
    cartridge label, rubber feet, the slot at the front). Landmarks: the
    blue rounded box, the small window, the slot and its lamp; compact.
    FLAG: blue."""
    ic = Icon()
    drive_frame(ic, 36, 34, 92, 96, "pblue")
    bevel(ic, 40, 38, 88, 90, "pblue", 3)
    bevel(ic, 52, 48, 76, 62, "glassb", 1)                     # the window
    bevel(ic, 55, 51, 73, 59, "offwhite", 3)
    fill(ic, 44, 90, 84, 92, "mask70", 0)                      # slot
    led(ic, 80, 84, "lime")
    for cx, cy in ((36, 34), (91, 34), (36, 95), (91, 95)):
        ic.put(cx, cy, "mask70", 0)
    return finish(ic, [], [(37, 35), (38, 35), (53, 49)], sheen_min=150)


def ez135():
    """SyQuery EZ135 (1995), the external drive on the printer port,
    top-down. Sources: SyQuest EZ135 photos (a small charcoal box, the
    cartridge slot at the front with its eject lever, a grey top panel).
    Landmarks: the charcoal box, its grey top inset, the front slot and
    lever; compact, squarer than the Zip. FLAG: panel colour."""
    ic = Icon()
    drive_frame(ic, 34, 36, 94, 94, "panel")
    bevel(ic, 40, 42, 88, 78, "case_g", 2)
    for y in range(46, 76, 4):
        fill(ic, 44, y, 84, y + 1, "case_g", 1)
        fill(ic, 44, y + 1, 84, y + 2, "case_g", 4)
    bevel(ic, 46, 80, 58, 84, "seablue", 3)                    # teal label strip
    for (cx, cy) in ((36, 38), (90, 38)):
        bevel(ic, cx, cy, cx + 3, cy + 3, "steel", 3)
    fill(ic, 40, 86, 80, 88, "mask70", 0)
    bevel(ic, 82, 84, 90, 90, "case_g", 4)                     # eject lever
    led(ic, 42, 82, "amber")
    return finish(ic, [], [(35, 37), (36, 37), (41, 43)], sheen_min=150)


def caviar():
    """Wayward Digital Caviar 21600 (1996), 1.6 GB IDE, top-down. Sources:
    Western Digital Caviar photos (a 3.5-inch drive with a silver lid, a
    large label and the green board showing at the base). Landmarks: the
    silver lid with its large label, the round bulge of the spindle, the
    green board edge; 3.5-inch size."""
    ic = Icon()
    drive35(ic, 36, 38, 92, 98, "alu", label=False)
    bevel(ic, 42, 44, 70, 84, "offwhite", 4)
    for y in range(50, 82):
        for x in range(70, 88):
            if ((x - 78) ** 2 + (y - 60) ** 2) ** 0.5 < 6:
                ic.put(x, y, "alu", 5 if x + y < 138 else 2)
    return finish(ic, [], [(37, 39), (38, 39), (43, 45)], sheen_min=150)


def jaz():
    """Ioalpha Jaz (1996), the external drive, top-down. Sources: Iomega Jaz
    photos (a larger blue-grey box than the Zip, a long front slot, a dark
    grey top band). Landmarks: the larger blue-grey box, the dark band, the
    long slot and lamp; bigger than the Zip. FLAG: colour."""
    ic = Icon()
    drive_frame(ic, 28, 30, 100, 98, "seablue")
    bevel(ic, 32, 34, 96, 50, "panel", 3)
    for x in range(36, 92, 4):
        fill(ic, x, 38, x + 2, 46, "panel", 1)
    bevel(ic, 32, 52, 96, 90, "seablue", 4)
    bevel(ic, 40, 58, 66, 70, "glassb", 2)                     # cartridge window
    bevel(ic, 43, 61, 63, 67, "offwhite", 3)
    for (cx, cy) in ((30, 32), (95, 32)):
        bevel(ic, cx, cy, cx + 3, cy + 3, "steel", 3)
    fill(ic, 38, 92, 86, 94, "mask70", 0)
    led(ic, 90, 92, "lime")
    return finish(ic, [], [(29, 31), (30, 31), (33, 53)], sheen_min=150)


# -------------------------------------------- 5-category batch C: memory
def simm(ic, pins, x0, y0, chips, board="mask70", chip_w=8, two_rows=False):
    """A SIMM lying flat at the shared scale (0.81 px a mm): the green
    stick, its gold contacts along the bottom edge, the round holes at each
    end, the left corner notch, and for 72-pin the off-centre notch."""
    w, h = (72, 15) if pins == 30 else (88, 20)
    cast(ic, x0, y0, x0 + w, y0 + h, "mask70", 0, 3)
    bevel(ic, x0, y0, x0 + w, y0 + h, board, 3)
    for x in range(x0 + 4, x0 + w - 3, 2):                     # contacts
        if pins == 72 and x0 + 40 <= x < x0 + 44:
            continue
        ic.put(x, y0 + h - 4, "gold", 4)
        ic.put(x, y0 + h - 3, "gold", 3)
        ic.put(x, y0 + h - 2, "gold", 2)
    if pins == 72:
        fill(ic, x0 + 40, y0 + h - 4, x0 + 44, y0 + h, "mask70", 0)  # off-centre notch
    for d in range(3):                                         # corner notch
        for k in range(3 - d):
            ic.put(x0 + d, y0 + h - 1 - k, "mask70", 0)
    for hx in (x0 + 3, x0 + w - 5):                            # holes
        fill(ic, hx, y0 + 3, hx + 2, y0 + 5, "mask70", 0)
    n = len(chips)
    span = w - 16
    for i, m in enumerate(chips):
        cx = x0 + 8 + i * span // n
        chip(ic, cx, y0 + 3, chip_w, h - 9, m=m, under=board)


def msimm256():
    """256 KB 30-pin SIMM (1986), top-down. Sources: 30-pin SIMM photos (a
    short green stick of nine small DRAM chips, eight plus parity, 30 gold
    contacts, a corner notch and no centre notch). Landmarks: the short
    stick, nine small chips, the contact row, the end holes."""
    ic = Icon()
    simm(ic, 30, 26, 58, ["chipb"] * 9, chip_w=5)
    return finish(ic, [], [(27, 59), (28, 59)], sheen_min=150)


def msimm1():
    """1 MB 30-pin SIMM (1988), top-down. Sources: 30-pin SIMM photos (the
    1 MB stick with three chips: two 4 Mbit chips and a parity chip, the
    same 30 contacts and corner notch). Landmarks: the short stick, three
    larger chips, the contact row."""
    ic = Icon()
    simm(ic, 30, 26, 58, ["chipb", "chipb", "chipb"], chip_w=12)
    return finish(ic, [], [(27, 59), (28, 59)], sheen_min=150)


def msimm4():
    """4 MB 30-pin SIMM (1991), top-down. Sources: 30-pin SIMM photos (the
    4 MB stick with nine denser chips on a dark board, same 30 contacts).
    Landmarks: the short dark-green stick, nine tall chips, the contacts."""
    ic = Icon()
    simm(ic, 30, 26, 58, ["chip"] * 9, board="subgrn", chip_w=5)
    return finish(ic, [], [(27, 59), (28, 59)], sheen_min=150)


def msimm724():
    """4 MB 72-pin SIMM (1992), top-down. Sources: 72-pin SIMM photos (a
    longer stick, 72 contacts with one off-centre notch, a corner notch,
    eight chips). Landmarks: the long stick, eight chips, the off-centre
    notch in the contact row."""
    ic = Icon()
    simm(ic, 72, 18, 54, ["chipb"] * 8, chip_w=7)
    return finish(ic, [], [(19, 55), (20, 55)], sheen_min=150)


def msimm72():
    """8 MB 72-pin SIMM (1993), top-down. Sources: 72-pin SIMM photos (the
    same long stick with chips on both faces; from above, twelve small chips
    on a blue-green board). Landmarks: the long stick with its dense chips,
    the off-centre notch. FLAG: chip count (both faces carry chips)."""
    ic = Icon()
    simm(ic, 72, 18, 54, ["chip"] * 12, board="teal", chip_w=4)
    return finish(ic, [], [(19, 55), (20, 55)], sheen_min=150)


def a3101():
    """Archimedes 1 MB of DRAM (1987), top-down. Sources: Acorn A310 board
    photos (the 1 MB as 32 small DRAM chips in four rows of eight). Landmarks:
    a tight block of 32 small black chips, four rows of eight. Loose chips
    only, no board."""
    ic = Icon()
    for r in range(4):
        for i in range(8):
            loose(ic, 24 + i * 10, 28 + r * 19, 6, 13, "chipb" if r % 2 else "plastic")
    return finish(ic, [], [(25, 29), (26, 29)], sheen_min=150)


def a3104():
    """Archimedes 4 MB RAM upgrade (1990), top-down. Sources: Simtec and CJE
    A310 4 MB board photos (a daughter board packed with DRAM chips that
    plugs into the MEMC and RAM sockets on header pins). Landmarks: the
    blue daughter board, its rows of chips, the gold header pins along one
    edge. FLAG: board colour (makers differed)."""
    ic = Icon()
    cast(ic, 20, 26, 106, 102, "mask70", 0, 3)
    bevel(ic, 20, 26, 106, 100, "pcbb", 3)
    for r in range(4):
        for i in range(9):
            chip(ic, 24 + i * 9, 32 + r * 15, 6, 11, under="pcbb")
    for x in range(24, 104, 2):                                # header pins
        ic.put(x, 94, "gold", 4)
        ic.put(x, 95, "gold", 2)
    return finish(ic, [], [(21, 27), (22, 27), (25, 33)], sheen_min=150)


def a1200chip():
    """Amiga 1200 2 MB Chip RAM (1992), top-down. Sources: Amiga 1200 board
    photos (the 2 MB as four long surface-mount DRAMs). Landmarks: four long
    flat chips with fine gull-wing legs down both sides, side by side.
    Loose chips only, no board."""
    ic = Icon()
    for i in range(4):
        x = 30 + i * 18
        cast(ic, x, 26, x + 10, 102, "mask70", 0, 3)
        for k in range(28, 100, 2):
            ic.put(x - 1, k, "tinned", 4)
            ic.put(x - 2, k, "tinned", 3)
            ic.put(x + 10, k, "tinned", 3)
            ic.put(x + 11, k, "tinned", 2)
        m = "chipb" if i % 2 else "plastic"
        bevel(ic, x, 26, x + 10, 102, m, 4)
        ic.put(x + 2, 28, m, 0)
        fill(ic, x + 3, 50, x + 7, 78, m, 3)                     # blank stamp
        ic.put(x + 3, 30, m, 1)
        ic.put(x + 4, 29, m, 5)
    return finish(ic, [], [(31, 27), (32, 27)], sheen_min=150)


def a1200fast4():
    """4 MB trapdoor Fast RAM card (1993), top-down. Sources: A1200 trapdoor
    RAM card photos (a small card with an edge connector on its short side,
    eight DRAM chips, a coin cell for the clock, often a socket for an
    FPU). Landmarks: the small card, the gold edge connector down its left
    side, the chips, the silver coin cell, the empty FPU socket. FLAG:
    layout."""
    ic = Icon()
    cast(ic, 26, 26, 102, 98, "mask70", 0, 3)
    bevel(ic, 26, 26, 102, 98, "mask70", 3)
    for y in range(30, 95, 2):                                 # edge connector
        ic.put(26, y, "gold", 4)
        ic.put(27, y, "gold", 3)
        ic.put(28, y, "gold", 2)
    for r in range(2):
        for i in range(4):
            chip(ic, 36 + i * 11, 32 + r * 22, 7, 16)
    for y in range(76, 94):                                    # coin cell
        for x in range(36, 54):
            d = ((x - 45) ** 2 + (y - 85) ** 2) ** 0.5
            if d < 8:
                ic.put(x, y, "silver", 4 if x + y < 130 else 2)
    bevel(ic, 66, 76, 92, 94, "drvbeige", 2)                   # FPU socket
    fill(ic, 70, 80, 88, 90, "mask70", 1)
    return finish(ic, [], [(27, 27), (28, 27), (39, 79)], sheen_min=150)


# --------------------------------------------- 5-category batch C: sound
def jack(ic, x, y, m="chipb"):
    bevel(ic, x, y, x + 7, y + 7, m, 3)
    ic.put(x + 3, y + 3, "mask70", 0)


def covox():
    """Covoice Speech Thing (1987), top-down. Sources: the reference sheet
    (a small beige plastic dongle moulded onto a DB-25 male plug, a 3.5 mm
    jack on its side) and Covox Speech Thing photos. Landmarks: the beige
    dongle body, the steel DB-25 shell and its pins at one end, the round
    jack on the side. No speaker or cable (owner, Dec 9)."""
    ic = Icon()
    cast(ic, 40, 36, 96, 88, "mask70", 0, 3)
    bevel(ic, 40, 36, 96, 88, "beige", 3)                      # the dongle
    bevel(ic, 44, 40, 92, 84, "beige", 4)
    for y in range(46, 80, 4):                                 # grip ribs
        fill(ic, 50, y, 86, y + 1, "beige", 2)
        fill(ic, 50, y + 1, 86, y + 2, "beige", 5)
    for (cx, cy) in ((46, 42), (88, 42), (46, 80), (88, 80)):
        bevel(ic, cx, cy, cx + 3, cy + 3, "steel", 3)
    bevel(ic, 28, 44, 40, 80, "steel", 4)                      # DB-25 shell
    for y in range(47, 78, 3):
        ic.put(31, y, "gold", 4)
        ic.put(35, y + 1, "gold", 3)
    for y in range(56, 68):                                    # the 3.5 mm jack
        for x in range(90, 102):
            d = ((x - 96) ** 2 + (y - 62) ** 2) ** 0.5
            if d < 5:
                ic.put(x, y, "chipb", 0 if d < 2 else 3)
    return finish(ic, [], [(41, 37), (42, 37), (29, 45)], sheen_min=150)


def adlib():
    """Ad Libitum Music Card (1987), 8-bit ISA, top-down. Sources: AdLib card
    photos (a short green 8-bit card, the YM3812 FM chip, a volume knob and
    a single output jack on the bracket). Landmarks: the short card, the
    big FM chip, the round volume knob, the jack."""
    ic = Icon()
    card(ic, 24, 36, 84, 90, "pcbg", 3)
    bracket(ic, 20, 38, 90)
    jack(ic, 21, 46)
    fingers(ic, 36, 78, 90)
    bevel(ic, 34, 44, 48, 76, "chipb", 3)                      # YM3812
    for k in range(46, 75, 3):
        ic.put(33, k, "tinned", 4)
        ic.put(48, k, "tinned", 3)
    for y in range(54, 70):                                    # volume knob
        for x in range(56, 72):
            d = ((x - 64) ** 2 + (y - 62) ** 2) ** 0.5
            if d < 7:
                ic.put(x, y, "black", 4 if x + y < 126 else 1)
    for i in range(3):
        chip(ic, 74, 42 + i * 14, 6, 10, under="pcbg")
    return finish(ic, [], [(25, 37), (26, 37), (35, 45)], sheen_min=150)


def cms():
    """Creativox Music System (1987), 8-bit ISA, top-down. Sources: Creative
    Music System / Game Blaster photos (a short card with two 28-pin Philips
    SAA1099 chips side by side, a stereo jack). Landmarks: the short card,
    the two big chips side by side, the stereo jack."""
    ic = Icon()
    card(ic, 24, 36, 86, 90, "mask70", 3)
    bracket(ic, 20, 38, 90)
    jack(ic, 21, 56)
    fingers(ic, 36, 80, 90)
    for x in (36, 54):
        bevel(ic, x, 42, x + 12, 80, "chipb", 3)
        for k in range(44, 79, 3):
            ic.put(x - 1, k, "tinned", 4)
            ic.put(x + 12, k, "tinned", 3)
    for i in range(3):
        chip(ic, 74, 42 + i * 14, 6, 10)
    return finish(ic, [], [(25, 37), (26, 37), (37, 43)], sheen_min=150)


def mt32():
    """Rolando MT-32 (1987), the MIDI synth box, top-down. Sources: Roland
    MT-32 photos (a wide black box, a long backlit LCD window on top, rows of
    small grey buttons, a volume slider, the MIDI sockets at the back).
    Landmarks: the wide black box, the long yellow-green display (blank),
    the row of grey buttons, the volume slider. FLAG: button colours."""
    ic = Icon()
    drive_frame(ic, 18, 36, 106, 94, "panel")
    bevel(ic, 22, 40, 102, 46, "panel", 4)
    bevel(ic, 28, 52, 76, 62, "lime", 2)                       # display
    for i in range(8):
        bevel(ic, 28 + i * 7, 70, 33 + i * 7, 76, "case_g", 3)
    bevel(ic, 86, 52, 90, 84, "chipb", 1)                      # slider track
    bevel(ic, 84, 62, 92, 68, "case_g", 4)
    for x in (30, 44, 58):                                     # MIDI sockets at the back
        for y in range(30, 37):
            for xx in range(x, x + 8):
                if ((xx - x - 3.5) ** 2 + (y - 33) ** 2) ** 0.5 < 3.5:
                    ic.put(xx, y, "steel", 3)
    return finish(ic, [], [(19, 37), (20, 37), (29, 53)], sheen_min=150)


def lapc():
    """Rolando LAPC-I (1989), 8-bit ISA, top-down. Sources: Roland LAPC-I
    photos (a full-length card, the big square LA sound chips, banks of ROM
    and RAM, two output jacks and the MIDI header). Landmarks: the two big
    square chips at the bracket end, the long ROM chips lying in a row
    across the middle, the MIDI header at the far end."""
    ic = Icon()
    card(ic, 24, 32, 106, 90, "mask70", 4)
    bracket(ic, 20, 34, 90)
    jack(ic, 21, 44)
    jack(ic, 21, 56)
    fingers(ic, 40, 86, 90)
    for y in (38, 60):
        bevel(ic, 32, y, 48, y + 16, "chipb", 4)
        for k in range(33, 48, 2):
            ic.put(k, y - 1, "tinned", 4)
            ic.put(k, y + 16, "tinned", 2)
    for r in range(3):
        chip(ic, 54, 40 + r * 12, 30, 6)
    for i in range(2):
        chip(ic, 88 + i * 8, 54, 5, 18)
    bevel(ic, 88, 38, 102, 46, "panel", 3)
    for x in range(90, 101, 2):
        ic.put(x, 42, "gold", 3)
    return finish(ic, [], [(25, 33), (26, 33), (33, 39)], sheen_min=150)


def sb1():
    """Creativox Blare 1.0 (1989), 8-bit ISA, top-down. Sources: Sound Blaster
    1.0 photos (an 8-bit card with the joystick socket, a volume wheel and
    two jacks on the bracket, the DSP chip, the FM chip, two empty sockets
    for the CMS chips). Landmarks: the joystick DB-15, the volume wheel, the
    two chips, the two empty sockets."""
    ic = Icon()
    card(ic, 24, 32, 100, 90, "mask70", 3)
    bracket(ic, 20, 34, 90)
    de15(ic, 23, 40)
    jack(ic, 21, 64)
    bevel(ic, 21, 74, 28, 84, "black", 4)                      # volume wheel
    fingers(ic, 40, 86, 90)
    bevel(ic, 34, 42, 46, 76, "chipb", 3)                      # DSP
    bevel(ic, 52, 42, 62, 70, "chipb", 3)                      # FM chip
    for x in (68, 82):                                         # empty CMS sockets
        bevel(ic, x, 42, x + 10, 76, "drvbeige", 2)
        fill(ic, x + 2, 44, x + 8, 74, "mask70", 1)
    return finish(ic, [], [(25, 33), (26, 33), (35, 43)], sheen_min=150)


def dss():
    """Castle Sound Source (1990), top-down. Sources: the reference sheet (a
    cream wedge speaker box with a 9 V battery door) and Disney Sound Source
    photos. Landmarks: the cream box with its round speaker grille, the
    battery door with its ribbed latch. The cable and its plug are left out
    (owner, Dec 9: standalone pieces)."""
    ic = Icon()
    drive_frame(ic, 30, 22, 98, 104, "beige")
    bevel(ic, 34, 26, 94, 100, "beige", 4)
    for y in range(32, 76):
        for x in range(40, 88):
            d = ((x - 64) ** 2 + (y - 54) ** 2) ** 0.5
            if d < 20 and (x + y) % 3 == 0:
                ic.put(x, y, "beige", 0)
            elif 20 <= d < 21.5:
                ic.put(x, y, "beige", 1)
    for y in range(46, 63):                                    # speaker cone behind the grille
        for x in range(56, 73):
            d = ((x - 64) ** 2 + (y - 54) ** 2) ** 0.5
            if d < 7 and (x + y) % 3 != 0:
                ic.put(x, y, "beige", 2 if d < 3 else 3)
    for (cx, cy) in ((36, 28), (90, 28), (36, 96), (90, 96)):
        bevel(ic, cx, cy, cx + 3, cy + 3, "steel", 3)
    bevel(ic, 46, 82, 82, 96, "beige", 2)                      # battery door
    for x in range(58, 70, 2):
        fill(ic, x, 86, x + 1, 92, "beige", 5)
    bevel(ic, 86, 82, 92, 90, "drvbeige", 3)                   # volume knob
    ic.put(88, 84, "drvbeige", 5)
    return finish(ic, [], [(31, 23), (32, 23), (35, 27)], sheen_min=150)


def pas():
    """Media Mirage Pro Audio Spectrum (1991), 16-bit ISA, top-down.
    Sources: Media Vision Pro Audio Spectrum photos (a full-length card, the
    big square mixer chip, the FM chips, a SCSI header for a CD-ROM, the
    joystick socket and jacks). Landmarks: the long card, the big square
    chip, the long SCSI header, the 16-bit fingers."""
    ic = Icon()
    card(ic, 24, 32, 106, 90, "mask70", 3)
    bracket(ic, 20, 34, 90)
    de15(ic, 23, 40)
    jack(ic, 21, 66)
    fingers(ic, 40, 90, 90)
    bevel(ic, 36, 42, 56, 62, "chipb", 3)
    for k in range(37, 56, 2):
        ic.put(k, 41, "tinned", 3)
        ic.put(k, 62, "tinned", 2)
    bevel(ic, 64, 38, 102, 44, "panel", 3)                     # SCSI header
    for x in range(66, 101, 2):
        ic.put(x, 41, "gold", 3)
    for i in range(5):
        chip(ic, 36 + i * 13, 70, 8, 12)
    return finish(ic, [], [(25, 33), (26, 33), (37, 43)], sheen_min=150)


def sbpro():
    """Creativox Blare Pro (1991), top-down. Sources: Sound Blaster Pro photos
    (a full-length card, two FM chips side by side for stereo, the CD-ROM
    interface header, the joystick socket and volume wheel; an 8-bit card
    whose longer edge only adds IRQ 10, per its note). Landmarks: the two FM
    chips, the long CD-ROM header, the joystick socket and wheel."""
    ic = Icon()
    card(ic, 24, 32, 106, 90, "mask70", 3)
    bracket(ic, 20, 34, 90)
    de15(ic, 23, 40)
    bevel(ic, 21, 74, 28, 84, "black", 4)
    fingers(ic, 40, 90, 90)
    for x in (34, 48):
        bevel(ic, x, 42, x + 10, 70, "chipb", 3)
    bevel(ic, 62, 42, 74, 74, "chipb", 3)                      # DSP
    bevel(ic, 80, 40, 102, 46, "panel", 3)                     # CD-ROM header
    for x in range(82, 101, 2):
        ic.put(x, 43, "gold", 3)
    for i in range(3):
        chip(ic, 82, 52 + i * 12, 12, 7)
    return finish(ic, [], [(25, 33), (26, 33), (35, 43)], sheen_min=150)


# ------------------------------------------- 5-category batch D: storage
def ls120():
    """Imitation LS-120 SuperDisk (1997), 3.5-inch internal, top-down.
    Sources: the reference sheet (a 3.5-inch floppy-size bezel, the soft
    electronic eject button; its emblem left off, no text); Imation LS-120
    drive photos (a steel top with a large round motor plate under it, a
    wide slot with a dark flap). Landmarks: the steel body with its round
    pressed plate (the floppy drive has ribs), the beige bezel with a wide
    dark flap, the round eject button; 3.5-inch size. FLAG: bezel colour."""
    ic = Icon()
    drive_frame(ic, 36, 40, 92, 96, "steel")
    for y in range(44, 84):
        for x in range(42, 88):
            d = ((x - 64) ** 2 + (y - 63) ** 2) ** 0.5
            if 15 < d < 18:
                ic.put(x, y, "steel", 5 if x + y < 126 else 1)
            elif d <= 15:
                ic.put(x, y, "steel", 4 if (x + y) % 4 else 3)
    bevel(ic, 36, 86, 92, 96, "beige", 3)
    bevel(ic, 40, 88, 78, 93, "panel", 2)                      # the dark flap
    for y in range(88, 94):                                    # round eject button
        for x in range(80, 88):
            if ((x - 83.5) ** 2 + (y - 90.5) ** 2) ** 0.5 < 3:
                ic.put(x, y, "beige", 1 if x + y > 174 else 4)
    led(ic, 88, 88, "amber")
    return finish(ic, [], [(37, 41), (38, 41), (52, 52)], sheen_min=150)


# -------------------------------------------- 5-category batch D: memory
def a1200fast8():
    """8 MB trapdoor Fast RAM card (1993), top-down. Sources: A1200 trapdoor
    RAM card photos (the same small card as the 4 MB one, with twice the
    DRAM: sixteen chips in two dense rows, the coin cell, the FPU socket).
    Landmarks: the gold edge connector down the left side, two full rows of
    narrow chips, the coin cell, the empty FPU socket. Same family as
    m-a1200-fast4 (eight wide chips); the dense rows tell it apart."""
    ic = Icon()
    cast(ic, 26, 26, 102, 98, "mask70", 0, 3)
    bevel(ic, 26, 26, 102, 98, "mask70", 3)
    for y in range(30, 95, 2):
        ic.put(26, y, "gold", 4)
        ic.put(27, y, "gold", 3)
        ic.put(28, y, "gold", 2)
    for r in range(2):
        for i in range(8):
            chip(ic, 34 + i * 8, 32 + r * 20, 5, 15)
    for y in range(76, 94):
        for x in range(36, 54):
            d = ((x - 45) ** 2 + (y - 85) ** 2) ** 0.5
            if d < 8:
                ic.put(x, y, "silver", 4 if x + y < 130 else 2)
    bevel(ic, 66, 76, 92, 94, "drvbeige", 2)
    fill(ic, 70, 80, 88, 90, "mask70", 1)
    return finish(ic, [], [(27, 27), (28, 27), (39, 79)], sheen_min=150)


# --------------------------------------------- 5-category batch D: sound
def sc55():
    """Rolando SC-55 (1991), the MIDI sound module, top-down. Sources: the
    reference sheet (a half-rack black desktop unit, the wide orange
    backlit display, two volume dials); Roland SC-55 photos (a black box
    with the sloped front panel). Landmarks: the black top with its vent
    slots, the front panel strip along the bottom edge with the orange
    display and two dials. External boxes stay top-down (rulebook)."""
    ic = Icon()
    drive_frame(ic, 20, 36, 108, 94, "black")
    for x in range(26, 102, 4):                                # vent slots
        fill(ic, x, 42, x + 2, 60, "black", 1)
    bevel(ic, 20, 72, 108, 94, "panel", 3)                     # front panel
    bevel(ic, 46, 76, 82, 88, "amber", 3)                      # the display
    fill(ic, 48, 78, 80, 86, "amber", 4)
    for cx in (30, 96):                                        # dials
        for y in range(76, 90):
            for x in range(cx - 6, cx + 7):
                if ((x - cx) ** 2 + (y - 83) ** 2) ** 0.5 < 5.5:
                    ic.put(x, y, "steel", 4 if x + y < cx + 83 else 2)
    return finish(ic, [], [(21, 37), (22, 37), (47, 77)], sheen_min=150)


# ------------------------------------------- 5-category batch D: storage
def ls120():
    """Imitation LS-120 SuperDisk (1997), 3.5-inch internal, top-down.
    Sources: the reference sheet (a 3.5-inch floppy-size bezel, the soft
    electronic eject button; its emblem left off, no text); Imation LS-120
    drive photos (a steel top with a large round motor plate under it, a
    wide slot with a dark flap). Landmarks: the steel body with its round
    pressed plate (the floppy drive has ribs), the beige bezel with a wide
    dark flap, the round eject button; 3.5-inch size. FLAG: bezel colour."""
    ic = Icon()
    drive_frame(ic, 36, 40, 92, 96, "steel")
    for y in range(44, 84):
        for x in range(42, 88):
            d = ((x - 64) ** 2 + (y - 63) ** 2) ** 0.5
            if 15 < d < 18:
                ic.put(x, y, "steel", 5 if x + y < 126 else 1)
            elif d <= 15:
                ic.put(x, y, "steel", 4 if (x + y) % 4 else 3)
    bevel(ic, 36, 86, 92, 96, "beige", 3)
    bevel(ic, 40, 88, 78, 93, "panel", 2)                      # the dark flap
    for y in range(88, 94):                                    # round eject button
        for x in range(80, 88):
            if ((x - 83.5) ** 2 + (y - 90.5) ** 2) ** 0.5 < 3:
                ic.put(x, y, "beige", 1 if x + y > 174 else 4)
    led(ic, 88, 88, "amber")
    return finish(ic, [], [(37, 41), (38, 41), (52, 52)], sheen_min=150)


def deskstar16gp():
    """Inland Deskstar 16GP (1997), 3.5-inch IDE, top-down. Sources: the
    reference sheet (a 3.5-inch ATA drive, a cast top with ribbing, the
    40-pin header) and IBM Deskstar photos (a bright lid with a raised
    plateau over the platters and the label beside it). Landmarks: the
    bright lid with its ribbed raised plateau, the white label to its
    left, the board edge; 3.5-inch size. Same Deskstar line as d-75gxp,
    which has the dark coated lid (owner, Dec 9: break up the drive
    clones)."""
    ic = Icon()
    drive35(ic, 36, 38, 92, 98, "alu", label=False)
    bevel(ic, 42, 44, 58, 80, "offwhite", 4)                   # label
    cast(ic, 60, 44, 86, 86, "mask70", 0, 2)
    bevel(ic, 60, 44, 86, 86, "steel", 4)                      # raised plateau
    for y in range(48, 84, 3):
        fill(ic, 63, y, 83, y + 1, "steel", 1)
    return finish(ic, [((60, 44, 86, 86), lambda p: sum(p) > 380, 2, 10)], [(37, 39), (38, 39), (61, 45)], sheen_min=150)


def deskstar75gxp():
    """Inland Deskstar 75GXP (2000), 3.5-inch IDE, top-down. Sources: the
    reference sheet (a thick multi-platter chassis, a breather hole with a
    silver seal); IBM Deskstar 75GXP photos (the dark coated lid with the
    Deskstar plateau). Landmarks: the near-black coated lid, its ribbed
    plateau, the round silver breather seal, the board edge; 3.5-inch
    size. Same line as d-16gp (bright lid)."""
    ic = Icon()
    drive35(ic, 36, 38, 92, 98, "black", label=False)
    bevel(ic, 42, 44, 58, 64, "offwhite", 3)                   # small label
    cast(ic, 60, 44, 86, 86, "mask70", 0, 2)
    bevel(ic, 60, 44, 86, 86, "black", 4)
    for y in range(48, 84, 3):
        fill(ic, 63, y, 83, y + 1, "black", 2)
    for y in range(68, 86):                                    # breather seal
        for x in range(42, 58):
            d = ((x - 50) ** 2 + (y - 77) ** 2) ** 0.5
            if d < 6.5:
                ic.put(x, y, "silver", 1 if d > 5.5 else (5 if x + y < 125 else 3))
    return finish(ic, [], [(37, 39), (38, 39), (61, 45)], sheen_min=150)


def fireball():
    """Quantumble Fireball Plus KA (1999), 3.5-inch IDE, top-down. Sources:
    the reference sheet (a rubber shock bumper round the drive, the Molex
    plug); Quantum Fireball photos (a lid pressed with a long recessed
    channel, the label across the middle). Landmarks: the dark rubber
    bumpers on all four corners, the long recessed channel down the lid,
    the wide label band; 3.5-inch size."""
    ic = Icon()
    drive35(ic, 36, 38, 92, 98, "alu", label=False)
    bevel(ic, 46, 42, 82, 88, "alu", 1)                        # recessed channel
    bevel(ic, 48, 44, 80, 86, "alu", 2)
    bevel(ic, 42, 58, 86, 72, "offwhite", 4)
    for (cx, cy) in ((34, 36), (84, 36), (34, 88), (84, 88)):  # shock bumpers
        bevel(ic, cx, cy, cx + 10, cy + 12, "panel", 3)
    return finish(ic, [], [(35, 37), (36, 37), (43, 59)], sheen_min=150)


def mpg3409():
    """Fujisan MPG3409AT (2000), 3.5-inch IDE, top-down. Sources: Fujitsu
    MPG photos (a warm cast lid pressed with a big round dish over the
    platters, a small label below it). Landmarks: the deep round dish
    with its shaded near rim and bright far rim, the spindle boss, the small amber label
    at the bottom, the board edge; 3.5-inch size."""
    ic = Icon()
    drive35(ic, 36, 38, 92, 98, "cast", label=False)
    for y in range(40, 86):
        for x in range(40, 88):
            d = ((x - 64) ** 2 + (y - 62) ** 2) ** 0.5
            if d < 19:
                ic.put(x, y, "cast", 3)
            elif d < 21:
                ic.put(x, y, "cast", 1 if x + y < 126 else 5)
    for y in range(57, 68):                                    # the spindle boss
        for x in range(59, 70):
            if ((x - 64) ** 2 + (y - 62) ** 2) ** 0.5 < 5:
                ic.put(x, y, "steel", 5 if x + y < 126 else 2)
    bevel(ic, 46, 84, 82, 90, "amber", 4)
    return finish(ic, [], [(37, 39), (38, 39), (61, 58)], sheen_min=150)


def optical(ic, bezel="beige", dome=True):
    """A 5.25-inch half-height optical drive from above: the steel top, the
    bezel along the front edge with the tray line."""
    drive_frame(ic, 22, 26, 106, 96, "steel")
    if dome:
        for y in range(32, 82):
            for x in range(34, 96):
                d = ((x - 64) ** 2 + (y - 56) ** 2) ** 0.5
                if 21 < d < 23:
                    ic.put(x, y, "steel", 5 if x + y < 120 else 2)
    bevel(ic, 22, 84, 106, 98, bezel, 3)
    fill(ic, 30, 88, 84, 89, bezel, 1)


def dvdrom():
    """DVD-ROM drive (1997), 5.25-inch IDE, top-down. Sources: the
    reference sheet (a beige 5.25-inch bezel, a motorised tray; its logo
    left off); first-generation DVD-ROM photos (a plain steel top with
    stamped plates). Landmarks: the two raised
    stamped plates side by side (no dome), the beige
    bezel, the big eject button; 5.25-inch size."""
    ic = Icon()
    optical(ic, dome=False)
    for xa in (30, 66):                                        # two stamped plates
        cast(ic, xa, 32, xa + 32, 78, "mask70", 0, 2)
        bevel(ic, xa, 32, xa + 32, 78, "steel", 4)
        bevel(ic, xa + 4, 36, xa + 28, 74, "steel", 3)
    bevel(ic, 88, 90, 102, 95, "beige", 1)
    led(ic, 80, 92, "lime")
    return finish(ic, [((30, 32, 98, 78), lambda p: sum(p) > 400, 2, 12)], [(23, 27), (24, 27), (31, 33)], sheen_min=150)


def cdrw():
    """CD-RW drive (1998), 5.25-inch IDE, top-down. Sources: the reference
    sheet (beige bezel, two lamps: amber write and green read, the tray's
    emergency eject hole); CD writer photos (a top pressed with long ribs
    front to back). Landmarks: the five long pressed ribs running front to
    back (no dome), the beige bezel with two lamps side by side and the pin
    hole; 5.25-inch size."""
    ic = Icon()
    optical(ic, dome=False)
    for x in range(32, 100, 13):                               # pressed ribs
        bevel(ic, x, 32, x + 6, 80, "steel", 4)
        fill(ic, x + 6, 33, x + 7, 81, "steel", 1)
    led(ic, 26, 92, "amber")
    led(ic, 31, 92, "lime")
    ic.put(40, 93, "mask70", 0)
    bevel(ic, 92, 90, 102, 95, "beige", 1)
    return finish(ic, [], [(23, 27), (24, 27), (33, 33)], sheen_min=150)


def cd52():
    """52x CD-ROM drive (2000), 5.25-inch IDE, top-down. Sources: late
    CD-ROM drive photos (the black bezel common by 2000, a steel top with a
    deep pressed ring and ribs either side). Landmarks: the deep pressed
    ring round a sunken centre, the short ribs down both sides, the black
    bezel; 5.25-inch size. FLAG: bezel colour (beige and black were both
    sold)."""
    ic = Icon()
    optical(ic, bezel="panel", dome=False)
    for y in range(30, 84):
        for x in range(36, 94):
            d = ((x - 64) ** 2 + (y - 56) ** 2) ** 0.5
            if d < 19:
                ic.put(x, y, "steel", 2)
            elif d < 23:
                ic.put(x, y, "steel", 5 if x + y < 120 else 1)
    for x in (26, 98):
        for y in range(34, 78, 5):
            fill(ic, x, y, x + 5, y + 2, "steel", 1)
    led(ic, 26, 92, "lime")
    bevel(ic, 32, 91, 38, 96, "chipb", 3)
    bevel(ic, 92, 90, 102, 95, "steel", 3)
    return finish(ic, [], [(23, 27), (24, 27), (47, 41)], sheen_min=150)


def usbkey():
    """Inland 8 MB USB key (2000), top-down. Sources: the reference sheet
    (the Trek ThumbDrive: a translucent blue body, the bare silver USB A
    plug). Landmarks: the wide translucent blue body with the board seen
    through it, the bright steel plug with its two latch holes; a compact part drawn to fill the safe zone. No
    lanyard, cap or cable."""
    ic = Icon()
    x0, x1 = 44, 84
    cast(ic, x0, 20, x1, 108, "mask70", 0, 3)
    bevel(ic, x0 + 6, 20, x1 - 6, 46, "silver", 4)             # the plug
    bevel(ic, x0 + 7, 21, x1 - 7, 45, "silver", 5)
    for wx in (x0 + 11, x1 - 17):                              # the two latch holes
        fill(ic, wx, 25, wx + 6, 27, "black", 0)
    fill(ic, x0 + 7, 40, x1 - 7, 41, "silver", 2)              # crimp line
    bevel(ic, x0, 44, x1, 108, "pblue", 4)                     # translucent body
    bevel(ic, x0 + 7, 52, x1 - 7, 96, "pblue", 2)
    bevel(ic, x0 + 11, 58, x1 - 11, 74, "pblue", 0)
    bevel(ic, x0 + 11, 78, x1 - 11, 88, "pblue", 0)
    for y in range(54, 94, 3):
        ic.put(x0 + 8, y, "gold", 2)
        ic.put(x1 - 9, y, "gold", 2)
    return finish(ic, [((x0, 44, x1, 108), lambda p: p[2] > 150, 2, 10)], [(x0 + 1, 45), (x0 + 2, 45), (x0 + 8, 22)], sheen_min=120)


# -------------------------------------------- 5-category batch D: memory
def a1200fast8():
    """8 MB trapdoor Fast RAM card (1993), top-down. Sources: A1200 trapdoor
    RAM card photos (the same small card as the 4 MB one, with twice the
    DRAM: sixteen chips in two dense rows, the coin cell, the FPU socket).
    Landmarks: the gold edge connector down the left side, two full rows of
    narrow chips, the coin cell, the empty FPU socket. Same family as
    m-a1200-fast4 (eight wide chips); the dense rows tell it apart."""
    ic = Icon()
    cast(ic, 26, 26, 102, 98, "mask70", 0, 3)
    bevel(ic, 26, 26, 102, 98, "mask70", 3)
    for y in range(30, 95, 2):
        ic.put(26, y, "gold", 4)
        ic.put(27, y, "gold", 3)
        ic.put(28, y, "gold", 2)
    for r in range(2):
        for i in range(8):
            chip(ic, 34 + i * 8, 32 + r * 20, 5, 15)
    for y in range(76, 94):
        for x in range(36, 54):
            d = ((x - 45) ** 2 + (y - 85) ** 2) ** 0.5
            if d < 8:
                ic.put(x, y, "silver", 4 if x + y < 130 else 2)
    bevel(ic, 66, 76, 92, 94, "drvbeige", 2)
    fill(ic, 70, 80, 88, 90, "mask70", 1)
    return finish(ic, [], [(27, 27), (28, 27), (39, 79)], sheen_min=150)


def medo():
    """16 MB EDO SIMM (1995), 72-pin, top-down. Sources: the reference sheet
    (a 72-pin stick, eight SOJ chips, small bypass capacitors along the top
    edge). Landmarks: the green stick with eight larger chips, the row of
    capacitors above them, the off-centre notch. Same 72-pin family as
    m-simm72 (twelve small chips on blue-green)."""
    ic = Icon()
    simm(ic, 72, 20, 54, ["chipb"] * 8, board="mask70", chip_w=7)
    for x in range(30, 104, 9):
        fill(ic, x, 55, x + 2, 56, "silver", 3)
    return finish(ic, [], [(21, 55), (22, 55)], sheen_min=150)


def dimm(ic, kind, chips, board="mask70", chip_m="chipb", chip_w=7, spd=False, y0=52, x0=18):
    """A DIMM lying flat (92 px for 133 mm, the reference sheet's scale):
    the stick, the gold contacts, the generation's keys (sdr: two notches;
    ddr: one off-centre; ddr2: one near the middle; rimm: two close in the
    middle), the side latch notches."""
    w, h = 92, 21
    cast(ic, x0, y0, x0 + w, y0 + h, "mask70", 0, 3)
    bevel(ic, x0, y0, x0 + w, y0 + h, board, 3)
    keys = {"sdr": (13, 44), "ddr": (36,), "ddr2": (49,), "rimm": (40, 50)}[kind]
    for x in range(x0 + 3, x0 + w - 2):
        if any(k - 1 <= x - x0 <= k + 2 for k in keys):
            continue
        if (x - x0) % 2:
            ic.put(x, y0 + h - 4, "gold", 4)
            ic.put(x, y0 + h - 3, "gold", 3)
            ic.put(x, y0 + h - 2, "gold", 2)
    for k in keys:
        fill(ic, x0 + k - 1, y0 + h - 5, x0 + k + 3, y0 + h, "mask70", 0)
    for yy in range(y0 + 7, y0 + 11):                          # side latch notches
        ic.put(x0, yy, "mask70", 0)
        ic.put(x0 + w - 1, yy, "mask70", 0)
    n = len(chips) if isinstance(chips, list) else chips
    span = w - 12
    for i in range(n):
        cx = x0 + 6 + i * span // n
        chip(ic, cx, y0 + 3, chip_w, h - 10, m=chip_m, under=board)
    if spd:
        chip(ic, x0 + w - 9, y0 + 12, 4, 3, m=chip_m, under=board)


def pc66():
    """32 MB PC66 DIMM (1997), 168-pin, top-down. Sources: the reference
    sheet (a full-length 168-pin DIMM, the two asymmetric keying notches,
    four TSOP chips). Landmarks: the long green stick, four chips spaced
    wide, the two notches. Same 168-pin family as m-pc100 and m-pc133."""
    ic = Icon()
    dimm(ic, "sdr", 4, chip_w=10)
    return finish(ic, [], [(19, 53), (20, 53)], sheen_min=150)


def pc100():
    """64 MB PC100 DIMM (1998), 168-pin, top-down. Sources: the reference
    sheet (eight TSOP chips and the small SPD chip, two notches).
    Landmarks: the green stick, eight chips, the SPD chip by the right end,
    the two notches. Same family as m-pc66: eight chips and the SPD chip
    tell it apart."""
    ic = Icon()
    dimm(ic, "sdr", 8, spd=True)
    return finish(ic, [], [(19, 53), (20, 53)], sheen_min=150)


def pc133():
    """128 MB PC133 DIMM (1999), 168-pin, top-down. Sources: the reference
    sheet (a dense module, decoupling capacitors in a row, two notches).
    Landmarks: the darker blue-green stick, nine chips, the line of small
    capacitors under them, the two notches. Same family as m-pc100."""
    ic = Icon()
    dimm(ic, "sdr", 9, board="teal", chip_w=6, spd=False)
    for x in range(24, 106, 4):
        ic.put(x, 65, "silver", 3)
    return finish(ic, [], [(19, 53), (20, 53)], sheen_min=150)


def rimm800():
    """128 MB PC800 RIMM (1999), 184-pin, top-down. Sources: the reference
    sheet (a full-cover aluminium heat spreader clamped over the module,
    two notches close together in the middle). Landmarks: the long silver
    spreader covering the chips, its clip rivets, the gold contacts with
    the twin centre notches."""
    ic = Icon()
    dimm(ic, "rimm", 0)
    bevel(ic, 20, 53, 108, 68, "alu", 4)                        # the spreader
    bevel(ic, 24, 56, 104, 65, "alu", 3)
    for rx in (30, 63, 96):
        bevel(ic, rx, 58, rx + 3, 61, "steel", 4)
    return finish(ic, [((20, 53, 108, 68), lambda p: sum(p) > 420, 2, 12)], [(21, 54), (22, 54), (25, 57)], sheen_min=150)


def ddr266():
    """256 MB DDR-266 (2000), 184-pin, top-down. Sources: the reference
    sheet (a 184-pin DDR DIMM, one off-centre notch, eight TSOP-66 chips).
    Landmarks: the green stick, eight long chips, the single notch left of
    centre. Same DDR family as m-ddr400."""
    ic = Icon()
    dimm(ic, "ddr", 8, chip_w=8)
    return finish(ic, [], [(19, 53), (20, 53)], sheen_min=150)


def ddr400():
    """512 MB DDR-400 (2003), 184-pin, top-down. Sources: DDR-400 module
    photos (a green board, eight long TSOP chips grouped four and four
    either side of the single notch, the SPD chip). Landmarks: the green
    stick, the two groups of four long chips, the single notch, the SPD
    chip. Same DDR1 family as m-ddr266 (eight chips evenly spaced); the
    grouping and SPD chip tell it apart (owner, Dec 9: green with TSOPs)."""
    ic = Icon()
    dimm(ic, "ddr", 0, spd=True)
    for cx in (21, 29, 37, 45, 64, 72, 80, 88):
        chip(ic, cx, 55, 6, 11, m="chipb", under="mask70")
    return finish(ic, [], [(19, 53), (20, 53)], sheen_min=150)


def ddr2_667():
    """512 MB DDR2-667 (2005), 240-pin, top-down. Sources: DDR2 module
    photos (small square FBGA chips instead of long TSOPs, the notch near
    the middle, the SPD chip; black boards were common by then). Landmarks:
    the black stick, eight small square chips, the notch near the middle,
    the SPD chip. FLAG: board colour (green and black both sold)."""
    ic = Icon()
    dimm(ic, "ddr2", 0, board="pcbblk", spd=True)
    for cx in (22, 32, 42, 52, 72, 82, 92, 102):
        bevel(ic, cx - 2, 56, cx + 5, 64, "chipb", 4)
        ic.put(cx - 1, 57, "chipb", 5)
    return finish(ic, [], [(19, 53), (20, 53)], sheen_min=150)


# --------------------------------------------- 5-category batch D: sound
def sc55():
    """Rolando SC-55 (1991), the MIDI sound module, top-down. Sources: the
    reference sheet (a half-rack black desktop unit, the wide orange
    backlit display, two volume dials); Roland SC-55 photos (a black box
    with the sloped front panel). Landmarks: the black top with its vent
    slots, the front panel strip along the bottom edge with the orange
    display and two dials. External boxes stay top-down (rulebook)."""
    ic = Icon()
    drive_frame(ic, 20, 36, 108, 94, "black")
    for x in range(26, 102, 4):                                # vent slots
        fill(ic, x, 42, x + 2, 60, "black", 1)
    bevel(ic, 20, 72, 108, 94, "panel", 3)                     # front panel
    bevel(ic, 46, 76, 82, 88, "amber", 3)                      # the display
    fill(ic, 48, 78, 80, 86, "amber", 4)
    for cx in (30, 96):                                        # dials
        for y in range(76, 90):
            for x in range(cx - 6, cx + 7):
                if ((x - cx) ** 2 + (y - 83) ** 2) ** 0.5 < 5.5:
                    ic.put(x, y, "steel", 4 if x + y < cx + 83 else 2)
    return finish(ic, [], [(21, 37), (22, 37), (47, 77)], sheen_min=150)


def wave_header(ic, x, y, n=13):
    """A two-row pin header (the wavetable daughterboard connector)."""
    bevel(ic, x, y, x + n * 2 + 2, y + 6, "panel", 3)
    for k in range(n):
        ic.put(x + 2 + k * 2, y + 2, "gold", 3)
        ic.put(x + 2 + k * 2, y + 4, "gold", 3)


def simm_socket(ic, x0, y0, x1):
    """An empty 30-pin SIMM socket lying along the card."""
    bevel(ic, x0, y0, x1, y0 + 5, "offwhite", 3)
    fill(ic, x0 + 2, y0 + 2, x1 - 2, y0 + 3, "mask70", 0)


def sb16():
    """Creativox Blare 16 (1992), 16-bit ISA, top-down. Sources: the
    reference sheet (the DSP chip, the FM chip, the 26-pin wavetable
    header). Landmarks: the green card, the big square DSP, the FM chip,
    the two-row wavetable header near the top edge, the joystick socket,
    the 16-bit fingers. Creativox family with s-awe32 and s-awe64."""
    ic = Icon()
    card(ic, 24, 32, 106, 90, "mask70", 3)
    bracket(ic, 20, 34, 90)
    de15(ic, 23, 40)
    jack(ic, 21, 66)
    fingers(ic, 40, 90, 90)
    bevel(ic, 36, 46, 54, 64, "chipb", 3)                      # DSP
    bevel(ic, 60, 50, 70, 62, "chipb", 3)                      # FM chip
    wave_header(ic, 70, 36)
    for i in range(4):
        chip(ic, 78 + (i % 2) * 12, 52 + (i // 2) * 14, 8, 10)
    return finish(ic, [], [(25, 33), (26, 33), (37, 47)], sheen_min=150)


def gus():
    """Gravy UltraSound (1992), 16-bit ISA, top-down. Sources: the
    reference sheet (the red board, the big square wavetable processor,
    the DRAM expansion sockets). Landmarks: the red card (unlike any other
    sound card in the set), the big square chip, the four memory sockets
    in a row, the 16-bit fingers."""
    ic = Icon()
    card(ic, 24, 32, 106, 90, "red", 2)
    bracket(ic, 20, 34, 90)
    jack(ic, 21, 44)
    jack(ic, 21, 56)
    de15(ic, 23, 66)
    fingers(ic, 40, 90, 90)
    bevel(ic, 38, 42, 60, 64, "chipb", 3)                      # the wavetable chip
    for k in range(39, 60, 2):
        ic.put(k, 41, "tinned", 3)
        ic.put(k, 64, "tinned", 2)
    for i in range(4):                                         # memory sockets
        bevel(ic, 66 + i * 9, 40, 72 + i * 9, 56, "offwhite", 3)
        fill(ic, 68 + i * 9, 42, 70 + i * 9, 54, "mask70", 0)
    for i in range(3):
        chip(ic, 66 + i * 12, 66, 8, 10)
    return finish(ic, [], [(25, 33), (26, 33), (39, 43)], sheen_min=150)


def awe32():
    """Creativox AWE32 (1994), 16-bit ISA, top-down. Sources: Sound Blaster
    AWE32 photos (a very long card, the big square wavetable chip, two
    30-pin SIMM sockets for sample RAM, the IDE header). Landmarks: the
    full-length green card, the two white SIMM sockets along the top edge,
    the big chip, the long header. Creativox family with s-sb16."""
    ic = Icon()
    card(ic, 24, 32, 106, 90, "mask70", 3)
    bracket(ic, 20, 34, 90)
    de15(ic, 23, 40)
    jack(ic, 21, 66)
    fingers(ic, 40, 90, 90)
    simm_socket(ic, 30, 36, 74)
    simm_socket(ic, 30, 44, 74)
    bevel(ic, 80, 38, 100, 58, "chipb", 3)                     # wavetable chip
    bevel(ic, 36, 56, 52, 72, "chipb", 3)                      # DSP
    bevel(ic, 58, 64, 102, 70, "panel", 3)                     # IDE header
    for x in range(60, 101, 2):
        ic.put(x, 67, "gold", 3)
    return finish(ic, [], [(25, 33), (26, 33), (81, 39)], sheen_min=150)


def soundscape():
    """Unsoniq Soundscape (1994), 16-bit ISA, top-down. Sources: Ensoniq
    Soundscape photos (a green card with the wavetable chip and two big
    sample ROM chips side by side, a daughterboard header). Landmarks: the
    two long ROM chips standing side by side, the square synth chip, the
    joystick socket, the 16-bit fingers."""
    ic = Icon()
    card(ic, 24, 32, 106, 90, "pcbg", 3)
    bracket(ic, 20, 34, 90)
    de15(ic, 23, 40)
    jack(ic, 21, 66)
    fingers(ic, 40, 90, 90)
    for x in (36, 50):                                         # sample ROMs
        bevel(ic, x, 38, x + 10, 74, "chipb", 3)
        bevel(ic, x + 3, 40, x + 7, 43, "chipb", 1)
    bevel(ic, 68, 44, 86, 62, "chipb", 3)
    for i in range(3):
        chip(ic, 92, 40 + i * 12, 8, 8)
    return finish(ic, [], [(25, 33), (26, 33), (37, 39)], sheen_min=150)


def tropez():
    """Tortoise Beach Tropez (1995), 16-bit ISA, top-down. Sources: the
    reference sheet (a dark green card, the wavetable synth chip, three
    30-pin SIMM sockets, the MIDI port). Landmarks: the dark green card,
    three white SIMM sockets stacked at the far end, the square synth chip,
    the MIDI socket on the bracket."""
    ic = Icon()
    card(ic, 24, 32, 106, 90, "subgrn", 3)
    bracket(ic, 20, 34, 90)
    bevel(ic, 21, 38, 28, 50, "panel", 4)                      # MIDI socket
    jack(ic, 21, 66)
    fingers(ic, 40, 90, 90)
    for k in range(3):
        simm_socket(ic, 70, 36 + k * 8, 104)
    bevel(ic, 36, 42, 56, 62, "chipb", 3)
    for i in range(3):
        chip(ic, 36 + i * 11, 68, 7, 10)
    return finish(ic, [], [(25, 33), (26, 33), (37, 43)], sheen_min=150)


def awe64():
    """Creativox AWE64 (1996), 16-bit ISA, half-length, top-down. Sources:
    Sound Blaster AWE64 photos (a much shorter card than the AWE32, one big
    combined chip, the wavetable chip and no SIMM sockets). Landmarks: the
    short green card, two square chips side by side, the 16-bit fingers.
    Creativox family: short, where s-awe32 is full length."""
    ic = Icon()
    card(ic, 24, 32, 106, 90, "mask70", 3)
    bracket(ic, 20, 34, 90)
    de15(ic, 23, 40)
    jack(ic, 21, 66)
    fingers(ic, 40, 90, 90)
    bevel(ic, 38, 44, 60, 66, "chipb", 3)
    bevel(ic, 68, 44, 88, 64, "chipb", 3)
    for i in range(3):
        chip(ic, 40 + i * 14, 72, 8, 8)
    return finish(ic, [], [(25, 33), (26, 33), (39, 45)], sheen_min=150)


def vortex():
    """Aurora Vortex (1997), PCI, top-down. Sources: Aureal Vortex AU8820
    reference card photos (a short card, the large square audio chip with
    fine legs on four sides, a codec chip, the CD-in headers along the top
    edge). Landmarks: the big square chip with legs on all four sides, the
    small codec, the white CD headers, the PCI fingers. FLAG: board colour
    varied by maker."""
    ic = Icon()
    card(ic, 24, 32, 106, 90, "pcbb", 3)
    bracket(ic, 20, 34, 90)
    jack(ic, 21, 42)
    jack(ic, 21, 54)
    de15(ic, 23, 66)
    fingers(ic, 40, 90, 90)
    bevel(ic, 44, 44, 70, 70, "chipb", 3)
    for k in range(46, 69, 2):
        ic.put(k, 43, "tinned", 3)
        ic.put(k, 70, "tinned", 2)
        ic.put(43, k, "tinned", 3)
        ic.put(70, k, "tinned", 2)
    bevel(ic, 78, 56, 88, 66, "chipb", 3)                      # codec
    for x in (78, 92):
        bevel(ic, x, 36, x + 9, 42, "offwhite", 3)
    return finish(ic, [], [(25, 33), (26, 33), (45, 45)], sheen_min=150)


def audiopci():
    """Unsoniq AudioPCI (1997), PCI, short, top-down. Sources: Ensoniq
    AudioPCI ES1370 photos (a small, nearly empty card: one square audio
    chip, a codec, a crystal, a few capacitors). Landmarks: the short sparse
    green card, the single square chip, the small codec and the silver
    crystal, the PCI fingers."""
    ic = Icon()
    card(ic, 24, 32, 106, 90, "mask70", 3)
    bracket(ic, 20, 34, 90)
    jack(ic, 21, 42)
    jack(ic, 21, 54)
    de15(ic, 23, 66)
    fingers(ic, 40, 90, 90)
    bevel(ic, 46, 46, 68, 68, "chipb", 3)
    bevel(ic, 78, 50, 88, 60, "chipb", 3)
    bevel(ic, 78, 66, 90, 71, "silver", 4)                     # crystal
    return finish(ic, [], [(25, 33), (26, 33), (47, 47)], sheen_min=150)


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
    # 5-category batch B: storage, memory and networking, oldest first
    "bench/r-disk2": disk2, "bench/r-atari410": atari410, "bench/r-810": atari810,
    "bench/d-st412": st412, "bench/r-360k": f360k, "bench/r-1541": c1541,
    "bench/d-ro352": ro352, "bench/d-st225": st225, "bench/r-12mb": f12mb,
    "bench/m-4027": m4027, "bench/m-16mcs": m16mcs, "bench/m-4116": m4116,
    "bench/m-4164": m4164, "bench/m-41256": m41256, "bench/m-cpq1": cpq1,
    "bench/m-cpq2": cpq2, "bench/m-cpq4": cpq4, "bench/m-cpq8": cpq8,
    "bench/n-3c501": n3c501, "bench/n-tokenring": tokenring, "bench/n-localtalk": localtalk,
    "bench/n-ne2000": ne2000, "bench/n-3c509": n3c509, "bench/n-3c595": n3c595,
    "bench/n-pro1000": pro1000, "bench/n-orinoco": orinoco, "bench/n-wmp54g": wmp54g,
    # 5-category batch C: storage, memory and sound, oldest first
    "bench/d-hardcard": hardcard, "bench/r-144": f144, "bench/d-cp3044": cp3044,
    "bench/r-cd2x": cd2x, "bench/d-lps540": lps540, "bench/r-zip": zip100,
    "bench/r-ez135": ez135, "bench/d-caviar": caviar, "bench/r-jaz": jaz,
    "bench/m-simm256": msimm256, "bench/m-a310-1": a3101, "bench/m-simm1": msimm1,
    "bench/m-a310-4": a3104, "bench/m-simm4": msimm4, "bench/m-a1200-chip": a1200chip,
    "bench/m-simm72-4": msimm724, "bench/m-simm72": msimm72, "bench/m-a1200-fast4": a1200fast4,
    "bench/s-covox": covox, "bench/s-adlib": adlib, "bench/s-cms": cms,
    "bench/s-mt32": mt32, "bench/s-lapc": lapc, "bench/s-sb": sb1,
    "bench/s-dss": dss, "bench/s-pas": pas, "bench/s-sbpro": sbpro,
    # 5-category batch D: storage, memory and sound, oldest first
    "bench/r-ls120": ls120, "bench/d-16gp": deskstar16gp, "bench/r-dvd": dvdrom,
    "bench/r-cdrw": cdrw, "bench/d-fireball": fireball, "bench/d-75gxp": deskstar75gxp,
    "bench/d-mpg": mpg3409, "bench/r-cd52": cd52, "bench/r-usbkey": usbkey,
    "bench/m-a1200-fast8": a1200fast8, "bench/m-edo": medo, "bench/m-pc66": pc66,
    "bench/m-pc100": pc100, "bench/m-pc133": pc133, "bench/m-rimm800": rimm800,
    "bench/m-ddr266": ddr266, "bench/m-ddr400": ddr400, "bench/m-ddr2-667": ddr2_667,
    "bench/s-sc55": sc55, "bench/s-sb16": sb16, "bench/s-gus": gus, "bench/s-awe32": awe32,
    "bench/s-soundscape": soundscape, "bench/s-tropez": tropez, "bench/s-awe64": awe64,
    "bench/s-vortex": vortex, "bench/s-audiopci": audiopci,
}

# Expansion cards and memory boards in this file get the same sleek card
# proportions as the graphics cards (owner, Dec 9).
MIXED_CARDS = {
    "single": ["n-80103a", "n-micromodem", "m-4mcd", "m-16mcs", "s-echo2", "s-mockingboard",
               "n-3c501", "n-tokenring", "n-ne2000", "n-pro1000", "n-orinoco", "n-wmp54g",
               "m-cpq4", "m-cpq8", "d-hardcard", "s-lapc", "s-sb", "s-pas", "s-sbpro",
               "s-sb16", "s-gus", "s-awe32", "s-soundscape", "s-tropez", "s-vortex"],
    "short": ["n-3c509", "n-3c595", "m-cpq1", "m-cpq2", "s-adlib", "s-cms", "s-awe64", "s-audiopci"],
}
# the bus of each bracket card here (benchParts.js), for the edge-connector
# rule in icon_gpus_topdown.py; S-100 and Apple II cards keep their rows
MIXED_BUS = {
    "n-3c501": "isa8", "n-tokenring": "isa8", "n-ne2000": "isa16", "n-3c509": "isa16",
    "n-3c595": "pci", "n-pro1000": "pci", "n-orinoco": "pci", "n-wmp54g": "pci",
    "d-hardcard": "isa8", "s-adlib": "isa8", "s-cms": "isa8", "s-lapc": "isa8", "s-sb": "isa8",
    "s-pas": "isa16", "s-sbpro": "isa8",
    "s-sb16": "isa16", "s-gus": "isa16", "s-awe32": "isa16", "s-soundscape": "isa16",
    "s-tropez": "isa16", "s-awe64": "isa16", "s-vortex": "pci", "s-audiopci": "pci",
}
for _kind, _ids in MIXED_CARDS.items():
    for _id in _ids:
        _fn = ICONS["bench/" + _id]
        if _id in MIXED_BUS:
            _fn = bus_rule(_fn, MIXED_BUS[_id])
        ICONS["bench/" + _id] = sleek(_fn, _kind)



# --------------------------- batch D craft layer (owner, Dec 9: Dark Hero depth)
def _header(ic, x0, x1, y, m="gold"):
    """A row of connector pins in a dark shroud (the IDE header seen from
    above at the drive's back edge)."""
    fill(ic, x0 - 1, y - 1, x1 + 1, y + 2, "chipb", 1)
    for x in range(x0, x1, 2):
        ic.put(x, y, m, 4)
        ic.put(x, y + 1, m, 2)


def _screws(ic, pts):
    for (x, y) in pts:
        bevel(ic, x, y, x + 3, y + 3, "steel", 4)
        ic.put(x + 1, y + 1, "steel", 1)


def _d_hdd(ic):
    _header(ic, 44, 76, 95)
    fill(ic, 80, 94, 88, 97, "offwhite", 3)                    # the power socket


def _d_optical(ic):
    _header(ic, 44, 84, 28)
    _screws(ic, [(24, 32), (102, 32), (24, 76), (102, 76)])
    fill(ic, 23, 85, 105, 85, "steel", 5)                      # lit bezel seam


def _d_ls120(ic):
    _header(ic, 48, 76, 42)
    _screws(ic, [(38, 46), (88, 46)])


def _d_usb(ic):
    for y in range(22, 44):                                    # the plug's lit edge
        ic.put(51, y, "silver", 5)
        ic.put(77, y, "silver", 1)


def _smd_row(ic, x0, x1, y, step=6, skip=()):
    for x in range(x0, x1, step):
        if any(a <= x <= b for a, b in skip):
            continue
        ic.put(x, y, "tinned", 4)
        ic.put(x + 1, y, "chipb", 3)
        ic.put(x + 2, y, "tinned", 2)


def _d_dimm(kind):
    keys = {"sdr": ((28, 35), (59, 66)), "ddr": ((51, 58),), "ddr2": ((64, 71),), "rimm": ((55, 72),)}[kind]

    def detail(ic):
        _smd_row(ic, 23, 104, 67, 6, keys)
    return detail


def _d_rimm(ic):
    for x in range(26, 102):                                   # the spreader's folded lip
        ic.put(x, 55, "alu", 5)
        ic.put(x, 66, "alu", 1)


def _d_simm(ic):
    _smd_row(ic, 26, 104, 69, 8, ((58, 66),))


def _d_trapdoor(ic):
    _smd_row(ic, 34, 96, 72, 6)
    bevel(ic, 58, 78, 64, 82, "silver", 4)                      # crystal


def _d_soundcard(ic):
    for i in range(4):                                         # electrolytic caps
        cx = 64 + i * 8
        bevel(ic, cx, 78, cx + 5, 83, "pblue", 2)
        ic.put(cx + 2, 80, "pblue", 4)
        ic.put(cx + 1, 79, "pblue", 5)
    _smd_row(ic, 30, 100, 86, 7)


def _d_sc55(ic):
    _screws(ic, [(22, 38), (104, 38), (22, 66), (104, 66)])
    for x in range(26, 102, 4):
        ic.put(x, 41, "black", 4)


MIXED_DETAIL = {
    "d-16gp": _d_hdd, "d-75gxp": _d_hdd, "d-fireball": _d_hdd, "d-mpg": _d_hdd,
    "r-dvd": _d_optical, "r-cdrw": _d_optical, "r-cd52": _d_optical, "r-ls120": _d_ls120,
    "r-usbkey": _d_usb,
    "m-a1200-fast8": _d_trapdoor, "m-edo": _d_simm, "m-pc66": _d_dimm("sdr"),
    "m-pc100": _d_dimm("sdr"), "m-pc133": _d_dimm("sdr"), "m-rimm800": _d_rimm,
    "m-ddr266": _d_dimm("ddr"), "m-ddr400": _d_dimm("ddr"), "m-ddr2-667": _d_dimm("ddr2"),
    "s-sc55": _d_sc55, "s-sb16": _d_soundcard, "s-gus": _d_soundcard, "s-awe32": _d_soundcard,
    "s-soundscape": _d_soundcard, "s-tropez": _d_soundcard, "s-awe64": _d_soundcard,
    "s-vortex": _d_soundcard, "s-audiopci": _d_soundcard,
}
for _id, _fn in MIXED_DETAIL.items():
    ICONS["bench/" + _id] = deep(with_detail(ICONS["bench/" + _id], _fn))


def main(root, only=None):
    for name, fn in ICONS.items():
        if only and name not in only:
            continue
        save_small(fn(), os.path.join(root, f"{name}.png"))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "public", "icons"))
