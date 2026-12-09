#!/usr/bin/env python3
"""CPU icons, straight top-down, test batch (owner, Dec 9, 2026).

The first run of the flat top-down camera on processors, to see how the
boards' SotN pipeline handles them before all 88 CPUs are redone: nine
chips across the package types (ceramic and plastic DIP, PLCC, ceramic
PGA, the slot cartridge, Socket A and LGA775). Same rules as the boards
(docs/game-rules.md, "Camera and framing"): planar top-down, the object
inside x/y 18-110, warm key light from the top left with a cool rim on the
lower-right edges, 48-64 colours, no text or logos, and landmarks (pin 1,
the notch, the package, the lid or heat spreader) that read at 64 px and
in the bench list's 1.4x crop. Highlights top out at warm white #FDFBF7,
never pure white.

Test batch approved Dec 9 (owner: the "approved top-down CPU standard").
Batch 1 (1974-1984) signed off as-is Dec 9, with the glint kept off new
dark plastic (sheen_min). Batch 2 (1985-1992) v2 (owner, Dec 9): 68030 top
side up with its gold lid, Cx486DLC on charcoal, 386SX and Am386 bare,
ARM2 on a blue carrier in a tan socket, 68040 with a lighter cap; signed
off as-is Dec 9, with the GPU starter pass v2. Batches 3 (1992-1995) and
4 (1996-1998) signed off as-is Dec 9 (the K6 and C6 kept as drawn).
Batch 5 (1999-2005) signed off as-is Dec 9 (c-a64 and c-x2 kept as
drawn). From Dec 9 the rest go out in 5-category mixed batches (CPUs,
cards, storage, memory and one more kind), oldest first in each kind;
batch A adds the two 1998 Socket 7 chips batch 4 left out (MII, mP6).
Batch A signed off as-is Dec 9. Batch B (9 a kind, 2005-2010): c-dual to
c-1100t; c-1100t is drawn turned over to its pins, so c-3950x (also pins
in the old notes) must get another view when it comes, and c-1800x must
not repeat c-a64's lidded square.
The pin-placement rule (owner, Dec 9) is part of the Master Art Rulebook
at the end of this header.
The rest follow oldest first, nine at a time. Never re-run
icon_batch3b_cpus.py over these: it would overwrite them.

Usage: python3 scripts/art/icon_cpus_topdown.py [public/icons root] [names]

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
from icon_batch1 import cap_colours  # noqa: E402
from icon_batch3b_boards import bevel, cast, deep, fan_round, fill, light, shine  # noqa: E402
from shrink_icons import save_small  # noqa: E402

R.update({
    # purple-grey ceramic (the C8086's side-brazed package)
    "cerpur": [(30, 22, 40), (58, 46, 72), (92, 78, 104), (128, 114, 134), (166, 152, 166), (204, 192, 198)],
    # the green organic substrate under an LGA775 heat spreader
    "subgrn": [(6, 22, 14), (12, 40, 24), (22, 62, 36), (36, 88, 50), (60, 120, 70), (100, 160, 104)],
    # the SECC cartridge's dark grey shell
    "secc": [(8, 8, 12), (18, 18, 24), (30, 30, 38), (46, 46, 56), (66, 66, 78), (96, 96, 110)],
    # a small iridescent hologram (no picture, just the colour shift)
    "holo": [(60, 30, 90), (40, 110, 170), (80, 190, 170), (220, 200, 90), (250, 236, 200)],
})

WARM_WHITE = (0xFD, 0xFB, 0xF7)


GROUND = {(13, 14, 32), (7, 8, 20)}
POOL = [(15, 17, 37), (18, 21, 44), (21, 26, 52), (25, 31, 61), (30, 37, 72)]  # cool bounce
CONTACT = [(5, 5, 14), (9, 10, 24)]                        # soft contact shadow
BAYER4 = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]


_PRE = []


def with_detail(fn, detail):
    """Batch D (owner, Dec 9: Dark Hero craft): draw an extra layer of
    true-to-the-part detail (caps, chokes, screws, grain, grooves) on the
    icon just before it is lit and finished. Only batch D icons use it,
    so the approved icons are untouched."""
    def run():
        _PRE.append(detail)
        try:
            return fn()
        finally:
            if _PRE and _PRE[-1] is detail:
                _PRE.pop()
    run.__name__ = getattr(fn, "__name__", "detail")
    return run


def finish(ic, shines=(), specs=(), sheen_min=0):
    """Light the icon, then the touches that make the SotN look on a small
    part: diagonal shine bands on polished metal and glossy plastic, a cool
    bounce pool on the ground off the lower-right edges (the key light is
    warm from the top left), warm-white glints, a 64-colour cap, and no
    pure white anywhere (#FDFBF7 at most)."""
    if _PRE:                                                  # batch D detail layer (with_detail)
        _PRE[-1](ic)
    if hasattr(ic, "map_pt"):                                 # a card drawn to sleek proportions
        shines = [((*ic.map_pt(b[0], b[1]), *ic.map_pt(b[2], b[3])), *rest) for (b, *rest) in shines]
        specs = [ic.map_pt(x, y) for (x, y) in specs]
    im = light(ic).convert("RGB")
    for box, test, width, gap in shines:
        shine(im, box, test, width, gap)
    px = im.load()
    pts = [(x, y) for y in range(im.height) for x in range(im.width) if px[x, y] not in GROUND]
    x1 = max(p[0] for p in pts)
    y1 = max(p[1] for p in pts)
    x0 = min(p[0] for p in pts)
    y0 = min(p[1] for p in pts)
    solid = set(pts)
    # a faint sheen on the lit half of the part: sparse diagonal glints a
    # ninth of the way to warm white, so flat faces pick up the SotN polish
    # without reading as stripes (skipped on near-black plastic, where any
    # glint reads as a stripe)
    for (x, y) in pts:
        lit = (x - x0) + (y - y0) < ((x1 - x0) + (y1 - y0)) * 0.55
        if lit and (x + y) % 9 == 0 and BAYER4[y % 4][x % 4] < 12 and sum(px[x, y]) >= sheen_min:
            r, g, b = px[x, y]
            px[x, y] = (r + (253 - r) // 9, g + (251 - g) // 9, b + (247 - b) // 9)
    cx, cy = (x0 + x1) / 2 + 5, (y0 + y1) / 2 + 5
    rx, ry = (x1 - x0) / 2 + 3, (y1 - y0) / 2 + 3
    for y in range(17, 111):                                  # inside the safe zone
        for x in range(17, 111):
            if (x, y) in solid:
                continue
            near = min((k for k in (1, 2, 3) if (x - k, y - k) in solid), default=0)
            if near:                                          # contact shadow
                px[x, y] = CONTACT[0 if near == 1 else 1] if (near < 3 or (x + y) % 2) else px[x, y]
                continue
            d = ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2
            if d >= 1:
                continue
            level = (1 - d) * 5 + BAYER4[y % 4][x % 4] / 16 - 0.5
            if level >= 0.5:
                px[x, y] = POOL[min(4, int(level))]
    for (x, y) in specs:
        px[x, y] = WARM_WHITE
    im = cap_colours(im, 64)
    px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b = px[x, y][:3]
            if r >= 250 and g >= 250 and b >= 250:
                px[x, y] = WARM_WHITE
    return im


def dip(ic, body, legs, lid=None, seal=None, top=24, bottom=104, x0=46, x1=82, dimple=True, n=20, lid_inset=24):
    """A 40-pin DIP lying flat, top-down: twenty legs down each side, the
    pin-1 notch at the top end, the pin-1 dot, and (ceramic parts) a lid or
    the glass seal line of a CERDIP."""
    cast(ic, x0 - 3, top, x1 + 3, bottom, "mask70", 0, 3)
    pitch = (bottom - top - 4) / n
    for i in range(n):                                        # the legs
        y = round(top + 3 + i * pitch)
        for x in (x0 - 4, x0 - 3, x0 - 2):
            ic.put(x, y, legs, 4 if x == x0 - 4 else 3)
            ic.put(x, y + 1, legs, 2)
        for x in (x1 + 1, x1 + 2, x1 + 3):
            ic.put(x, y, legs, 3 if x == x1 + 3 else 2)
            ic.put(x, y + 1, legs, 1)
    bevel(ic, x0, top, x1, bottom, body, 3)
    mid = (x0 + x1) // 2
    for dx in range(-3, 4):                                   # pin-1 notch, top end
        for dy in range(0, 3 - abs(dx) // 2):
            ic.put(mid + dx, top + dy, "mask70", 0)
    if seal:                                                  # CERDIP glass seal lines
        for y in range(top + 2, bottom - 1):
            for x in (x0 + 2, x0 + 3):
                ic.put(x, y, seal, 3 if x == x0 + 2 else 1)
            for x in (x1 - 4, x1 - 3):
                ic.put(x, y, seal, 2 if x == x1 - 4 else 0)
    if lid:
        cast(ic, x0 + 7, top + lid_inset, x1 - 7, bottom - lid_inset, body, 0)
        bevel(ic, x0 + 7, top + lid_inset, x1 - 7, bottom - lid_inset, lid, 3)
    if dimple:                                                # pin-1 dot
        bevel(ic, x0 + 3, top + 5, x0 + 7, top + 9, body, 0)


def c8080():
    """8080 (1974), the C8080A in its side-brazed ivory ceramic DIP, top-down.
    Sources: the sourced notes in icon_batch3b_cpus.py (side-brazed warm
    ivory ceramic DIP40, a dark seal line, gold lid, gold leads); Intel
    8080 photos. Landmarks: the long DIP, the gold lid, the dark seal
    lines, gold legs, the pin-1 notch and dot. FLAG: exact ceramic tint."""
    ic = Icon()
    dip(ic, "ivory", "gold", lid="gold", seal="chipb")
    return finish(ic, [((53, 48, 76, 82), lambda p: p[0] > 150 and p[2] < 150, 2, 7)], [(54, 49), (55, 49), (54, 50)])


def c6502():
    """6502 (1975), the first "MCS" 6502 in white ceramic, top-down. Sources:
    the sourced notes in icon_batch3b_cpus.py (white ceramic DIP40, plain
    top); MOS 6502 photos. Landmarks: the plain white body with no lid or
    seal line, tinned legs, the notch and pin-1 dot."""
    ic = Icon()
    dip(ic, "offwhite", "tinned")
    return finish(ic, [((47, 25, 82, 104), lambda p: sum(p) > 240, 2, 14)], [(47, 25), (48, 25), (47, 26)])


def cz80():
    """Z80 (1976) in black plastic, top-down. Sources: the sourced notes in
    icon_batch3b_cpus.py (black plastic DIP40, tinned leads); Zilog Z80
    photos. Landmarks: the black moulded body with its two ejector-pin
    circles, tinned legs, the notch and pin-1 dot. No markings."""
    ic = Icon()
    dip(ic, "chipb", "tinned")
    for cy in (38, 84):                                       # moulding marks
        bevel(ic, 59, cy, 69, cy + 8, "chipb", 1)
    return finish(ic, [], [(47, 25), (48, 25)])


def c8088():
    """8088 (1979) as in the IBM PC, in a CERDIP, top-down. Sources: the
    sourced notes in icon_batch3b_cpus.py (CERDIP40: ivory ceramic halves
    with the darker glass seal line, no lid); Intel 8088 photos. Landmarks:
    the ivory body, the dark seal lines down both sides, tinned legs, the
    notch and pin-1 dot. FLAG: exact tint."""
    ic = Icon()
    dip(ic, "cer", "tinned", seal="chipb")
    return finish(ic, [], [(48, 26), (49, 26)])


def c286():
    """80286 (1982) in a 68-lead PLCC, top-down. Sources: Intel 80286
    photos (PLCC-68 plastic, also PGA and LCC ceramic). Landmarks: the
    square black body, J-leads on all four sides, the chamfered pin-1
    corner and dot. FLAG: PLCC over the ceramic PGA."""
    ic = Icon()
    x0, y0, s = 34, 34, 60
    cast(ic, x0 - 3, y0 - 3, x0 + s + 3, y0 + s + 3, "mask70", 0, 3)
    for i in range(17):                                       # 17 leads a side
        p = x0 + 4 + i * 3
        for d in (1, 2, 3):
            ic.put(p, y0 - d, "tinned", 4 - d)
            ic.put(p, y0 + s + d - 1, "tinned", 3 - d // 2)
            ic.put(x0 - d, p, "tinned", 4 - d)
            ic.put(x0 + s + d - 1, p, "tinned", 3 - d // 2)
    bevel(ic, x0, y0, x0 + s, y0 + s, "chipb", 3)
    for d in range(6):                                        # chamfered pin-1 corner
        for k in range(6 - d):
            ic.put(x0 + d, y0 + k, "mask70", 0)
    bevel(ic, x0 + 8, y0 + 8, x0 + 13, y0 + 13, "chipb", 0)  # pin-1 dot
    bevel(ic, x0 + 22, y0 + 22, x0 + s - 22, y0 + s - 22, "chipb", 4)  # mould gate
    return finish(ic, [], [(41, 35), (42, 35), (35, 41)])


def c486():
    """486 (1989) ceramic PGA, shown pin side up, top-down. Sources: Intel
    i486 photos (168-pin ceramic PGA; the gold lid over the die cavity sits
    in the middle of the pin side, ringed by rows of gold pins). Landmarks:
    the ceramic square, three rings of gold pins, the gold cavity lid, the
    pin-1 corner. FLAG: pin side shown because the top side is plain
    ceramic with only printing, which the no-text rule removes."""
    ic = Icon()
    x0, y0, s = 24, 24, 80
    cast(ic, x0, y0, x0 + s, y0 + s, "mask70", 0, 3)
    bevel(ic, x0, y0, x0 + s, y0 + s, "cer", 3)
    for ring in range(3):                                     # three rings of pins
        a, b = x0 + 5 + ring * 6, x0 + s - 6 - ring * 6
        for p in range(a, b + 1, 4):
            for (x, y) in ((p, a), (p, b), (a, p), (b, p)):
                ic.put(x, y, "gold", 4)
                ic.put(x + 1, y + 1, "gold", 1)
    bevel(ic, x0 + 25, y0 + 25, x0 + s - 25, y0 + s - 25, "gold", 3)  # cavity lid
    for d in range(5):                                        # pin-1 corner key
        ic.put(x0 + 2 + d, y0 + 2, "gold", 3)
        ic.put(x0 + 2, y0 + 2 + d, "gold", 3)
    return finish(ic, [((49, 49, 79, 79), lambda p: p[0] > 150 and p[2] < 150, 2, 7), ((24, 24, 104, 104), lambda p: p[0] > 200 and p[2] > 180, 2, 18)], [(50, 50), (51, 50), (50, 51), (25, 25)])


def cp2():
    """Pentium II (1997) SECC cartridge lying flat, top-down. Sources:
    Intel SECC photos (a black plastic shell about 14 x 6.5 cm, the gold
    edge connector along one long side with its key notch, a hologram
    patch, latch holes at the top corners). Landmarks: the long dark
    shell, its moulded ridge, the gold fingers and key, the hologram
    patch, the latch holes. FLAG: hologram drawn as a plain colour shift,
    no picture."""
    ic = Icon()
    x0, y0, x1, y1 = 20, 36, 106, 86
    cast(ic, x0, y0, x1, y1 + 6, "mask70", 0, 3)
    bevel(ic, x0, y0, x1, y1, "secc", 3)
    bevel(ic, x0 + 4, y0 + 4, x1 - 4, y0 + 10, "secc", 4)    # moulded ridge
    for x in range(x0 + 6, x1 - 6):                           # gold edge fingers
        if x in range(x0 + 52, x0 + 56):
            continue                                          # key notch
        ic.put(x, y1, "gold", 3 if x % 2 else 1)
        ic.put(x, y1 + 1, "gold", 4 if x % 2 else 2)
        ic.put(x, y1 + 2, "gold", 2 if x % 2 else 0)
    for cx in (x0 + 4, x1 - 9):                               # latch holes
        bevel(ic, cx, y0 + 16, cx + 5, y0 + 21, "mask70", 0)
    for y in range(y0 + 24, y0 + 38):                         # hologram patch
        for x in range(x0 + 60, x0 + 76):
            ic.put(x, y, "holo", ((x + y) // 3) % 5)
    return finish(ic, [], [(21, 37), (22, 37), (80, 60)])


def ctbird():
    """Athlon Thunderbird (2000), Socket A, top-down. Sources: the sourced
    notes in icon_batch3b_cpus.py (brown ceramic Socket A package, bare die,
    four pads, bridge dots); AMD Thunderbird photos (ceramic Socket A package; the bare die in the middle
    with four foam pads at the corners; the L1 bridges near the die; a
    pin-1 marker at one corner). Landmarks: the ceramic square, the dark
    bare die, the four foam pads, the gold bridge dots, the pin-1 corner.
    FLAG: package tint."""
    ic = Icon()
    x0, y0, s = 24, 24, 80
    cast(ic, x0, y0, x0 + s, y0 + s, "mask70", 0, 3)
    bevel(ic, x0, y0, x0 + s, y0 + s, "brownp", 3)
    for px, py in ((10, 10), (s - 16, 10), (10, s - 16), (s - 16, s - 16)):
        bevel(ic, x0 + px, y0 + py, x0 + px + 6, y0 + py + 6, "foam", 2)
    bevel(ic, x0 + 30, y0 + 32, x0 + 50, y0 + 48, "pblue", 1)  # bare die
    bevel(ic, x0 + 32, y0 + 34, x0 + 48, y0 + 46, "pblue", 2)
    for i in range(8):                                        # L1 bridges
        ic.put(x0 + 31 + i * 2, y0 + 28, "gold", 4)
        ic.put(x0 + 31 + i * 2, y0 + 27, "gold", 2)
    for d in range(6):                                        # pin-1 triangle
        for k in range(6 - d):
            ic.put(x0 + 3 + d, y0 + s - 4 - k, "gold", 3)
    return finish(ic, [((54, 56, 74, 72), lambda p: p[2] > 80, 1, 6)], [(25, 25), (26, 25), (25, 26), (55, 57)])


def ce6600():
    """Core 2 Duo E6600 (2006), LGA775, top-down. Sources: Intel LGA775
    photos (a green organic substrate with two key notches on opposite
    edges; the nickel heat spreader with rounded corners; a gold pin-1
    triangle at one corner). Landmarks: the green square, the two notches,
    the large silver spreader with its lit top edge, the gold triangle."""
    ic = Icon()
    x0, y0, s = 24, 24, 80
    cast(ic, x0, y0, x0 + s, y0 + s, "mask70", 0, 3)
    bevel(ic, x0, y0, x0 + s, y0 + s, "subgrn", 3)
    for x0n in (x0, x0 + s - 4):                              # notches left and right
        fill(ic, x0n, y0 + 24, x0n + 4, y0 + 30, "mask70", 0)
    bevel(ic, x0 + 10, y0 + 10, x0 + s - 10, y0 + s - 10, "alu", 4)  # heat spreader
    for (cx, cy) in ((10, 10), (s - 11, 10), (10, s - 11), (s - 11, s - 11)):
        ic.put(x0 + cx, y0 + cy, "subgrn", 3)                  # rounded corners
    for d in range(6):                                        # pin-1 triangle
        for k in range(6 - d):
            ic.put(x0 + 3 + d, y0 + s - 4 - k, "gold", 3)
    return finish(ic, [((34, 34, 94, 94), lambda p: abs(p[0] - p[2]) < 40 and sum(p) > 300, 2, 14)], [(35, 35), (36, 35), (35, 36), (37, 35)])


# ------------------------------------------------- batch 1 (1974-1984)
def dip_socket(ic, x0, y0, x1, y1, m, contact, turned):
    """The socket under a DIP: its frame, and its contacts showing past the
    chip's legs: round gold holes for a turned-pin socket, flat tinned
    wipers for a cheap stamped one."""
    cast(ic, x0, y0, x1, y1, "mask70", 0, 3)
    bevel(ic, x0, y0, x1, y1, m, 3)
    fill(ic, x0 + 8, y0 + 4, x1 - 8, y1 - 4, m, 0)            # the open middle
    pitch = (y1 - y0 - 8) / 20
    for i in range(20):
        y = round(y0 + 5 + i * pitch)
        for x in (x0 + 2, x1 - 4):
            if turned:
                bevel(ic, x, y, x + 3, y + 3, contact, 3)
                ic.put(x + 1, y + 1, contact, 0)
            else:
                fill(ic, x, y, x + 3, y + 2, contact, 3)


def c6800():
    """MC6800 (1974) in ivory ceramic, top-down. Sources: the sourced notes in
    icon_batch3b_cpus.py (ivory ceramic DIP40, a smaller gold lid); Motorola
    MC6800 photos. Landmarks: the ivory DIP, the small square gold lid, gold
    legs, the notch and pin-1 dot; no seal lines, so it reads apart from
    the 8080. FLAG: exact tint."""
    ic = Icon()
    dip(ic, "ivory", "gold", lid="gold", lid_inset=30)
    return finish(ic, [((53, 54, 76, 76), lambda p: p[0] > 150 and p[2] < 150, 2, 7)], [(54, 55), (55, 55)], sheen_min=150)


def ctms9900():
    """TMS9900 (1976), the 64-pin ceramic DIP, top-down. Sources: the sourced
    notes in icon_batch3b_cpus.py (a 64-pin, 0.9 in wide ceramic DIP, gold
    pins, gold lid; white ceramic was the rare one, so it is drawn dark);
    TI TMS9900 photos. Landmarks: the wide dark body, thirty-two gold legs a
    side, the gold lid, the notch. FLAG: body colour."""
    ic = Icon()
    dip(ic, "bake", "gold", lid="gold", top=19, bottom=105, x0=40, x1=88, n=32, lid_inset=30)
    return finish(ic, [((48, 50, 80, 80), lambda p: p[0] > 150 and p[2] < 150, 2, 7)], [(41, 20), (42, 20)], sheen_min=150)


def c8086():
    """8086 (1978) in a side-brazed purple-grey ceramic DIP, top-down.
    Sources: the sourced notes in icon_batch3b_cpus.py (side-brazed ceramic
    DIP40, gold lid); Intel C8086 photos (the purple-grey ceramic with the
    gold lid). Landmarks: the purple-grey body, the gold lid, the gold
    brazing pads along both long edges, gold legs, the notch. FLAG: tint
    (purple-grey here so it reads apart from the ivory 8080)."""
    ic = Icon()
    dip(ic, "cerpur", "gold", lid="gold")
    for i in range(20):                                       # brazed pads on the edges
        y = round(24 + 3 + i * 3.8)
        ic.put(47, y, "gold", 4)
        ic.put(80, y, "gold", 2)
    return finish(ic, [((53, 48, 76, 82), lambda p: p[0] > 150 and p[2] < 150, 2, 7)], [(54, 49), (55, 49)], sheen_min=150)


def c6809():
    """MC6809 (1978) in black plastic, in a turned-pin socket, top-down.
    Sources: the sourced notes in icon_batch3b_cpus.py (black plastic DIP40,
    drawn in a turned-pin socket so it reads apart from the Z80; ceramic
    also existed). Landmarks: the black DIP, the socket frame round it with
    its round gold contacts, the notch. FLAG: package."""
    ic = Icon()
    dip_socket(ic, 40, 20, 88, 106, "panel", "gold", True)
    dip(ic, "chipb", "tinned")
    return finish(ic, [], [(47, 25), (48, 25), (41, 21)], sheen_min=150)


def c68000():
    """MC68000 (1979), the long white ceramic DIP64, top-down. Sources: the
    sourced notes in icon_batch3b_cpus.py (white ceramic DIP64 with the gold
    cover); Motorola MC68000 photos. Landmarks: the longest body of the set,
    thirty-two legs a side, the long gold cover, the notch."""
    ic = Icon()
    dip(ic, "offwhite", "gold", lid="gold", top=19, bottom=105, x0=42, x1=86, n=32, lid_inset=22)
    return finish(ic, [((50, 40, 78, 88), lambda p: p[0] > 150 and p[2] < 150, 2, 7)], [(43, 19), (44, 19)], sheen_min=150)


def c6510():
    """6510 (1982), the Commodore 64's processor, soldered on its board,
    top-down. Sources: the sourced notes in icon_batch3b_cpus.py (black
    plastic DIP40 soldered on a strip of the green board, owner, Dec 8).
    Landmarks: the green board strip behind it, the black DIP, the solder
    fillets at each leg, the notch."""
    ic = Icon()
    cast(ic, 30, 19, 98, 106, "mask70", 0, 3)
    bevel(ic, 30, 19, 98, 106, "mask70", 3)                   # board strip
    for y in range(22, 104, 6):                               # traces off the legs
        for x in range(32, 40):
            ic.put(x, y, "mask70", 5)
        for x in range(88, 96):
            ic.put(x, y, "mask70", 5)
    dip(ic, "chipb", "tinned")
    for i in range(20):                                       # solder fillets
        y = round(24 + 3 + i * 3.8)
        ic.put(41, y, "silver", 4)
        ic.put(86, y, "silver", 3)
    return finish(ic, [], [(47, 25), (48, 25), (31, 19)], sheen_min=150)


def cv20():
    """NEC V20 (1982) in black plastic, in a stamped DIP socket, top-down.
    Sources: the sourced notes in icon_batch3b_cpus.py (black plastic DIP40,
    drawn sitting in a DIP socket: it was sold as a drop-in swap for the
    8088). Landmarks: the tan socket frame with its flat tinned wipers, the
    black DIP, the notch; a stamped socket, not the 6809's turned-pin one."""
    ic = Icon()
    dip_socket(ic, 40, 20, 88, 106, "beige", "tinned", False)
    dip(ic, "chipb", "tinned")
    return finish(ic, [], [(47, 25), (48, 25), (41, 21)], sheen_min=150)


def c68020():
    """MC68020 (1984), the 114-pin ceramic PGA, gold top up, top-down.
    Sources: the sourced notes in icon_batch3b_cpus.py (114-pin ceramic PGA
    with the gold top); Motorola MC68020 photos. Landmarks: the ceramic
    square, the big gold lid, the chamfered pin-1 corner. Top side up, so
    it reads apart from the 486 (pin side)."""
    ic = Icon()
    x0, y0, s = 28, 28, 72
    cast(ic, x0, y0, x0 + s, y0 + s, "mask70", 0, 3)
    bevel(ic, x0, y0, x0 + s, y0 + s, "cer", 3)
    for d in range(7):                                        # chamfered pin-1 corner
        for k in range(7 - d):
            ic.put(x0 + d, y0 + k, "mask70", 0)
    cast(ic, x0 + 14, y0 + 14, x0 + s - 14, y0 + s - 14, "cer", 0)
    bevel(ic, x0 + 14, y0 + 14, x0 + s - 14, y0 + s - 14, "gold", 3)
    return finish(ic, [((42, 42, 86, 86), lambda p: p[0] > 150 and p[2] < 150, 2, 7)], [(43, 43), (44, 43), (43, 44), (36, 29)], sheen_min=150)


def c65c816():
    """W65C816 (1984) in a 44-pin PLCC, top-down. Sources: the sourced notes in
    icon_batch3b_cpus.py (44-pin PLCC; the Apple IIGS part's package not
    confirmed); WDC data sheet (the 65C816 in DIP40 and PLCC44). Landmarks:
    a small black square, eleven J-leads a side, the chamfered pin-1 corner
    and dot, in a tan PLCC socket with its keyed corner; smaller than the
    286's 68-lead carrier. FLAG: package, and the socket."""
    ic = Icon()
    x0, y0, s = 38, 38, 52
    cast(ic, x0 - 9, y0 - 9, x0 + s + 9, y0 + s + 9, "mask70", 0, 3)
    bevel(ic, x0 - 9, y0 - 9, x0 + s + 9, y0 + s + 9, "beige", 3)   # PLCC socket
    fill(ic, x0 - 5, y0 - 5, x0 + s + 5, y0 + s + 5, "beige", 0)
    for d in range(8):                                        # its keyed corner
        for k in range(8 - d):
            ic.put(x0 - 9 + d, y0 - 9 + k, "mask70", 0)
    for i in range(11):
        p = x0 + 5 + i * 4
        for d in (1, 2, 3):
            ic.put(p, y0 - d, "tinned", 4 - d)
            ic.put(p + 1, y0 - d, "tinned", 3 - d // 2)
            ic.put(p, y0 + s + d - 1, "tinned", 3 - d // 2)
            ic.put(x0 - d, p, "tinned", 4 - d)
            ic.put(x0 - d, p + 1, "tinned", 3 - d // 2)
            ic.put(x0 + s + d - 1, p, "tinned", 3 - d // 2)
    bevel(ic, x0, y0, x0 + s, y0 + s, "chipb", 3)
    for d in range(5):
        for k in range(5 - d):
            ic.put(x0 + d, y0 + k, "mask70", 0)
    bevel(ic, x0 + 7, y0 + 7, x0 + 11, y0 + 11, "chipb", 0)
    bevel(ic, x0 + 20, y0 + 20, x0 + 32, y0 + 32, "chipb", 4)  # mould gate
    return finish(ic, [], [(44, 39), (45, 39), (39, 44)], sheen_min=150)


# ------------------------------------------------- batch 2 (1985-1992)
def board_patch(ic, x0, y0, x1, y1):
    """A slice of green board under a soldered chip, with its traces."""
    cast(ic, x0, y0, x1, y1, "mask70", 0, 3)
    bevel(ic, x0, y0, x1, y1, "mask70", 3)
    for y in range(y0 + 4, y1 - 2, 5):
        for x in range(x0 + 2, x0 + 7):
            ic.put(x, y, "mask70", 5)
        for x in range(x1 - 7, x1 - 2):
            ic.put(x, y, "mask70", 5)


def qfp(ic, x0, y0, w, h, nw, nh, body="chipb", lead=4):
    """A plastic quad flat pack: gull-wing leads out of all four sides,
    longer and finer than a PLCC's J-leads, and a cut pin-1 corner with
    its dot."""
    cast(ic, x0 - lead, y0 - lead, x0 + w + lead, y0 + h + lead, "mask70", 0, 3)
    for i in range(nw):
        x = x0 + 3 + round(i * (w - 6) / max(1, nw - 1))
        for d in range(1, lead + 1):
            ic.put(x, y0 - d, "tinned", 4 if d > 1 else 2)
            ic.put(x, y0 + h + d - 1, "tinned", 3 if d > 1 else 1)
    for i in range(nh):
        y = y0 + 3 + round(i * (h - 6) / max(1, nh - 1))
        for d in range(1, lead + 1):
            ic.put(x0 - d, y, "tinned", 4 if d > 1 else 2)
            ic.put(x0 + w + d - 1, y, "tinned", 3 if d > 1 else 1)
    bevel(ic, x0, y0, x0 + w, y0 + h, body, 3)
    for d in range(4):
        for k in range(4 - d):
            ic.put(x0 + d, y0 + k, "mask70", 0)
    bevel(ic, x0 + 5, y0 + 5, x0 + 9, y0 + 9, body, 0)


def pin_side(ic, x0, y0, s, rings, body="cer", lid=False, full=False):
    """A ceramic PGA shown pin side up: rings of gold pins (or a full grid),
    an optional gold cavity lid, a pin-1 key in the corner."""
    cast(ic, x0, y0, x0 + s, y0 + s, "mask70", 0, 3)
    bevel(ic, x0, y0, x0 + s, y0 + s, body, 3)
    a0, a1 = x0 + 5, x0 + s - 6
    for y in range(a0, a1 + 1, 4):
        for x in range(a0, a1 + 1, 4):
            ring = min(x - a0, a1 - x, y - a0, a1 - y) // 4
            if full or ring < rings:
                ic.put(x, y, "gold", 4)
                ic.put(x + 1, y + 1, "gold", 1)
    if lid:
        q = s // 3
        bevel(ic, x0 + q, y0 + q, x0 + s - q, y0 + s - q, "gold", 3)
    for d in range(5):
        ic.put(x0 + 2 + d, y0 + 2, "gold", 3)
        ic.put(x0 + 2, y0 + 2 + d, "gold", 3)


def c386():
    """386DX (1985), the 132-pin ceramic PGA, cavity down, in its black
    socket, top-down. Sources: the sourced notes in icon_batch3b_cpus.py
    (132-pin ceramic PGA, cavity down so the top is plain ceramic, in a
    black PGA socket on the board). Landmarks: the black socket frame with
    its rows of holes showing round the chip, the plain ceramic top, the
    cut pin-1 corner."""
    ic = Icon()
    x0, y0, s = 22, 22, 84
    cast(ic, x0, y0, x0 + s, y0 + s, "mask70", 0, 3)
    bevel(ic, x0, y0, x0 + s, y0 + s, "panel", 3)               # the socket
    for y in range(y0 + 3, y0 + s - 2, 4):
        for x in range(x0 + 3, x0 + s - 2, 4):
            if min(x - x0, x0 + s - x, y - y0, y0 + s - y) < 9:
                ic.put(x, y, "panel", 0)
    c = 9
    bevel(ic, x0 + c, y0 + c, x0 + s - c, y0 + s - c, "cer", 3)  # the chip
    for d in range(6):
        for k in range(6 - d):
            ic.put(x0 + c + d, y0 + c + k, "panel", 1)
    bevel(ic, x0 + c + 26, y0 + c + 26, x0 + s - c - 26, y0 + s - c - 26, "cer", 4)
    return finish(ic, [((31, 31, 99, 99), lambda p: sum(p) > 300, 2, 16)], [(32, 38), (33, 38), (38, 32)], sheen_min=150)


def c8502():
    """8502 (1985), the Commodore 128's processor, in its socket on the
    board, top-down. Sources: the sourced notes in icon_batch3b_cpus.py
    (plain black plastic DIP40, no heatsink, owner Dec 8, in its socket on
    the board). Landmarks: the green board strip, the black socket with its
    contacts, the black DIP, the notch; socketed, where the 6510 is
    soldered."""
    ic = Icon()
    board_patch(ic, 30, 19, 98, 106)
    dip_socket(ic, 40, 21, 88, 105, "panel", "tinned", False)
    dip(ic, "chipb", "tinned")
    return finish(ic, [], [(47, 25), (48, 25), (31, 20)], sheen_min=150)


def carm2():
    """ARM2 (1986), the VLSI VL86C010 in an 84-pin PLCC, top-down (v2).
    Sources: the sourced notes in icon_batch3b_cpus.py (84-pin plastic
    PLCC). Landmarks: a large black square with twenty-one J-leads a side,
    the chamfered pin-1 corner and dot, seated in a tan PLCC socket on a
    blue carrier board, so it reads apart from the bare 386SX and Am386.
    FLAG: the socket and carrier colour."""
    ic = Icon()
    cast(ic, 21, 21, 106, 106, "mask70", 0, 3)
    bevel(ic, 21, 21, 106, 106, "pcbb", 3)                     # blue carrier board
    for y in range(24, 106, 5):
        for x in range(22, 28):
            ic.put(x, y, "pcbb", 5)
        for x in range(99, 104):
            ic.put(x, y, "pcbb", 5)
    x0, y0, s = 38, 38, 52
    bevel(ic, x0 - 9, y0 - 9, x0 + s + 9, y0 + s + 9, "beige", 3)   # tan PLCC socket
    fill(ic, x0 - 5, y0 - 5, x0 + s + 5, y0 + s + 5, "beige", 0)
    for d in range(8):
        for k in range(8 - d):
            ic.put(x0 - 9 + d, y0 - 9 + k, "pcbb", 1)
    for i in range(21):
        p = x0 + 2 + round(i * 2.4)
        for d in (1, 2):
            ic.put(p, y0 - d, "tinned", 4 - d)
            ic.put(p, y0 + s + d - 1, "tinned", 2)
            ic.put(x0 - d, p, "tinned", 4 - d)
            ic.put(x0 + s + d - 1, p, "tinned", 2)
    bevel(ic, x0, y0, x0 + s, y0 + s, "chipb", 3)
    for d in range(6):
        for k in range(6 - d):
            ic.put(x0 + d, y0 + k, "beige", 0)
    bevel(ic, x0 + 8, y0 + 8, x0 + 12, y0 + 12, "chipb", 0)
    bevel(ic, x0 + 20, y0 + 20, x0 + 32, y0 + 32, "chipb", 4)
    return finish(ic, [], [(21, 21), (22, 21), (30, 30), (45, 39)], sheen_min=40)


def c68030():
    """MC68030 (1987), the 128-pin ceramic PGA, top side up, top-down (v2).
    Sources: the sourced notes in icon_batch3b_cpus.py (128-pin ceramic PGA
    with its gold lid); Motorola MC68030 photos. Landmarks: a slightly
    larger ceramic square than the 68020 with a darker seal ring framing
    its square gold lid, the cut pin-1 corner. Continues the 68020's family
    look; the v1 pin-side view read too close to the Cx486DLC."""
    ic = Icon()
    x0, y0, s = 24, 24, 80
    cast(ic, x0, y0, x0 + s, y0 + s, "mask70", 0, 3)
    bevel(ic, x0, y0, x0 + s, y0 + s, "cer", 3)
    for d in range(7):                                        # chamfered pin-1 corner
        for k in range(7 - d):
            ic.put(x0 + d, y0 + k, "mask70", 0)
    bevel(ic, x0 + 18, y0 + 18, x0 + s - 18, y0 + s - 18, "cer", 1)   # seal ring
    cast(ic, x0 + 21, y0 + 21, x0 + s - 21, y0 + s - 21, "cer", 0)
    bevel(ic, x0 + 21, y0 + 21, x0 + s - 21, y0 + s - 21, "gold", 3)
    return finish(ic, [((45, 45, 83, 83), lambda p: p[0] > 150 and p[2] < 150, 2, 7)], [(46, 46), (47, 46), (46, 47), (32, 25)])


def c386sx():
    """386SX (1988) in the 100-pin plastic quad flat pack, bare, top-down (v2).
    Sources: the sourced notes in icon_batch3b_cpus.py (100-pin plastic QFP;
    the package is oblong, 14 x 20 mm). Landmarks: the clearly oblong black
    body, fine gull-wing leads on all four sides (more on the long sides),
    the cut pin-1 corner and dot. No carrier board (v2)."""
    ic = Icon()
    qfp(ic, 44, 26, 40, 76, 16, 34, lead=5)
    bevel(ic, 56, 56, 72, 72, "chipb", 4)                     # mould gate
    return finish(ic, [], [(48, 27), (49, 27), (45, 30), (57, 57)], sheen_min=0)


def cam386():
    """Am386DX-40 (1991) in its 132-pin plastic quad flat pack, bare,
    top-down (v2). Sources: the sourced notes in icon_batch3b_cpus.py (the
    common 132-pin PQFP). Landmarks: the square black body with its
    moulded corner bumpers, long gull-wing leads on four sides, the cut
    pin-1 corner and dot. No carrier board (v2)."""
    ic = Icon()
    qfp(ic, 36, 36, 56, 56, 28, 28, lead=6)
    for (cx, cy) in ((32, 32), (88, 32), (32, 88), (88, 88)):  # corner bumpers
        bevel(ic, cx, cy, cx + 8, cy + 8, "chipb", 2)
    bevel(ic, 58, 58, 70, 70, "chipb", 4)
    for (cx, cy) in ((42, 78), (78, 42)):                     # ejector-pin circles
        bevel(ic, cx, cy, cx + 7, cy + 7, "chipb", 1)
        ic.put(cx + 3, cy + 3, "chipb", 5)
    return finish(ic, [], [(40, 37), (41, 37), (37, 40), (59, 59)], sheen_min=0)


def c486sx():
    """486SX (1991) in its plastic quad flat pack (KU80486SX), top-down.
    Sources: the sourced notes in icon_batch3b_cpus.py (486SX in the plastic
    quad flat pack). Landmarks: a large square black body with a moulded
    heat slug window, very fine leads on all four sides, the cut pin-1
    corner and dot. FLAG: the slug window."""
    ic = Icon()
    qfp(ic, 32, 32, 64, 64, 34, 34, lead=5)
    bevel(ic, 52, 52, 76, 76, "steel", 2)                       # heat slug window
    return finish(ic, [((52, 52, 76, 76), lambda p: sum(p) > 200, 2, 8)], [(36, 33), (37, 33), (53, 53)], sheen_min=150)


def ccx486dlc():
    """Cyrix Cx486DLC (1992), the 132-pin PGA for the 386 socket, pin side
    up, on dark charcoal ceramic, top-down (v2). Sources: the sourced notes
    in icon_batch3b_cpus.py (132-pin ceramic PGA, drawn on its pin side to
    show the 386-style pin rows); Cyrix Cx486DLC photos (dark ceramic).
    Landmarks: the charcoal square, three rings of bright gold pins round a
    bare middle (no lid, unlike the 486), the pin-1 key. FLAG: tint."""
    ic = Icon()
    pin_side(ic, 26, 26, 76, 3, body="bake")
    bevel(ic, 48, 48, 80, 80, "bake", 2)                       # the bare middle, a step down
    bevel(ic, 56, 56, 72, 72, "bake", 5)                       # the ceramic standoff pad
    bevel(ic, 60, 60, 68, 68, "cer", 1)
    for x in range(28, 101):                                   # edge bevel of the package
        ic.put(x, 99, "bake", 1)
        ic.put(99, x, "bake", 1)
        ic.put(x, 27, "bake", 4)
        ic.put(27, x, "bake", 4)
    for (cx, cy) in ((29, 99), (99, 29), (99, 99)):           # corner pads
        ic.put(cx, cy, "gold", 2)
    return finish(ic, [((26, 26, 102, 102), lambda p: p[0] > 150 and p[2] < 150, 1, 5)], [(27, 27), (28, 27), (27, 28), (49, 49)], sheen_min=0)


def c68040():
    """MC68040 (1990), the 179-pin ceramic PGA, cavity down, top-down.
    Sources: the sourced notes in icon_batch3b_cpus.py (179-pin ceramic PGA,
    cavity down, larger than the 486). Landmarks: the biggest square of the
    set, a dark ceramic top with its raised seal ring, three steel corner
    standoffs, the gold pin-1 triangle. FLAG: top finish (drawn dark grey)
    and the standoffs."""
    ic = Icon()
    x0, y0, s = 21, 21, 85
    cast(ic, x0, y0, x0 + s, y0 + s, "mask70", 0, 3)
    bevel(ic, x0, y0, x0 + s, y0 + s, "bake", 3)
    bevel(ic, x0 + 10, y0 + 10, x0 + s - 10, y0 + s - 10, "bake", 4)   # seal ring
    bevel(ic, x0 + 13, y0 + 13, x0 + s - 13, y0 + s - 13, "bake", 2)
    cast(ic, x0 + 24, y0 + 24, x0 + s - 24, y0 + s - 24, "bake", 0)
    bevel(ic, x0 + 24, y0 + 24, x0 + s - 24, y0 + s - 24, "alu", 3)   # the cap (v2: lighter)
    for d in range(7):
        for k in range(7 - d):
            ic.put(x0 + 3 + d, y0 + s - 4 - k, "gold", 3)
    for (cx, cy) in ((6, 6), (s - 9, 6), (s - 9, s - 9)):      # corner standoffs
        bevel(ic, x0 + cx, y0 + cy, x0 + cx + 3, y0 + cy + 3, "steel", 3)
    return finish(ic, [((45, 45, 82, 82), lambda p: sum(p) > 300, 2, 10)], [(22, 22), (23, 22), (22, 23), (46, 46), (47, 46)], sheen_min=40)

# ------------------------------------------------- batch 3 (1992-1995)
def pga_top(ic, x0, y0, w, h, body, chamfer=True):
    """A ceramic package seen top side up: the body, its edge bevel and the
    cut pin-1 corner."""
    cast(ic, x0, y0, x0 + w, y0 + h, "mask70", 0, 3)
    bevel(ic, x0, y0, x0 + w, y0 + h, body, 3)
    if chamfer:
        for d in range(6):
            for k in range(6 - d):
                ic.put(x0 + d, y0 + k, "mask70", 0)


def c486dx2():
    """486DX2-66 (1992) under the black finned heatsink many shipped with,
    top-down. Sources: the sourced notes in icon_batch3b_cpus.py (168-pin
    ceramic PGA with the black finned heatsink). Landmarks: the cream PGA
    edge showing round a black anodised heatsink with its rows of fins and
    the clip across it. FLAG: heatsink model."""
    ic = Icon()
    pga_top(ic, 24, 24, 80, 80, "cer")
    cast(ic, 30, 30, 98, 98, "mask70", 0, 2)
    bevel(ic, 30, 30, 98, 98, "black", 3)                       # heatsink base
    for y in range(33, 96, 4):                                  # fin rows
        for x in range(33, 96):
            ic.put(x, y, "black", 5)
            ic.put(x, y + 1, "black", 4)
            ic.put(x, y + 2, "black", 0)
    bevel(ic, 26, 60, 102, 66, "steel", 4)                      # the clip
    return finish(ic, [((26, 60, 102, 66), lambda p: sum(p) > 200, 2, 10)], [(25, 25), (26, 25), (27, 61)], sheen_min=150)


def cam486():
    """Am486DX2-66 (1993), the 168-pin ceramic PGA with its plain grey top,
    top-down. Sources: the sourced notes in icon_batch3b_cpus.py (ceramic
    168-pin PGA, plain grey top). Landmarks: the mid-grey square, its darker
    seal outline round the cavity, the gold pin-1 triangle; grey where the
    386 and 68020 are cream. FLAG: exact grey."""
    ic = Icon()
    pga_top(ic, 26, 26, 76, 76, "case_g", chamfer=False)
    bevel(ic, 40, 40, 88, 88, "case_g", 1)                      # seal outline
    bevel(ic, 42, 42, 86, 86, "case_g", 2)                      # plain, a shade darker
    for d in range(7):
        for k in range(7 - d):
            ic.put(29 + d, 98 - k, "gold", 3)
    return finish(ic, [((26, 26, 102, 102), lambda p: sum(p) > 300, 2, 14)], [(27, 27), (28, 27), (43, 43)])


def c586():
    """Pentium P5 60/66 (1993) in the cream zero-force Socket 4, top-down.
    Sources: the sourced notes in icon_batch3b_cpus.py (273-pin ceramic PGA
    with a gold-toned heat slug, owner Dec 8, in the cream zero-force
    Socket 4). Landmarks: the cream socket with its lever down the right,
    the ceramic package, the big gold-toned heat slug."""
    ic = Icon()
    cast(ic, 20, 22, 104, 106, "mask70", 0, 3)
    bevel(ic, 20, 22, 100, 106, "ivory", 3)                     # Socket 4
    for y in range(24, 104):                                    # its lever
        ic.put(102, y, "steel", 5)
        ic.put(103, y, "steel", 2)
    bevel(ic, 99, 22, 105, 27, "steel", 3)
    pga_top(ic, 26, 28, 68, 72, "cer")
    cast(ic, 40, 44, 80, 84, "cer", 0)
    bevel(ic, 40, 44, 80, 84, "gold", 3)                        # heat slug
    return finish(ic, [((40, 44, 80, 84), lambda p: p[0] > 150 and p[2] < 150, 2, 7)], [(41, 45), (42, 45), (21, 23)])


def cppc601():
    """PowerPC 601 (1993), the 304-lead ceramic quad flat pack, top-down.
    Sources: the sourced notes in icon_batch3b_cpus.py (304-lead ceramic QFP,
    gold leads and lid). Landmarks: a white ceramic square ringed by a
    dense fringe of gold gull-wing leads, the gold lid, the pin-1 corner;
    gold leads where the plastic QFPs are tinned. FLAG: lid colour."""
    ic = Icon()
    x0, y0, s = 34, 34, 60
    cast(ic, x0 - 7, y0 - 7, x0 + s + 7, y0 + s + 7, "mask70", 0, 3)
    for i in range(0, s - 2, 2):
        for d in range(1, 8):
            st = 4 if d < 3 else 3 if d < 6 else 2
            ic.put(x0 + 1 + i, y0 - d, "gold", st)
            ic.put(x0 + 1 + i, y0 + s + d - 1, "gold", st - 1)
            ic.put(x0 - d, y0 + 1 + i, "gold", st)
            ic.put(x0 + s + d - 1, y0 + 1 + i, "gold", st - 1)
    bevel(ic, x0, y0, x0 + s, y0 + s, "offwhite", 3)
    for d in range(5):
        for k in range(5 - d):
            ic.put(x0 + d, y0 + k, "mask70", 0)
    cast(ic, x0 + 14, y0 + 14, x0 + s - 14, y0 + s - 14, "offwhite", 0)
    bevel(ic, x0 + 14, y0 + 14, x0 + s - 14, y0 + s - 14, "gold", 3)
    return finish(ic, [((48, 48, 80, 80), lambda p: p[0] > 150 and p[2] < 150, 2, 7)], [(49, 49), (50, 49), (35, 40)])


def cnx586():
    """NexGen Nx586 (1994), the 463-pin ceramic PGA, 5 cm square, pin side
    up, top-down. Sources: the sourced notes in icon_batch3b_cpus.py (463-pin
    ceramic PGA, 5 cm square). Landmarks: the biggest square of the batch,
    a dense full grid of gold pins on white ceramic, the pin-1 key.
    FLAG: shown pin side up because its top finish is unconfirmed."""
    ic = Icon()
    x0, y0, s = 21, 21, 85
    cast(ic, x0, y0, x0 + s, y0 + s, "mask70", 0, 3)
    bevel(ic, x0, y0, x0 + s, y0 + s, "offwhite", 3)
    for y in range(y0 + 4, y0 + s - 3, 3):
        for x in range(x0 + 4 + (1 if (y // 3) % 2 else 0), x0 + s - 3, 3):
            ic.put(x, y, "gold", 4)
            ic.put(x + 1, y + 1, "gold", 1)
    for d in range(6):
        ic.put(x0 + 2 + d, y0 + 2, "gold", 3)
        ic.put(x0 + 2, y0 + 2 + d, "gold", 3)
    return finish(ic, [((21, 21, 106, 106), lambda p: sum(p) > 500, 2, 12)], [(22, 22), (23, 22), (22, 23)])


def cp54c():
    """Pentium P54C 100 (1994), the 296-pin staggered ceramic PGA with its
    nickel heat slug, top-down. Sources: the sourced notes in
    icon_batch3b_cpus.py (296-pin staggered ceramic PGA, nickel slug).
    Landmarks: the bare cream package (no socket, unlike the P5), the big
    bright nickel slug, the cut pin-1 corner."""
    ic = Icon()
    pga_top(ic, 24, 24, 80, 80, "cer")
    cast(ic, 38, 38, 90, 90, "cer", 0)
    bevel(ic, 38, 38, 90, 90, "alu", 4)                         # nickel slug
    return finish(ic, [((38, 38, 90, 90), lambda p: sum(p) > 380, 2, 10)], [(39, 39), (40, 39), (39, 40), (30, 25)])


def ccx5x86():
    """Cyrix 5x86-100 (1995), the 168-pin PGA with its copper heat spreader,
    top-down. Sources: the sourced notes in icon_batch3b_cpus.py (168-pin
    PGA with copper heat spreader). Landmarks: the copper plate covering
    most of the top, the dark ceramic rim round it, the pin-1 corner."""
    ic = Icon()
    pga_top(ic, 26, 26, 76, 76, "bake")
    cast(ic, 32, 32, 96, 96, "bake", 0)
    bevel(ic, 32, 32, 96, 96, "cu", 3)                          # copper spreader
    return finish(ic, [((32, 32, 96, 96), lambda p: p[0] > 150, 2, 9)], [(33, 33), (34, 33), (33, 34)])


def c586pro():
    """Pentium Pro (1995), the wide two-cavity package with its big metal
    top, top-down. Sources: the sourced notes in icon_batch3b_cpus.py (wide
    two-cavity package with its big metal top). Landmarks: the only
    oblong ceramic package of the set, the big metal lid over both
    cavities, the ceramic step down one side, the pin-1 corner.
    FLAG: top colour."""
    ic = Icon()
    pga_top(ic, 18, 30, 88, 70, "cer")
    cast(ic, 24, 36, 100, 94, "cer", 0)
    bevel(ic, 24, 36, 100, 94, "alu", 4)                        # metal top
    for x in range(62, 64):                                     # seam between cavities
        for y in range(38, 92):
            ic.put(x, y, "alu", 2)
    return finish(ic, [((24, 36, 100, 94), lambda p: sum(p) > 380, 2, 12)], [(25, 37), (26, 37), (25, 38)])


def cam5x86():
    """Am5x86-133 (1995) under its boxed cooler, top-down. Sources: the
    sourced notes in icon_batch3b_cpus.py (the boxed cooler: bare aluminium
    fins, black fan shroud, owner Dec 8). Landmarks: the bare aluminium fin
    block, the black square shroud on top with its round fan, the cream PGA
    edge below. FLAG: exact cooler model."""
    ic = Icon()
    pga_top(ic, 24, 24, 80, 80, "cer")
    cast(ic, 28, 28, 100, 100, "mask70", 0, 2)
    bevel(ic, 28, 28, 100, 100, "alu", 3)                       # fin block
    for x in range(30, 99, 3):
        for y in range(29, 99):
            ic.put(x, y, "alu", 5)
            ic.put(x + 1, y, "alu", 1)
    bevel(ic, 36, 36, 92, 92, "black", 2)                       # fan shroud
    fan_round(ic, 64, 64, 22)
    return finish(ic, [], [(29, 29), (30, 29), (37, 37)], sheen_min=150)

# ------------------------------------------------- batch 4 (1996-1998)
def zif_socket(ic, x0, y0, w, h, m="ivory"):
    """A zero-force socket (Socket 7 / Super Socket 7) under the chip, with
    its lever down the right side."""
    cast(ic, x0, y0, x0 + w + 4, y0 + h, "mask70", 0, 3)
    bevel(ic, x0, y0, x0 + w, y0 + h, m, 3)
    for y in range(y0 + 2, y0 + h - 2):
        ic.put(x0 + w + 2, y, "steel", 5)
        ic.put(x0 + w + 3, y, "steel", 2)
    bevel(ic, x0 + w + 1, y0, x0 + w + 5, y0 + 5, "steel", 3)


def ck5():
    """AMD K5 PR100 (1996), the 296-pin ceramic with its dark metal lid,
    top-down. Sources: the sourced notes in icon_batch3b_cpus.py (296-pin
    ceramic with metal lid). Landmarks: the cream package with a large
    dark charcoal lid (dark where the P54C's slug is bright), the cut pin-1
    corner. FLAG: lid colour."""
    ic = Icon()
    pga_top(ic, 24, 24, 80, 80, "cer")
    cast(ic, 36, 36, 92, 92, "cer", 0)
    bevel(ic, 36, 36, 92, 92, "bake", 3)
    bevel(ic, 40, 40, 88, 88, "bake", 4)
    return finish(ic, [], [(37, 37), (38, 37), (30, 25), (41, 41)], sheen_min=40)


def c6x86():
    """Cyrix 6x86 PR166+ (1996), copper spreader, in a cream socket,
    top-down. Sources: the sourced notes in icon_batch3b_cpus.py (296-pin
    ceramic with copper spreader, cream socket). Landmarks: the cream
    Socket 7 and its lever, the dark ceramic, the copper spreader (the
    Cx5x86 has no socket)."""
    ic = Icon()
    zif_socket(ic, 20, 20, 82, 86)
    pga_top(ic, 26, 28, 70, 72, "bake")
    cast(ic, 34, 36, 88, 92, "bake", 0)
    bevel(ic, 34, 36, 88, 92, "cu", 3)
    return finish(ic, [((34, 36, 88, 92), lambda p: p[0] > 150, 2, 9)], [(35, 37), (36, 37), (21, 21)])


def c586mmx():
    """Pentium MMX P55C 166 (1997) in a black Socket 7 on the board, its
    heatsink half on, top-down. Sources: the sourced notes in
    icon_batch3b_cpus.py (ceramic 296-pin with nickel slug, black Socket 7
    on a green board, a finned heatsink half on). Landmarks: the green
    board, the black socket and lever, the nickel slug, and a finned
    aluminium heatsink slid over the right half."""
    ic = Icon()
    cast(ic, 19, 19, 106, 106, "mask70", 0, 3)
    bevel(ic, 19, 19, 106, 106, "mask70", 3)
    zif_socket(ic, 22, 26, 72, 76, "panel")
    pga_top(ic, 28, 32, 60, 64, "cer")
    bevel(ic, 38, 42, 78, 86, "alu", 4)                        # nickel slug
    cast(ic, 64, 24, 103, 102, "mask70", 0, 3)
    bevel(ic, 64, 24, 103, 102, "alu", 3)                      # heatsink, half on
    for x in range(66, 102, 3):
        for y in range(25, 101):
            ic.put(x, y, "alu", 5)
            ic.put(x + 1, y, "alu", 1)
    return finish(ic, [((38, 42, 64, 86), lambda p: sum(p) > 380, 2, 9)], [(39, 43), (40, 43), (20, 20)])


def ck6():
    """AMD K6-200 (1997), the 321-pin ceramic with its large nickel spreader,
    top-down. Sources: the sourced notes in icon_batch3b_cpus.py (321-pin
    ceramic with large nickel heat spreader). Landmarks: the grey ceramic
    rim, the nickel spreader nearly edge to edge, its gold pin-1 triangle.
    Bare (the K6-2 sits in a socket)."""
    ic = Icon()
    pga_top(ic, 24, 24, 80, 80, "case_g")
    cast(ic, 29, 29, 99, 99, "case_g", 0)
    bevel(ic, 29, 29, 99, 99, "alu", 4)
    for d in range(6):
        for k in range(6 - d):
            ic.put(31 + d, 97 - k, "gold", 3)
    return finish(ic, [((29, 29, 99, 99), lambda p: sum(p) > 380, 2, 10)], [(30, 30), (31, 30), (30, 31)])


def c6x86mx():
    """Cyrix 6x86MX PR233 (1997) with its aluminium fan heatsink beside it,
    top-down. Sources: the sourced notes in icon_batch3b_cpus.py (6x86MX,
    same family, its aluminium fan heatsink beside it). Landmarks: the chip
    with its copper spreader at the top left, the fan heatsink lifted off
    and set down beside it at the lower right."""
    ic = Icon()
    pga_top(ic, 20, 20, 52, 52, "bake")
    cast(ic, 26, 26, 66, 66, "bake", 0)
    bevel(ic, 26, 26, 66, 66, "cu", 3)
    cast(ic, 58, 58, 106, 106, "mask70", 0, 3)
    bevel(ic, 58, 58, 106, 106, "alu", 3)                      # fan heatsink
    for x in range(60, 105, 3):
        for y in range(59, 105):
            ic.put(x, y, "alu", 5)
    fan_round(ic, 82, 82, 17, "black")
    return finish(ic, [((26, 26, 66, 66), lambda p: p[0] > 150, 2, 9)], [(27, 27), (28, 27), (59, 59)])


def cc6():
    """IDT WinChip C6-200 (1997), plain ceramic with a small lid, top-down.
    Sources: the sourced notes in icon_batch3b_cpus.py (plain ceramic, small
    lid). Landmarks: a bright white plain ceramic square with a small steel
    lid, the cut pin-1 corner; whiter and plainer than the rest of the
    Socket 7 chips. FLAG: top finish."""
    ic = Icon()
    pga_top(ic, 26, 26, 76, 76, "offwhite")
    cast(ic, 54, 54, 74, 74, "offwhite", 0)
    bevel(ic, 54, 54, 74, 74, "steel", 4)
    return finish(ic, [((26, 26, 102, 102), lambda p: sum(p) > 520, 2, 14)], [(27, 32), (28, 32), (55, 55)])


def cppc750():
    """PowerPC 750 (1997), the small ceramic ball grid array with its bare
    die, top-down. Sources: the sourced notes in icon_batch3b_cpus.py (small
    ceramic ball grid array, bare die). Landmarks: the smallest package of
    the set, white ceramic, the dark blue bare die in the middle, a ring of
    small capacitors, the pin-1 dot."""
    ic = Icon()
    x0, y0, s = 40, 40, 48
    cast(ic, x0, y0, x0 + s, y0 + s, "mask70", 0, 3)
    bevel(ic, x0, y0, x0 + s, y0 + s, "offwhite", 3)
    bevel(ic, x0 + 14, y0 + 14, x0 + s - 14, y0 + s - 14, "pblue", 2)   # bare die
    bevel(ic, x0 + 16, y0 + 16, x0 + s - 16, y0 + s - 16, "pblue", 3)
    for i in range(6):                                         # capacitors
        bevel(ic, x0 + 6 + i * 6, y0 + 5, x0 + 9 + i * 6, y0 + 8, "cu", 3)
        bevel(ic, x0 + 6 + i * 6, y0 + s - 8, x0 + 9 + i * 6, y0 + s - 5, "cu", 3)
    bevel(ic, x0 + 3, y0 + 3, x0 + 5, y0 + 5, "gold", 3)
    return finish(ic, [], [(41, 41), (42, 41), (55, 55)])


def c300a():
    """Celeron 300A (1998), the SEPP card with no shell, lying flat, top-down.
    Sources: the sourced notes in icon_batch3b_cpus.py (Celeron 300A SEPP,
    bare green card, CPU under a small spreader; the 300A also came in the
    PPGA socket package). Landmarks: the bare green card (no black shell,
    unlike the P-II), the gold edge fingers and key, the small silver
    spreader over the CPU, a row of small parts. FLAG: package."""
    ic = Icon()
    x0, y0, x1, y1 = 20, 36, 106, 86
    cast(ic, x0, y0, x1, y1 + 4, "mask70", 0, 3)
    bevel(ic, x0, y0, x1, y1, "mask70", 4)
    for x in range(x0 + 6, x1 - 6):                            # gold edge fingers
        if x in range(x0 + 50, x0 + 54):
            continue
        ic.put(x, y1, "gold", 3 if x % 2 else 1)
        ic.put(x, y1 + 1, "gold", 4 if x % 2 else 2)
        ic.put(x, y1 + 2, "gold", 2 if x % 2 else 0)
    cast(ic, 50, 44, 78, 72, "mask70", 0)
    bevel(ic, 50, 44, 78, 72, "alu", 4)                        # the spreader
    for i in range(8):                                         # small parts
        bevel(ic, 26 + i * 3, 50, 28 + i * 3, 53, "cu", 3)
        bevel(ic, 84 + (i % 4) * 4, 50 + (i // 4) * 6, 86 + (i % 4) * 4, 53 + (i // 4) * 6, "chipb", 3)
    for cx in (x0 + 4, x1 - 9):
        bevel(ic, cx, y0 + 4, cx + 5, y0 + 9, "mask70", 0)    # retention holes
    return finish(ic, [((50, 44, 78, 72), lambda p: sum(p) > 380, 2, 9)], [(21, 37), (22, 37), (51, 45)])


def ck62():
    """AMD K6-2 300 (1998), the K6's package in a cream Super Socket 7,
    top-down. Sources: the sourced notes in icon_batch3b_cpus.py (the same
    package in a cream Super Socket 7). Landmarks: the cream socket and
    lever, the grey ceramic, the large nickel spreader; the bare K6's
    package, socketed."""
    ic = Icon()
    zif_socket(ic, 20, 20, 82, 86)
    pga_top(ic, 26, 28, 70, 72, "case_g")
    cast(ic, 31, 33, 91, 95, "case_g", 0)
    bevel(ic, 31, 33, 91, 95, "alu", 4)
    return finish(ic, [((31, 33, 91, 95), lambda p: sum(p) > 380, 2, 10)], [(32, 34), (33, 34), (21, 21)])

# ------------------------------------------------- batch 5 (1999-2005)
def slot_card(ic, x0, y0, x1, y1, key):
    """A slot processor card lying flat: its board and gold edge fingers with
    the key gap, plus the two retention holes."""
    cast(ic, x0, y0, x1, y1 + 4, "mask70", 0, 3)
    bevel(ic, x0, y0, x1, y1, "mask70", 4)
    for x in range(x0 + 6, x1 - 6):
        if key[0] <= x < key[1]:
            continue
        ic.put(x, y1, "gold", 3 if x % 2 else 1)
        ic.put(x, y1 + 1, "gold", 4 if x % 2 else 2)
        ic.put(x, y1 + 2, "gold", 2 if x % 2 else 0)
    for cx in (x0 + 4, x1 - 9):
        bevel(ic, cx, y0 + 4, cx + 5, y0 + 9, "mask70", 0)


def cover_behind(ic, x0, y0, x1, y1):
    """The SECC2 cover lying behind the card, showing as a black rim."""
    cast(ic, x0, y0, x1, y1, "mask70", 0, 3)
    bevel(ic, x0, y0, x1, y1, "secc", 2)


def ck7():
    """Athlon 600 (1999), the Slot A cartridge lying flat, top-down. Sources:
    the sourced notes in icon_batch3b_cpus.py (Athlon Slot A card module,
    matte charcoal shell, owner Dec 8). Landmarks: the charcoal shell with
    its big raised plate and the two screw bosses, the gold fingers with
    the key off to the other side from Slot 1's. FLAG: plate shape."""
    ic = Icon()
    x0, y0, x1, y1 = 20, 34, 106, 88
    cast(ic, x0, y0, x1, y1 + 6, "mask70", 0, 3)
    bevel(ic, x0, y0, x1, y1, "bake", 2)                       # charcoal shell
    cast(ic, x0 + 10, y0 + 8, x1 - 10, y1 - 8, "bake", 0)
    bevel(ic, x0 + 10, y0 + 8, x1 - 10, y1 - 8, "bake", 3)     # raised plate
    for cx in (x0 + 16, x1 - 21):
        bevel(ic, cx, y0 + 14, cx + 5, y0 + 19, "steel", 3)    # screw bosses
    for x in range(x0 + 6, x1 - 6):
        if x in range(x0 + 30, x0 + 34):
            continue                                           # Slot A key
        ic.put(x, y1, "gold", 3 if x % 2 else 1)
        ic.put(x, y1 + 1, "gold", 4 if x % 2 else 2)
        ic.put(x, y1 + 2, "gold", 2 if x % 2 else 0)
    return finish(ic, [], [(21, 35), (22, 35), (31, 43), (37, 49)], sheen_min=40)


def cp3():
    """Pentium III 500 Katmai (1999), the SECC2 card side, top-down. Sources:
    the sourced notes in icon_batch3b_cpus.py (the card side with the CPU
    package and two cache chips, cover behind). Landmarks: the green card
    on its black cover, the CPU package in the middle with a cache chip on
    each side, the gold fingers."""
    ic = Icon()
    cover_behind(ic, 19, 30, 106, 84)
    slot_card(ic, 22, 34, 102, 86, (72, 76))
    bevel(ic, 30, 46, 44, 70, "chipb", 3)                      # cache chip
    bevel(ic, 82, 46, 96, 70, "chipb", 3)                      # cache chip
    bevel(ic, 50, 44, 76, 72, "pcbg", 3)                       # CPU package
    bevel(ic, 56, 50, 70, 66, "alu", 4)                        # its lid
    return finish(ic, [((56, 50, 70, 66), lambda p: sum(p) > 380, 2, 8)], [(19, 31), (20, 31), (57, 51)], sheen_min=150)


def cp31000():
    """Pentium III 1000 Coppermine (2000) on its SECC2 card, top-down.
    Sources: the sourced notes in icon_batch3b_cpus.py (the game's part is
    Slot 1; the card with only the bare die). Landmarks: the green card on
    its black cover, no cache chips, the small dark bare die on its green
    substrate in the middle, the fingers."""
    ic = Icon()
    cover_behind(ic, 19, 30, 106, 84)
    slot_card(ic, 22, 34, 102, 86, (72, 76))
    bevel(ic, 50, 46, 76, 70, "pcbg", 3)                       # substrate
    bevel(ic, 58, 53, 68, 63, "pblue", 2)                      # bare die
    for i in range(6):
        bevel(ic, 30 + i * 4, 76, 32 + i * 4, 79, "cu", 3)     # caps
    return finish(ic, [], [(19, 31), (20, 31), (59, 54)], sheen_min=150)


def cp4a():
    """Pentium 4 2.0 (2001), mPGA478, in a cream socket, top-down. Sources:
    the sourced notes in icon_batch3b_cpus.py (mPGA478, a small square cap,
    in a cream socket). Landmarks: the cream socket and lever, the green
    organic package, the small square heat spreader (much smaller than the
    package), the gold triangle."""
    ic = Icon()
    zif_socket(ic, 22, 22, 80, 84)
    bevel(ic, 30, 30, 94, 98, "subgrn", 3)                     # mPGA478 package
    cast(ic, 46, 48, 78, 80, "subgrn", 0)
    bevel(ic, 46, 48, 78, 80, "alu", 4)                        # small cap
    for d in range(6):
        for k in range(6 - d):
            ic.put(32 + d, 96 - k, "gold", 3)
    return finish(ic, [((46, 48, 78, 80), lambda p: sum(p) > 380, 2, 9)], [(23, 23), (24, 23), (47, 49)])


def cxp():
    """Athlon XP 1800+ (2001) in a cream Socket A, top-down. Sources: the
    sourced notes in icon_batch3b_cpus.py (brown organic package, bare die,
    four pads, gold bridges, in a cream Socket A). Landmarks: the cream
    socket and lever, the orange-brown organic package (the Thunderbird is
    ceramic and bare), the bare die, four pads, the gold bridges."""
    ic = Icon()
    zif_socket(ic, 20, 20, 82, 86)
    x0, y0, s = 28, 28, 70
    bevel(ic, x0, y0, x0 + s, y0 + s, "vlbrown", 3)            # organic package
    for px, py in ((8, 8), (s - 14, 8), (8, s - 14), (s - 14, s - 14)):
        bevel(ic, x0 + px, y0 + py, x0 + px + 6, y0 + py + 6, "foam", 2)
    bevel(ic, x0 + 26, y0 + 28, x0 + 44, y0 + 42, "pblue", 1)   # bare die
    bevel(ic, x0 + 28, y0 + 30, x0 + 42, y0 + 40, "pblue", 2)
    for i in range(8):
        ic.put(x0 + 27 + i * 2, y0 + 24, "gold", 4)
        ic.put(x0 + 27 + i * 2, y0 + 23, "gold", 2)
    return finish(ic, [], [(21, 21), (22, 21), (x0 + 29, y0 + 31)], sheen_min=40)


def cp4():
    """Pentium 4 3.0C (2003), mPGA478 turned over, top-down. Sources: the
    sourced notes in icon_batch3b_cpus.py (mPGA478 turned over: the pin
    field). Landmarks: the green substrate, the dense field of gold pins
    with the empty middle where its capacitors sit, the pin-1 corner."""
    ic = Icon()
    x0, y0, s = 24, 24, 80
    cast(ic, x0, y0, x0 + s, y0 + s, "mask70", 0, 3)
    bevel(ic, x0, y0, x0 + s, y0 + s, "subgrn", 3)
    for y in range(y0 + 4, y0 + s - 3, 3):
        for x in range(x0 + 4, x0 + s - 3, 3):
            if x0 + 26 < x < x0 + s - 26 and y0 + 26 < y < y0 + s - 26:
                continue
            ic.put(x, y, "gold", 4)
            ic.put(x + 1, y + 1, "gold", 1)
    for i in range(5):                                         # middle capacitors
        for j in range(5):
            bevel(ic, x0 + 30 + i * 4, y0 + 30 + j * 4, x0 + 32 + i * 4, y0 + 32 + j * 4, "cu", 3)
    for d in range(5):
        for k in range(5 - d):
            ic.put(x0 + d, y0 + k, "mask70", 0)
    return finish(ic, [((24, 24, 104, 104), lambda p: p[0] > 150 and p[2] < 150, 1, 4)], [(25, 30), (26, 30), (30, 25)])


def ca64():
    """Athlon 64 (2003), the lidded 754/939 package, top-down. Sources: the
    sourced notes in icon_batch3b_cpus.py (lidded 754/939 package, square
    spreader). Landmarks: the green substrate, the big spreader with its
    raised centre plateau and broad flange, the gold triangle; no notches
    (the LGA775 parts have them)."""
    ic = Icon()
    x0, y0, s = 24, 24, 80
    cast(ic, x0, y0, x0 + s, y0 + s, "mask70", 0, 3)
    bevel(ic, x0, y0, x0 + s, y0 + s, "subgrn", 3)
    cast(ic, x0 + 8, y0 + 8, x0 + s - 8, y0 + s - 8, "subgrn", 0)
    bevel(ic, x0 + 8, y0 + 8, x0 + s - 8, y0 + s - 8, "alu", 3)   # flange
    bevel(ic, x0 + 16, y0 + 16, x0 + s - 16, y0 + s - 16, "alu", 5)  # plateau
    for d in range(7):
        for k in range(7 - d):
            ic.put(x0 + 3 + d, y0 + s - 4 - k, "gold", 3)
    return finish(ic, [((40, 40, 88, 88), lambda p: sum(p) > 400, 2, 12)], [(41, 41), (42, 41), (33, 33)])


def cp4560():
    """Pentium 4 560 (2004), the LGA775 spreader with its side ears,
    top-down. Sources: the sourced notes in icon_batch3b_cpus.py (LGA775
    spreader with side ears). Landmarks: the green substrate with its two
    notches, the spreader with a wide ear out to each side, the gold
    triangle."""
    ic = Icon()
    x0, y0, s = 24, 24, 80
    cast(ic, x0, y0, x0 + s, y0 + s, "mask70", 0, 3)
    bevel(ic, x0, y0, x0 + s, y0 + s, "subgrn", 3)
    for xn in (x0, x0 + s - 4):
        fill(ic, xn, y0 + 24, xn + 4, y0 + 30, "mask70", 0)
    cast(ic, x0 + 6, y0 + 30, x0 + s - 6, y0 + 50, "subgrn", 0)
    bevel(ic, x0 + 6, y0 + 30, x0 + s - 6, y0 + 50, "alu", 3)  # the ears
    bevel(ic, x0 + 16, y0 + 12, x0 + s - 16, y0 + s - 12, "alu", 4)  # spreader body
    for d in range(6):
        for k in range(6 - d):
            ic.put(x0 + 3 + d, y0 + s - 4 - k, "gold", 3)
    return finish(ic, [((40, 36, 88, 92), lambda p: sum(p) > 380, 2, 12)], [(41, 37), (42, 37), (31, 55)])


def cx2():
    """Athlon 64 X2 4800+ (2005), Socket 939, in a black socket with its
    lever on a blue board, top-down. Sources: the sourced notes in
    icon_batch3b_cpus.py (939, in a black socket with lever, blue board).
    Landmarks: the blue board, the black socket and lever, the Athlon 64
    spreader on its green substrate."""
    ic = Icon()
    cast(ic, 20, 20, 106, 106, "mask70", 0, 3)
    bevel(ic, 20, 20, 106, 106, "pcbb", 3)
    zif_socket(ic, 24, 24, 74, 78, "panel")
    x0, y0, s = 30, 30, 62
    bevel(ic, x0, y0, x0 + s, y0 + s, "subgrn", 3)
    cast(ic, x0 + 6, y0 + 6, x0 + s - 6, y0 + s - 6, "subgrn", 0)
    bevel(ic, x0 + 6, y0 + 6, x0 + s - 6, y0 + s - 6, "alu", 3)
    bevel(ic, x0 + 12, y0 + 12, x0 + s - 12, y0 + s - 12, "alu", 5)
    return finish(ic, [((42, 42, 80, 80), lambda p: sum(p) > 400, 2, 12)], [(20, 20), (21, 20), (43, 43)])

# ------------------------------------------ 5-category batch A (1998 CPUs)
def cmii():
    """Cyclix MII-300 (1998), the last Cyrix design, in its Socket 7 on a
    blue board, top-down. Sources: the sourced notes in icon_batch3b_cpus.py
    (MII-300, nickel spreader, blue board). Landmarks: the blue board, the
    cream ZIF socket and lever, the grey ceramic with a nickel spreader that
    stops well short of the edge (the K6's runs almost edge to edge).
    FLAG: spreader size."""
    ic = Icon()
    cast(ic, 20, 20, 106, 106, "mask70", 0, 3)
    bevel(ic, 20, 20, 106, 106, "seablue", 3)
    for i in range(5):                                         # board traces
        for x in range(22, 104):
            if (x + i * 7) % 9 < 5:
                ic.put(x, 100 - i * 2, "seablue", 2)
    zif_socket(ic, 24, 24, 70, 70)
    pga_top(ic, 30, 30, 58, 58, "case_g")
    cast(ic, 42, 42, 76, 76, "case_g", 0)
    bevel(ic, 42, 42, 76, 76, "alu", 4)                        # nickel spreader
    for d in range(5):
        for k in range(5 - d):
            ic.put(32 + d, 86 - k, "gold", 3)
    return finish(ic, [((42, 42, 76, 76), lambda p: sum(p) > 380, 2, 9)], [(21, 21), (22, 21), (43, 43)])


def cmp6():
    """Riser mP6 266 (1998), the plain ceramic in a black socket, top-down.
    Sources: the sourced notes in icon_batch3b_cpus.py (Rise mP6, plain
    ceramic in a black socket). Landmarks: the black ZIF socket and its
    lever, the plain white ceramic with only a small gold die lid in the
    middle and its row of capacitors, no spreader. FLAG: finish."""
    ic = Icon()
    zif_socket(ic, 22, 22, 78, 80, "panel")
    pga_top(ic, 28, 28, 66, 66, "offwhite")
    cast(ic, 50, 50, 72, 72, "offwhite", 0)
    bevel(ic, 50, 50, 72, 72, "gold", 3)                       # die lid
    for i in range(6):
        bevel(ic, 44 + i * 6, 80, 47 + i * 6, 83, "cu", 3)     # capacitors
    for d in range(5):
        for k in range(5 - d):
            ic.put(30 + d, 92 - k, "gold", 4)
    return finish(ic, [((50, 50, 72, 72), lambda p: p[0] > 150 and p[2] < 140, 2, 7)], [(23, 23), (24, 23), (51, 51)], sheen_min=150)

# ------------------------------------- 5-category batch B (2005-2010 CPUs)
def tri(ic, x, y, n=6, m="gold", v=3, up=True):
    """The gold pin-1 triangle in a corner (pointing into the corner)."""
    for d in range(n):
        for k in range(n - d):
            ic.put(x + d, y - k if up else y + k, m, v)


def lga_sub(ic, x0, y0, w, h, m="subgrn", notches=True):
    """An LGA substrate with its shadow and the two key notches."""
    cast(ic, x0, y0, x0 + w, y0 + h, "mask70", 0, 3)
    bevel(ic, x0, y0, x0 + w, y0 + h, m, 3)
    if notches:
        for xn in (x0, x0 + w - 4):
            fill(ic, xn, y0 + h * 3 // 10, xn + 4, y0 + h * 3 // 10 + 6, "mask70", 0)


def amd_lid(ic, x0, y0, s, m="alu"):
    """The AM2/AM3 heat spreader: square, the corners cut round, with a
    raised flat top."""
    cast(ic, x0, y0, x0 + s, y0 + s, "subgrn", 0)
    bevel(ic, x0, y0, x0 + s, y0 + s, m, 3)
    bevel(ic, x0 + 4, y0 + 4, x0 + s - 4, y0 + s - 4, m, 4)
    for cx, cy in ((0, 0), (s - 1, 0), (0, s - 1), (s - 1, s - 1)):
        for d in range(3):
            ic.put(x0 + cx + (d if cx == 0 else -d), y0 + cy, "mask70", 0)
            ic.put(x0 + cx, y0 + cy + (d if cy == 0 else -d), "mask70", 0)


def cdual():
    """Pentium D 820 (2005), LGA775 turned over to its lands, top-down.
    Sources: the sourced notes in icon_batch3b_cpus.py (c-dual turned over
    to the lands). Landmarks: the green substrate with its two notches, the
    field of flat gold land pads (bigger and flatter than the P4's pins),
    the block of brown capacitors in the bare middle."""
    ic = Icon()
    x0, y0, s = 24, 24, 80
    lga_sub(ic, x0, y0, s, s)
    for y in range(y0 + 4, y0 + s - 4, 3):
        for x in range(x0 + 6, x0 + s - 6, 3):
            if x0 + 26 < x < x0 + s - 28 and y0 + 22 < y < y0 + s - 24:
                continue
            ic.put(x, y, "gold", 5)
            ic.put(x + 1, y, "gold", 3)
            ic.put(x, y + 1, "gold", 2)
            ic.put(x + 1, y + 1, "gold", 1)
    for i in range(6):
        for j in range(5):
            bevel(ic, x0 + 30 + i * 4, y0 + 28 + j * 5, x0 + 32 + i * 4, y0 + 30 + j * 5, "vlbrown", 3)
    tri(ic, x0 + 3, y0 + s - 4)
    return finish(ic, [((24, 24, 104, 104), lambda p: p[0] > 150 and p[2] < 140, 1, 9)], [(25, 30), (26, 30), (31, 29)])


def cq6600():
    """Core 2 Quad Q6600 (2007), LGA775, standalone, top-down. Sources: the
    reference sheet (two dual-core dies under one large spreader, gold
    contact test pads on the substrate); Intel LGA775 photos (green
    substrate, two key notches, the spreader with its side ears). Landmarks:
    the green substrate, the eared spreader, the rows of gold test pads
    along the top and bottom edges, pin 1 top left. No cooler (owner,
    Dec 9: standalone pieces only)."""
    ic = Icon()
    x0, y0, s = 24, 24, 80
    lga_sub(ic, x0, y0, s, s)
    for x in range(x0 + 8, x0 + s - 8, 4):                     # test pads
        fill(ic, x, y0 + 3, x + 2, y0 + 5, "gold", 3)
        fill(ic, x, y0 + s - 5, x + 2, y0 + s - 3, "gold", 3)
    bevel(ic, x0 + 6, y0 + 30, x0 + s - 6, y0 + 50, "alu", 3)  # ears
    bevel(ic, x0 + 16, y0 + 10, x0 + s - 16, y0 + s - 10, "alu", 4)
    tri(ic, x0 + 3, y0 + 7, 5, up=False)
    return finish(ic, [((40, 34, 88, 94), lambda p: sum(p) > 380, 2, 12)], [(25, 30), (26, 30), (41, 35)])


def cphenom():
    """Phenom X4 9600 (2007), AM2+, standalone, top-down. Sources: the
    reference sheet (thick nickel lid, green substrate); AMD AM2+ photos
    (the square lid with cut corners and a raised top, on a green organic
    substrate). Landmarks: the green substrate edge all round, the stepped
    thick lid, pin 1 top left. No socket or board."""
    ic = Icon()
    lga_sub(ic, 24, 24, 80, 80, notches=False)
    amd_lid(ic, 32, 32, 64)
    bevel(ic, 44, 44, 84, 84, "alu", 5)                        # the raised step
    tri(ic, 27, 27, 6, up=False)
    return finish(ic, [((44, 44, 84, 84), lambda p: sum(p) > 380, 2, 10)], [(25, 25), (26, 25), (45, 45)])


def cq9650():
    """Core 2 Quad Q9650 (2008), LGA775, standalone, top-down. Sources: the
    reference sheet (45 nm Yorkfield, stepped spreader, darker green
    substrate, gold corner index). Landmarks: the darker green substrate,
    the eared spreader with a stepped centre plate, pin 1 top left."""
    ic = Icon()
    x0, y0, s = 24, 24, 80
    lga_sub(ic, x0, y0, s, s, m="teal")
    bevel(ic, x0 + 6, y0 + 30, x0 + s - 6, y0 + 50, "alu", 3)
    bevel(ic, x0 + 14, y0 + 10, x0 + s - 14, y0 + s - 10, "alu", 3)
    bevel(ic, x0 + 22, y0 + 18, x0 + s - 22, y0 + s - 18, "alu", 5)   # the step
    tri(ic, x0 + 3, y0 + 7, 6, up=False)
    return finish(ic, [((46, 42, 82, 86), lambda p: sum(p) > 400, 2, 10)], [(25, 30), (26, 30), (47, 43)])


def ci7920():
    """Core i7-920 (2008), LGA1366, top-down. Sources: the sourced notes in
    icon_batch3b_cpus.py (LGA1366, the larger rectangular package); Intel
    LGA1366 photos (45 x 42.5 mm, the spreader with notched sides, rows of
    capacitors showing beside it). Landmarks: the wide green substrate, the
    notches top and bottom, the rectangular spreader with its side notches,
    the capacitor rows left and right."""
    ic = Icon()
    x0, y0, w, h = 19, 21, 88, 86                              # bigger than LGA775 and LGA1156 (owner, Dec 9)
    cast(ic, x0, y0, x0 + w, y0 + h, "mask70", 0, 3)
    bevel(ic, x0, y0, x0 + w, y0 + h, "subgrn", 3)
    for yn in (y0, y0 + h - 4):
        fill(ic, x0 + 26, yn, x0 + 32, yn + 4, "mask70", 0)
    for side in (x0 + 4, x0 + w - 12):
        for j in range(10):
            bevel(ic, side, y0 + 10 + j * 7, side + 7, y0 + 13 + j * 7, "vlbrown", 3)
    bevel(ic, x0 + 16, y0 + 8, x0 + w - 16, y0 + h - 8, "alu", 3)   # spreader
    bevel(ic, x0 + 20, y0 + 12, x0 + w - 20, y0 + h - 12, "alu", 4)
    for yn in (y0 + 8, y0 + h - 10):
        fill(ic, x0 + w // 2 - 4, yn, x0 + w // 2 + 4, yn + 2, "subgrn", 2)
    tri(ic, x0 + 3, y0 + 3, up=False)
    return finish(ic, [((39, 33, 87, 95), lambda p: sum(p) > 380, 2, 12)], [(20, 22), (21, 22), (40, 34)])


def cph2():
    """Phenom II X4 940 (2009), AM2+, standalone, top-down. Sources: the
    reference sheet (full nickel lid, gold corner pip); AMD Phenom II photos
    (a plain flat lid nearly to the substrate edge). Landmarks: a thin
    green border round the big flat lid, the gold pip top left, no step
    (the 9600's lid is stepped)."""
    ic = Icon()
    lga_sub(ic, 24, 24, 80, 80, notches=False)
    amd_lid(ic, 28, 28, 72)
    tri(ic, 31, 31, 7, up=False)
    return finish(ic, [((32, 32, 96, 96), lambda p: sum(p) > 380, 2, 12)], [(25, 25), (26, 25), (33, 33)])


def ci7860():
    """Core i7-860 (2009), LGA1156, standalone, top-down. Sources: the
    reference sheet (compact symmetrical spreader, twin side-latch notches,
    deep green substrate). Landmarks: the deep green substrate with a notch
    in each side, the square spreader with its front and back tabs, pin 1
    top left. No loading frame."""
    ic = Icon()
    x0, y0, s = 24, 24, 80
    lga_sub(ic, x0, y0, s, s, m="subgrn")
    bevel(ic, x0 + 30, y0 + 6, x0 + 50, y0 + 12, "alu", 3)
    bevel(ic, x0 + 30, y0 + s - 12, x0 + 50, y0 + s - 6, "alu", 3)
    bevel(ic, x0 + 14, y0 + 12, x0 + s - 14, y0 + s - 12, "alu", 4)
    tri(ic, x0 + 3, y0 + 7, 5, up=False)
    return finish(ic, [((38, 36, 90, 92), lambda p: sum(p) > 380, 2, 10)], [(25, 30), (26, 30), (39, 37)])


def cph2955():
    """Phenom II X4 955 (2009), AM3, standalone, turned over to its pins,
    top-down. Sources: the reference sheet (Socket AM3 PGA, high-density pin
    matrix, gold corner pip); AMD Phenom II underside photos (a square ring
    of gold pins round a wide bare centre holding the capacitor block, the
    pin-1 corner of the substrate cut off). Landmarks: the teal substrate
    with its cut-off top-left corner, the ring of separate gold pins (wider
    spaced than the Pentium D's land grid), the wide bare centre with its
    brown capacitor block, the gold pip by the cut corner. Distinct from the
    other Phenoms, which are drawn lid up."""
    ic = Icon()
    x0, y0, s = 22, 22, 84
    lga_sub(ic, x0, y0, s, s, m="teal", notches=False)
    for d in range(12):                                        # the cut-off pin-1 corner
        for k in range(12 - d):
            ic.put(x0 + d, y0 + k, "mask70", 0)
    for d in range(12):
        ic.put(x0 + d, y0 + 11 - d, "teal", 4)
    ring = 22
    for y in range(y0 + 5, y0 + s - 4, 4):
        for x in range(x0 + 5, x0 + s - 4, 4):
            inner = x0 + ring < x < x0 + s - ring and y0 + ring < y < y0 + s - ring
            if inner or (x - x0) + (y - y0) < 20:
                continue
            ic.put(x, y, "gold", 5)
            ic.put(x + 1, y, "gold", 3)
            ic.put(x, y + 1, "gold", 2)
            ic.put(x + 1, y + 1, "teal", 0)
    bevel(ic, x0 + ring + 2, y0 + ring + 2, x0 + s - ring - 2, y0 + s - ring - 2, "teal", 2)
    for i in range(5):                                         # the capacitor block
        for j in range(5):
            bevel(ic, x0 + 30 + i * 5, y0 + 30 + j * 5, x0 + 33 + i * 5, y0 + 33 + j * 5, "vlbrown", 3)
    tri(ic, x0 + 13, y0 + 4, 4, up=False)
    return finish(ic, [], [(35, 23), (36, 23), (23, 35)])


def c1100t():
    """Phenom II X6 1100T (2010), AM3, standalone, lid up, top-down. Sources:
    the reference sheet (flat nickel-plated heat cap, gold corner triangle);
    AMD Thuban photos (the AM3 lid on a darker substrate). Landmarks: the
    dark substrate, the flat lid with its cut corners and a fine engraved
    border, pin 1 top left."""
    ic = Icon()
    lga_sub(ic, 24, 24, 80, 80, m="teal", notches=False)
    amd_lid(ic, 30, 30, 68)
    for x in range(40, 88):
        ic.put(x, 40, "alu", 2)
        ic.put(x, 87, "alu", 2)
    for y in range(40, 88):
        ic.put(40, y, "alu", 2)
        ic.put(87, y, "alu", 2)
    tri(ic, 27, 27, 6, up=False)
    return finish(ic, [((40, 40, 88, 88), lambda p: sum(p) > 380, 2, 12)], [(25, 25), (26, 25), (41, 41)])


# ------------------------------------- 5-category batch C (2011-2017 CPUs)
def tabs_lid(ic, x0, y0, s, sub="subgrn", tab=True):
    """LGA1155/1150/1151: the square substrate with its two notches near the
    top edge, the spreader with a tab front and back, pin 1 top left."""
    cast(ic, x0, y0, x0 + s, y0 + s, "mask70", 0, 3)
    bevel(ic, x0, y0, x0 + s, y0 + s, sub, 3)
    for xn in (x0 + s // 5, x0 + s - s // 5 - 5):
        fill(ic, xn, y0, xn + 5, y0 + 4, "mask70", 0)
    k = s // 6
    if tab:
        bevel(ic, x0 + s // 2 - 8, y0 + k - 5, x0 + s // 2 + 8, y0 + k + 1, "alu", 3)
        bevel(ic, x0 + s // 2 - 8, y0 + s - k - 1, x0 + s // 2 + 8, y0 + s - k + 5, "alu", 3)
    bevel(ic, x0 + k, y0 + k, x0 + s - k, y0 + s - k, "alu", 4)
    tri(ic, x0 + 3, y0 + 3, 5, up=False)


def c2600k():
    """Core i7-2600K (2011), LGA1155, standalone, top-down. Sources: the
    reference sheet and Wikimedia Commons top view (polished spreader with
    flared base wings, two key slots near the top corners). Landmarks: the
    green substrate with its two top notches, the spreader with wide flared
    wings left and right, pin 1 top left."""
    ic = Icon()
    x0, y0, s = 24, 24, 80
    tabs_lid(ic, x0, y0, s, tab=False)
    bevel(ic, x0 + 6, y0 + 34, x0 + s - 6, y0 + 46, "alu", 3)  # flared wings
    bevel(ic, x0 + 14, y0 + 14, x0 + s - 14, y0 + s - 14, "alu", 4)
    tri(ic, x0 + 3, y0 + 3, 5, up=False)
    return finish(ic, [((38, 38, 90, 90), lambda p: sum(p) > 380, 2, 12)], [(25, 30), (26, 30), (39, 39)])


def cfx8150():
    """FX-8150 (2011), AM3+, standalone, top-down. Sources: the reference
    sheet (broad lid, dark green substrate). Landmarks: the dark green
    substrate, the broad lid with cut corners and a dark centre stamp
    block, pin 1 top left."""
    ic = Icon()
    lga_sub(ic, 24, 24, 80, 80, m="subgrn", notches=False)
    amd_lid(ic, 30, 30, 68)
    bevel(ic, 46, 50, 82, 78, "alu", 2)                        # the stamp block, blank
    tri(ic, 27, 27, 6, up=False)
    return finish(ic, [((34, 34, 94, 94), lambda p: sum(p) > 420, 2, 12)], [(25, 25), (26, 25), (35, 35)])


def land_side(ic, x0, y0, s, sub, island):
    """An LGA package turned over: the fine land grid edge to edge round a
    bare centre, with the capacitor island in it."""
    cast(ic, x0, y0, x0 + s, y0 + s, "mask70", 0, 3)
    bevel(ic, x0, y0, x0 + s, y0 + s, sub, 3)
    for xn in (x0 + s // 5, x0 + s - s // 5 - 5):
        fill(ic, xn, y0, xn + 5, y0 + 4, "mask70", 0)
    c0, c1 = x0 + s // 2 - island, x0 + s // 2 + island
    for y in range(y0 + 5, y0 + s - 3, 2):
        for x in range(x0 + 4 + (y // 2) % 2, x0 + s - 3, 2):
            if c0 - 2 < x < c1 + 2 and c0 - 2 < y - y0 + x0 < c1 + 2:
                continue
            ic.put(x, y, "gold", 4 if (x + y) % 4 == 0 else 3)
    return c0, c1


def c3770k():
    """Core i7-3770K (2012), LGA1155, standalone, top-down. Sources: the
    reference sheet (thin substrate, nickel spreader, a small marker dot).
    Landmarks: the green substrate with its two top notches, the plain
    square spreader with front and back tabs, a dark marker dot near its
    corner, pin 1 top left."""
    ic = Icon()
    tabs_lid(ic, 24, 24, 80)
    bevel(ic, 80, 80, 84, 84, "alu", 1)                        # marker dot
    return finish(ic, [((38, 38, 90, 90), lambda p: sum(p) > 380, 2, 12)], [(25, 30), (26, 30), (39, 39)])


def c4770k():
    """Core i7-4770K (2013), LGA1150, standalone, top-down. Sources: the
    reference sheet (FIVR surface capacitors, keyed side notches).
    Landmarks: the green substrate with a notch in each side, the rows of
    small capacitors down both sides of the spreader, the tabbed spreader,
    pin 1 top left."""
    ic = Icon()
    x0, y0, s = 24, 24, 80
    lga_sub(ic, x0, y0, s, s)
    for side in (x0 + 6, x0 + s - 11):
        for j in range(10):
            bevel(ic, side, y0 + 10 + j * 6, side + 5, y0 + 13 + j * 6, "vlbrown", 3)
    bevel(ic, x0 + 30, y0 + 8, x0 + 50, y0 + 14, "alu", 3)
    bevel(ic, x0 + 30, y0 + s - 14, x0 + 50, y0 + s - 8, "alu", 3)
    bevel(ic, x0 + 16, y0 + 14, x0 + s - 16, y0 + s - 14, "alu", 4)
    tri(ic, x0 + 3, y0 + 3, 5, up=False)
    return finish(ic, [((40, 38, 88, 90), lambda p: sum(p) > 380, 2, 12)], [(25, 30), (26, 30), (41, 39)])


def c4790k():
    """Core i7-4790K (2014), LGA1150 turned over, standalone, top-down.
    Sources: the reference sheet (the updated underside capacitor array of
    Devil's Canyon). Landmarks: the fine gold land grid, the wide centre
    with its long double row of capacitors across it, the side notches.
    No cooler (owner, Dec 9: standalone pieces only)."""
    ic = Icon()
    c0, c1 = land_side(ic, 24, 24, 80, "subgrn", 18)
    for i in range(8):
        for j in range(2):
            bevel(ic, c0 + 2 + i * 4, 60 + j * 6, c0 + 5 + i * 4, 64 + j * 6, "vlbrown", 3)
    return finish(ic, [((24, 24, 104, 104), lambda p: p[0] > 150 and p[2] < 140, 1, 10)], [(25, 30), (26, 30)])


def c6700k():
    """Core i7-6700K (2015), LGA1151, standalone, top-down. Sources: the
    reference sheet (ultrathin substrate, broad-shouldered spreader with an
    etched alignment bar). Landmarks: the thin teal-green substrate edge,
    the broad spreader with square shoulders, the etched bar across its top
    third, pin 1 top left."""
    ic = Icon()
    x0, y0, s = 24, 24, 80
    lga_sub(ic, x0, y0, s, s, m="teal")
    bevel(ic, x0 + 8, y0 + 8, x0 + s - 8, y0 + s - 8, "alu", 4)   # broad shoulders
    fill(ic, x0 + 18, y0 + 26, x0 + s - 18, y0 + 28, "alu", 1)    # etched bar
    tri(ic, x0 + 3, y0 + 3, 4, up=False)
    return finish(ic, [((32, 32, 96, 96), lambda p: sum(p) > 380, 2, 12)], [(25, 30), (26, 30), (33, 33)])


def c7700k():
    """Core i7-7700K (2017), LGA1151, standalone, top-down. Sources: the
    reference sheet (revised spreader with a stepped lip, gold pin-1
    corner). Landmarks: the thin teal substrate, the spreader's outer lip
    and raised inner plate (two steps), pin 1 top left."""
    ic = Icon()
    x0, y0, s = 24, 24, 80
    lga_sub(ic, x0, y0, s, s, m="teal")
    bevel(ic, x0 + 10, y0 + 10, x0 + s - 10, y0 + s - 10, "alu", 2)   # the lip
    bevel(ic, x0 + 16, y0 + 16, x0 + s - 16, y0 + s - 16, "alu", 4)
    tri(ic, x0 + 3, y0 + 3, 6, up=False)
    return finish(ic, [((40, 40, 88, 88), lambda p: sum(p) > 380, 2, 12)], [(25, 30), (26, 30), (41, 41)])


def c1800x():
    """Ryzen 7 1800X (2017), AM4, standalone, top-down. Sources: the
    reference sheet (large square nickel lid, gold corner triangle); AMD
    Ryzen photos (the lid with notched sides and small corner cut-outs over
    a green substrate). Landmarks: the green substrate, the big lid with
    its notched sides and corner cut-outs, pin 1 top left. Kept apart from
    c-a64 by the notched lid and the larger size."""
    ic = Icon()
    lga_sub(ic, 22, 22, 84, 84, notches=False)
    bevel(ic, 26, 26, 102, 102, "alu", 3)
    bevel(ic, 30, 30, 98, 98, "alu", 4)
    for xn in (44, 78):                                        # notched sides
        fill(ic, xn, 26, xn + 6, 29, "subgrn", 2)
        fill(ic, xn, 99, xn + 6, 102, "subgrn", 2)
    for yn in (44, 78):
        fill(ic, 26, yn, 29, yn + 6, "subgrn", 2)
        fill(ic, 99, yn, 102, yn + 6, "subgrn", 2)
    for cx, cy in ((26, 26), (99, 26), (26, 99), (99, 99)):
        fill(ic, cx, cy, cx + 3, cy + 3, "subgrn", 2)
    tri(ic, 30, 30, 6, up=False)
    return finish(ic, [((30, 30, 98, 98), lambda p: sum(p) > 400, 2, 12)], [(23, 23), (24, 23), (31, 31)])


def c1950x():
    """Threadripper 1950X (2017), TR4, in its orange carrier frame, top-down.
    Sources: the sourced notes in icon_batch3b_cpus.py (Threadripper in its
    orange carrier frame, the ridge on the lid). Landmarks: the bright
    orange plastic frame with its rails and handle tabs, the big rectangular
    lid with its raised ridge, the green substrate edge."""
    ic = Icon()
    cast(ic, 18, 26, 106, 104, "mask70", 0, 3)
    bevel(ic, 18, 26, 106, 104, "amber", 2)                    # orange carrier
    bevel(ic, 20, 28, 104, 102, "amber", 3)
    for xh in (18, 102):                                       # handle tabs
        bevel(ic, xh, 52, xh + 4, 78, "amber", 1)
    bevel(ic, 28, 34, 96, 96, "subgrn", 3)
    bevel(ic, 32, 38, 92, 92, "alu", 3)                        # the lid
    bevel(ic, 36, 42, 88, 88, "alu", 4)
    bevel(ic, 40, 60, 84, 70, "alu", 5)                        # the ridge
    tri(ic, 30, 36, 5, up=False)
    return finish(ic, [((36, 42, 90, 88), lambda p: sum(p) > 400, 2, 12)], [(19, 27), (20, 27), (37, 43)], sheen_min=150)


# ------------------------------------- 5-category batch D (2017-2022 CPUs)
def am4_lid(ic, x0, s, sub="subgrn", lid="alu", notch=6):
    """The AM4 package lid up: the square substrate, the big lid with a
    notch in the middle of each side and a small cut-out at each corner."""
    lga_sub(ic, x0, x0, s, s, m=sub, notches=False)
    a, b = x0 + 4, x0 + s - 4
    bevel(ic, a, a, b, b, lid, 3)
    bevel(ic, a + 4, a + 4, b - 4, b - 4, lid, 4)
    m = (a + b) // 2
    for c in (m - 17, m + 11):
        fill(ic, c, a, c + notch, a + 3, sub, 2)
        fill(ic, c, b - 3, c + notch, b, sub, 2)
        fill(ic, a, c, a + 3, c + notch, sub, 2)
        fill(ic, b - 3, c, b, c + notch, sub, 2)
    for cx, cy in ((a, a), (b - 3, a), (a, b - 3), (b - 3, b - 3)):
        fill(ic, cx, cy, cx + 3, cy + 3, sub, 2)
    return a, b


# ------------------------------------- 5-category batch D (2017-2022 CPUs)
def am4_lid(ic, x0, s, sub="subgrn", lid="alu", notch=6):
    """The AM4 package lid up: the square substrate, the big lid with a
    notch in the middle of each side and a small cut-out at each corner."""
    lga_sub(ic, x0, x0, s, s, m=sub, notches=False)
    a, b = x0 + 4, x0 + s - 4
    bevel(ic, a, a, b, b, lid, 3)
    bevel(ic, a + 4, a + 4, b - 4, b - 4, lid, 4)
    m = (a + b) // 2
    for c in (m - 17, m + 11):
        fill(ic, c, a, c + notch, a + 3, sub, 2)
        fill(ic, c, b - 3, c + notch, b, sub, 2)
        fill(ic, a, c, a + 3, c + notch, sub, 2)
        fill(ic, b - 3, c, b, c + notch, sub, 2)
    for cx, cy in ((a, a), (b - 3, a), (a, b - 3), (b - 3, b - 3)):
        fill(ic, cx, cy, cx + 3, cy + 3, sub, 2)
    return a, b


def c8700k():
    """Core i7-8700K (2017), LGA1151 v2, standalone, top-down. Sources: the
    reference sheet (Coffee Lake: thin green substrate, the spreader with
    its stepped lip); Intel Coffee Lake top photos (a short row of surface
    capacitors left of the spreader). Landmarks: the green substrate with
    the two top notches, the lipped spreader, the column of small brown
    capacitors on its left, pin 1 top left. Same family as c-7700k (lip),
    kept apart by the green substrate and the capacitor column."""
    ic = Icon()
    x0, y0, s = 24, 24, 80
    tabs_lid(ic, x0, y0, s, tab=False)
    bevel(ic, x0 + 14, y0 + 10, x0 + s - 10, y0 + s - 10, "alu", 2)   # the lip
    bevel(ic, x0 + 20, y0 + 16, x0 + s - 16, y0 + s - 16, "alu", 4)
    for j in range(7):
        bevel(ic, x0 + 5, y0 + 18 + j * 7, x0 + 10, y0 + 22 + j * 7, "vlbrown", 3)
    tri(ic, x0 + 3, y0 + 3, 5, up=False)
    return finish(ic, [((44, 40, 90, 88), lambda p: sum(p) > 380, 2, 12)], [(25, 30), (26, 30), (45, 41)])


def c9900k():
    """Core i9-9900K (2018), LGA1151 v2, soldered, standalone, top-down.
    Sources: the reference sheet (thicker soldered spreader, wider than the
    7700K's); Intel Coffee Lake Refresh photos (the spreader nearly
    edge to edge, a dark substrate rim). Landmarks: the dark teal rim, the
    near-full-width thick spreader with a bevelled edge and a raised
    centre plate, the notches, a big gold pin-1 triangle."""
    ic = Icon()
    x0, y0, s = 24, 24, 80
    tabs_lid(ic, x0, y0, s, sub="teal", tab=False)
    bevel(ic, x0 + 6, y0 + 7, x0 + s - 6, y0 + s - 6, "steel", 3)    # thick bevelled edge
    bevel(ic, x0 + 9, y0 + 10, x0 + s - 9, y0 + s - 9, "alu", 3)
    bevel(ic, x0 + 18, y0 + 19, x0 + s - 18, y0 + s - 18, "alu", 5)  # raised plate
    tri(ic, x0 + 2, y0 + 2, 6, up=False)
    return finish(ic, [((42, 43, 86, 86), lambda p: sum(p) > 420, 2, 12)], [(25, 30), (26, 30), (43, 44)])


def c2700x():
    """Ryzen 7 2700X (2018), AM4, standalone, top-down. Sources: the
    reference sheet (the AM4 lid, gold corner triangle); AMD Zen+ photos
    (the same notched lid as the 1800X). Landmarks: the green substrate,
    the notched lid, pin 1 top left, and a fine engraved frame round the
    lid's face. Same family as c-1800x; the frame tells them apart."""
    ic = Icon()
    a, b = am4_lid(ic, 22, 84)
    for t in range(a + 10, b - 10):
        ic.put(t, a + 10, "alu", 2)
        ic.put(t, b - 11, "alu", 2)
        ic.put(a + 10, t, "alu", 2)
        ic.put(b - 11, t, "alu", 2)
    tri(ic, a + 4, a + 4, 6, up=False)
    return finish(ic, [((30, 30, 98, 98), lambda p: sum(p) > 400, 2, 12)], [(23, 23), (24, 23), (31, 31)])


def c3950x():
    """Ryzen 9 3950X (2019), AM4, standalone, top-down. Sources: the
    reference sheet (the AM4 lid on a darker substrate); AMD Matisse photos
    (the same notched lid). Landmarks: the dark teal substrate, the notched
    lid with a brushed band across its middle, pin 1 top left. Same AM4
    family as the 1800X and 2700X; the darker substrate and the brushed
    band tell it apart."""
    ic = Icon()
    a, b = am4_lid(ic, 22, 84, sub="teal")
    for y in range(a + 24, b - 24):
        for x in range(a + 6, b - 6):
            if (x + 2 * y) % 5 == 0:
                ic.put(x, y, "alu", 3)
    tri(ic, a + 4, a + 4, 6, up=False)
    return finish(ic, [((30, 30, 98, 98), lambda p: sum(p) > 400, 2, 12)], [(23, 23), (24, 23), (31, 31)])


def c5950x():
    """Ryzen 9 5950X (2020), AM4, standalone, top-down. Sources: the
    reference sheet (AM4 lid, gold triangle); AMD Vermeer photos (the
    notched lid, darker nickel). Landmarks: the green substrate, the darker
    notched lid with a raised square plate in its centre, pin 1 top left.
    Same AM4 family; the darker lid and centre plate tell it apart."""
    ic = Icon()
    a, b = am4_lid(ic, 22, 84, lid="steel")
    bevel(ic, a + 18, a + 18, b - 18, b - 18, "steel", 5)
    tri(ic, a + 4, a + 4, 7, up=False)
    return finish(ic, [((30, 30, 98, 98), lambda p: sum(p) > 360, 2, 12)], [(23, 23), (24, 23), (49, 49)])


def tr_carrier(ic, sub="subgrn"):
    """The Threadripper package in its orange carrier frame (kept, owner
    Dec 9)."""
    cast(ic, 18, 26, 106, 104, "mask70", 0, 3)
    bevel(ic, 18, 26, 106, 104, "amber", 2)
    bevel(ic, 20, 28, 104, 102, "amber", 3)
    for xh in (18, 102):
        bevel(ic, xh, 52, xh + 4, 78, "amber", 1)
    bevel(ic, 28, 34, 96, 96, sub, 3)
    bevel(ic, 32, 38, 92, 92, "alu", 3)
    bevel(ic, 36, 42, 88, 88, "alu", 4)


def c2990wx():
    """Threadripper 2990WX (2018), TR4, in its orange carrier frame,
    top-down. Sources: the sourced notes in icon_batch3b_cpus.py (the
    carrier frame); AMD Colfax photos (the same TR4 lid, 32 cores under
    it). Landmarks: the orange frame with rails and handle tabs, the big
    lid with two parallel raised ridges, the green substrate edge. Same
    family as c-1950x (one ridge); the twin ridges tell it apart."""
    ic = Icon()
    tr_carrier(ic, sub="teal")
    bevel(ic, 40, 52, 84, 60, "alu", 5)                        # twin ridges
    bevel(ic, 40, 70, 84, 78, "alu", 5)
    tri(ic, 30, 36, 5, up=False)
    return finish(ic, [((36, 42, 90, 88), lambda p: sum(p) > 400, 2, 12)], [(19, 27), (20, 27), (37, 43)], sheen_min=150)


def lga1700(ic, sub="subgrn", lid="alu"):
    """LGA1700: the long rectangular substrate (45 x 37.5 mm) with two key
    notches in each long side, the spreader with its narrow waist (wings
    at each end), pin 1 top left."""
    x0, y0, x1, y1 = 18, 30, 110, 100
    cast(ic, x0, y0, x1, y1, "mask70", 0, 3)
    bevel(ic, x0, y0, x1, y1, sub, 3)
    for xn in (x0 + 18, x1 - 24):
        fill(ic, xn, y0, xn + 6, y0 + 4, "mask70", 0)
        fill(ic, xn, y1 - 4, xn + 6, y1, "mask70", 0)
    bevel(ic, x0 + 8, y0 + 8, x0 + 24, y1 - 8, lid, 3)            # end wings
    bevel(ic, x1 - 24, y0 + 8, x1 - 8, y1 - 8, lid, 3)
    bevel(ic, x0 + 16, y0 + 14, x1 - 16, y1 - 14, lid, 4)          # the main face
    tri(ic, x0 + 3, y0 + 3, 6, up=False)
    return x0, y0, x1, y1


def c12900k():
    """Core i9-12900K (2021), LGA1700, standalone, top-down. Sources: the
    reference sheet (rectangular Alder Lake package, spreader with end
    wings); Intel Alder Lake top photos. Landmarks: the long rectangle
    (the only non-square socket in the set), the notched long sides, the
    winged spreader, pin 1 top left."""
    ic = Icon()
    lga1700(ic)
    return finish(ic, [((34, 44, 94, 86), lambda p: sum(p) > 400, 2, 12)], [(19, 31), (20, 31), (35, 45)])


def c13900k():
    """Core i9-13900K (2022), LGA1700, standalone, top-down. Sources: the
    reference sheet (Raptor Lake: the same LGA1700 package); Intel photos.
    Landmarks: the long rectangle with notched sides, the winged spreader
    on a darker teal substrate, a raised plate in the centre of the face.
    Same family as c-12900k; the teal substrate and raised plate tell it
    apart."""
    ic = Icon()
    x0, y0, x1, y1 = lga1700(ic, sub="teal")
    bevel(ic, x0 + 26, y0 + 22, x1 - 26, y1 - 22, "alu", 5)      # raised centre plate
    return finish(ic, [((34, 44, 94, 86), lambda p: sum(p) > 400, 2, 12)], [(19, 31), (20, 31), (35, 45)])


def c7950x():
    """Ryzen 9 7950X (2022), AM5 (LGA), standalone, top-down. Sources: the
    reference sheet (AM5 lid); AMD Raphael photos (the lid's eight
    cut-outs, two in each side, with surface capacitors showing in them).
    Landmarks: the square green substrate with two side notches, the lid
    with its eight deep cut-outs and the brown capacitors inside them, pin
    1 top left. Unlike any other lid in the set."""
    ic = Icon()
    lga_sub(ic, 22, 22, 84, 84)
    a, b = 26, 102
    bevel(ic, a, a, b, b, "alu", 3)
    bevel(ic, a + 4, a + 4, b - 4, b - 4, "alu", 4)
    for c in (38, 76):                                         # the eight cut-outs
        for (x, y, w, h) in ((c, a, 14, 10), (c, b - 10, 14, 10), (a, c, 10, 14), (b - 10, c, 10, 14)):
            fill(ic, x, y, x + w, y + h, "subgrn", 2)
            for k in range(3):
                cx = x + 2 + k * 4 if w > h else x + 3
                cy = y + 3 if w > h else y + 2 + k * 4
                bevel(ic, cx, cy, cx + 3, cy + 3, "vlbrown", 3)
    tri(ic, a + 4, a + 4, 6, up=False)
    return finish(ic, [((40, 40, 90, 90), lambda p: sum(p) > 400, 2, 12)], [(23, 23), (24, 23), (41, 41)])


ICONS = {
    "bench/c-8080": c8080, "bench/c-6502": c6502, "bench/c-z80": cz80,
    "bench/c-8088": c8088, "bench/c-286": c286, "bench/c-486": c486,
    "bench/c-p2": cp2, "bench/c-tbird": ctbird, "bench/c-e6600": ce6600,
    # batch 1 (1974-1984), oldest first
    "bench/c-6800": c6800, "bench/c-tms9900": ctms9900, "bench/c-8086": c8086,
    "bench/c-6809": c6809, "bench/c-68000": c68000, "bench/c-6510": c6510,
    "bench/c-v20": cv20, "bench/c-68020": c68020, "bench/c-65c816": c65c816,
    # batch 2 (1985-1992), oldest first
    "bench/c-386": c386, "bench/c-8502": c8502, "bench/c-arm2": carm2,
    "bench/c-68030": c68030, "bench/c-386sx": c386sx, "bench/c-68040": c68040,
    "bench/c-am386": cam386, "bench/c-486sx": c486sx, "bench/c-cx486dlc": ccx486dlc,
    # batch 3 (1992-1995), oldest first
    "bench/c-486dx2": c486dx2, "bench/c-am486": cam486, "bench/c-586": c586,
    "bench/c-ppc601": cppc601, "bench/c-nx586": cnx586, "bench/c-p54c": cp54c,
    "bench/c-cx5x86": ccx5x86, "bench/c-586pro": c586pro, "bench/c-am5x86": cam5x86,
    # batch 4 (1996-1998), oldest first
    "bench/c-k5": ck5, "bench/c-6x86": c6x86, "bench/c-586mmx": c586mmx,
    "bench/c-k6": ck6, "bench/c-6x86mx": c6x86mx, "bench/c-c6": cc6,
    "bench/c-ppc750": cppc750, "bench/c-300a": c300a, "bench/c-k62": ck62,
    # batch 5 (1999-2005), oldest first
    "bench/c-k7": ck7, "bench/c-p3": cp3, "bench/c-p3-1000": cp31000,
    "bench/c-p4a": cp4a, "bench/c-xp": cxp, "bench/c-p4": cp4,
    "bench/c-a64": ca64, "bench/c-p4560": cp4560, "bench/c-x2": cx2,
    # 5-category batch A (the two 1998 Socket 7 chips batch 4 left out)
    "bench/c-mii": cmii, "bench/c-mp6": cmp6,
    # 5-category batch B (2005-2010)
    "bench/c-dual": cdual, "bench/c-q6600": cq6600, "bench/c-phenom": cphenom,
    "bench/c-q9650": cq9650, "bench/c-i7920": ci7920, "bench/c-ph2": cph2,
    "bench/c-i7860": ci7860, "bench/c-ph2-955": cph2955, "bench/c-1100t": c1100t,
    # 5-category batch C (2011-2017)
    "bench/c-2600k": c2600k, "bench/c-fx8150": cfx8150, "bench/c-3770k": c3770k,
    "bench/c-4770k": c4770k, "bench/c-4790k": c4790k, "bench/c-6700k": c6700k,
    "bench/c-7700k": c7700k, "bench/c-1800x": c1800x, "bench/c-1950x": c1950x,
    # 5-category batch D (2017-2022)
    "bench/c-8700k": c8700k, "bench/c-2700x": c2700x, "bench/c-2990wx": c2990wx,
    "bench/c-9900k": c9900k, "bench/c-3950x": c3950x, "bench/c-5950x": c5950x,
    "bench/c-12900k": c12900k, "bench/c-7950x": c7950x, "bench/c-13900k": c13900k,
}
# --------------------------- batch D craft layer (owner, Dec 9: Dark Hero depth)
def grain(ic, x0, y0, x1, y1, m="alu", hi=5, lo=None):
    """Fine lapped grain on a heat spreader: sparse diagonal steps."""
    for y in range(y0, y1):
        for x in range(x0, x1):
            k = (x * 3 + y * 7) % 23
            if k == 0:
                ic.put(x, y, m, hi)
            elif k == 11 and lo is not None:
                ic.put(x, y, m, lo)


def smd(ic, x, y, n, horiz=True, gap=5):
    """Tiny surface-mount capacitors: a brown body with tinned ends."""
    for i in range(n):
        cx, cy = (x + i * gap, y) if horiz else (x, y + i * gap)
        if horiz:
            ic.put(cx, cy, "tinned", 4)
            ic.put(cx + 1, cy, "vlbrown", 4)
            ic.put(cx + 2, cy, "tinned", 2)
        else:
            ic.put(cx, cy, "tinned", 4)
            ic.put(cx, cy + 1, "vlbrown", 4)
            ic.put(cx, cy + 2, "tinned", 2)


def _d_lga1151(ic):
    grain(ic, 46, 42, 86, 86)
    smd(ic, 42, 99, 9)


def _d_am4(ic):
    grain(ic, 32, 32, 96, 96)
    for x in range(36, 92):                                    # the lid's machined edge
        ic.put(x, 99, "alu", 1)


def _d_tr(ic):
    for x in range(24, 101, 2):                                # carrier rails
        ic.put(x, 30, "amber", 4)
        ic.put(x, 100, "amber", 1)
    grain(ic, 38, 44, 86, 86)
    for sx, sy in ((22, 30), (100, 30), (22, 96), (100, 96)):
        bevel(ic, sx, sy, sx + 3, sy + 3, "steel", 4)


def _d_lga1700(ic):
    grain(ic, 36, 46, 92, 84)
    smd(ic, 28, 34, 7, gap=7)
    smd(ic, 28, 95, 7, gap=7)


def _d_am5(ic):
    grain(ic, 40, 40, 90, 90)
    for x in range(38, 92):
        ic.put(x, 99, "alu", 1)


CPU_DETAIL = {
    "c-8700k": _d_lga1151, "c-9900k": _d_lga1151, "c-2700x": _d_am4, "c-3950x": _d_am4,
    "c-5950x": _d_am4, "c-2990wx": _d_tr, "c-12900k": _d_lga1700, "c-13900k": _d_lga1700,
    "c-7950x": _d_am5,
}
for _id, _fn in CPU_DETAIL.items():
    ICONS["bench/" + _id] = deep(with_detail(ICONS["bench/" + _id], _fn))



def main(root, only=None):
    for name, fn in ICONS.items():
        if only and name not in only:
            continue
        save_small(fn(), os.path.join(root, f"{name}.png"))


if __name__ == "__main__":
    root = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "public", "icons")
    main(root, sys.argv[2].split(",") if len(sys.argv) > 2 else None)
