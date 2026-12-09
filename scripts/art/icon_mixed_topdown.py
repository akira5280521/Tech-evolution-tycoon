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
- External dongles and adapters: compact beside full cards (n-localtalk about 28% smaller than a card).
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
from icon_batch3b_boards import bevel, cast, chip, fan_round, fill  # noqa: E402
from icon_cpus_topdown import finish  # noqa: E402
from icon_gpus_topdown import bracket, bus_rule, can, card, fingers, regulator, sleek  # noqa: E402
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
    """5.25-inch 360 KB drive (1982), half height, top-down. Sources: TEAC
    and Tandon half-height drive photos (a steel frame, the green logic
    board over it, the black bezel with the twist lever). Landmarks: the
    steel frame, the green logic board, the black bezel with its slot and
    lever, the green lamp. FLAG: maker."""
    ic = Icon()
    bare_floppy(ic, 26, 96, [(5, 5, 9), (5, 5, 9)])
    door_slot(ic, 22, 106, 88)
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
    Sources: Rodime RO352 photos (a small black-painted 3.5-inch drive with
    its circuit board along the back, much smaller than the 5.25-inch drives
    round it). Landmarks: the small dark drive, its platter bulge, the
    green board strip at the back, the black bezel, the empty space round
    it (its size is the point)."""
    ic = Icon()
    drive_frame(ic, 36, 40, 92, 96, "black")                   # 14 px shorter (owner, Dec 9)
    hda_cover(ic, 39, 50, 89, 88, "black")
    for y in range(52, 87):
        for x in range(44, 85):
            d = ((x - 64) ** 2 + (y - 69) ** 2) ** 0.5
            if 15 < d < 17:
                ic.put(x, y, "black", 5 if x + y < 133 else 1)
    bevel(ic, 38, 40, 90, 48, "pcbg", 3)                       # board strip
    for i in range(5):
        chip(ic, 41 + i * 10, 41, 6, 5)
    bezel(ic, 36, 92, 90, "chipb", 6)
    led(ic, 84, 92)
    return finish(ic, [], [(37, 41), (38, 41), (40, 51)], sheen_min=150)


def st225():
    """Seabird ST-225 (1984), 20 MB half height, top-down. Sources: Seagate
    ST-225 photos (a black-painted sealed cover over a cast frame, a pale
    label, the black bezel with its red lamp). Landmarks: the black cover
    over the cast frame, the pale label, the black bezel with its lamp.
    FLAG: cover finish."""
    ic = Icon()
    drive_frame(ic, 22, 26, 106, 98, "cast")
    hda_cover(ic, 26, 30, 102, 86, "pcbblk")
    bevel(ic, 34, 40, 74, 60, "offwhite", 4)                   # label
    fill(ic, 36, 64, 70, 66, "pcbblk", 5)
    bezel(ic, 22, 106, 88, "chipb", 8)
    led(ic, 94, 91)
    return finish(ic, [], [(23, 27), (24, 27), (35, 41)], sheen_min=150)


def f12mb():
    """Inland 1.2 MB drive (1984), half height, with a disk in it, top-down.
    Sources: IBM PC/AT 1.2 MB drive photos (a half-height drive with a black
    bezel and lever; high-density 5.25-inch disks in black sleeves with a
    white label). Landmarks: the steel frame and board, the black bezel,
    the black disk sleeve half in the slot with its white label and hub
    hole. FLAG: maker."""
    ic = Icon()
    bare_floppy(ic, 18, 80, [(5, 5, 9), (5, 5, 9)])
    door_slot(ic, 22, 106, 72)
    cast(ic, 32, 78, 88, 107, "mask70", 0, 2)
    bevel(ic, 32, 78, 88, 107, "black", 2)                     # the disk
    bevel(ic, 38, 80, 62, 88, "offwhite", 4)                   # label
    for y in range(90, 104):
        for x in range(52, 68):
            d = ((x - 60) ** 2 + (y - 97) ** 2) ** 0.5
            if 4 < d < 6:
                ic.put(x, y, "black", 4)
            elif d <= 4:
                ic.put(x, y, "mask70", 0)
    return finish(ic, [], [(23, 19), (24, 19), (39, 81)], sheen_min=150)


# -------------------------------------------- 5-category batch B: memory
def m4027():
    """4 KB of 4027 chips (1976), in their shipping tubes, top-down. Sources:
    Mostek MK4027 photos (16-pin chips; loose chips shipped end to end in
    clear anti-static tubes). Landmarks: two pink tubes, each with four
    black 16-pin chips lined up inside, the end plugs. FLAG: tube colour."""
    ic = Icon()
    for ty in (36, 70):
        cast(ic, 20, ty, 106, ty + 22, "mask70", 0, 3)
        bevel(ic, 20, ty, 106, ty + 22, "magenta", 2)
        fill(ic, 22, ty + 3, 104, ty + 19, "magenta", 1)
        for i in range(4):
            chip(ic, 26 + i * 20, ty + 6, 16, 10, under="magenta")
        for ex in (20, 102):
            bevel(ic, ex, ty + 2, ex + 4, ty + 20, "white", 3)  # end plugs
        for x in range(24, 102, 2):
            ic.put(x, ty + 1, "magenta", 4)
    return finish(ic, [], [(21, 37), (22, 37), (21, 71)], sheen_min=150)


def m16mcs():
    """Mighty Systems 88-16MCS 16K board (1976), S-100, top-down. Sources:
    MITS 88-16MCS photos (an S-100 card packed edge to edge with small
    static RAM chips, regulators along the top). Landmarks: the S-100 card
    with its long finger row, the dense grid of small RAM chips, three
    regulator heatsinks. FLAG: chip count drawn (fewer than real)."""
    ic = Icon()
    card(ic, 19, 30, 105, 94, "pcbg", 3)
    fingers(ic, 23, 101, 94, key=(58, 62))
    for x in (24, 56, 86):
        regulator(ic, x, 32)
    for r in range(4):
        for i in range(10):
            chip(ic, 23 + i * 8, 48 + r * 11, 5, 8)
    return finish(ic, [], [(20, 31), (21, 31), (25, 33)], sheen_min=150)


def m4116():
    """16 KB of 4116 chips (1977), an upgrade kit on its card, top-down.
    Sources: 4116 upgrade kit photos (eight 16-pin chips sold pressed into
    foam on a printed card, for the TRS-80, Apple II and PET). Landmarks: the
    blue backing card, the clear blister, two rows of four black chips in
    it. FLAG: backing colour."""
    ic = Icon()
    cast(ic, 22, 22, 106, 106, "mask70", 0, 3)
    bevel(ic, 22, 22, 106, 106, "pblue", 3)
    bevel(ic, 30, 36, 98, 98, "glassb", 3)                     # blister
    fill(ic, 32, 38, 96, 96, "foam", 2)
    for r in range(2):
        for i in range(4):
            chip(ic, 36 + i * 15, 44 + r * 28, 9, 20, under="foam")
    bevel(ic, 56, 26, 72, 31, "mask70", 0)                     # hang hole
    for x in range(31, 97):
        ic.put(x, 37, "glassb", 5)
    return finish(ic, [], [(23, 23), (24, 23), (31, 37)], sheen_min=150)


def m4164():
    """64 KB of 4164 chips (1980), nine chips on grey foam, top-down.
    Sources: 4164 photos (16-pin chips; a 64 KB bank on PC-class boards was
    eight chips plus a ninth for parity). Landmarks: a square of grey foam
    with nine black chips in three rows of three, the parity chip set
    apart in the middle row with a tan body."""
    ic = Icon()
    cast(ic, 22, 22, 106, 106, "mask70", 0, 3)
    bevel(ic, 22, 22, 106, 106, "foam", 3)
    for y in range(24, 104):
        for x in range(24, 104):
            if (x * 7 + y * 13) % 11 == 0:
                ic.put(x, y, "foam", 1)
            elif (x * 5 + y * 3) % 17 == 0:
                ic.put(x, y, "foam", 2)
    for r in range(3):
        for i in range(3):
            m = "vlbrown" if (r, i) == (1, 2) else "chipb"
            chip(ic, 32 + i * 24, 30 + r * 25, 12, 18, m=m, under="foam")
    return finish(ic, [], [(23, 23), (24, 23), (33, 31)], sheen_min=150)


def m41256():
    """256 KB of 41256 chips (1984), a bank on an AT-class board, top-down.
    Sources: IBM PC/AT and clone board photos (256 Kbit chips in a column
    of nine sockets, decoupling capacitors between them). Landmarks: a
    blue-grey board patch, one column of nine chips in sockets with yellow
    capacitors between them, the empty column beside it. FLAG: board."""
    ic = Icon()
    cast(ic, 26, 18, 102, 106, "mask70", 0, 3)
    bevel(ic, 26, 18, 102, 106, "seablue", 3)
    for i in range(9):
        y = 21 + i * 9
        for x0 in (34, 70):
            bevel(ic, x0, y, x0 + 22, y + 7, "drvbeige", 2)
        chip(ic, 35, y + 1, 20, 5)
        bevel(ic, 60, y + 2, 64, y + 5, "uvy", 3)              # capacitors
        for k in range(72, 91, 3):
            ic.put(k, y + 1, "gold", 2)
            ic.put(k, y + 5, "gold", 2)
    return finish(ic, [], [(27, 19), (28, 19), (35, 22)], sheen_min=150)


def cpq_board(ic, x0, x1, banks, filled, stiffener):
    """A Compass 32-bit memory board: the long card, its banks of chip
    sockets (filled or empty), the edge connector, a steel stiffener on the
    expansion board."""
    card(ic, x0, 28, x1, 96, "pcbg", 3)
    fingers(ic, x0 + 6, x1 - 6, 96, key=((x0 + x1) // 2, (x0 + x1) // 2 + 3))
    if stiffener:
        bevel(ic, x0, 28, x1, 34, "steel", 3)
    for b in range(banks):
        y = (38 if stiffener else 34) + b * (56 // banks)
        for i in range((x1 - x0 - 8) // 7):
            x = x0 + 5 + i * 7
            if b < filled:
                chip(ic, x, y, 5, max(6, 56 // banks - 5), under="pcbg")
            else:
                bevel(ic, x, y, x + 5, y + max(6, 56 // banks - 5), "drvbeige", 2)
                ic.put(x + 2, y + 2, "mask70", 0)


def cpq1():
    """Compass 1 MB 32-bit memory board (1986), top-down. Sources: Compaq
    Deskpro 386 photos (the system memory board, a card of DIP sockets; 1 MB
    fills half of it). Landmarks: the shorter card with two banks, the top
    bank full of chips and the bottom bank empty sockets."""
    ic = Icon()
    cpq_board(ic, 26, 102, 2, 1, False)
    return finish(ic, [], [(27, 29), (28, 29), (31, 35)], sheen_min=150)


def cpq2():
    """Compass 2 MB 32-bit memory board (1986), top-down. Sources: Compaq
    Deskpro 386 photos (the same system memory board, full). Landmarks:
    the shorter card with both banks full of chips."""
    ic = Icon()
    cpq_board(ic, 26, 102, 2, 2, False)
    return finish(ic, [], [(27, 29), (28, 29), (31, 35)], sheen_min=150)


def cpq4():
    """Compass 4 MB 32-bit memory board (1986), top-down. Sources: Compaq
    Deskpro 386 photos (the longer 32-bit expansion board with its steel
    stiffener along the top; 4 MB fills two of its four banks). Landmarks:
    the long card, the steel stiffener, two banks of chips and two of
    empty sockets."""
    ic = Icon()
    cpq_board(ic, 18, 106, 4, 2, True)
    return finish(ic, [], [(19, 29), (20, 29), (23, 39)], sheen_min=150)


def cpq8():
    """Compass 8 MB 32-bit memory board (1986), top-down. Sources: Compaq
    Deskpro 386 photos (the expansion board, full). Landmarks: the long
    card, the steel stiffener, all four banks full of chips."""
    ic = Icon()
    cpq_board(ic, 18, 106, 4, 4, True)
    return finish(ic, [], [(19, 29), (20, 29), (23, 39)], sheen_min=150)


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
    """Tricycle Networks EtherLink (1982), 8-bit ISA, top-down. Sources: 3Com
    3C501 photos (a full-length 8-bit card covered in TTL chips, the big
    Ethernet controller and its buffer RAM, a BNC jack and a 15-pin AUI
    socket on the bracket). Landmarks: the long card with its rows of small
    chips, the big controller, the BNC and the AUI on the bracket."""
    ic = Icon()
    card(ic, 24, 30, 106, 90, "mask70", 3)
    bracket(ic, 20, 32, 90)
    bnc(ic, 26, 42)
    aui(ic, 21, 58)
    fingers(ic, 40, 86, 90)
    cast(ic, 36, 38, 52, 72, "mask70", 0, 2)
    bevel(ic, 36, 38, 52, 72, "cerpur", 3)                     # controller
    fill(ic, 41, 50, 47, 60, "gold", 3)
    for r in range(4):
        for i in range(6):
            chip(ic, 58 + i * 8, 36 + r * 12, 5, 8)
    can(ic, 38, 78, 10, 6)
    return finish(ic, [], [(25, 31), (26, 31), (37, 39)], sheen_min=150)


def tokenring():
    """Inland Token Ring card (1985), 8-bit ISA, with its data connector,
    top-down. Sources: IBM Token-Ring adapter photos (a short card, a DB-9
    on the bracket; the lobe cable ends in IBM's square black hermaphroditic
    data connector). Landmarks: the short card with its square chips, the
    DB-9, the cable running to the big square black connector."""
    ic = Icon()
    card(ic, 24, 36, 78, 88, "mask70", 3)
    bracket(ic, 20, 38, 88)
    bevel(ic, 21, 50, 28, 66, "steel", 3)                      # DB-9
    fill(ic, 23, 53, 26, 63, "chipb", 1)
    fingers(ic, 36, 70, 88)
    for (cx, cy) in ((34, 44), (54, 44)):
        bevel(ic, cx, cy, cx + 14, cy + 14, "chipb", 3)
        for k in range(cx + 1, cx + 14, 2):
            ic.put(k, cy - 1, "tinned", 3)
            ic.put(k, cy + 14, "tinned", 2)
    for i in range(4):
        chip(ic, 34 + i * 10, 66, 6, 10)
    for x in range(78, 90):                                    # cable
        ic.put(x, 54, "chipb", 2)
        ic.put(x, 55, "chipb", 0)
    cast(ic, 87, 40, 106, 70, "mask70", 0, 3)
    bevel(ic, 87, 40, 106, 70, "black", 3)                     # data connector
    bevel(ic, 91, 44, 102, 66, "black", 1)
    fill(ic, 93, 48, 100, 50, "gold", 3)
    fill(ic, 93, 60, 100, 62, "gold", 2)
    return finish(ic, [], [(25, 37), (26, 37), (35, 45), (89, 41)], sheen_min=150)


def localtalk():
    """Orchard LocalTalk (1985), the connector box, top-down. Sources: Apple
    LocalTalk Connector photos (a small beige box with two round mini-DIN
    ports for the network cables and a short cable ending in a round plug
    for the Mac's serial port). Landmarks: the small beige box, its two
    round ports, the cable and its round 8-pin plug."""
    ic = Icon()
    drive_frame(ic, 50, 36, 92, 70, "beige")                   # about 28% smaller (owner, Dec 9)
    bevel(ic, 53, 39, 89, 67, "beige", 4)
    for (cx, cy) in ((54, 40), (85, 40), (54, 63), (85, 63)):
        bevel(ic, cx, cy, cx + 3, cy + 3, "steel", 4)
    fill(ic, 58, 62, 84, 64, "beige", 1)                       # seam
    for cx in (63, 79):
        for y in range(45, 59):
            for x in range(cx - 7, cx + 8):
                d = ((x - cx) ** 2 + (y - 52) ** 2) ** 0.5
                if d < 6:
                    ic.put(x, y, "chipb", 1 if d > 4.5 else 0)
                    if d < 3.6 and (x + y) % 3 == 0:
                        ic.put(x, y, "gold", 3)
    for y in range(70, 88):                                    # cable
        ic.put(70, y, "beige", 2)
        ic.put(71, y, "beige", 0)
    cast(ic, 64, 87, 78, 98, "mask70", 0, 2)
    bevel(ic, 64, 87, 78, 98, "beige", 3)                      # round plug
    fill(ic, 67, 90, 75, 95, "steel", 3)
    for k in range(68, 75, 2):
        ic.put(k, 91, "gold", 4)
        ic.put(k, 93, "gold", 2)
    return finish(ic, [], [(51, 37), (52, 37), (54, 40)], sheen_min=150)


def ne2000():
    """Novella NE2000 (1987), 16-bit ISA, top-down. Sources: Novell NE2000
    photos (a long 16-bit card, the square National 8390 controller, the
    PROM, rows of support chips, BNC and AUI on the bracket). Landmarks: the
    long card with its split 16-bit fingers, the big square controller in
    its socket, the rows of chips, the BNC and AUI."""
    ic = Icon()
    card(ic, 24, 32, 106, 90, "pcbg", 3)
    bracket(ic, 20, 34, 90)
    bnc(ic, 26, 44)
    aui(ic, 21, 60)
    fingers(ic, 36, 70, 90)
    fingers(ic, 76, 100, 90)
    bevel(ic, 34, 40, 58, 64, "drvbeige", 2)                   # PLCC socket
    bevel(ic, 37, 43, 55, 61, "chipb", 3)                      # DP8390
    for r in range(3):
        for i in range(5):
            chip(ic, 64 + i * 8, 38 + r * 14, 5, 9, under="pcbg")
    for i in range(3):
        chip(ic, 34 + i * 9, 70, 6, 12, under="pcbg")
    return finish(ic, [], [(25, 33), (26, 33), (35, 41)], sheen_min=150)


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
    """Lucid Orinoco (1999), the PC Card on its PCI adapter, top-down.
    Sources: Lucent/Agere Orinoco PCI photos (a PCI bridge card with a slot
    at the bracket; the silver Orinoco PC Card slid in through it, its dark
    antenna cap sticking out). Landmarks: the PCI card, the silver PC Card
    lying across it, the dark grey antenna cap past the bracket."""
    ic = Icon()
    card(ic, 30, 36, 104, 88, "mask70", 3)
    bracket(ic, 26, 38, 88)
    pci_fingers(ic, 46, 96, 88)
    for i in range(3):
        chip(ic, 84, 42 + i * 12, 12, 8)
    cast(ic, 32, 44, 80, 80, "mask70", 0, 3)
    bevel(ic, 32, 44, 80, 80, "silver", 3)                     # PC Card
    bevel(ic, 38, 50, 74, 74, "silver", 4)
    cast(ic, 18, 46, 32, 78, "mask70", 0, 3)
    bevel(ic, 18, 46, 32, 78, "keycap", 2)                     # antenna cap
    for y in range(50, 75, 3):
        ic.put(21, y, "keycap", 4)
    return finish(ic, [((38, 50, 74, 74), lambda p: sum(p) > 400, 2, 10)], [(19, 47), (20, 47), (39, 51)], sheen_min=150)


def wmp54g():
    """Blinksys WMP54G (2003), 54 Mbit/s Wi-Fi, PCI, top-down. Sources:
    Linksys WMP54G photos (a short PCI card with a metal RF shield over the
    radio, the controller, and a black screw-on antenna at the bracket).
    Landmarks: the short card, the bright metal RF shield, the black antenna
    lying flat off the bracket, a lamp. FLAG: board colour."""
    ic = Icon()
    card(ic, 40, 38, 104, 86, "pblue", 3)
    bracket(ic, 36, 40, 86)
    pci_fingers(ic, 54, 98, 86)
    cast(ic, 48, 44, 80, 74, "mask70", 0, 2)
    bevel(ic, 48, 44, 80, 74, "steel", 4)                      # RF shield
    for x in range(50, 79, 4):
        ic.put(x, 46, "steel", 6)
    chip(ic, 86, 48, 12, 12, under="pblue")
    led(ic, 90, 72, "lime")
    bevel(ic, 34, 48, 40, 56, "steel", 3)                      # antenna base
    cast(ic, 18, 50, 36, 54, "mask70", 0, 2)
    for x in range(18, 36):                                    # antenna
        ic.put(x, 50, "black", 4)
        ic.put(x, 51, "black", 2)
        ic.put(x, 52, "black", 1)
    bevel(ic, 18, 49, 22, 54, "black", 3)
    return finish(ic, [], [(41, 39), (42, 39), (49, 45)], sheen_min=150)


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
}

# Expansion cards and memory boards in this file get the same sleek card
# proportions as the graphics cards (owner, Dec 9).
MIXED_CARDS = {
    "single": ["n-80103a", "n-micromodem", "m-4mcd", "m-16mcs", "s-echo2", "s-mockingboard",
               "n-3c501", "n-tokenring", "n-ne2000", "n-pro1000", "n-orinoco", "n-wmp54g",
               "m-cpq4", "m-cpq8"],
    "short": ["n-3c509", "n-3c595", "m-cpq1", "m-cpq2"],
}
# the bus of each bracket card here (benchParts.js), for the edge-connector
# rule in icon_gpus_topdown.py; S-100 and Apple II cards keep their rows
MIXED_BUS = {
    "n-3c501": "isa8", "n-tokenring": "isa8", "n-ne2000": "isa16", "n-3c509": "isa16",
    "n-3c595": "pci", "n-pro1000": "pci", "n-orinoco": "pci", "n-wmp54g": "pci",
}
for _kind, _ids in MIXED_CARDS.items():
    for _id in _ids:
        _fn = ICONS["bench/" + _id]
        if _id in MIXED_BUS:
            _fn = bus_rule(_fn, MIXED_BUS[_id])
        ICONS["bench/" + _id] = sleek(_fn, _kind)


def main(root, only=None):
    for name, fn in ICONS.items():
        if only and name not in only:
            continue
        save_small(fn(), os.path.join(root, f"{name}.png"))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "public", "icons"))
