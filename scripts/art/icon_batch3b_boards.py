"""Icon batch 3b, boards, redone in mini-batches of 8-10 (owner, Dec 8, 2026).
Each board is composed by hand in its own function from its checked
layout: no shared board renderer, no auto-placed parts, no text. The source
notes for each board are in its docstring; anything not confirmed is
marked FLAG.

Mini-batch 1 (1975-1979, approved Dec 8): b-altair, b-altair680, b-imsai,
b-orchard1, b-orchard2, b-orchard2p, b-pet, b-trs80, b-ti994.
Mini-batch 2 (1980-1984, approved Dec 8): b-trs80m3 (tan on the next pass,
owner), b-vic20, b-c64, b-orchard2e, b-5150, b-5160, b-at, b-deskpro86,
b-mac128.
Mini-batch 3 (1980-1989, approved Dec 8): b-amiga1000, b-520st, b-ps2m30,
b-deskpro, b-deskpro386s, b-deskpro486, b-coco, b-zx81, b-ti994a.
Mini-batch 4 (1981-1984, approved Dec 8): b-bbcb, b-pc9801, b-zxspectrum,
b-800xl, b-lisa, b-portable, b-tandy1000, b-pcjr, b-cpc464 (gate array
shield box per the owner's tweak).
Mini-batch 5 (1985-1987, approved Dec 8): b-c128, b-turbopc, b-iigs,
b-macplus, b-1040st, b-pc1512, b-neat, b-a500, b-mac2.
Mini-batch 6 (1987-1992, the last of Part A, approved Dec 8): b-ps2m50,
b-a310, b-4dx2, b-420tx, b-vlb, b-a1200.
Part B mini-batch 1 (signed off as-is, Dec 9): the three Part A boards #224 added (b-a2000,
b-nextcube, b-a4000), then b-430lx, b-nxvl, b-430nx, b-pm6100, b-430fx,
b-440fx.
Part B mini-batch 2 (1997-1999, signed off as-is, Dec 9): b-430tx, b-440lx, b-mvp3, b-440bx,
b-imac, b-be6, b-amd750, b-820, b-bp6.
Part B mini-batch 3 (2000-2003, signed off as-is, Dec 9): b-kt7, b-815e, b-pro133a, b-845,
b-kt266a, b-850, b-8rda, b-875p, b-ic7.
Part B mini-batch 4 (2003-2007, v1 kept as-is, owner Dec 9): b-k8t800, b-nf3, b-nf4, b-915btx,
b-nf3gb, b-lanparty, b-945p, b-p965, b-p35.
Part B mini-batch 5 (2007-2008, the last of Part B, in release order;
signed off as-is Dec 9, including the six-DIMM X58):
b-790fx, b-x48, b-p45, b-x58.
Part C (2009 on) goes in at release years with the 5-category mixed
batches once CPUs and cards reach the same year; batch B (Dec 9): b-x58c,
b-p55, b-790fx-am3.

Camera (owner, Dec 8, docs/game-rules.md "Camera and framing"): straight
top-down for boards, straight front elevation for front-panel systems; no
three-quarter views. About five bold landmarks, all inside x and y 18-110
(the bench list zooms 1.4x and shows only that middle area), readable at
128, at 64 px and in that crop.

Light (Symphony of the Night): a warm key light from the top left with
half-step dithered falloff to the bottom right, raised parts lit on their
top and left edges and dark on their bottom and right, a cast shadow down
and right, the outline, and a cold 1 px rim on the right and lower right.

Usage: python3 scripts/art/icon_batch3b_boards.py [public/icons]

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
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from icon_batch0 import N, R, RIM, SHADOW, Icon  # noqa: E402
from icon_batch1 import cap_colours, floor_shadow  # noqa: E402
import icon_batch2  # noqa: E402,F401
import icon_batch3  # noqa: E402,F401
import icon_batch3c  # noqa: E402,F401
import icon_batch3b_cpus  # noqa: E402,F401
from shrink_icons import save_small  # noqa: E402

R.update({
    # deep 1970s solder mask (owner, Dec 8: dark green on all nine boards)
    "mask70": [(3, 12, 12), (6, 24, 20), (10, 38, 28), (16, 56, 38), (28, 80, 50), (54, 116, 70), (96, 156, 96)],
    # tinned copper showing through on the Apple I (owner: yellow/tan traces)
    "tinned": [(40, 34, 18), (84, 70, 34), (138, 116, 58), (190, 166, 96), (232, 214, 150)],
    "silk": [(70, 84, 78), (130, 146, 132), (196, 206, 190), (236, 240, 226)],
    "sprague": [(6, 14, 46), (14, 32, 92), (28, 62, 150), (62, 112, 206), (130, 176, 240), (206, 226, 255)],
    "panel": [(5, 5, 9), (12, 12, 18), (22, 22, 30), (34, 34, 46), (54, 54, 70), (86, 86, 104)],
    "ledred": [(70, 6, 10), (150, 16, 20), (230, 40, 36), (255, 120, 100), (255, 200, 180)],
    "paddle_r": [(48, 6, 12), (104, 14, 22), (170, 32, 36), (222, 76, 70), (252, 150, 128), (255, 210, 190)],
    "paddle_b": [(8, 12, 46), (16, 34, 104), (30, 66, 170), (74, 120, 224), (150, 186, 250), (212, 228, 255)],
    "imsai_blue": [(6, 14, 40), (12, 30, 78), (22, 52, 122), (40, 82, 166), (80, 126, 206), (150, 186, 236)],
    "chipb": [(6, 6, 12), (12, 12, 20), (22, 22, 32), (36, 36, 50), (58, 58, 76), (92, 94, 112)],
    "cer": [(60, 46, 58), (110, 96, 100), (164, 150, 140), (212, 200, 180), (240, 232, 210), (252, 248, 236)],
    "case_g": [(26, 28, 40), (54, 58, 74), (88, 92, 106), (128, 132, 142), (170, 172, 176), (210, 210, 206), (238, 236, 226)],
    "shield": [(30, 32, 44), (62, 66, 82), (104, 108, 120), (150, 152, 158), (196, 196, 194), (232, 230, 220), (252, 250, 240)],
    "ribbon": [(60, 60, 70), (110, 110, 118), (160, 160, 164), (206, 206, 204)],
    # the brown VL-Bus extension connector (Wikipedia: "often colored a distinctive brown")
    "vlbrown": [(30, 18, 10), (58, 36, 20), (92, 60, 34), (128, 88, 52), (168, 122, 78), (206, 160, 110)],
    # phenolic tan/brown board (owner, Dec 8: the TRS-80 Model III)
    "phenolic": [(34, 22, 12), (62, 42, 22), (98, 70, 36), (138, 104, 58), (176, 142, 88), (212, 184, 130), (238, 220, 176)],
})

NOLIGHT = {"ledred"}
BAYER = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]


# --------------------------------------------------------------- 2D helpers
def fill(ic, x0, y0, x1, y1, m, st):
    for y in range(y0, y1):
        for x in range(x0, x1):
            ic.put(x, y, m, st)


def bevel(ic, x0, y0, x1, y1, m, base=2):
    """A raised flat part seen straight on: top row and left column catch
    the key light, bottom row and right column fall into shadow."""
    fill(ic, x0, y0, x1, y1, m, base)
    for x in range(x0, x1):
        ic.put(x, y0, m, base + 2)
        ic.put(x, y1 - 1, m, base - 1)
    for y in range(y0 + 1, y1 - 1):
        ic.put(x0, y, m, base + 1)
        ic.put(x1 - 1, y, m, base - 1)


def cast(ic, x0, y0, x1, y1, m, st=0, d=1):
    """The shadow a raised part casts down and right onto the surface below."""
    for y in range(y0 + d, y1 + d):
        ic.put(x1 - 1 + d, y, m, st)
    for x in range(x0 + d, x1 + d):
        ic.put(x, y1 - 1 + d, m, st)


def drop(ic, x0, y0, x1, y1, d=3):
    """The whole board's shadow on the ground, down and right."""
    for y in range(y0 + d, y1 + d):
        for x in range(x0 + d, x1 + d):
            if x >= x1 or y >= y1:
                ic.raw(x, y, SHADOW)


def board(ic, x0, y0, x1, y1, m="mask70", holes=True):
    drop(ic, x0, y0, x1, y1)
    bevel(ic, x0, y0, x1, y1, m, 3)
    if holes:
        for (x, y) in ((x0 + 2, y0 + 2), (x1 - 4, y0 + 2), (x0 + 2, y1 - 4), (x1 - 4, y1 - 4)):
            fill(ic, x, y, x + 2, y + 2, "steel", 5)
            ic.put(x + 1, y + 1, "steel", 2)


def chip(ic, x0, y0, w, h, m="chipb", legs=True, under="mask70"):
    """A DIP seen from above: legs along both long sides, pin-1 notch."""
    cast(ic, x0, y0, x0 + w, y0 + h, under, 0)
    bevel(ic, x0, y0, x0 + w, y0 + h, m, 2)
    if legs:
        if w >= h:
            for x in range(x0 + 1, x0 + w - 1, 2):
                ic.put(x, y0 - 1, "steel", 5)
                ic.put(x, y0 + h, "steel", 3)
        else:
            for y in range(y0 + 1, y0 + h - 1, 2):
                ic.put(x0 - 1, y, "steel", 5)
                ic.put(x0 + w, y, "steel", 3)
    if w >= h:
        ic.put(x0, y0 + h // 2, m, 0)
    else:
        ic.put(x0 + w // 2, y0, m, 0)


def gold_edge(ic, x0, y0, x1, y1, m="mask70"):
    """A card edge: board tab with gold fingers."""
    bevel(ic, x0, y0, x1, y1, m, 3)
    for x in range(x0 + 1, x1 - 1, 2):
        for y in range(y0 + 1, y1 - 1):
            ic.put(x, y, "gold", 4 if y == y0 + 1 else 3)


def light(ic):
    """Key light from the top left with half-step dithered falloff, a warm
    graze on upper edges, then the outline and the cold 1 px rim."""
    look = {}
    for m, r in R.items():
        for i, col in enumerate(r):
            look.setdefault(col, (m, i))
    keep = dict(ic.p)
    for (x, y), col in keep.items():
        if col == SHADOW or col not in look:
            continue
        m, i = look[col]
        if m in NOLIGHT:
            continue
        t = (x * 0.6 + y * 0.4) / N
        d = (0.5 - t) * 5.0
        base = int(d // 1)
        hs = base + (1 if (d - base) * 16 > BAYER[y % 4][x % 4] else 0)
        up = (x, y - 1) not in keep or keep[(x, y - 1)] == SHADOW
        if up and x < N * 0.6:
            hs += 2
        r = R[m]
        lo = max(0, min(len(r) - 1, i + hs // 2))
        if hs % 2 and lo + 1 < len(r):
            a, b = r[lo], r[lo + 1]
            ic.raw(x, y, tuple((a[j] + b[j]) // 2 for j in range(3)))
        else:
            ic.raw(x, y, r[lo])
    shadow = {q for q, col in ic.p.items() if col == SHADOW}
    for q in shadow:
        del ic.p[q]
    ic.outline()
    ink = (R["ink"][0], R["ink"][2])
    rows, cols = {}, {}
    for (x, y), col in ic.p.items():
        if col in ink:
            continue
        rows[y] = max(rows.get(y, -1), x)
        cols[x] = max(cols.get(x, -1), y)
    for y, x in rows.items():
        ic.raw(x, y, RIM[1] if y % 3 else RIM[0])
    for x, y in cols.items():
        if x > N * 0.55 and ic.p.get((x, y)) not in RIM:
            ic.raw(x, y, RIM[0])
    from PIL import Image
    im = Image.new("RGB", (N, N), (13, 14, 32))
    px = im.load()
    for (x, y) in shadow:
        if (x, y) not in ic.p:
            px[x, y] = SHADOW
    for (x, y), col in ic.p.items():
        px[x, y] = col
    return im


def shine(im, box, test, width=2, gap=8):
    """Diagonal shine bands on polished metal, after the light pass."""
    px = im.load()
    x0, y0, x1, y1 = box
    for y in range(y0, y1):
        for x in range(x0, x1):
            if (x + y) % (width + gap) < width and test(px[x, y]):
                r, g, b = px[x, y]
                k = 0.5 if (x + y) % (width + gap) == 0 else 0.3
                px[x, y] = (int(r + (252 - r) * k), int(g + (250 - g) * k), int(b + (236 - b) * k))
    return im


# ------------------------------------------------- mini-batch 1: elevations
def altair():
    """Altair 8800 (1975), front elevation of the CPU card standing in the
    backplane. Sources: Computer History Museum images (green boards);
    TechRepublic / Vintage-Computer.com (4-slot backplane boards chained);
    NeoTeo (the CPU card's 8080 is a white ceramic chip). Landmarks: the
    CPU card face with the white 8080, the regulator heatsink on its top
    edge, the taller memory card showing above it from the slot behind,
    the black slot connector and the backplane edge below. FLAG: the
    chained backplanes run away from the viewer and can't show in an
    elevation; chip counts simplified to large parts."""
    ic = Icon(); floor_shadow(ic, 64, 104, 46, 4)
    bevel(ic, 26, 20, 102, 30, "mask70", 2)                  # memory card behind, its top
    for x in range(30, 98, 12):
        chip(ic, x, 22, 9, 6, legs=False)
    bevel(ic, 18, 94, 110, 100, "mask70", 3)                 # backplane edge
    bevel(ic, 22, 88, 106, 95, "panel", 2)                   # slot connector
    for x in range(24, 104, 2):
        ic.put(x, 89, "gold", 3)
    bevel(ic, 24, 32, 104, 90, "mask70", 3)                  # the CPU card
    chip(ic, 32, 50, 30, 9, "cer")                           # 8080
    chip(ic, 70, 50, 14, 8)
    chip(ic, 32, 68, 14, 7)
    chip(ic, 52, 68, 14, 7)
    chip(ic, 72, 68, 14, 7)
    for x in range(84, 100):                                 # regulator heatsink fins
        for y in range(34, 46):
            ic.put(x, y, "alu", 5 if y == 34 else (4 if x % 3 == 0 else 2))
    cast(ic, 84, 34, 100, 46, "mask70", 0)
    for x in range(26, 102, 2):                              # gold fingers into the slot
        ic.put(x, 87, "gold", 4)
    return light(ic)


def altair680():
    """Altair 680 (1975), front elevation of the front-panel board on the
    main board. Sources: Smithsonian (blue and grey cabinet, black face);
    MITS sheets (almost all circuitry on one large board; the front-panel
    board on a 100-contact edge connector; switches and LEDs for 16 address
    and 8 data lines); AtariAge (about 25 switches); owner, Dec 8 (dark green
    mask on both boards). Landmarks: the panel board, its LED strip, the
    toggle row, the 100-contact connector under it, the main board's edge
    and its tallest part (the regulator heatsink) behind. FLAG: 24 toggles
    drawn."""
    ic = Icon(); floor_shadow(ic, 64, 104, 46, 4)
    fill(ic, 84, 38, 100, 50, "alu", 3)                      # regulator heatsink behind the panel
    for x in range(84, 100, 3):
        for y in range(38, 50):
            ic.put(x, y, "alu", 5 if y == 38 else 1)
    bevel(ic, 18, 94, 110, 100, "mask70", 3)                 # main board edge
    bevel(ic, 20, 86, 108, 95, "panel", 2)                   # 100-contact edge connector
    for x in range(22, 106, 2):
        ic.put(x, 87, "gold", 3)
    bevel(ic, 18, 46, 110, 88, "mask70", 3)                  # the front-panel board
    bevel(ic, 21, 52, 107, 60, "panel", 1)                   # LED strip
    for i in range(24):
        x = 23 + int(i * 3.55)
        ic.put(x, 55, "ledred", 3 if i % 3 == 0 else 2)
        ic.put(x + 1, 55, "ledred", 1)
        ic.put(x, 56, "ledred", 1)
        ic.put(x, 57, "ledred", 0)
        ic.put(x + 1, 54, "ledred", 0)
        fill(ic, x - 1, 78, x + 3, 81, "steel", 2)           # toggle bushing
        ic.put(x - 1, 78, "steel", 4)
        for y in range(68, 78):                              # the bat handle, up
            ic.put(x, y, "steel", 6 if y < 70 else 4)
            ic.put(x + 1, y, "steel", 3 if y < 70 else 2)
        cast(ic, x, 68, x + 2, 78, "mask70", 1)
    return light(ic)


def imsai():
    """IMSAI 8080 (1975), front elevation. Sources: Bonhams (22 alternating
    red and blue switches, numerous LEDs, 22-slot motherboard); retrocmp.de
    (paddles in coloured groups, black-masked LEDs); IMSAI brochures (the
    front panel board CP-A, the blue case). Landmarks: the blue case frame,
    the black LED panel, an LED over each paddle, the 22 red and blue
    paddles in groups, the lower switch rail. FLAG: LEDs drawn one per
    paddle (the real panel also has status and data rows)."""
    ic = Icon(); floor_shadow(ic, 64, 104, 46, 4)
    bevel(ic, 18, 30, 110, 98, "imsai_blue", 3)              # the case front
    bevel(ic, 21, 36, 107, 92, "panel", 2)                   # the black panel
    bevel(ic, 23, 46, 105, 54, "panel", 1)                   # LED window
    grp = [0, 0, 1, 1, 1, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1, 1]
    for i in range(22):
        x = 23 + int(i * 3.75)
        ic.put(x + 1, 49, "ledred", 3 if i % 3 == 0 else 2)
        ic.put(x + 1, 50, "ledred", 1)
        m = "paddle_r" if grp[i] == 0 else "paddle_b"
        bevel(ic, x, 64, x + 3, 82, m, 3)                    # the paddle, standing out of the panel
        ic.put(x + 1, 64, m, 5)
        cast(ic, x, 64, x + 3, 82, "panel", 0)
    bevel(ic, 22, 84, 106, 88, "alu", 2)                     # the switch rail
    return light(ic)


# --------------------------------------------------- mini-batch 1: top-down
def orchard1():
    """Apple I (1976), straight top-down. Sources: Apple-1 registry /
    Wikipedia (a long board, 23 x 11 in, chips in a neat grid; three large
    axial capacitors lying on their sides, usually blue Sprague; a
    prototyping area); owner, Dec 8 (medium-dark green mask, yellow/tan
    tinned traces, white silkscreen outlines, the capacitors in the top-left
    power corner, the prototyping patch on the right). Landmarks: the three
    blue capacitors, the outlined chip grid, the ceramic 6502, the tan
    prototyping patch, tan traces. FLAG: about 60 chips shown as 11."""
    ic = Icon()
    board(ic, 18, 42, 110, 86)
    for y in (60, 79):                                       # tan trace runs
        for x in range(21, 88):
            if x % 11 < 8:
                ic.put(x, y, "tinned", 2)
    for x in (47, 70):
        for y in range(45, 83):
            if y % 9 < 6:
                ic.put(x, y, "tinned", 2)
    for i in range(3):                                       # three blue Sprague capacitors
        y = 45 + i * 5
        for x in range(21, 43):
            for k, st in enumerate((4, 3, 2, 1)):
                ic.put(x, y + k, "sprague", st if 21 < x < 42 else st - 1)
        ic.put(22, y, "sprague", 5)
        ic.put(23, y, "sprague", 5)
        cast(ic, 21, y, 43, y + 4, "mask70", 0)
    for row in range(3):                                     # the chip grid, white silk outlines
        for col in range(3):
            x, y = 50 + col * 13, 45 + row * 8
            for xx in range(x - 1, x + 11):
                ic.put(xx, y - 1, "silk", 2)
            chip(ic, x, y, 10, 4)
    chip(ic, 22, 64, 24, 6, "cer")                           # the 6502
    chip(ic, 22, 74, 10, 4)
    chip(ic, 35, 74, 10, 4)
    bevel(ic, 89, 45, 107, 83, "tinned", 2)                  # the prototyping patch
    for y in range(47, 82, 2):
        for x in range(91, 106, 2):
            ic.put(x, y, "tinned", 0)
    return light(ic)


def _apple2(ic):
    """The Apple II main board (1979 Reference Manual: large and green,
    about eighty ICs, three rows of eight RAM sockets, eight gold-toothed
    slots across the back, each running front to back). Top-down with the
    back (the slots) at the top. FLAG: RAM drawn as 3 rows of 5 large
    sockets (24 on the real board)."""
    board(ic, 22, 22, 106, 106)
    for s in range(8):                                       # the eight slots
        x = 28 + s * 10
        bevel(ic, x, 26, x + 4, 46, "panel", 2)
        for y in range(27, 45, 2):
            ic.put(x + 1, y, "gold", 4)
            ic.put(x + 2, y, "gold", 2)
        cast(ic, x, 26, x + 4, 46, "mask70", 0)
    chip(ic, 28, 54, 26, 6, "cer")                           # the 6502
    chip(ic, 60, 54, 16, 6)
    chip(ic, 82, 54, 16, 6)
    for row in range(3):                                     # the RAM rows
        for i in range(5):
            chip(ic, 28 + i * 15, 70 + row * 11, 12, 5)


def orchard2():
    """Apple II (1977), all eight slots empty as it shipped. Sources: the
    1979 Apple II Reference Manual; Wikipedia."""
    ic = Icon()
    _apple2(ic)
    return light(ic)


def orchard2p():
    """Apple II Plus (1979): the same main board (the Plus changed ROMs, not
    the board), as usually filled: the 16 KB language card in slot 0
    (apple-history.com) and the disk controller card in slot 6 (Wikipedia),
    seen from above as card tops with their long shadows, the disk card's
    grey ribbon running off the back."""
    ic = Icon()
    _apple2(ic)
    for s in (0, 6):
        x = 28 + s * 10
        for y in range(27, 50):                              # the tall card's long shadow, down and right
            for d in range(1, 6):
                if d < 3 or (x + d + y) % 2 == 0:
                    ic.put(x + 4 + d, y + 2, "mask70", 0)
        bevel(ic, x, 24, x + 5, 48, "mask70", 4)             # the card's top edge, standing up
        for y in range(25, 47, 4):
            ic.put(x + 2, y, "gold", 3)                      # its top-edge parts catching light
    x = 28 + 6 * 10
    for y in range(17, 34):                                  # the grey ribbon off the disk card
        for k in range(7):
            ic.put(x - 1 + k, y, "ribbon", 3 if 0 < k < 6 else 1)
        if y % 2 == 0:
            for k in range(1, 6, 2):
                ic.put(x - 1 + k, y, "ribbon", 2)
    return light(ic)


def pet():
    """PET 2001 (1977), top-down. Sources: Wikipedia (four card-edge ports
    on the main board: memory expansion, second cassette, user port,
    IEEE-488); vintagecomputers.sdfeu.org; owner, Dec 8 (deep 1970s green;
    early 2001-8 board with 6550 static RAM in rows along the front edge,
    the 40-pin MOS cluster, four card edges along the rear). Landmarks: the
    four gold card edges at the back, the four 40-pin chips, the 6550 RAM
    rows at the front. FLAG: RAM shown as 8 large chips."""
    ic = Icon()
    board(ic, 20, 28, 108, 104)
    for (x0, w) in ((24, 14), (42, 22), (68, 16), (88, 12)):   # the four card edges
        gold_edge(ic, x0, 21, x0 + w, 29)
    for (x, y, m) in ((26, 40, "cer"), (66, 40, "chipb"), (26, 52, "chipb"), (66, 52, "chipb")):
        chip(ic, x, y, 34, 7, m)
    for row in range(2):                                     # the 6550 static RAM
        for i in range(4):
            chip(ic, 26 + i * 20, 74 + row * 12, 16, 6)
    im = light(ic)
    return shine(im, (20, 18, 110, 30), lambda p: p[0] > 150 and p[2] < 120)


def trs80():
    """TRS-80 Model I (1977), top-down with the keyboard unit's lid off.
    Sources: Wikipedia (the computer is in the keyboard unit); Deskthority
    (Alps or Hi-Tek keyboard); classiccmp (no numeric keypad on early units,
    a nameplate in its place); owner, Dec 8 (dark green board, keyboard
    header, Z80 and ROM/RAM rows, rear card-edge port, silver-grey case).
    Landmarks: the rear gold card edge, the Z80 and ROMs, the white keyboard
    header, the grey key plate with four rows of keys, the nameplate.
    FLAG: 10-11 keys per row drawn (up to 12 on the real one)."""
    ic = Icon()
    board(ic, 18, 26, 110, 102)
    gold_edge(ic, 70, 20, 100, 27)                           # rear card edge
    chip(ic, 24, 32, 30, 7)                                  # the Z80
    chip(ic, 60, 32, 18, 7)                                  # ROMs
    chip(ic, 84, 32, 18, 7)
    for i in range(6):                                       # RAM row
        chip(ic, 24 + i * 14, 45, 11, 5)
    bevel(ic, 22, 54, 106, 58, "white", 2)                   # keyboard header
    for x in range(23, 105, 2):
        ic.put(x, 55, "steel", 2)
    bevel(ic, 20, 60, 108, 100, "case_g", 3)                 # the key plate
    for r, n in enumerate((11, 11, 10, 10)):
        y = 63 + r * 8
        for j in range(n):
            x = 23 + r * 2 + j * 6
            cast(ic, x, y, x + 5, y + 5, "case_g", 0)
            bevel(ic, x, y, x + 5, y + 5, "keycap", 3)
    bevel(ic, 38, 94, 74, 98, "keycap", 3)                   # space bar
    bevel(ic, 92, 64, 105, 92, "alu", 3)                     # the nameplate
    return light(ic)


def ti994():
    """TI-99/4 (1979), top-down. Sources: oldcomputers.net (cartridges plug
    in at the front); ti994.com; AtariAge (RF shielding over the board);
    owner, Dec 8 (brushed silver stamped steel shield over a dark green
    board, the dark cartridge port at the side, the rear peripheral edge
    connector out of the shield). Landmarks: the shield with three stamped
    ribs, the cartridge port with its gold contacts at the side, the gold
    rear edge connector, the green board lip."""
    ic = Icon()
    board(ic, 20, 28, 108, 104)
    gold_edge(ic, 46, 21, 76, 29)                            # rear edge connector
    cast(ic, 24, 32, 94, 100, "mask70", 0, 2)
    bevel(ic, 24, 32, 94, 100, "shield", 3)                  # the shield
    for y in (48, 64, 80):                                   # stamped ribs
        for x in range(30, 88):
            ic.put(x, y, "shield", 6)
            ic.put(x, y + 1, "shield", 1)
    for y in range(36, 97, 2):                               # brushed grain
        for x in range(28, 91, 5):
            ic.put(x + (y % 4), y, "shield", 2)
    bevel(ic, 94, 44, 104, 80, "panel", 2)                   # the cartridge port, side
    fill(ic, 96, 47, 102, 77, "panel", 0)
    for y in range(48, 76, 2):
        ic.put(98, y, "gold", 3)
        ic.put(99, y, "gold", 2)
    im = light(ic)
    return shine(im, (24, 32, 94, 100), lambda p: p[0] > 120 and abs(p[0] - p[2]) < 40, width=3, gap=14)


# ------------------------------------------------ mini-batch 2 (1980-1984)
def slot_v(ic, x0, y0, x1, y1, m="panel"):
    """An edge connector seen from above, running front to back, with its
    gold contact slit."""
    cast(ic, x0, y0, x1, y1, "mask70", 0)
    bevel(ic, x0, y0, x1, y1, m, 2)
    mid = (x0 + x1) // 2
    for y in range(y0 + 1, y1 - 1):
        ic.put(mid, y, "gold", 3 if y % 2 else 1)


def socket(ic, x0, y0, w, h):
    """An empty DIP socket: a frame with its two rows of holes."""
    bevel(ic, x0, y0, x0 + w, y0 + h, "panel", 3)
    fill(ic, x0 + 2, y0 + 2, x0 + w - 2, y0 + h - 2, "panel", 0)
    for x in range(x0 + 1, x0 + w - 1, 2):
        ic.put(x, y0 + 1, "steel", 4)
        ic.put(x, y0 + h - 2, "steel", 2)


def dipsw(ic, x0, y0, n=8):
    """A DIP switch block: dark body, a white lever per switch."""
    bevel(ic, x0, y0, x0 + n * 2 + 1, y0 + 6, "panel", 2)
    for i in range(n):
        x = x0 + 1 + i * 2
        ic.put(x, y0 + (1 if i % 3 else 3), "white", 5)
        ic.put(x, y0 + (2 if i % 3 else 4), "white", 3)


def ram_bank(ic, x0, y0, n, w=5, h=4, pitch=6, under="mask70"):
    for i in range(n):
        chip(ic, x0 + i * pitch, y0, w, h, legs=False, under=under)


def din(ic, x0, y0):
    """A DIN socket at the back edge, seen from above: steel shell."""
    bevel(ic, x0, y0, x0 + 9, y0 + 7, "steel", 3)
    fill(ic, x0 + 3, y0 + 2, x0 + 6, y0 + 5, "panel", 0)


def dshell(ic, x0, y0, w):
    """A D-sub at the back edge, seen from above: its steel shell."""
    bevel(ic, x0, y0, x0 + w, y0 + 5, "steel", 3)
    for x in range(x0 + 2, x0 + w - 2, 2):
        ic.put(x, y0 + 2, "panel", 1)


def card_top(ic, x0, y0, y1, m="mask70"):
    """A card standing in a slot, seen from above: its top edge and the
    long shadow it throws down and right."""
    for y in range(y0, y1):
        for d in range(1, 5):
            if d < 3 or (x0 + d + y) % 2 == 0:
                ic.put(x0 + 3 + d, y + 1, "mask70", 0)
    bevel(ic, x0, y0, x0 + 4, y1, m, 4)
    for y in range(y0 + 2, y1 - 1, 5):
        ic.put(x0 + 1, y, "gold", 4)


def trs80m3():
    """TRS-80 Model III (1980), main logic board, top-down, on a phenolic
    tan/brown board (owner, Dec 8). Sources: trs-80.com (Z80A at 2.03 MHz,
    4K-48K RAM, Model III BASIC in 14K ROM); Wikipedia (released mid-1980,
    the Model I's successor). Landmarks: the Z80A, the three ROMs, three 16K
    RAM banks, the white video and keyboard headers, the gold edge for the
    disk controller. FLAG: header and edge positions not confirmed by a
    text source."""
    ic = Icon()
    pb = "phenolic"
    board(ic, 18, 24, 110, 104, pb)
    gold_edge(ic, 70, 18, 102, 25, pb)                       # edge for the disk controller board
    chip(ic, 24, 32, 30, 7, under=pb)                        # Z80A
    for i in range(3):                                       # ROMs
        chip(ic, 60 + i * 15, 32, 12, 6, under=pb)
    for b in range(3):                                       # three 16K banks of eight
        ram_bank(ic, 24, 50 + b * 10, 8, 8, 5, 10, under=pb)
    bevel(ic, 24, 86, 60, 91, "white", 2)                    # keyboard header
    bevel(ic, 66, 86, 104, 91, "white", 2)                   # video header
    for x in list(range(25, 59, 2)) + list(range(67, 103, 2)):
        ic.put(x, 88, "steel", 2)
    return light(ic)


def vic20():
    """VIC-20 (1981), VIC-1001 style main board, top-down. Sources:
    retroisle.com (user port 12-pin edge, cartridge slot, cassette port;
    a CR board with the 6502 in the bottom right and 4116 RAMs);
    c64-wiki (the expansion port is a 44-contact edge at the back);
    commodore-info.com (the large black heatsink for the 5 V regulator on
    the right, moved out on later boards); Wikipedia (the 6560/6561 VIC,
    5 KB SRAM). Landmarks: the wide gold expansion edge and the user and
    cassette edges at the back, the black regulator heatsink, the VIC and
    6502, the two VIAs. FLAG: board colour not confirmed."""
    ic = Icon()
    board(ic, 18, 26, 110, 102)
    gold_edge(ic, 22, 19, 56, 27)                            # expansion port (44 contacts)
    gold_edge(ic, 62, 19, 82, 27)                            # user port
    gold_edge(ic, 88, 19, 100, 27)                           # cassette
    bevel(ic, 88, 36, 106, 92, "black", 3)                   # regulator heatsink, right side
    for y in range(38, 91, 3):
        for x in range(89, 105):
            ic.put(x, y, "black", 5 if x < 92 else 4)
    cast(ic, 88, 36, 106, 92, "mask70", 0, 2)
    chip(ic, 24, 36, 32, 8, "cer")                           # 6560 VIC
    chip(ic, 24, 80, 28, 7)                                  # 6502
    chip(ic, 24, 52, 22, 6)                                  # VIA
    chip(ic, 52, 52, 22, 6)                                  # VIA
    for i in range(3):                                       # BASIC, KERNAL and character ROMs
        chip(ic, 24 + i * 20, 66, 17, 5)
    chip(ic, 60, 80, 12, 6)                                  # 2 x 4116 RAM
    chip(ic, 74, 80, 10, 6)
    return light(ic)


def c64():
    """Commodore 64 (1982), breadbin board ASSY 326298, top-down. Sources:
    C64 Service Manual (326298 board; VIC-II, SID, 6510, PLA, two CIAs;
    user, serial, cartridge, video, cassette ports, two joystick ports);
    portcommodore.com (the earliest boards had a cardboard and tinfoil
    shield); allaboutcircuits.com teardown (the RAM chips bottom left, the
    VIC in the middle). Landmarks: the shield box over the VIC-II in the
    middle, the RAM bank bottom left, the cartridge and user port edges at
    the back, the two joystick ports on the right side, the silver RF
    modulator. FLAG: board colour and shield finish not confirmed."""
    ic = Icon()
    board(ic, 18, 26, 108, 102)
    gold_edge(ic, 22, 19, 50, 27)                            # cartridge port
    gold_edge(ic, 70, 19, 94, 27)                            # user port
    bevel(ic, 54, 20, 66, 27, "steel", 4)                    # RF modulator can at the back
    cast(ic, 54, 20, 66, 27, "mask70", 0)
    dshell(ic, 101, 40, 9)                                   # joystick ports on the right
    dshell(ic, 101, 54, 9)
    cast(ic, 44, 38, 80, 66, "mask70", 0, 2)
    bevel(ic, 44, 38, 80, 66, "shield", 3)                   # the shield box over the VIC-II
    for y in range(42, 63, 5):
        for x in range(48, 77):
            ic.put(x, y, "shield", 5 if x < 60 else 4)
    chip(ic, 22, 34, 18, 6)                                  # 6510
    chip(ic, 22, 46, 18, 6)                                  # PLA
    chip(ic, 84, 34, 14, 6)                                  # CIA
    chip(ic, 84, 46, 14, 6)                                  # CIA
    chip(ic, 84, 60, 14, 6, "cer")                           # SID
    for r in range(2):                                       # the RAM bank, bottom left
        ram_bank(ic, 22, 76 + r * 10, 4, 7, 5, 9)
    chip(ic, 60, 76, 16, 5)                                  # ROMs
    chip(ic, 60, 86, 16, 5)
    return light(ic)


def orchard2e():
    """Apple IIe (1983), top-down. Sources: Wikipedia (seven Apple II slots
    with 50-pin card edges; an auxiliary slot with a 60-pin edge; 64 KB on
    the board; a much cleaner board); iFixit (chips cut from 120 to 31);
    Apple IIe manual (the seven slots along the rear, the AUX CONNECTOR on
    the left side of the board). Landmarks: the seven rear slots, the aux
    slot on the left running across, the two big custom chips (MMU, IOU),
    the 6502, eight 64K RAM chips. FLAG: board colour; MMU/IOU sizes."""
    ic = Icon()
    board(ic, 18, 22, 110, 106)
    for s in range(7):                                       # seven slots across the back
        x = 44 + s * 9
        slot_v(ic, x, 26, x + 4, 46)
    bevel(ic, 22, 54, 50, 58, "panel", 2)                    # aux slot, left side, running across
    for x in range(23, 49):
        ic.put(x, 56, "gold", 3 if x % 2 else 1)
    cast(ic, 22, 54, 50, 58, "mask70", 0)
    chip(ic, 56, 54, 26, 7, "cer")                           # 6502
    chip(ic, 22, 66, 30, 8)                                  # MMU
    chip(ic, 58, 66, 30, 8)                                  # IOU
    ram_bank(ic, 24, 84, 8, 8, 5, 10)                        # eight 4164 RAM
    bevel(ic, 30, 96, 80, 100, "white", 2)                   # keyboard connector at the front
    return light(ic)


def ibm5150():
    """IBM PC 5150 (1981), 64-256 KB system board, top-down. Sources:
    lo-tech.co.uk (8088 at 4.77 MHz, an 8087 socket, five slots, four banks
    of nine RAM chips, 9 x 13 in, keyboard and cassette DIN sockets, two
    DIP switch blocks); raspberrypi.com (the 8087 socket right above the
    CPU); pcworld.com (RAM lower right, five slots lower left in their
    photo); dosdays.co.uk (ROMs in the middle column). Landmarks: five
    slots, the 8088 with the empty 8087 socket, four RAM banks of nine, two
    DIP switch blocks, the keyboard and cassette DIN sockets. FLAG: board
    colour; DIP switch colours."""
    ic = Icon()
    board(ic, 18, 28, 110, 100)
    for s in range(5):                                       # five slots, rear left
        x = 22 + s * 8
        slot_v(ic, x, 32, x + 4, 62)
    din(ic, 98, 29)                                          # keyboard
    din(ic, 86, 29)                                          # cassette
    socket(ic, 64, 36, 20, 6)                                # empty 8087 socket
    chip(ic, 64, 46, 20, 6)                                  # 8088
    for i in range(5):                                       # ROMs, middle column
        chip(ic, 92, 42 + i * 5, 12, 3, legs=False)
    for b in range(4):                                       # four banks of nine
        ram_bank(ic, 50, 70 + b * 7, 9, 5, 4, 6)
    dipsw(ic, 22, 70)                                        # SW1
    dipsw(ic, 22, 82)                                        # SW2
    return light(ic)


def ibm5160():
    """IBM PC/XT 5160 (1983), top-down. Sources: Wikipedia (slots up from
    five to eight; the 8087 socket kept); dosdays.co.uk (one DIP switch
    block on the XT; the slots closer together, two of them short);
    minuszerodegrees.net (the 8087 socket U4 by the power connectors);
    lo-tech.co.uk (8088 at 4.77 MHz, four RAM banks). Landmarks: eight
    closer slots with the two short ones, the 8088 and 8087 socket by the
    white power connectors, four RAM banks, one DIP switch block, the
    keyboard DIN (no cassette port). FLAG: board colour; which two slots
    are the short ones."""
    ic = Icon()
    board(ic, 18, 28, 110, 100)
    for s in range(8):
        x = 22 + s * 6
        slot_v(ic, x, 32, x + 4, 50 if s == 7 else 62)       # slot 8 short (behind the drive bay)
    din(ic, 98, 29)                                          # keyboard only
    bevel(ic, 74, 30, 92, 35, "white", 2)                    # power connectors
    socket(ic, 74, 40, 20, 6)                                # 8087 socket
    chip(ic, 74, 50, 20, 6)                                  # 8088
    chip(ic, 98, 42, 8, 12, legs=False)                      # ROM pair
    for b in range(4):
        ram_bank(ic, 50, 70 + b * 7, 9, 5, 4, 6)
    dipsw(ic, 22, 76)
    return light(ic)


def ibm5170():
    """IBM PC/AT 5170 (1984), type 1 board, top-down. Sources: IBM AT
    Technical Reference via manualslib (about 30.5 x 35 cm; eight slots,
    six with a 36-pin and a 62-pin card-edge socket, two with the 62-pin
    only; 512K subsystem); pcjs.org (80287 socket); dosdays.co.uk (a
    battery-backed clock on the board). Landmarks: six two-part 16-bit
    slots and two 8-bit slots, the square 80286 carrier, the 80287
    socket, the RAM banks, the keyboard DIN. FLAG: board colour; which
    two slots are 8-bit; RAM drawn as 4 rows of 9."""
    ic = Icon()
    board(ic, 20, 20, 108, 108)
    for s in range(8):
        x = 24 + s * 8
        slot_v(ic, x, 24, x + 4, 46)
        if s not in (0, 6):
            slot_v(ic, x, 48, x + 4, 60)                     # the 36-pin extension
    din(ic, 96, 21)
    cast(ic, 88, 66, 104, 82, "mask70", 0, 2)
    bevel(ic, 88, 66, 104, 82, "cer", 3)                     # 80286 in its square carrier
    bevel(ic, 92, 70, 100, 78, "gold", 3)
    socket(ic, 88, 88, 16, 6)                                # 80287 socket
    for b in range(4):
        ram_bank(ic, 24, 68 + b * 9, 9, 5, 5, 6)
    return light(ic)


def deskpro86():
    """Compaq Deskpro (1984, 8086), top-down. Sources: seasip.info (eight
    expansion slots; a power-out socket for the monitor beside them; the
    floppy controller carries the printer port); Computer History Museum
    brochure (six slots free for the buyer, 640K possible on the board);
    th99 (8086 at 8 MHz, 8087 option, board 332 x 333 mm); VCFed forum
    (RAM banks 0/1 socketed, 2/3 soldered). Landmarks: eight slots with the
    display card and floppy card standing in two, the 8086 and 8087 socket,
    four RAM banks, the monitor power-out socket at the back. FLAG: board
    colour; which slots the two factory cards use."""
    ic = Icon()
    board(ic, 20, 20, 108, 108)
    for s in range(8):
        x = 24 + s * 7
        slot_v(ic, x, 24, x + 4, 58)
    for s in (0, 1):                                         # display and floppy cards
        card_top(ic, 24 + s * 7, 22, 60)
    din(ic, 92, 21)                                          # monitor power-out
    socket(ic, 86, 36, 18, 6)                                # 8087 socket
    chip(ic, 86, 46, 18, 6)                                  # 8086
    for b in range(4):                                       # banks 0/1 socketed, 2/3 soldered
        if b < 2:
            for i in range(9):
                socket(ic, 24 + i * 8, 66 + b * 9, 6, 5)
                chip(ic, 25 + i * 8, 67 + b * 9, 4, 3, legs=False)
        else:
            ram_bank(ic, 24, 66 + b * 9, 9, 6, 5, 8)
    return light(ic)


def mac128():
    """Macintosh 128K (1984) logic board, top-down. Sources: iFixit
    teardown (MC68000G8, sixteen 4264 RAM chips soldered, two ROMs, the
    IWM, the 8530 SCC); Wikipedia (sixteen 64K x 1 DRAMs; no slots);
    Apple support spec style (DB-19 floppy, DE-9 serial ports). Landmarks:
    the long 64-pin 68000, sixteen RAM in two rows, the two ROMs, the IWM
    and SCC, the row of steel port shells along the back. FLAG: board
    colour; port order along the back."""
    ic = Icon()
    board(ic, 18, 30, 110, 98)
    for x, w in ((22, 12), (38, 10), (52, 10), (66, 14), (84, 10)):
        dshell(ic, x, 24, w)                                 # mouse, two serial, floppy, audio
    chip(ic, 22, 40, 44, 7, "cer")                           # 68000, 64 pins
    chip(ic, 72, 40, 14, 6)                                  # ROM
    chip(ic, 90, 40, 14, 6)                                  # ROM
    chip(ic, 72, 52, 14, 6)                                  # IWM
    chip(ic, 90, 52, 14, 6)                                  # SCC
    for r in range(2):                                       # sixteen RAM chips
        ram_bank(ic, 22, 72 + r * 10, 8, 8, 5, 10)
    return light(ic)


# ------------------------------------------------ mini-batch 3 (1980-1989)
def plcc(ic, x0, y0, s, m="chipb", under="mask70"):
    """A square chip with legs on all four sides (PLCC or flat pack)."""
    cast(ic, x0, y0, x0 + s, y0 + s, under, 0)
    bevel(ic, x0, y0, x0 + s, y0 + s, m, 2)
    for k in range(1, s - 1, 2):
        ic.put(x0 + k, y0 - 1, "steel", 5)
        ic.put(x0 + k, y0 + s, "steel", 3)
        ic.put(x0 - 1, y0 + k, "steel", 5)
        ic.put(x0 + s, y0 + k, "steel", 3)
    ic.put(x0 + 2, y0 + 2, m, 0)


def pga(ic, x0, y0, s, lid=True):
    """A ceramic PGA seen from above, with its gold lid."""
    cast(ic, x0, y0, x0 + s, y0 + s, "mask70", 0, 2)
    bevel(ic, x0, y0, x0 + s, y0 + s, "cer", 3)
    if lid:
        q = s // 4
        bevel(ic, x0 + q, y0 + q, x0 + s - q, y0 + s - q, "gold", 3)


def pga_socket(ic, x0, y0, s):
    """An empty PGA socket: a grid of holes."""
    bevel(ic, x0, y0, x0 + s, y0 + s, "white", 2)
    for y in range(y0 + 2, y0 + s - 1, 2):
        for x in range(x0 + 2, x0 + s - 1, 2):
            if not (x0 + 5 < x < x0 + s - 6 and y0 + 5 < y < y0 + s - 6):
                ic.put(x, y, "panel", 0)


def edge_side(ic, x0, y0, x1, y1, m="mask70"):
    """A card edge running down the board's right side."""
    bevel(ic, x0, y0, x1, y1, m, 3)
    for y in range(y0 + 1, y1 - 1, 2):
        for x in range(x0 + 1, x1 - 1):
            ic.put(x, y, "gold", 4 if x == x0 + 1 else 3)


def crystal(ic, x0, y0):
    """The clock crystal: a small steel can lying flat."""
    cast(ic, x0, y0, x0 + 9, y0 + 4, "mask70", 0)
    bevel(ic, x0, y0, x0 + 9, y0 + 4, "steel", 4)
    ic.put(x0 + 1, y0 + 1, "steel", 6)


def amiga1000():
    """Amiga 1000 (1985, NTSC board), top-down. Sources:
    amiga.resource.cx (Agnus, Denise, Paula; on NTSC boards the WCS sits on
    a daughterboard; side expansion connector); Wikipedia (68000 at 7.16
    MHz, 256 KB ROM-loaded WCS, 256 KB chip RAM); de.ifixit (the mezzanine
    daughterboard with 256 KB). Landmarks: the WCS daughterboard riding on
    top, the long 68000, the three custom chips, the chip-RAM rows, the
    gold side expansion edge on the right, the D-sub ports at the back.
    FLAG: board and daughterboard colours; chip and port placement."""
    ic = Icon()
    board(ic, 18, 28, 104, 102)
    edge_side(ic, 103, 66, 110, 98)                          # side expansion connector
    dshell(ic, 24, 22, 18)                                   # serial / parallel / video
    dshell(ic, 46, 22, 16)
    dshell(ic, 66, 22, 14)
    for r in range(4):                                       # chip RAM, left
        ram_bank(ic, 22, 36 + r * 8, 3, 7, 5, 9)
    chip(ic, 22, 72, 44, 7)                                  # 68000
    for i in range(3):                                       # Agnus, Denise, Paula
        chip(ic, 22 + i * 26, 86, 22, 6)
    cast(ic, 54, 34, 100, 66, "mask70", 0, 3)                # the WCS daughterboard, raised
    bevel(ic, 54, 34, 100, 66, "mask70", 4)
    for r in range(2):
        ram_bank(ic, 58, 38 + r * 9, 5, 7, 5, 8, under="mask70")
    chip(ic, 58, 56, 16, 5)
    chip(ic, 78, 56, 16, 5)
    crystal(ic, 74, 74)
    im = light(ic)
    return shine(im, (18, 18, 110, 110), lambda p: p[0] > 90 and abs(p[0] - p[2]) < 30 and abs(p[0] - p[1]) < 30, width=1, gap=5)


def st520():
    """Atari 520ST (1985), top-down with the RF shield lifted. Sources:
    retrotechcollection wiki (68000 at 8 MHz, 512 KB; Shifter, GLUE, MMU and
    DMA custom chips; 192 KB TOS in six 32 KB ROMs on the 520STM);
    computinghistory.org.uk (40-way cartridge edge, two 5-pin DIN MIDI
    ports); pcworld.com (the shield, and a small metal box near the board's
    centre on the 1040STf). Landmarks: the two MIDI DINs at the back, the
    long 68000, the six ROMs, the square GLUE and MMU, the small inner
    shield box, the RAM rows. FLAG: board colour; GLUE/MMU packages; the
    inner box is from a 1040STf teardown."""
    ic = Icon()
    board(ic, 18, 26, 110, 104)
    din(ic, 84, 20)                                          # MIDI in
    din(ic, 96, 20)                                          # MIDI out
    dshell(ic, 24, 20, 18)                                   # printer / modem
    dshell(ic, 46, 20, 12)
    chip(ic, 22, 34, 44, 7)                                  # 68000
    for i in range(6):                                       # six TOS ROMs
        chip(ic, 22 + i * 8, 48, 6, 9, legs=False)
    plcc(ic, 74, 34, 12)                                     # GLUE
    plcc(ic, 92, 34, 12)                                     # MMU
    cast(ic, 72, 54, 104, 70, "mask70", 0, 2)                # the small inner shield box
    bevel(ic, 72, 54, 104, 70, "shield", 3)
    for x in range(75, 102, 4):
        ic.put(x, 58, "shield", 6)
    for r in range(2):                                       # 16 RAM chips
        ram_bank(ic, 22, 78 + r * 10, 8, 8, 5, 10)
    return light(ic)


def ps2m30():
    """IBM PS/2 Model 30 (1987), top-down. Sources: Wikipedia (8 MHz 8086;
    three 8-bit ISA slots on a riser card standing in the middle of the
    board, cards running parallel to it; VLSI gate arrays for parallel,
    serial, mouse, keyboard, floppy, disk and on-board MCGA graphics);
    ardent-tool.com (an 8087 socket; a 3 V lithium battery soldered to the
    board). Landmarks: the riser card standing in the centre with its three
    slot connectors, the 8086 and 8087 socket, the square gate arrays, the
    lithium battery, the port shells at the back. FLAG: board colour;
    memory not drawn (layout unconfirmed)."""
    ic = Icon()
    board(ic, 18, 26, 110, 104)
    for x, w in ((24, 16), (44, 18), (66, 12)):              # MCGA, parallel, serial
        dshell(ic, x, 20, w)
    for y in range(30, 98):                                  # the riser's long shadow
        for d in range(1, 6):
            if d < 3 or (y + d) % 2 == 0:
                ic.put(60 + 3 + d, y + 1, "mask70", 0)
    bevel(ic, 58, 28, 63, 98, "mask70", 4)                   # the riser card, standing
    for y0 in (34, 54, 74):                                  # its three slot connectors
        bevel(ic, 63, y0, 67, y0 + 16, "panel", 2)
        for y in range(y0 + 1, y0 + 15, 2):
            ic.put(65, y, "gold", 3)
    for (x, y) in ((24, 36), (40, 36), (24, 54), (40, 54)):  # gate arrays
        plcc(ic, x, y, 11)
    chip(ic, 76, 36, 24, 6)                                  # 8086
    socket(ic, 76, 48, 24, 6)                                # 8087 socket
    cast(ic, 80, 80, 102, 88, "mask70", 0)
    bevel(ic, 80, 80, 102, 88, "steel", 4)                   # lithium battery, lying
    ic.put(81, 81, "steel", 6)
    return light(ic)


def deskpro386():
    """Compaq Deskpro 386 (1986), top-down. Sources: dfarq.homeip.net and
    ardent-tool.com (a 32-bit memory slot, four full-size 8/16-bit slots,
    three 8-bit slots, two full size and one half size; the 1 MB memory
    board ships in the 32-bit slot); Wikipedia (16 MHz 80386). Landmarks:
    the 32-bit memory board standing in its own slot, the four two-part
    16-bit slots, the three 8-bit slots (one short), the ceramic 386 PGA
    with its gold lid, the ROM pair. FLAG: board colour; slot order."""
    ic = Icon()
    board(ic, 18, 22, 110, 106)
    slot_v(ic, 22, 26, 27, 74)                               # the 32-bit memory slot
    card_top(ic, 22, 24, 76)                                 # with its memory board standing
    for s in range(4):                                       # four 16-bit slots
        x = 32 + s * 8
        slot_v(ic, x, 26, x + 4, 52)
        slot_v(ic, x, 54, x + 4, 66)
    for s in range(3):                                       # three 8-bit slots, the last short
        x = 64 + s * 8
        slot_v(ic, x, 26, x + 4, 40 if s == 2 else 52)
    pga(ic, 84, 60, 20)                                      # 80386
    chip(ic, 30, 84, 16, 6)                                  # ROM pair
    chip(ic, 52, 84, 16, 6)
    return light(ic)


def deskpro386s():
    """Compaq Deskpro 386s (1988), top-down. Sources: thecomputerarchive
    brochure (the first PC on the 16 MHz 386SX); th99 (board 332 x 333 mm,
    80387SX option, VGA, IDE, floppy, parallel, serial and bus-mouse ports
    on the board, a proprietary memory card slot); ardent-tool.com (switch
    blocks SW1-SW3); a 386s spec sheet (four expansion slots). Landmarks:
    four 16-bit slots, the memory card standing in its slot, the square
    386SX flat pack, the empty 80387SX socket, three DIP switch blocks,
    the port row at the back. FLAG: board colour; slot count from one
    secondary source."""
    ic = Icon()
    board(ic, 20, 24, 108, 108)
    for x, w in ((58, 14), (76, 16), (96, 10)):              # VGA, parallel, serial
        dshell(ic, x, 19, w)
    for s in range(4):
        x = 24 + s * 8
        slot_v(ic, x, 26, x + 4, 54)
        slot_v(ic, x, 56, x + 4, 68)
    card_top(ic, 58, 28, 66)                                 # memory card
    plcc(ic, 76, 40, 14)                                     # 386SX
    pga_socket(ic, 76, 60, 14)                               # 80387SX socket
    for i in range(3):
        dipsw(ic, 26 + i * 20, 92, 6)
    return light(ic)


def deskpro486():
    """Compaq Deskpro 486/25 (1989), top-down. Sources: ardent-tool.com
    (system board assembly 001532; the 486 at U10 and a Weitek 4167 socket
    at U12; two system ROMs); an Apple competitive brief (25 MHz 486 with a
    cache controller and 128K of static RAM); Wikipedia (one of the first
    two EISA machines). Landmarks: the EISA slots, the 486 PGA with its
    gold lid, the empty Weitek socket, the cache SRAM rows, the ROM pair.
    FLAG: board colour; slot count (six drawn); cache chip count."""
    ic = Icon()
    board(ic, 20, 20, 108, 108)
    for s in range(6):
        x = 24 + s * 8
        slot_v(ic, x, 24, x + 5, 70)
    pga(ic, 76, 26, 22)                                      # 80486
    pga_socket(ic, 78, 54, 18)                               # Weitek 4167 socket
    for r in range(2):                                       # cache SRAM
        ram_bank(ic, 24, 78 + r * 9, 6, 7, 5, 9)
    chip(ic, 82, 80, 16, 5)                                  # ROMs
    chip(ic, 82, 90, 16, 5)
    return light(ic)


def coco():
    """TRS-80 Color Computer (1980), top-down. Sources: Wikipedia (6809E at
    0.895 MHz, MC6847 video); Color Computer Technical Reference (the
    MC6883 SAM); Sams Computerfacts (a row of RAM chips); the Color
    Computer 2 service manual and Tandy bulletins (cartridge connector J6,
    RS232 connector, joysticks, PCB shield); the MC-10 service manual (the
    MC1372 RF modulator). Landmarks: the gold cartridge edge on the right,
    the DIN sockets at the back, the row of big 40-pin chips (6809E, SAM,
    VDG, two PIAs), the RAM row, the steel RF modulator can. FLAG: board
    colour; exact chip placement."""
    ic = Icon()
    board(ic, 18, 26, 104, 102)
    edge_side(ic, 103, 42, 110, 82)                          # cartridge connector
    for i in range(4):                                       # RS232, joysticks, cassette
        din(ic, 22 + i * 12, 20)
    chip(ic, 22, 36, 24, 7)                                  # 6809E
    chip(ic, 22, 50, 24, 7)                                  # SAM
    chip(ic, 52, 36, 24, 7)                                  # VDG
    chip(ic, 52, 50, 24, 7)                                  # PIA
    chip(ic, 52, 64, 24, 7)                                  # PIA
    cast(ic, 82, 32, 98, 50, "mask70", 0, 2)
    bevel(ic, 82, 32, 98, 50, "steel", 4)                    # RF modulator can
    ram_bank(ic, 22, 82, 8, 7, 7, 10)                        # 8 RAM chips
    crystal(ic, 84, 60)
    im = light(ic)
    return shine(im, (18, 18, 110, 110), lambda p: p[0] > 90 and abs(p[0] - p[2]) < 30 and abs(p[0] - p[1]) < 30, width=1, gap=5)


def zx81():
    """Sinclair ZX81 (1981), top-down. Sources: Wikipedia (four chips: Z80A,
    the Ferranti ULA, an 8 KB ROM and 1 KB RAM; the edge connector at the
    back is an extension of the board); TechRepublic teardown (one 4118 or
    two 2118/2114 RAMs; the 7805 regulator on a metal square heatsink);
    retroisle.com (44-pin edge; RF output); worldofspectrum.org (the
    keyboard tails plug into the board). Landmarks: the four chips, the
    gold edge at the back, the metal heatsink, the RF modulator can, the
    two keyboard tails. FLAG: board colour; positions."""
    ic = Icon()
    board(ic, 22, 30, 106, 98)
    gold_edge(ic, 30, 22, 74, 31)                            # the edge connector
    chip(ic, 30, 42, 26, 8)                                  # ULA
    chip(ic, 30, 58, 26, 8)                                  # Z80A
    chip(ic, 62, 42, 16, 7)                                  # 8 KB ROM
    chip(ic, 62, 58, 14, 7)                                  # 1 KB RAM
    cast(ic, 84, 38, 100, 54, "mask70", 0, 2)
    bevel(ic, 84, 38, 100, 54, "alu", 4)                     # regulator heatsink
    cast(ic, 84, 62, 100, 78, "mask70", 0, 2)
    bevel(ic, 84, 62, 100, 78, "steel", 4)                   # RF modulator
    for x0 in (34, 58):                                      # the two keyboard tails
        for y in range(82, 97):
            for k in range(16):
                ic.put(x0 + k, y, "ribbon", 3 if k % 3 else 1)
    return light(ic)


def ti994a():
    """TI-99/4A (1981), top-down with its shield off. Sources: Wikipedia
    (TMS9900 at 3 MHz, TMS9918A video, TMS9919 sound, 16 KB); unige.ch
    Tech Pages (TMS9901 interface; side port; cartridge port);
    connectorbook.com (the 44-contact side port on the right side);
    Hackaday / 8-Bit Guy (the cartridge interface front right); rigpix.com
    (36-pin cartridge edge, DE-9 cassette and joystick ports). Landmarks:
    the long 64-pin TMS9900, the 9918A with its eight video RAMs, the
    9901 and 9919, the gold side port on the right, the cartridge port at
    the front right. FLAG: board colour; shield not shown."""
    ic = Icon()
    board(ic, 18, 26, 104, 102)
    edge_side(ic, 103, 38, 110, 72)                          # side port
    dshell(ic, 26, 20, 12)                                   # cassette
    dshell(ic, 44, 20, 12)                                   # joystick
    chip(ic, 22, 34, 52, 8)                                  # TMS9900, 64 pins
    chip(ic, 22, 50, 24, 7)                                  # TMS9918A
    for r in range(2):                                       # video RAM
        ram_bank(ic, 52, 50 + r * 8, 4, 8, 5, 10)
    chip(ic, 22, 66, 20, 6)                                  # TMS9901
    chip(ic, 22, 78, 16, 6)                                  # TMS9919
    bevel(ic, 70, 84, 100, 96, "panel", 2)                   # cartridge port
    fill(ic, 72, 88, 98, 92, "panel", 0)
    for x in range(73, 98, 2):
        ic.put(x, 89, "gold", 3)
        ic.put(x, 90, "gold", 2)
    return light(ic)


# ------------------------------------------------ mini-batch 4 (1981-1984)
def idc(ic, x0, y0, w, h=5):
    """A boxed IDC header: black shroud, two rows of pins."""
    cast(ic, x0, y0, x0 + w, y0 + h, "mask70", 0)
    bevel(ic, x0, y0, x0 + w, y0 + h, "panel", 2)
    for x in range(x0 + 1, x0 + w - 1, 2):
        ic.put(x, y0 + 1, "gold", 3)
        ic.put(x, y0 + h - 2, "gold", 2)


def heatsink(ic, x0, y0, x1, y1, fins=3):
    """A flat aluminium heatsink plate seen from above, ribbed."""
    cast(ic, x0, y0, x1, y1, "mask70", 0, 2)
    bevel(ic, x0, y0, x1, y1, "alu", 4)
    for y in range(y0 + 2, y1 - 1, fins):
        for x in range(x0 + 1, x1 - 1):
            ic.put(x, y, "alu", 2)


def bbcb():
    """BBC Micro Model B (1981), top-down. Sources: 8bs.com mapped board
    (6502A, the video ULA); Wikipedia and computinghistory.org.uk (2 MHz
    6502A, 32 KB RAM, printer, RS-423, user port, 1 MHz bus and Tube);
    cpcwiki (four 16 KB paged ROM sockets on board); moca.ncl.ac.uk (the
    rear row: UHF, video, RGB, RS423, cassette, analogue in, Econet; the
    underside row: Tube, user port, printer, disc drive). Landmarks: the
    four sideways ROM sockets, the rear DIN row, the boxed IDC headers along
    the front, the 6502A and video ULA, sixteen RAM chips. FLAG: board
    colour; chip positions."""
    ic = Icon()
    board(ic, 18, 26, 110, 100)
    for i in range(5):                                       # rear DIN row
        din(ic, 22 + i * 11, 20)
    dshell(ic, 80, 20, 16)                                   # analogue in
    chip(ic, 22, 34, 24, 7)                                  # 6502A
    plcc(ic, 52, 34, 12)                                     # video ULA
    chip(ic, 70, 34, 22, 6)                                  # 6845
    for r in range(2):                                       # 16 RAM chips
        ram_bank(ic, 22, 50 + r * 9, 8, 7, 5, 9)
    for i in range(4):                                       # four sideways ROM sockets
        socket(ic, 22 + i * 18, 70, 15, 6)
    chip(ic, 23, 71, 13, 4, legs=False)                      # BASIC in the first
    for x, w in ((22, 18), (44, 18), (66, 14), (84, 20)):    # Tube, user, printer, disc headers
        idc(ic, x, 88, w)
    return light(ic)


def pc9801():
    """NEC PC-9801 (1982), top-down. Sources: IPSJ computer museum (a 5 MHz
    uPD8086 and two uPD7220 graphic display controllers); giantbomb (one
    GDC for graphics, one for text); tvtropes (an 8087 socket); oguchi-rd
    schematics (memory in 4164 chips by eighteens, with parity);
    necretro.org and Wikipedia (C-bus slots). Landmarks: the two GDCs side
    by side, the 8086 and 8087 socket, two rows of nine RAM chips, the
    C-bus slots. FLAG: board colour; C-bus slot count (four drawn) and
    whether they sit on the board or a riser."""
    ic = Icon()
    board(ic, 18, 22, 110, 106)
    for s in range(4):                                       # C-bus slots
        x = 22 + s * 8
        slot_v(ic, x, 26, x + 5, 66)
    chip(ic, 60, 28, 24, 7, "cer")                           # uPD7220 GDC, graphics
    chip(ic, 60, 40, 24, 7, "cer")                           # uPD7220 GDC, text
    chip(ic, 90, 28, 14, 18, legs=False)                     # 8086
    socket(ic, 90, 50, 14, 14)                               # 8087 socket
    for r in range(2):                                       # 2 x 9 RAM (4164 with parity)
        ram_bank(ic, 22, 76 + r * 10, 9, 7, 6, 9)
    return light(ic)


def zxspectrum():
    """Sinclair ZX Spectrum 48K (1982), issue 3 board, top-down. Sources:
    the Spectrum hardware manual plate (video modulator, ULA, Z80 CPU,
    heatsink, ROM, video and program memory, 32K additional memory);
    allaboutcircuits.com teardown (Z80 and D23128C ROM; the edge connector
    above the Z80; the 7805 with its large heatsink); worldofspectrum.org
    (issue 3 heatsink visible through the edge connector slot); derek
    fountain (lower 16K in eight 4116s); service manual (5- and 8-way
    keyboard ribbon connectors). Landmarks: the aluminium heatsink, the
    ULA, Z80 and ROM, the lower and upper RAM rows, the modulator can, the
    gold edge connector, the two keyboard connectors. FLAG: board colour."""
    ic = Icon()
    board(ic, 18, 28, 110, 102)
    gold_edge(ic, 40, 20, 86, 29)                            # edge connector
    heatsink(ic, 22, 32, 36, 98)                             # the long heatsink, left
    chip(ic, 42, 34, 24, 8)                                  # ULA
    chip(ic, 42, 48, 24, 7)                                  # Z80A
    chip(ic, 72, 34, 16, 7)                                  # ROM
    cast(ic, 92, 34, 106, 50, "mask70", 0, 2)
    bevel(ic, 92, 34, 106, 50, "steel", 4)                   # modulator
    ram_bank(ic, 42, 64, 8, 6, 6, 8)                         # lower 16K
    ram_bank(ic, 42, 78, 8, 6, 6, 8)                         # upper 32K
    bevel(ic, 44, 92, 56, 96, "white", 2)                    # keyboard connectors
    bevel(ic, 62, 92, 82, 96, "white", 2)
    return light(ic)


def atari800xl():
    """Atari 800XL (1983), top-down with the RF plate off. Sources: ANTIC
    magazine 1984 (under the RF plate the major chips run along the front:
    GTIA, ANTIC, the 6502 and PIA, with POKEY above PIA; the parallel bus
    just above the cartridge slot at the back); 800XL service manual (6502C,
    ANTIC, GTIA, POKEY, PIA, MMU, 64 KB, a single cartridge slot); iFixit
    (two controller ports on the right side). Landmarks: the cartridge slot
    and parallel bus edge at the back, the front row of four big chips,
    POKEY over PIA, the two controller ports on the right, the RAM row.
    FLAG: board colour."""
    ic = Icon()
    board(ic, 18, 26, 104, 104)
    gold_edge(ic, 44, 20, 84, 27)                            # parallel bus
    bevel(ic, 30, 30, 92, 38, "panel", 2)                    # cartridge slot
    for x in range(32, 90, 2):
        ic.put(x, 34, "gold", 3)
    dshell(ic, 102, 44, 8)                                   # controller ports, right side
    dshell(ic, 102, 58, 8)
    ram_bank(ic, 22, 46, 8, 8, 6, 10)                        # 64K RAM
    chip(ic, 82, 72, 20, 7)                                  # POKEY, above PIA
    for i, m in enumerate(("chipb", "chipb", "cer", "chipb")):   # GTIA, ANTIC, 6502C, PIA along the front
        chip(ic, 22 + i * 20, 88, 18, 7, m)
    return light(ic)


def lisa():
    """Apple Lisa (1983), the card cage seen from above. Sources: Lisa
    Emulator Project (the motherboard slides in from the back and holds the
    I/O, CPU and two memory cards; serial, parallel, mouse and video ports
    are on it; three expansion slots on the left); Byte via guidebookgallery
    (four boards in a sandwich, colour-coded); Apple specs (68000 at 5 MHz,
    three Lisa slots, two memory card slots). Landmarks: the four tall
    cards standing side by side, the three empty expansion slots on the
    left, the port shells at the back. FLAG: board and card colours; the
    colour coding is not drawn."""
    ic = Icon()
    board(ic, 18, 26, 110, 102)
    for x, w in ((60, 14), (78, 14), (96, 10)):              # serial, parallel, video
        dshell(ic, x, 20, w)
    for s in range(3):                                       # three expansion slots, left
        x = 22 + s * 8
        slot_v(ic, x, 30, x + 5, 96)
    for i, x in enumerate((50, 62, 76, 90)):                 # I/O, CPU, two memory cards
        slot_v(ic, x, 32, x + 5, 98)
        for y in range(32, 98):                              # long shadow of each tall card
            for d in range(1, 6):
                if d < 3 or (x + d + y) % 2 == 0:
                    ic.put(x + 4 + d, y + 2, "mask70", 0)
        bevel(ic, x, 30, x + 5, 96, "mask70", 4)
        for y in range(34, 94, 6):
            ic.put(x + 2, y, "gold", 4 if i < 2 else 3)
    return light(ic)


def compaq_portable():
    """Compaq Portable (1983), system board top-down. Sources: oldcomputers
    and Wikipedia (8088 at 4.77 MHz, 128K to 640K); dosdays.co.uk (five
    slots, two filled at the factory by the display card and the floppy
    controller); seasip.info (five slots; the floppy card carries the
    printer port; two banks of motherboard switches on the original);
    BYTE, Jan 1983 (three slots free). Landmarks: five slots with the two
    factory cards standing, the 8088, four RAM banks, two DIP switch
    blocks. FLAG: board colour; which slots the factory cards use."""
    ic = Icon()
    board(ic, 18, 26, 110, 102)
    for s in range(5):
        x = 22 + s * 9
        slot_v(ic, x, 30, x + 4, 62)
    for s in (0, 1):
        card_top(ic, 22 + s * 9, 28, 64)
    chip(ic, 72, 32, 20, 6)                                  # 8088
    socket(ic, 72, 42, 20, 6)                                # 8087 socket
    for b in range(4):
        ram_bank(ic, 22, 70 + b * 7, 9, 5, 4, 6)
    dipsw(ic, 80, 72)
    dipsw(ic, 80, 84)
    return light(ic)


def tandy1000():
    """Tandy 1000 (1984), top-down. Sources: carleton.ca and tvtropes (8088
    at 4.77 MHz, 128 KB, three 8-bit ISA slots, SN76496 three-voice sound);
    computinghistory.org.uk (an 8-pin DIN keyboard port and two 6-pin DIN
    joystick ports on the front; a proprietary edge-card printer
    connector). Landmarks: three ISA slots, the keyboard and joystick DINs
    along the front, the printer card edge at the back, the 8088, the
    SN76496, the RAM rows. FLAG: board colour; slot side."""
    ic = Icon()
    board(ic, 18, 26, 110, 100)
    gold_edge(ic, 74, 20, 98, 27)                            # printer card edge
    for s in range(3):
        x = 22 + s * 10
        slot_v(ic, x, 30, x + 5, 70)
    chip(ic, 56, 32, 22, 7)                                  # 8088
    chip(ic, 84, 34, 16, 6)                                  # SN76496
    for r in range(2):                                       # 128K
        ram_bank(ic, 56, 48 + r * 9, 6, 6, 5, 8)
    for i in range(3):                                       # keyboard and joystick DINs, front
        din(ic, 56 + i * 14, 93)
    return light(ic)


def pcjr():
    """IBM PCjr (1984), top-down. Sources: Wikipedia (8088 at 4.77 MHz,
    64 KB, two ROM cartridge slots on the front, sidecar modules on the
    side; SN76496 sound); boginjr.com (no ISA; four custom card slots, each
    for one PCjr part); TechRepublic (memory/display, floppy controller,
    modem, power boards); vtda.org (the sidecar connector). Landmarks: the
    two wide cartridge slots at the front, the custom card slots, the
    sidecar edge on the right, the 8088, the 64K RAM. FLAG: board colour;
    positions."""
    ic = Icon()
    board(ic, 18, 24, 104, 104)
    edge_side(ic, 103, 36, 110, 78)                          # sidecar bus
    for s in range(4):                                       # custom card slots
        x = 22 + s * 9
        slot_v(ic, x, 28, x + 5, 60)
    chip(ic, 62, 30, 22, 7)                                  # 8088
    chip(ic, 62, 44, 16, 6)                                  # SN76496
    ram_bank(ic, 62, 56, 4, 8, 5, 9)                         # 64K
    for i in range(2):                                       # two cartridge slots, front
        bevel(ic, 24 + i * 40, 86, 58 + i * 40, 96, "panel", 2)
        fill(ic, 26 + i * 40, 90, 56 + i * 40, 92, "panel", 0)
        for x in range(27 + i * 40, 56 + i * 40, 2):
            ic.put(x, 90, "gold", 3)
    return light(ic)


def cpc464():
    """Amstrad CPC 464 (1984), version 1 board, top-down. Sources: cpcwiki
    (the board is about 405 x 152 mm, long and narrow; the 40007 gate array
    normally hidden from view); Wikipedia (Z80 at 4 MHz, 64 KB, 6845 with a
    gate array, AY-3-8912; owner, Dec 8: the gate array sits under a flat
    tin-plate shield box); CPC464 manual via manualslib (edge connectors
    for expansion and printer, 9-pin joystick D-sub); rigpix (50-pin
    expansion and 34-pin printer edges, 6-pin DIN for RGB). Landmarks: the
    long narrow board, the two gold edges at the back, the gate array's
    shield box, the Z80, ROM, AY and 8255, eight RAM chips, the DIN and
    joystick port. FLAG: board colour."""
    ic = Icon()
    board(ic, 18, 42, 110, 86)
    gold_edge(ic, 22, 36, 50, 43)                            # expansion, 50 pins
    gold_edge(ic, 56, 36, 76, 43)                            # printer, 34 pins
    din(ic, 82, 36)                                          # RGB
    dshell(ic, 96, 37, 10)                                   # joystick
    cast(ic, 22, 48, 40, 64, "mask70", 0, 2)                 # gate array under its flat tin-plate shield box
    bevel(ic, 22, 48, 40, 64, "shield", 4)
    ic.put(23, 49, "shield", 6)
    chip(ic, 46, 48, 22, 6)                                  # Z80
    chip(ic, 74, 48, 16, 6)                                  # ROM
    chip(ic, 94, 48, 12, 6)                                  # AY-3-8912
    chip(ic, 46, 58, 22, 5)                                  # 8255
    chip(ic, 74, 58, 22, 5)                                  # 6845
    ram_bank(ic, 22, 72, 8, 8, 6, 11)                        # 64K
    return light(ic)


# ------------------------------------------------ mini-batch 5 (1985-1987)
def simm(ic, x0, y0, x1, y1, chips=8):
    """A 30-pin SIMM standing in its socket, seen from above: the socket,
    the module's top edge, a row of its chip tops."""
    bevel(ic, x0, y0, x1, y1, "white", 2)                    # socket
    bevel(ic, x0 + 1, y0 + 1, x1 - 1, y0 + 3, "mask70", 4)  # module top edge
    for x in range(x0 + 2, x1 - 2, max(2, (x1 - x0) // chips)):
        ic.put(x, y0 + 1, "chipb", 3)


def c128():
    """Commodore 128 (1985), top-down with the RF shield off. Sources:
    Wikipedia (8502 at 1-2 MHz and a Z80 for CP/M; two video chips, the
    VIC-IIe and the VDC; an RF shield with fingers touching the major
    chips); c64-wiki and computinghistory (128 KB in two banks; the 8563
    VDC with 16 KB of its own video RAM); C128 service manual (PCB top and
    bottom shields; cartridge, user, serial ports). Landmarks: the two CPUs
    side by side, the VDC with its video RAM, VIC-IIe and SID, the
    cartridge and user port edges at the back, the RAM banks. FLAG: board
    colour; positions."""
    ic = Icon()
    board(ic, 18, 26, 110, 104)
    gold_edge(ic, 22, 20, 50, 27)                            # cartridge port
    gold_edge(ic, 70, 20, 94, 27)                            # user port
    dshell(ic, 54, 20, 12)                                   # RGBI
    chip(ic, 22, 34, 22, 7)                                  # 8502
    chip(ic, 50, 34, 22, 7)                                  # Z80
    chip(ic, 80, 34, 22, 7, "cer")                           # 8563 VDC
    ram_bank(ic, 80, 46, 2, 8, 5, 12)                        # its 16 KB video RAM
    chip(ic, 22, 48, 22, 7)                                  # VIC-IIe
    chip(ic, 50, 48, 22, 7)                                  # SID
    plcc(ic, 22, 60, 10)                                     # MMU
    for r in range(2):                                       # 128 KB in two banks
        ram_bank(ic, 22, 78 + r * 10, 8, 8, 5, 10)
    return light(ic)


def turbopc():
    """PC's Limited Turbo PC (1985), the ARC Turbo board, top-down. Sources:
    vintagecomputer.net and kennettclassic.com (an XT clone; ARC made the
    first Turbo PC motherboard; the maker's first model); ithistory.org (a
    turbo button taking the 8088 from 4.77 to 8 MHz); a Dell forum note
    (a DIP switch could hold turbo on). Landmarks: eight XT slots, the 8088
    and 8087 socket, the turbo crystal pair, four RAM banks, the DIP switch
    block, the keyboard DIN. FLAG: board colour; slot count and layout
    follow XT clones of the time (dosdays), not this exact board."""
    ic = Icon()
    board(ic, 18, 28, 110, 100)
    for s in range(8):
        x = 22 + s * 6
        slot_v(ic, x, 32, x + 4, 62)
    din(ic, 98, 29)
    chip(ic, 74, 36, 20, 6)                                  # 8088
    socket(ic, 74, 46, 20, 6)                                # 8087 socket
    crystal(ic, 74, 56)                                      # 4.77 MHz
    crystal(ic, 86, 56)                                      # turbo clock
    for b in range(4):
        ram_bank(ic, 22, 68 + b * 7, 9, 5, 4, 6)
    dipsw(ic, 80, 72)
    return light(ic)


def iigs():
    """Apple IIGS (1986), top-down. Sources: Wikipedia (65C816, the Mega II,
    the Ensoniq 5503 DOC; seven slots like the IIe and a memory expansion
    slot); inCider, Oct 1986 (slots along the rear, a dedicated eighth slot;
    256K as two sets of four 256K-bit chips; the game I/O socket); Wikiwand
    (64 KB DOC RAM); reference.org (a 3.6 V lithium battery). Landmarks: the
    seven rear slots, the memory expansion slot, the Mega II and FPI, the
    65C816, the DOC with its RAM, the eight RAM chips, the battery. FLAG:
    board colour; positions."""
    ic = Icon()
    board(ic, 18, 22, 110, 106)
    for s in range(7):
        x = 46 + s * 9
        slot_v(ic, x, 26, x + 4, 46)
    slot_v(ic, 22, 26, 40, 30)                               # memory expansion slot, across
    plcc(ic, 22, 54, 14)                                     # Mega II
    plcc(ic, 42, 54, 14)                                     # FPI
    chip(ic, 64, 54, 22, 7)                                  # 65C816
    chip(ic, 64, 66, 20, 6)                                  # Ensoniq DOC
    ram_bank(ic, 90, 54, 2, 8, 6, 10)                        # DOC RAM
    for r in range(2):                                       # two sets of four
        ram_bank(ic, 22, 80 + r * 10, 4, 8, 6, 11)
    cast(ic, 76, 82, 100, 92, "mask70", 0)
    bevel(ic, 76, 82, 100, 92, "steel", 4)                   # lithium battery
    return light(ic)


def macplus():
    """Macintosh Plus (1986) logic board, top-down. Sources: Wikipedia (8
    MHz 68000; four SIMM slots, shipped with four 256 KB SIMMs; the first
    Mac SCSI port; DE-9 mouse); hardwaresecrets (the NCR 5380 SCSI
    controller added to a 512K-style board); Apple specs (DB-19 floppy,
    DB-25 SCSI); lowendmac (mini DIN-8 serial ports). Landmarks: the four
    SIMMs, the long 68000, the 5380, the IWM and ROMs, the port row at the
    back. FLAG: board colour; port order."""
    ic = Icon()
    board(ic, 18, 28, 110, 100)
    dshell(ic, 22, 22, 20)                                   # SCSI DB-25
    dshell(ic, 46, 22, 14)                                   # floppy DB-19
    din(ic, 64, 22)                                          # two serial mini DIN-8
    din(ic, 76, 22)
    dshell(ic, 90, 22, 10)                                   # mouse DE-9
    chip(ic, 22, 36, 44, 7, "cer")                           # 68000
    plcc(ic, 74, 36, 12)                                     # NCR 5380
    chip(ic, 90, 36, 14, 6)                                  # IWM
    chip(ic, 22, 50, 16, 6)                                  # ROMs
    chip(ic, 44, 50, 16, 6)
    for i in range(4):                                       # four SIMMs
        simm(ic, 22, 62 + i * 9, 106, 68 + i * 9, 16)
    return light(ic)


def st1040():
    """Atari 1040STf (1986), top-down with the shield lifted. Sources:
    homecomputermuseum.nl and computinghistory.org.uk (1 MB on board; the
    power supply and a double-sided drive moved inside the case);
    PCWorld teardown (nearly everything under sheet-metal shielding; the
    power supply assembly at the left); retrotechcollection (68000, GLUE,
    MMU, Shifter, DMA). Landmarks: the shielded supply block on the left,
    the 68000, the square GLUE and MMU, the ROMs, the 1 MB of RAM, the
    MIDI DINs. FLAG: board colour; RAM chip count drawn as 32."""
    ic = Icon()
    board(ic, 18, 26, 110, 104)
    din(ic, 86, 20)                                          # MIDI
    din(ic, 98, 20)
    cast(ic, 20, 28, 40, 102, "mask70", 0, 2)
    bevel(ic, 20, 28, 40, 102, "shield", 3)                  # the internal supply, shielded
    for y in range(32, 100, 6):
        for x in range(23, 37):
            ic.put(x, y, "shield", 5 if x < 30 else 4)
    chip(ic, 44, 32, 40, 7)                                  # 68000
    plcc(ic, 88, 32, 10)                                     # GLUE
    plcc(ic, 88, 46, 10)                                     # MMU
    for i in range(2):                                       # TOS ROMs
        chip(ic, 44 + i * 12, 44, 9, 7, legs=False)
    for r in range(4):                                       # 1 MB
        ram_bank(ic, 44, 62 + r * 9, 8, 6, 5, 8)
    return light(ic)


def pc1512():
    """Amstrad PC1512 (1986), top-down. Sources: dosdays.co.uk (board
    MC0032B: three 8-bit ISA slots top right; serial and parallel D-subs,
    a monitor DIN and a keyboard DIN along the top; an unpopulated 128 KB
    expansion area); moca.ncl.ac.uk (the 8086-2 just above the hole in the
    middle of the board, the empty 8087 socket above it); ctrl-alt-rees
    (512 KB soldered in the left two banks); Wikipedia (16 more 4164s for
    640 KB). Landmarks: the three slots, the port row, the 8086 and 8087
    socket, the soldered RAM banks, the empty RAM sockets, the board hole.
    FLAG: board colour."""
    ic = Icon()
    board(ic, 18, 26, 110, 104)
    dshell(ic, 22, 20, 18)                                   # serial
    dshell(ic, 44, 20, 18)                                   # parallel
    din(ic, 66, 20)                                          # monitor
    din(ic, 78, 20)                                          # keyboard
    for s in range(3):                                       # three ISA slots, top right
        y = 32 + s * 8
        bevel(ic, 66, y, 106, y + 4, "panel", 2)
        for x in range(67, 105):
            ic.put(x, y + 2, "gold", 3 if x % 2 else 1)
        cast(ic, 66, y, 106, y + 4, "mask70", 0)
    socket(ic, 66, 60, 22, 6)                                # 8087 socket
    chip(ic, 66, 70, 22, 6)                                  # 8086
    fill(ic, 72, 82, 80, 90, "panel", 0)                     # the hole in the board
    for b in range(2):                                       # 512 KB soldered, left banks
        for r in range(4):
            ram_bank(ic, 22 + b * 22, 34 + r * 8, 3, 6, 5, 7)
    for r in range(2):                                       # empty 128 KB area
        for i in range(8):
            socket(ic, 22 + i * 5, 74 + r * 9, 4, 6)
    return light(ic)


def neat286():
    """A 286 board on the Chips & Technologies NEAT chipset (1986), top-down.
    Sources: Wikipedia (CS8221: 82C211, 82C212, 82C215 and the 82C206 IPC,
    four chips); dosdays.co.uk (the four large square chips are the NEAT
    chipset; a NEAT board with six 16-bit and two 8-bit ISA slots; two BIOS
    ROMs); C&T data book (about 24 logic chips plus memory); vogons (SIPP
    banks of nine chips). Landmarks: the four square NEAT chips, the 286
    and empty 287 socket, six two-part 16-bit and two 8-bit slots, the
    SIPP memory banks, the ROM pair. FLAG: board colour; this is a typical
    NEAT board, not one maker's."""
    ic = Icon()
    board(ic, 18, 20, 110, 108)
    for s in range(8):
        x = 22 + s * 7
        slot_v(ic, x, 24, x + 4, 48)
        if s < 6:
            slot_v(ic, x, 50, x + 4, 62)
    plcc(ic, 82, 26, 12)                                     # 286
    socket(ic, 82, 44, 22, 6)                                # 287 socket
    for i, (x, y) in enumerate(((24, 70), (42, 70), (24, 88), (42, 88))):   # 82C211/212/215/206
        plcc(ic, x, y, 13)
    for r in range(4):                                       # SIPP banks
        bevel(ic, 62, 60 + r * 9, 104, 64 + r * 9, "white", 2)
        ram_bank(ic, 63, 61 + r * 9, 9, 3, 2, 4)
    chip(ic, 62, 98, 18, 5)                                  # BIOS ROMs
    chip(ic, 84, 98, 18, 5)
    return light(ic)


def a500():
    """Amiga 500 (1987), Rev 6A board, top-down. Sources: amiga.resource.cx
    (socketed 68000; Fat Agnus, Denise, Paula, Gary; one trapdoor slot and
    one side expansion connector); bigbookofamigahardware (86-pin side
    slot, 56-pin trapdoor slot, Kickstart as a single 40-pin DIL);
    Wikipedia (the 86-pin edge on the left side behind a cover);
    retroisle.com (Rev 6A, ASSY 312510). Landmarks: the square Fat Agnus,
    the long socketed 68000, Denise and Paula, the Kickstart ROM, the side
    edge on the left, the trapdoor connector, the chip RAM. FLAG: board
    colour; chip RAM count."""
    ic = Icon()
    board(ic, 24, 24, 110, 104)
    bevel(ic, 18, 44, 25, 82, "mask70", 3)                   # side expansion edge, left
    for y in range(45, 81, 2):
        for x in range(19, 24):
            ic.put(x, y, "gold", 4 if x == 19 else 3)
    for x, w in ((30, 18), (52, 14), (70, 12)):              # rear ports
        dshell(ic, x, 18, w)
    plcc(ic, 30, 34, 18)                                     # Fat Agnus in its socket
    chip(ic, 54, 32, 44, 7)                                  # 68000, socketed
    chip(ic, 54, 44, 22, 6)                                  # Denise
    chip(ic, 80, 44, 22, 6)                                  # Paula
    chip(ic, 30, 60, 22, 6)                                  # Kickstart ROM
    chip(ic, 58, 58, 18, 6)                                  # CIAs
    chip(ic, 80, 58, 18, 6)
    ram_bank(ic, 30, 74, 4, 10, 6, 13)                       # chip RAM
    idc(ic, 30, 90, 40, 6)                                   # trapdoor connector
    return light(ic)


def mac2():
    """Macintosh II (1987) logic board, top-down. Sources: grinnell.edu (the
    68020 and the smaller 68881 under grey metal lids; six NuBus slots on
    the left, eight SIMM slots on the right); Apple specs (16 MHz 68020,
    68881, six NuBus slots, eight 30-pin SIMM slots in groups of four);
    lowendmac (two ADB ports, two DIN-8 serial ports, DB-25 SCSI). Landmarks:
    six long NuBus connectors, eight SIMMs, the 68020 and 68881 with their
    grey lids, the port row. FLAG: board colour."""
    ic = Icon()
    board(ic, 18, 24, 110, 106)
    for x, w in ((62, 18), (84, 8), (94, 8)):                # SCSI, serial
        dshell(ic, x, 18, w)
    for s in range(6):                                       # NuBus (96-pin, three rows)
        x = 22 + s * 6
        slot_v(ic, x, 30, x + 4, 100)
    for i in range(8):                                       # eight SIMMs, right
        simm(ic, 62, 56 + i * 6, 106, 61 + i * 6, 12)
    cast(ic, 62, 30, 80, 48, "mask70", 0, 2)
    bevel(ic, 62, 30, 80, 48, "cer", 3)                      # 68020 PGA
    bevel(ic, 66, 34, 76, 44, "steel", 4)                    # its grey lid
    cast(ic, 88, 32, 102, 46, "mask70", 0, 2)
    bevel(ic, 88, 32, 102, 46, "cer", 3)                     # 68881
    bevel(ic, 91, 35, 99, 43, "steel", 4)
    return light(ic)


# ------------------------------------------------ mini-batch 6 (1987-1992)
def zif(ic, x0, y0, s, chip_in=True):
    """A white ZIF socket with its lever, a ceramic 486 in it."""
    cast(ic, x0, y0, x0 + s + 3, y0 + s, "mask70", 0, 2)
    bevel(ic, x0, y0, x0 + s, y0 + s, "white", 3)
    for y in range(y0 + 1, y0 + s - 1):                      # the lever down the right side
        ic.put(x0 + s, y, "steel", 4)
        ic.put(x0 + s + 1, y, "steel", 2)
    if chip_in:
        pga(ic, x0 + 2, y0 + 2, s - 4)


def ps2m50():
    """IBM PS/2 Model 50 (1987), type 1 system board, top-down. Sources:
    Wikipedia (four Micro Channel slots; two SIMM slots of 512 KB on the 50);
    ardent-tool.com (10 MHz 80286, an 80287 socket; ports for keyboard,
    mouse, serial, parallel and VGA); th99 (board 355 x 304 mm); dosdays
    (the 50Z later shrank the board and moved parts to risers). Landmarks:
    four Micro Channel slots, the 286 and empty 287 socket, two SIMMs, the
    VGA logic, the port row with two mini-DINs. FLAG: board colour; slot
    and SIMM positions."""
    ic = Icon()
    board(ic, 18, 24, 110, 104)
    din(ic, 22, 18)                                          # keyboard, mouse
    din(ic, 34, 18)
    for x, w in ((48, 18), (70, 18), (92, 14)):              # parallel, serial, VGA
        dshell(ic, x, 18, w)
    for s in range(4):                                       # Micro Channel slots
        x = 22 + s * 9
        slot_v(ic, x, 30, x + 4, 76)
    plcc(ic, 64, 32, 14)                                     # 80286
    socket(ic, 84, 34, 20, 6)                                # 80287 socket
    for i in range(2):                                       # two SIMMs
        simm(ic, 62, 52 + i * 9, 106, 58 + i * 9, 9)
    plcc(ic, 64, 76, 12)                                     # VGA logic
    chip(ic, 84, 76, 18, 6)                                  # ROMs
    chip(ic, 84, 88, 18, 6)
    return light(ic)


def a310():
    """Acorn Archimedes A310 (1987), top-down. Sources: Wikipedia (ARM2 with
    the MEMC, VIDC and IOC chipset); chrisacorns (8 MHz ARM2, MEMC1, 1 MB;
    the A310 board with the 1 MB of RAM at the top and the keyboard
    connector top left; podules need a backplane); computinghistory (A305
    and A310 shipped without a backplane); retro-kit (three 100 uF tantalum
    decoupling capacitors). Landmarks: the four square chips (ARM2, MEMC,
    VIDC, IOC), the RAM rows at the top, the keyboard connector top left,
    the empty backplane socket, the ROMs, the tantalums. FLAG: board
    colour; chip packages; port row."""
    ic = Icon()
    board(ic, 18, 22, 110, 106)
    bevel(ic, 22, 26, 34, 31, "white", 2)                    # keyboard connector, top left
    for r in range(2):                                       # 1 MB at the top
        ram_bank(ic, 40, 26 + r * 8, 8, 6, 5, 8)
    for i, (x, y) in enumerate(((24, 46), (44, 46), (64, 46), (84, 46))):   # ARM2, MEMC, VIDC, IOC
        plcc(ic, x, y, 14 if i else 12)
    for i in range(4):                                       # ROMs
        chip(ic, 24 + i * 14, 70, 10, 5, legs=False)
    idc(ic, 24, 86, 40, 6)                                   # backplane socket, empty
    for i in range(3):                                       # three tantalum capacitors
        bevel(ic, 74 + i * 8, 88, 79 + i * 8, 93, "vlbrown", 3)
    return light(ic)


def gw4dx2():
    """Gateway 2000 4DX2-66V (1992), top-down. Sources: vogons (Gateway used
    Micronics boards; the "V" meant VL-Bus; up to 256 KB cache; an Intel
    OverDrive socket 2 on a Micronics VLB board); Wikipedia (a VLB slot is
    an extra connector in line with an ISA slot, often brown); game spec
    (eight 30-pin SIMMs). Landmarks: the white ZIF socket with the 486DX2,
    eight 30-pin SIMMs, ISA slots with two brown VL-Bus extensions, the
    cache SRAM row, the battery. FLAG: board colour; which Micronics board
    and its exact layout."""
    ic = Icon()
    board(ic, 18, 20, 110, 108)
    for s in range(6):
        x = 22 + s * 7
        slot_v(ic, x, 24, x + 4, 60)
        if s < 2:
            slot_v(ic, x, 62, x + 4, 84, "vlbrown")          # VL-Bus extensions
    zif(ic, 70, 24, 20)                                      # OverDrive socket with the DX2
    for i in range(8):                                       # eight 30-pin SIMMs
        simm(ic, 66, 50 + i * 5, 106, 54 + i * 5, 8)
    ram_bank(ic, 22, 90, 8, 6, 6, 8)                         # cache SRAM
    cast(ic, 96, 92, 104, 100, "mask70", 0)
    bevel(ic, 96, 92, 104, 100, "sprague", 3)                # battery
    return light(ic)


def b420tx():
    """A 486 board on Intel's 420TX "Saturn" (1992), top-down. Sources:
    os2museum.com (Intel's first PCI chipset: 82423TX and 82424TX as the
    northbridge, 82378IB as the southbridge; a Socket 2 board with three PCI
    slots); Microprocessor Report, Dec 1992 (CDC and SIO in 208-pin QFPs,
    the DPU in a 160-pin QFP; optional cache; an OverDrive socket; six ISA
    slots); vogons (a 420TX board with 5 ISA and 3 PCI slots). Landmarks:
    three white PCI slots beside five ISA slots, the three square QFP
    chips, the ZIF socket with its 486, eight SIMMs. FLAG: board colour;
    this is a typical 420TX board, not one maker's."""
    ic = Icon()
    board(ic, 18, 20, 110, 108)
    for s in range(5):                                       # ISA
        x = 22 + s * 7
        slot_v(ic, x, 24, x + 4, 72)
    for s in range(3):                                       # PCI, white, offset
        x = 58 + s * 7
        slot_v(ic, x, 30, x + 4, 62, "white")
    plcc(ic, 24, 80, 16)                                     # 82424TX CDC
    plcc(ic, 46, 82, 13)                                     # 82423TX DPU
    plcc(ic, 66, 80, 16)                                     # 82378IB SIO
    zif(ic, 82, 24, 20)
    for i in range(4):
        simm(ic, 88, 50 + i * 6, 106, 55 + i * 6, 4)
    for i in range(4):
        simm(ic, 88, 74 + i * 6, 106, 79 + i * 6, 4)
    return light(ic)


def vlb486():
    """A typical 486 VL-Bus board (1992), top-down. Sources: Wikipedia (most
    VLB PCs have two or three VLB-capable ISA slots out of five or six; the
    extension is in line and often brown); infania.net (eight 30-pin SIMM
    sockets in banks of four; the level two cache chips; the keyboard
    connector, BIOS ROM, power connector, RTC module); dosdays (a board
    with six 16-bit ISA, three of them VLB, one 8-bit; two cache banks).
    Landmarks: the white ZIF socket with its 486, three brown VLB
    extensions, eight 30-pin SIMMs in two banks, two cache banks, the BIOS
    ROM, the RTC module. FLAG: board colour; typical layout, not one
    maker's."""
    ic = Icon()
    board(ic, 18, 20, 110, 108)
    for s in range(7):
        x = 22 + s * 6
        slot_v(ic, x, 24, x + 4, 60 if s < 6 else 50)
        if s < 3:
            slot_v(ic, x, 62, x + 4, 82, "vlbrown")
    zif(ic, 68, 24, 20)
    for b in range(2):                                       # two banks of four SIMMs
        for i in range(4):
            simm(ic, 64, 50 + b * 22 + i * 5, 106, 54 + b * 22 + i * 5, 8)
    for b in range(2):                                       # two cache banks in sockets
        for i in range(4):
            socket(ic, 22 + i * 10, 88 + b * 9, 8, 6)
    bevel(ic, 64, 96, 74, 104, "black", 3)                   # RTC module
    chip(ic, 80, 98, 20, 5)                                  # BIOS
    return light(ic)


def a1200():
    """Amiga 1200 (1992), top-down. Sources: amiga.resource.cx (68EC020 at
    14 MHz soldered to the board; Alice and Lisa; a 150-pin trapdoor slot, a
    PCMCIA slot; a 44-pin IDE header and a 34-pin floppy header; DB23
    floppy, two DB9, RCA ports); bigbookofamigahardware (Kickstart in two
    40-pin ROMs; the Budgie bus controller); A1200 functional spec (Alice,
    Lisa, Paula, Gayle, Budgie); jamesskingdom (the PCMCIA slot at the
    left). Landmarks: the square Alice and Lisa, the 68EC020, the two
    Kickstart ROMs, the 150-pin trapdoor edge, the PCMCIA slot on the left,
    the IDE and floppy headers, the rear ports. FLAG: board colour; chip
    RAM chip count."""
    ic = Icon()
    board(ic, 26, 26, 110, 104)
    bevel(ic, 18, 40, 27, 84, "panel", 2)                    # PCMCIA slot, left
    fill(ic, 20, 42, 25, 82, "panel", 0)
    for y in range(43, 82, 2):
        ic.put(22, y, "gold", 3)
    for x, w in ((30, 16), (50, 14), (68, 8), (80, 8)):      # DB23, DB25, two DB9
        dshell(ic, x, 20, w)
    plcc(ic, 30, 34, 16)                                     # Alice
    plcc(ic, 52, 34, 13)                                     # Lisa
    plcc(ic, 72, 34, 10)                                     # 68EC020
    chip(ic, 88, 34, 16, 6)                                  # Paula
    chip(ic, 30, 58, 22, 6)                                  # Kickstart ROMs
    chip(ic, 56, 58, 22, 6)
    plcc(ic, 84, 50, 8)                                      # Budgie
    plcc(ic, 96, 50, 8)                                      # Gayle
    ram_bank(ic, 30, 70, 4, 10, 6, 13)                       # chip RAM
    idc(ic, 84, 66, 22, 5)                                   # IDE 44-pin
    idc(ic, 84, 76, 18, 5)                                   # floppy 34-pin
    gold_edge(ic, 30, 88, 100, 96)                           # 150-pin trapdoor edge
    return light(ic)


# ------------------------------------------- Part B mini-batch 1 (1987-1996)
# The three Part A boards added by #224 (b-a2000, b-nextcube, b-a4000)
# lead the batch, then the first six Part B boards.
def heatsink_fins(ic, x0, y0, x1, y1):
    """A finned aluminium heatsink seen from above: fin rows, a lit top
    edge on each fin, a deep shadow between them."""
    cast(ic, x0, y0, x1, y1, "mask70", 0, 3)
    bevel(ic, x0, y0, x1, y1, "alu", 2)
    for x in range(x0 + 1, x1 - 1, 3):
        for y in range(y0 + 1, y1 - 1):
            ic.put(x, y, "alu", 5 if y < y0 + 3 else 4)
            ic.put(x + 1, y, "alu", 1)


def riser(ic, x0, y0, y1, slots):
    """A riser card standing up out of the board, seen from above, with its
    long shadow and the slot connectors along its side."""
    for y in range(y0, y1):
        for d in range(1, 6):
            if d < 3 or (y + d) % 2 == 0:
                ic.put(x0 + 4 + d, y + 1, "mask70", 0)
    bevel(ic, x0, y0, x0 + 5, y1, "mask70", 4)
    for ys in slots:
        bevel(ic, x0 + 5, ys, x0 + 9, ys + 14, "panel", 2)
        for y in range(ys + 1, ys + 13, 2):
            ic.put(x0 + 7, y, "gold", 3)


def a2000():
    """Amiga 2000 (1987), top-down. Sources: amiga.resource.cx (one CPU slot,
    five Zorro II slots, a video slot, two AT and two XT ISA slots, all on
    the motherboard; two AT ISA slots in line with Zorro II slots, the XT
    and video slots not); Big Book of Amiga Hardware (100-pin Zorro II, an
    86-pin CPU slot); Wikipedia (battery-backed clock on the board).
    Landmarks: the five long Zorro II slots, the two ISA slots in line with
    two of them, the two XT ISA slots and the video slot apart, the CPU
    slot, the Fat Agnus, 68000 and Kickstart. FLAG: board colour; exact
    slot order."""
    ic = Icon()
    board(ic, 18, 20, 110, 108)
    for s in range(5):                                       # Zorro II
        x = 22 + s * 8
        slot_v(ic, x, 24, x + 4, 66)
        if s in (2, 3):
            slot_v(ic, x, 68, x + 4, 88)                     # ISA in line
    for s in range(2):                                       # XT ISA, not in line
        x = 64 + s * 8
        slot_v(ic, x, 70, x + 4, 100)
    slot_v(ic, 64, 24, 68, 56)                               # video slot
    bevel(ic, 76, 24, 106, 28, "panel", 2)                   # CPU slot, along the back
    for x in range(77, 105, 2):
        ic.put(x, 26, "gold", 3)
    plcc(ic, 76, 34, 14)                                     # Fat Agnus
    chip(ic, 76, 54, 28, 6)                                  # 68000
    chip(ic, 94, 34, 12, 6)                                  # Kickstart
    chip(ic, 94, 44, 12, 5)                                  # Paula / Denise
    return light(ic)


def nextcube():
    """NeXTcube (1990) 68040 system board, top-down. Sources: Wikipedia
    (25 MHz 68040 with its FPU, a 56001 DSP, sixteen 30-pin SIMM slots; the
    board fills one of four NeXTbus slots); BYTE via simson.net (a densely
    packed, mostly surface-mount single board in one slot); comp.sys.next
    (an NBIC chip by the NeXTbus connector); vintagecomputer.ca (board
    top, ports, CPU). Landmarks: the 68040 PGA with its heatsink, the DSP,
    sixteen SIMM slots, the NeXTbus connector along one edge, the NBIC,
    the port row. FLAG: board colour; positions."""
    ic = Icon()
    board(ic, 22, 24, 110, 108)
    bevel(ic, 18, 30, 23, 100, "panel", 2)                   # NeXTbus connector, left edge
    for y in range(31, 99, 2):
        ic.put(20, y, "gold", 3)
        ic.put(21, y, "gold", 2)
    plcc(ic, 28, 34, 10)                                     # NBIC by the connector
    for x, w in ((46, 16), (66, 10), (80, 10), (94, 10)):    # SCSI, serial, DSP port
        dshell(ic, x, 19, w)
    heatsink_fins(ic, 44, 28, 66, 50)                        # 68040 under its heatsink
    plcc(ic, 74, 30, 12)                                     # DSP56001
    for r in range(2):                                       # sixteen 30-pin SIMMs
        for i in range(8):
            x = 30 + i * 10
            bevel(ic, x, 58 + r * 24, x + 4, 80 + r * 24, "white", 2)
            bevel(ic, x + 1, 59 + r * 24, x + 3, 79 + r * 24, "mask70", 4)
            for y in range(60 + r * 24, 78 + r * 24, 3):
                ic.put(x + 2, y, "chipb", 3)
    return light(ic)


def a4000():
    """Amiga 4000 (1992), top-down. Sources: amiga.resource.cx (the CPU on a
    card in the processor slot on most A4000s; Alice, Lisa, Paula, Ramsey,
    Super Buster; four Zorro III slots, a video slot); Wikipedia (2 MB chip
    and up to 16 MB fast RAM in 72-pin SIMMs; a 200-pin CPU slot; a 40-pin
    IDE); retroisle (four or five 72-pin SIMM slots); Big Book of Amiga
    Hardware (the slots sit on a daughterboard). Landmarks: the CPU card
    standing in its slot, the Zorro daughterboard standing with its
    connectors, the square Alice and Lisa, Paula and Ramsey, the five
    SIMMs, the IDE header. FLAG: board colour; positions."""
    ic = Icon()
    board(ic, 18, 22, 110, 106)
    riser(ic, 22, 26, 100, (30, 48, 66, 84))                 # the Zorro III daughterboard
    card_top(ic, 40, 26, 66)                                 # the CPU card in its 200-pin slot
    plcc(ic, 54, 28, 14)                                     # Alice
    plcc(ic, 74, 28, 12)                                     # Lisa
    plcc(ic, 92, 28, 10)                                     # Ramsey
    chip(ic, 54, 48, 22, 6)                                  # Paula
    chip(ic, 80, 48, 22, 6)                                  # Kickstart ROMs
    for i in range(5):                                       # five 72-pin SIMMs
        simm(ic, 54, 62 + i * 7, 106, 67 + i * 7, 12)
    bevel(ic, 40, 74, 48, 100, "panel", 2)                   # IDE header
    for y in range(75, 99, 2):
        ic.put(42, y, "gold", 3)
        ic.put(45, y, "gold", 3)
    return light(ic)


def b430lx():
    """An Intel 430LX "Mercury" board (1993), modelled on Intel's own Batman
    board, top-down. Sources: vogons (Batman's Revenge: Socket 4, 430LX,
    256 KB L2, three PCI and five ISA slots, four RAM slots); Tom's
    Hardware (Socket 4, 5 V, Pentium 60 and 66 only, "OverDrive Ready");
    dosdays (the first Pentium chipset, PCI and FPM memory); th99 (board
    330 x 218 mm). Landmarks: the Socket 4 with its Pentium, three white
    PCI slots and five ISA slots, four 72-pin SIMMs, the L2 cache chips,
    the chipset. FLAG: board colour; chip packages."""
    ic = Icon()
    board(ic, 18, 22, 110, 106)
    for s in range(5):
        x = 22 + s * 7
        slot_v(ic, x, 26, x + 4, 70)
    for s in range(3):
        x = 58 + s * 7
        slot_v(ic, x, 30, x + 4, 60, "white")
    zif(ic, 82, 26, 20)                                      # Socket 4, Pentium 60
    for i in range(4):
        simm(ic, 80, 52 + i * 6, 106, 57 + i * 6, 6)
    ram_bank(ic, 22, 78, 8, 7, 5, 9)                         # L2 cache
    plcc(ic, 24, 90, 12)                                     # chipset
    plcc(ic, 42, 90, 12)
    return light(ic)


def nxvl():
    """A NexGen Nx586 VL-Bus board on the NxVL chip (1994), top-down.
    Sources: NexGen VESA/ISA board manual (Nx586 P80-P100, the NxVL chipset,
    256 KB write-back cache); retronn.de (Baby-AT, two VLB and seven ISA
    slots, two shared; the NxVL as a ceramic chip; six PS/2 RAM slots to 192
    MB); Microprocessor Report (the 82C206 beside the NxVL). Landmarks: the
    Nx586 in its socket, the ceramic NxVL, two brown VLB extensions among
    seven ISA slots, six SIMMs, the cache. FLAG: board colour; positions."""
    ic = Icon()
    board(ic, 18, 20, 110, 108)
    for s in range(7):
        x = 22 + s * 6
        slot_v(ic, x, 24, x + 4, 62)
        if s < 2:
            slot_v(ic, x, 64, x + 4, 84, "vlbrown")
    zif(ic, 68, 24, 18)                                      # Nx586
    pga(ic, 92, 26, 14)                                      # NxVL, ceramic
    for i in range(6):                                       # six 72-pin SIMMs
        simm(ic, 66, 48 + i * 6, 106, 53 + i * 6, 8)
    ram_bank(ic, 22, 90, 8, 6, 6, 8)                         # 256 KB cache
    return light(ic)


def b430nx():
    """An Intel 430NX "Neptune" board (1994), modelled on Intel's Plato,
    top-down. Sources: vogons (Premiere/PCI II "Plato": Socket 5, 430NX,
    Baby AT, very like Batman); Tom's Hardware (Plato moved to Socket 5,
    five ISA and three PCI slots, the first Intel board to sell a million);
    dosdays (the chipset for the 90-133 MHz 3.3 V Pentiums); AOpen DP5
    manual (82434NX and two 82433NX). Landmarks: the Socket 5 ZIF with its
    Pentium, three PCI and five ISA slots, the 82434NX and two 82433NX,
    the SIMMs, the L2 cache. FLAG: board colour; layout."""
    ic = Icon()
    board(ic, 18, 22, 110, 106)
    for s in range(5):
        x = 22 + s * 7
        slot_v(ic, x, 26, x + 4, 70)
    for s in range(3):
        x = 58 + s * 7
        slot_v(ic, x, 26, x + 4, 56, "white")
    zif(ic, 82, 26, 20)                                      # Socket 5
    for i in range(4):
        simm(ic, 80, 52 + i * 6, 106, 57 + i * 6, 6)
    plcc(ic, 22, 80, 14)                                     # 82434NX
    plcc(ic, 42, 82, 10)                                     # 82433NX x2
    plcc(ic, 56, 82, 10)
    ram_bank(ic, 22, 98, 6, 7, 5, 9)                         # L2 cache
    return light(ic)


def pm6100():
    """Power Macintosh 6100 (1994) logic board, top-down. Sources: Wikipedia
    (PowerPC 601 at 60-66 MHz, the AV card and DOS card both sit in the
    PDS); Apple specs (two 72-pin SIMM slots, 8 MB on the board, 256K L2
    on the /66); everymac (one 601 PDS, a NuBus slot by adapter; AAUI-15
    Ethernet); Performa 6100 service manual (rear panel: SCSI, Ethernet,
    HDI-45 video, sound, ADB, modem, printer). Landmarks: the 601 under its
    heatsink, the two SIMMs, the long PDS slot, the ROM, the rear port
    row. FLAG: board colour; positions."""
    ic = Icon()
    board(ic, 18, 26, 110, 102)
    for x, w in ((22, 18), (44, 12), (60, 14), (78, 8), (90, 8)):   # SCSI, AAUI, HDI-45, serial
        dshell(ic, x, 20, w)
    heatsink_fins(ic, 24, 34, 48, 56)                        # PowerPC 601
    bevel(ic, 56, 34, 106, 39, "panel", 2)                   # the PDS
    for x in range(57, 105, 2):
        ic.put(x, 36, "gold", 3)
    cast(ic, 56, 34, 106, 39, "mask70", 0)
    for i in range(2):                                       # two 72-pin SIMMs
        simm(ic, 56, 48 + i * 8, 106, 54 + i * 8, 10)
    chip(ic, 24, 66, 24, 7)                                  # ROM
    plcc(ic, 56, 70, 12)                                     # custom chips
    plcc(ic, 74, 70, 12)
    ram_bank(ic, 24, 84, 8, 8, 5, 10)                        # 8 MB on board
    return light(ic)


def b430fx():
    """An Intel 430FX "Triton" board (1995), top-down. Sources: dosdays (the
    first Intel chipset for EDO and pipeline burst cache, 128 MB, 64 MB
    cacheable); hwupgrade.it (one 208-pin QFP and two 100-pin QFPs);
    redhill.net.au (the brown COAST cache module slot); vogons/theretroweb
    (a 430FX Socket 7 board with four PCI and three ISA slots); DFI manual
    (four 72-pin SIMM sockets). Landmarks: the Socket 7 ZIF, four PCI and
    three ISA slots, the brown COAST slot with its module, four SIMMs, the
    three chipset QFPs. FLAG: board colour; typical layout."""
    ic = Icon()
    board(ic, 18, 22, 110, 106)
    for s in range(3):
        x = 22 + s * 7
        slot_v(ic, x, 26, x + 4, 72)
    for s in range(4):
        x = 44 + s * 7
        slot_v(ic, x, 26, x + 4, 58, "white")
    zif(ic, 82, 26, 20)                                      # Socket 7
    for i in range(4):
        simm(ic, 80, 52 + i * 6, 106, 57 + i * 6, 6)
    bevel(ic, 46, 66, 74, 70, "vlbrown", 2)                  # COAST slot, module in it
    bevel(ic, 47, 64, 73, 67, "mask70", 4)
    plcc(ic, 22, 82, 16)                                     # 208-pin QFP
    plcc(ic, 44, 84, 11)                                     # two 100-pin QFPs
    plcc(ic, 60, 84, 11)
    return light(ic)


def b440fx():
    """An Intel 440FX "Natoma" Pentium Pro board (1996), top-down. Sources:
    Wikipedia (82441FX and 82442FX, PIIX3; Socket 8); Microprocessor Report
    (the 82441FX PMC and 82442FX DBX, PCI and ISA slots); vogonswiki (Socket
    8 for the Pentium Pro; 440FX has no AGP or SDRAM); Pentium Pro
    (a large rectangular Socket 8). Landmarks: the big rectangular Socket 8
    with the two-cavity Pentium Pro, the PMC and two DBX chips, PIIX3,
    PCI and ISA slots, SIMMs. FLAG: board colour; typical layout."""
    ic = Icon()
    board(ic, 18, 22, 110, 106)
    for s in range(3):
        x = 22 + s * 7
        slot_v(ic, x, 26, x + 4, 72)
    for s in range(4):
        x = 44 + s * 7
        slot_v(ic, x, 26, x + 4, 58, "white")
    cast(ic, 76, 26, 106, 50, "mask70", 0, 3)                # Socket 8, white, rectangular
    bevel(ic, 76, 26, 106, 50, "white", 3)
    bevel(ic, 79, 29, 103, 47, "cer", 3)                     # the Pentium Pro package
    bevel(ic, 81, 31, 91, 45, "gold", 3)                     # CPU die cavity
    bevel(ic, 93, 31, 101, 45, "gold", 2)                    # L2 cache die cavity
    for i in range(4):
        simm(ic, 76, 56 + i * 6, 106, 61 + i * 6, 6)
    plcc(ic, 22, 82, 16)                                     # 82441FX PMC
    plcc(ic, 44, 84, 11)                                     # 82442FX DBX x2
    plcc(ic, 60, 84, 11)
    plcc(ic, 78, 84, 13)                                     # PIIX3
    return light(ic)


# ------------------------------------------- Part B mini-batch 2 (1997-1999)
def dimm_v(ic, x0, y0, y1, chips=True, m="panel"):
    """A 168-pin DIMM socket running front to back, seen from above: the
    black socket, the white latches at both ends, and the module's top edge
    with a row of chip tops."""
    cast(ic, x0, y0, x0 + 4, y1, "mask70", 0)
    bevel(ic, x0, y0, x0 + 4, y1, m, 2)
    bevel(ic, x0, y0 - 2, x0 + 4, y0 + 1, "white", 3)
    bevel(ic, x0, y1 - 1, x0 + 4, y1 + 2, "white", 3)
    for y in range(y0 + 2, y1 - 1):
        ic.put(x0 + 1, y, "mask70", 4)
        ic.put(x0 + 2, y, "mask70", 5)
        if chips and (y - y0) % 5 in (1, 2):
            ic.put(x0 + 2, y, "chipb", 4)


def rimm_v(ic, x0, y0, y1, spreader=True):
    """A RIMM socket with a Rambus module under its aluminium heat
    spreader, or (spreader False) a bare continuity CRIMM."""
    cast(ic, x0, y0, x0 + 5, y1, "mask70", 0)
    bevel(ic, x0, y0, x0 + 5, y1, "panel", 2)
    bevel(ic, x0, y0 - 2, x0 + 5, y0 + 1, "white", 3)
    bevel(ic, x0, y1 - 1, x0 + 5, y1 + 2, "white", 3)
    if spreader:
        bevel(ic, x0 + 1, y0 + 2, x0 + 4, y1 - 1, "alu", 4)
    else:
        for y in range(y0 + 2, y1 - 1):
            ic.put(x0 + 2, y, "mask70", 5)


def cpu_slot(ic, x0, y0, y1, m="panel", sink=True):
    """Slot 1 (or Slot A) with its processor cartridge standing in it, seen
    from above: the long connector, the black cartridge with its lit top
    edge, the finned heatsink on its back, and its long shadow."""
    for y in range(y0, y1):                                   # shadow, down-right
        for d in range(1, 7):
            if d < 4 or (x0 + d + y) % 2 == 0:
                ic.put(x0 + 12 + d if sink else x0 + 6 + d, y + 2, "mask70", 0)
    bevel(ic, x0 - 1, y0 - 2, x0 + 7, y1 + 2, "vlbrown", 1)  # the connector
    bevel(ic, x0, y0, x0 + 6, y1, m, 3)                      # the cartridge
    for y in range(y0 + 1, y1 - 1):
        ic.put(x0 + 1, y, m, 5)
    if sink:
        bevel(ic, x0 + 6, y0 + 2, x0 + 13, y1 - 2, "alu", 3)
        for y in range(y0 + 3, y1 - 3, 2):
            for x in range(x0 + 7, x0 + 12):
                ic.put(x, y, "alu", 1)


def ppga(ic, x0, y0, s):
    """A white Socket 370 with a PPGA Celeron in it: the green organic
    package and its square nickel heat slug."""
    zif(ic, x0, y0, s, chip_in=False)
    bevel(ic, x0 + 2, y0 + 2, x0 + s - 2, y0 + s - 2, "mask70", 4)
    q = s // 3
    bevel(ic, x0 + q, y0 + q, x0 + s - q, y0 + s - q, "alu", 4)


def nb_sink(ic, x0, y0, s):
    """A northbridge under its small finned heatsink."""
    cast(ic, x0, y0, x0 + s, y0 + s, "mask70", 0, 2)
    bevel(ic, x0, y0, x0 + s, y0 + s, "alu", 3)
    for x in range(x0 + 2, x0 + s - 1, 2):
        for y in range(y0 + 1, y0 + s - 1):
            ic.put(x, y, "alu", 1)


def ide(ic, x0, y0, y1, m="panel"):
    """A 40-pin IDE header running front to back: shroud and two pin rows."""
    bevel(ic, x0, y0, x0 + 5, y1, m, 2)
    for y in range(y0 + 1, y1 - 1, 2):
        ic.put(x0 + 2, y, "gold", 3)
        ic.put(x0 + 3, y, "gold", 2)


def atx_slots(ic, isa, pci, agp=True, amr=False, top=60, x=22, agp_m="vlbrown"):
    """The expansion slots of an ATX board along the left: black ISA, white
    PCI, then the brown AGP (set back from the others) and a short AMR."""
    for _ in range(isa):
        slot_v(ic, x, top, x + 4, 106)
        x += 7
    for _ in range(pci):
        slot_v(ic, x, top + 4, x + 4, 100, "white")
        x += 7
    if agp:
        slot_v(ic, x, top + 8, x + 4, 92, agp_m)
        x += 7
    if amr:
        slot_v(ic, x, 92, x + 4, 106, "vlbrown")
        x += 7
    return x


def b430tx():
    """An Intel 430TX board (1997), Baby AT, top-down. Sources: Intel
    AN430TX/CN430TX specs (82439TX MTXC and 82371AB PIIX4, two 168-pin DIMM
    sockets, pipeline-burst L2 soldered on); Tom's Hardware Socket 7 review
    (Asus TXP4: 4 PCI, 3 ISA, 4 SIMM, 2 DIMM, 512 KB cache); dosdays (Lucky
    Star 5I-TX2A: the same 4/3 mix, two SIMM and two DIMM). Landmarks: the
    Socket 7 ZIF, four white PCI and three black ISA slots, two black DIMM
    sockets beside four white SIMM sockets, the MTXC and PIIX4, the L2
    chips. No AGP: the 430TX has none. FLAG: board colour; typical layout."""
    ic = Icon()
    board(ic, 18, 22, 110, 106)
    for s in range(3):
        x = 22 + s * 7
        slot_v(ic, x, 26, x + 4, 72)
    for s in range(4):
        x = 43 + s * 7
        slot_v(ic, x, 26, x + 4, 58, "white")
    zif(ic, 82, 26, 20)                                      # Socket 7
    dimm_v(ic, 74, 54, 102)                                  # two DIMMs
    dimm_v(ic, 80, 54, 102)
    for i in range(4):                                       # four SIMMs
        simm(ic, 87, 54 + i * 6, 107, 59 + i * 6, 5)
    plcc(ic, 22, 80, 15)                                     # MTXC
    plcc(ic, 43, 84, 12)                                     # PIIX4
    chip(ic, 60, 86, 8, 5)                                   # L2 cache
    chip(ic, 60, 96, 8, 5)
    return light(ic)


def b440lx():
    """An Intel 440LX board (1997), ATX, top-down. Sources: Intel press
    release (the 82443LX PAC in a 492-ball BGA, the PIIX4); retronn.de
    (Intel AL440LX: Slot 1, three DIMMs, one AGP, four PCI, two ISA); Tom's
    Hardware 440LX review (the first AGP boards, 4 PCI and 3 ISA typical);
    AnandTech (Slot 1 in the power supply's airflow, DIMMs at the edge).
    Landmarks: the Pentium II cartridge standing in Slot 1 with its finned
    heatsink, the brown AGP slot, four PCI and two ISA slots, three DIMMs,
    the PAC. FLAG: board colour; slot orientation simplified."""
    ic = Icon()
    board(ic, 18, 20, 110, 108)
    x = atx_slots(ic, 2, 4)
    cpu_slot(ic, 64, 24, 66)                                 # Slot 1, Pentium II
    for i in range(3):                                       # three DIMMs
        dimm_v(ic, 90 + i * 6, 26, 72)
    plcc(ic, x + 1, 76, 14)                                  # 82443LX PAC
    plcc(ic, 92, 84, 11)                                     # PIIX4
    ide(ic, 22, 26, 52)
    ide(ic, 30, 26, 52)
    return light(ic)


def mvp3():
    """A VIA Apollo MVP3 Super Socket 7 board (1998), top-down. Sources:
    Tom's Hardware July 1998 (FIC VA-503+: AGP, 3 PCI, 3 ISA, 2 DIMM, 4
    SIMM, 1 MB L2; AOpen AX59Pro: 4 PCI, 2 ISA, 2 SIMM, 3 DIMM); AnandTech
    (Epox MVP3G-M: the VT82C598MVP north bridge by the socket, three DIMMs
    behind the I/O panel; FIC PA-2013: four L2 chips by the DIMMs); Tom's
    chipset guide (AGP v1.0, 66-100 MHz). Landmarks: the AGP slot on a
    Socket 7 board, the white ZIF with a K6-2, four PCI and two ISA slots,
    three DIMMs and two SIMMs, the 598 north bridge, four L2 chips.
    FLAG: board colour; typical layout."""
    ic = Icon()
    board(ic, 18, 22, 110, 106)
    for s in range(2):
        x = 22 + s * 7
        slot_v(ic, x, 26, x + 4, 72)
    for s in range(4):
        x = 36 + s * 7
        slot_v(ic, x, 30, x + 4, 64, "white")
    slot_v(ic, 64, 34, 68, 60, "vlbrown")                    # AGP
    zif(ic, 76, 26, 18)                                      # Super Socket 7, K6-2
    for i in range(3):
        dimm_v(ic, 80 + i * 6, 52, 102)
    for i in range(2):                                       # two SIMMs
        bevel(ic, 99 + i * 5, 52, 103 + i * 5, 100, "white", 2)
        for y in range(53, 99, 4):
            ic.put(101 + i * 5, y, "chipb", 3)
    plcc(ic, 24, 80, 15)                                     # VT82C598MVP
    for i in range(4):                                       # 1 MB L2
        chip(ic, 44 + i * 8, 84, 6, 5)
    plcc(ic, 46, 94, 10)                                     # VT82C586B
    return light(ic)


def b440bx():
    """An Intel 440BX board (1998), ATX, top-down. Sources: Microprocessor
    Report (440BX: 100 MHz bus, four DIMMs, five PCI slots, AGP 2x);
    AnandTech (Intel SE440BX: 4 PCI, 2 ISA, 1 AGP, three DIMMs; Abit BX6
    rev 2: four DIMMs); Wikipedia (82443BX north bridge and 82371EB PIIX4E).
    Landmarks: the Slot 1 cartridge with its heatsink, the AGP slot, five
    PCI and two ISA slots, four DIMMs, the 82443BX under its heatsink.
    FLAG: board colour; four DIMMs as on the BX6 rev 2."""
    ic = Icon()
    board(ic, 18, 20, 110, 108)
    x = atx_slots(ic, 2, 5)
    cpu_slot(ic, 64, 24, 64)                                 # Slot 1
    for i in range(4):                                       # four DIMMs
        dimm_v(ic, 86 + i * 6, 26, 72)
    nb_sink(ic, x + 1, 74, 13)                               # 82443BX
    plcc(ic, 94, 86, 11)                                     # PIIX4E
    ide(ic, 22, 28, 52)
    ide(ic, 30, 28, 52)
    return light(ic)


def imac_g3():
    """iMac G3 (1998) logic board, top-down. Sources: Apple specs (G3 at
    233 MHz, 512K backside L2, two SO-DIMM RAM slots); The Register (the
    ATI Rage IIc and SGRAM on the board, a SO-DIMM slot for more video
    RAM, the mezzanine slot); moca.ncl.ac.uk (the CPU sits on a daughter
    card with its own heatsink above the logic board); everymac (Rev A/B
    "Columbus" board). Landmarks: the CPU daughter card under its heatsink,
    the two RAM SO-DIMMs, the ATI chip and its SGRAM, the port row (USB,
    Ethernet, modem, audio), the IDE header. FLAG: board colour; positions."""
    ic = Icon()
    board(ic, 18, 26, 110, 104)
    for x, w in ((22, 8), (32, 8), (44, 10), (58, 8)):        # USB x2, Ethernet, modem
        dshell(ic, x, 20, w)
    for x in (72, 80, 88):                                   # audio jacks
        bevel(ic, x, 20, x + 6, 26, "chipb", 2)
        ic.put(x + 3, 23, "panel", 0)
    bevel(ic, 22, 34, 62, 72, "mask70", 3)                   # CPU daughter card
    cast(ic, 22, 34, 62, 72, "mask70", 0, 2)
    heatsink(ic, 28, 40, 56, 66, 3)                          # its heatsink
    for i in range(2):                                       # two SO-DIMMs
        bevel(ic, 70, 34 + i * 12, 106, 42 + i * 12, "panel", 2)
        bevel(ic, 72, 35 + i * 12, 104, 41 + i * 12, "mask70", 4)
        for x in range(74, 103, 6):
            bevel(ic, x, 36 + i * 12, x + 4, 40 + i * 12, "chipb", 3)
    plcc(ic, 70, 62, 12)                                     # ATI Rage
    chip(ic, 86, 62, 8, 5)                                   # SGRAM
    chip(ic, 86, 70, 8, 5)
    bevel(ic, 22, 80, 60, 85, "panel", 2)                    # IDE header
    for x in range(23, 59, 2):
        ic.put(x, 82, "gold", 3)
    plcc(ic, 70, 82, 11)                                     # I/O controller
    chip(ic, 86, 84, 16, 6)                                  # ROM
    return light(ic)


def be6():
    """The Bitty BE6 (1999), a 440BX board with a second IDE controller,
    top-down. Sources: AnandTech BE6 review (Slot 1, 440BX, three DIMMs,
    five PCI and two ISA slots, AGP, the HighPoint HPT366); PCStats (two
    ATA-66 headers on top of the two ATA-33, four IDE headers in all);
    Abit BE6 manual (HPT366 built in). Landmarks: the four IDE headers in a
    row, the HPT366, the Slot 1 cartridge, three DIMMs, the BX under its
    heatsink, five PCI and two ISA slots. FLAG: board colour; IDE header
    colours."""
    ic = Icon()
    board(ic, 18, 20, 110, 108)
    x = atx_slots(ic, 2, 5)
    cpu_slot(ic, 64, 24, 64)                                 # Slot 1
    for i in range(3):
        dimm_v(ic, 90 + i * 6, 26, 66)
    for i in range(4):                                       # four IDE headers
        ide(ic, 22 + i * 9, 24, 52, "panel" if i < 2 else "imsai_blue")
    nb_sink(ic, x + 1, 74, 13)                               # 82443BX
    plcc(ic, 92, 74, 10)                                     # HPT366
    plcc(ic, 92, 90, 10)                                     # PIIX4E
    return light(ic)


def amd750():
    """An AMD-750 "Irongate" Slot A board (1999), top-down. Sources:
    Microprocessor Report (the 751 system controller and 756 bus controller;
    PC100 SDRAM, AGP 2x; Slot A); Gigabyte GA-7IX/7IXE (three DIMMs, AGP,
    five PCI, two ISA); HotHardware (the Irongate under its heatsink on the
    MSI MS-6167); Wikipedia Slot 1 (Slot A is the same connector, turned
    round). Landmarks: the Athlon cartridge in Slot A with its heatsink, the
    751 under a heatsink, the AGP slot, five PCI and two ISA slots, three
    DIMMs, the 756. FLAG: board colour; the cartridge is drawn black."""
    ic = Icon()
    board(ic, 18, 20, 110, 108)
    x = atx_slots(ic, 2, 5)
    cpu_slot(ic, 72, 24, 68, "chipb")                        # Slot A, Athlon
    for i in range(3):
        dimm_v(ic, 22 + i * 8, 26, 54)
    nb_sink(ic, 46, 30, 14)                                  # AMD-751
    plcc(ic, x + 1, 76, 12)                                  # AMD-756
    ide(ic, 92, 76, 104)
    ide(ic, 100, 76, 104)
    return light(ic)


def i820():
    """An Intel 820 "Camino" board (1999), top-down. Sources: AnandTech
    (Intel VC820: Slot 1, RIMM slots, the AMR slot; every empty RIMM slot
    holds a continuity CRIMM; heat spreaders on the RIMMs); The Register
    (five PCI slots and no ISA at all); Gigabyte GA-6CX (two RIMM sockets,
    AGP 4x, one AMR, five PCI). Landmarks: two RIMM slots, one with a
    heat-spread Rambus module and one with a bare CRIMM, the Slot 1
    cartridge, the AGP and short AMR slots, five PCI and no ISA, the MCH
    under its heatsink. FLAG: board colour; layout."""
    ic = Icon()
    board(ic, 18, 20, 110, 108)
    x = atx_slots(ic, 0, 5, amr=True)
    cpu_slot(ic, 64, 24, 64)                                 # Slot 1
    rimm_v(ic, 90, 26, 72)                                   # RIMM, heat spreader
    rimm_v(ic, 98, 26, 72, spreader=False)                   # CRIMM
    nb_sink(ic, x + 2, 74, 13)                               # 82820 MCH
    plcc(ic, 92, 84, 11)                                     # ICH
    ide(ic, 22, 28, 52)
    ide(ic, 30, 28, 52)
    return light(ic)


def bp6():
    """The Bitty BP6 (1999), the first dual Socket 370 board, top-down.
    Sources: Wikipedia (two Socket 370, 440BX: 82443BX and 82371AB; one AGP,
    five PCI, two ISA); AnandTech (three DIMMs, the HPT366 with two more
    IDE channels, a thermistor in each socket); hwupgrade.it (a slightly
    wider ATX board). Landmarks: the two white sockets side by side, each
    with a PPGA Celeron, three DIMMs, four IDE headers, the HPT366, the BX
    under its heatsink, the slots. FLAG: board colour; IDE header colours."""
    ic = Icon()
    board(ic, 18, 20, 110, 108)
    x = atx_slots(ic, 2, 5)
    ppga(ic, 64, 26, 17)                                     # CPU 1
    ppga(ic, 64, 46, 17)                                     # CPU 2
    for i in range(3):
        dimm_v(ic, 90 + i * 6, 26, 66)
    for i in range(4):                                       # four IDE headers
        ide(ic, 22 + i * 9, 24, 52, "panel" if i < 2 else "imsai_blue")
    nb_sink(ic, x + 1, 74, 13)                               # 82443BX
    plcc(ic, 92, 74, 10)                                     # HPT366
    plcc(ic, 92, 90, 10)                                     # PIIX4
    return light(ic)


# ------------------------------------------- Part B mini-batch 3 (2000-2003)
def cpu_pkg(ic, x0, y0, s, kind):
    """A processor seen from above, sitting in its socket: the package and
    what shows on top of it. thunderbird: ceramic with the bare die and its
    four foam pads; xp: brown organic with the bare die; fcpga: the green
    Pentium III package with its bare die; ihs: the Pentium 4's nickel
    heat spreader."""
    if kind == "thunderbird":
        bevel(ic, x0, y0, x0 + s, y0 + s, "cer", 3)
        for px, py in ((2, 2), (s - 4, 2), (2, s - 4), (s - 4, s - 4)):
            fill(ic, x0 + px, y0 + py, x0 + px + 2, y0 + py + 2, "foam", 2)
    elif kind == "xp":
        bevel(ic, x0, y0, x0 + s, y0 + s, "vlbrown", 3)
    elif kind == "fcpga":
        bevel(ic, x0, y0, x0 + s, y0 + s, "mask70", 4)
    if kind == "ihs":
        bevel(ic, x0, y0, x0 + s, y0 + s, "mask70", 4)
        bevel(ic, x0 + 2, y0 + 2, x0 + s - 2, y0 + s - 2, "alu", 4)
    else:
        c = s // 2
        bevel(ic, x0 + c - 3, y0 + c - 2, x0 + c + 3, y0 + c + 3, "pblue", 2)


def sock(ic, x0, y0, s, kind):
    """A white ZIF socket (Socket A, Socket 370) with its processor."""
    zif(ic, x0, y0, s, chip_in=False)
    cpu_pkg(ic, x0 + 2, y0 + 2, s - 4, kind)


def s478(ic, x0, y0):
    """Socket 478 inside the black heatsink retention frame, with a
    Pentium 4 under its heat spreader."""
    cast(ic, x0, y0, x0 + 30, y0 + 30, "mask70", 0, 2)
    bevel(ic, x0, y0, x0 + 30, y0 + 30, "panel", 3)          # the retention frame
    fill(ic, x0 + 3, y0 + 3, x0 + 27, y0 + 27, "mask70", 1)
    for cx, cy in ((0, 0), (26, 0), (0, 26), (26, 26)):      # its corner posts
        bevel(ic, x0 + cx, y0 + cy, x0 + cx + 4, y0 + cy + 4, "panel", 5)
    zif(ic, x0 + 5, y0 + 5, 19, chip_in=False)
    cpu_pkg(ic, x0 + 7, y0 + 7, 15, "ihs")


def fan_round(ic, cx, cy, r, m="black"):
    """A small round fan from above: frame, five blades, the hub."""
    for y in range(cy - r - 1, cy + r + 2):
        for x in range(cx - r - 1, cx + r + 2):
            d = ((x - cx) ** 2 + (y - cy) ** 2) ** 0.5
            if d <= r + 1.2:
                ic.put(x + 2, y + 2, "mask70", 0)
    for y in range(cy - r - 1, cy + r + 2):
        for x in range(cx - r - 1, cx + r + 2):
            d = ((x - cx) ** 2 + (y - cy) ** 2) ** 0.5
            if d > r + 1.2:
                continue
            if d > r - 0.3:
                ic.put(x, y, m, 3 if x + y < cx + cy else 1)
            elif d < 2.2:
                ic.put(x, y, m, 4)
            else:
                a = (math.atan2(y - cy, x - cx) + d * 0.18) % (2 * math.pi / 5)
                ic.put(x, y, m, 3 if a < 0.55 else 0)


def sata(ic, x0, y0, m="red"):
    """A SATA port seen from above: the small L-shaped plastic key."""
    bevel(ic, x0, y0, x0 + 4, y0 + 7, m, 2)
    for y in range(y0 + 1, y0 + 6):
        ic.put(x0 + 2, y, m, 0)
    ic.put(x0 + 1, y0 + 5, m, 0)


def kt7():
    """The Bitty KT7 (2000), a VIA KT133 Socket A board, top-down. Sources:
    AnandTech KT7-RAID review (Socket A, KT133, three DIMMs, one AGP, six
    PCI, one shared ISA); Hexus (the HPT370's extra IDE headers are aqua
    green); AnandTech KT7A (the north bridge under Abit's own fan, right by
    the socket). Landmarks: the white Socket A with a Thunderbird (bare die,
    four foam pads), the north bridge fan, three DIMMs, the AGP, six PCI and
    one ISA slot, four IDE headers, two of them aqua. FLAG: board colour."""
    ic = Icon()
    board(ic, 18, 20, 110, 108)
    atx_slots(ic, 1, 6)
    sock(ic, 60, 24, 22, "thunderbird")                      # Socket A
    fan_round(ic, 70, 56, 6)                                 # KT133 north bridge fan
    for i in range(3):
        dimm_v(ic, 90 + i * 6, 26, 66)
    for i in range(4):                                       # IDE, two aqua (HPT370)
        ide(ic, 22 + i * 9, 24, 52, "panel" if i < 2 else "teal")
    plcc(ic, 88, 78, 11)                                     # 686A south bridge
    plcc(ic, 88, 92, 9)                                      # HPT370
    return light(ic)


def i815e():
    """A Chipwright 815E board (2000), Socket 370, top-down. Sources:
    AnandTech i815 roundup (every 815 board is Socket 370; the GMCH and the
    ICH2, which brought the CNR slot; three DIMMs, two qualified at PC133);
    AnandTech (Chaintech CT-6OJV2: three DIMMs, six PCI, CNR, AGP, no ISA).
    Landmarks: the white Socket 370 with a green FC-PGA Pentium III, the
    graphics-carrying GMCH under its heatsink, the blue VGA port of its
    built-in graphics on the port row, three DIMMs, AGP, six PCI and a short
    brown CNR, the ICH2. FLAG: board colour; layout."""
    ic = Icon()
    board(ic, 18, 24, 110, 108)
    dshell(ic, 22, 18, 12)                                   # serial
    bevel(ic, 38, 18, 50, 24, "pblue", 3)                    # VGA, from the GMCH
    for x in range(40, 49, 2):
        ic.put(x, 21, "pblue", 0)
    atx_slots(ic, 0, 6, amr=True)
    sock(ic, 60, 28, 21, "fcpga")                            # Socket 370
    nb_sink(ic, 62, 54, 13)                                  # 82815E GMCH
    for i in range(3):
        dimm_v(ic, 90 + i * 6, 30, 70)
    ide(ic, 22, 30, 54)
    ide(ic, 30, 30, 54)
    plcc(ic, 90, 82, 12)                                     # ICH2
    return light(ic)


def pro133a():
    """A VIA Apollo Pro133A board (2000), Socket 370, top-down. Sources:
    AnandTech (the VT82C694X north bridge for AGP 4x, a 596B or 686A south
    bridge); Tom's Hardware 694X roundup (three DIMMs, 4 PCI and 1 ISA, AGP
    and AMR typical); PC World (Abit SE6: three DIMMs, four PCI). Landmarks:
    the white Socket 370 with an FC-PGA Pentium III, the 694X with its
    heatsink, three DIMMs, AGP, four PCI, the ISA slot an 815 board no longer
    has, the short AMR, the 686A. FLAG: board colour; layout."""
    ic = Icon()
    board(ic, 18, 20, 110, 108)
    atx_slots(ic, 1, 4, amr=True)
    sock(ic, 64, 26, 21, "fcpga")                            # Socket 370
    nb_sink(ic, 66, 54, 12)                                  # VT82C694X
    for i in range(3):
        dimm_v(ic, 92 + i * 6, 28, 70)
    ide(ic, 22, 26, 52)
    ide(ic, 30, 26, 52)
    plcc(ic, 42, 30, 12)                                     # 686A
    plcc(ic, 88, 82, 10)                                     # I/O chip
    return light(ic)


def i845():
    """A Chipwright 845 board (2001), Socket 478, top-down. Sources: Tom's
    Hardware (the 845 arrived in July 2001 for Socket 423/478 Pentium 4s,
    after the Rambus 850); Wikipedia Intel 850 (Socket 478, 400 MHz bus);
    Intel D845 boards (PC133 SDRAM in three DIMMs, the ICH2, a CNR).
    Landmarks: the black heatsink retention frame round Socket 478 and the
    Pentium 4 heat spreader, the MCH under its heatsink, three SDRAM DIMMs,
    AGP, six PCI, a CNR, the ICH2. FLAG: board colour; layout."""
    ic = Icon()
    board(ic, 18, 20, 110, 108)
    atx_slots(ic, 0, 6, amr=True)
    s478(ic, 54, 22)                                         # Socket 478 in its frame
    nb_sink(ic, 60, 58, 12)                                  # 82845 MCH
    for i in range(3):
        dimm_v(ic, 92 + i * 6, 26, 70)
    ide(ic, 22, 26, 52)
    ide(ic, 30, 26, 52)
    plcc(ic, 90, 82, 12)                                     # ICH2
    return light(ic)


def kt266a():
    """A VIA KT266A board (2001), Socket A with DDR, top-down. Sources:
    AnandTech (the VT8366A north bridge and VT8233 south bridge on V-Link;
    Abit KR7A: four DDR DIMMs and six PCI; most KT266A boards have three);
    Tom's Hardware (KR7A: six PCI, AGP 4x, a RAID controller, four DIMMs for
    PC2100). Landmarks: the Socket A with a brown Athlon XP, the 8366A
    under its heatsink, four DDR DIMMs, AGP, six PCI and no ISA, the
    VT8233. FLAG: board colour; four DIMMs as on the KR7A."""
    ic = Icon()
    board(ic, 18, 20, 110, 108)
    atx_slots(ic, 0, 6)
    sock(ic, 58, 24, 22, "xp")                               # Socket A, Athlon XP
    nb_sink(ic, 62, 54, 13)                                  # VT8366A
    for i in range(4):                                       # four DDR DIMMs
        dimm_v(ic, 86 + i * 6, 26, 70)
    ide(ic, 22, 26, 52)
    ide(ic, 30, 26, 52)
    plcc(ic, 88, 84, 11)                                     # VT8233
    return light(ic)


def i850():
    """A Chipwright 850 board (2001), Rambus for the Pentium 4, top-down.
    Sources: Wikipedia Intel 850 (82850 MCH, dual-channel RDRAM, four PC800
    RIMM slots, AGP 4x; Socket 423 or 478); AnandTech 850 roundup (two RIMMs
    per channel, so modules go in matched pairs and empty slots take
    CRIMMs); Intel D850MD/MV guide (the ICH2). Landmarks: four RIMM slots
    with a heat-spread pair and a CRIMM pair, Socket 478 in its frame, the
    big MCH heatsink, AGP, five PCI and a CNR. FLAG: board colour; layout."""
    ic = Icon()
    board(ic, 18, 20, 110, 108)
    atx_slots(ic, 0, 5, amr=True)
    s478(ic, 50, 22)                                         # Socket 478
    nb_sink(ic, 56, 58, 15)                                  # 82850 MCH
    rimm_v(ic, 84, 26, 72)                                   # channel A, B: a pair
    rimm_v(ic, 90, 26, 72)
    rimm_v(ic, 98, 26, 72, spreader=False)                   # CRIMMs
    rimm_v(ic, 104, 26, 72, spreader=False)
    plcc(ic, 90, 84, 12)                                     # ICH2
    return light(ic)


def rda8():
    """The Epoxy 8RDA+ (2002), an nForce2 Socket A board, top-down. Sources:
    Hexus (Epox's dark green board; a passive north bridge heatsink; three
    DDR DIMMs; the purple AGP slot carried over from its VIA boards; six
    PCI); AnandTech (nForce2 SPP and MCP-T; AGP 8x, six PCI; the IDE ports
    pushed low). Landmarks: the purple AGP slot, the Socket A with an
    Athlon XP, the big passive SPP heatsink, three DIMMs, six PCI, the
    MCP-T, the debug LED. FLAG: chip positions."""
    ic = Icon()
    board(ic, 18, 20, 110, 108)
    atx_slots(ic, 0, 6, agp_m="magenta")
    sock(ic, 58, 24, 22, "xp")                               # Socket A
    heatsink(ic, 60, 52, 80, 70, 2)                          # passive SPP cooler
    for i in range(3):
        dimm_v(ic, 90 + i * 6, 26, 70)
    ide(ic, 90, 78, 104)                                     # IDE, set low
    ide(ic, 98, 78, 104)
    plcc(ic, 26, 30, 12)                                     # MCP-T
    bevel(ic, 42, 30, 50, 36, "chipb", 2)                    # debug LED display
    fill(ic, 43, 31, 49, 35, "ledred", 2)
    return light(ic)


def i875p():
    """A Chipwright 875P "Canterwood" board (2003), top-down. Sources:
    HotHardware IC7-MAX3 specs (875P with the ICH5, CSA gigabit, dual-channel
    DDR400); 3DNews (Socket 478 Pentium 4 at 400-800 MHz bus); Tom's
    Hardware 865/875 roundup. Landmarks: Socket 478 in its frame, four DDR
    DIMMs colour-coded in two channel pairs, the 875P MCH heatsink, AGP 8x,
    five PCI, the ICH5 with its two red SATA ports. FLAG: board colour;
    DIMM colours."""
    ic = Icon()
    board(ic, 18, 20, 110, 108)
    atx_slots(ic, 0, 5)
    s478(ic, 50, 22)                                         # Socket 478
    nb_sink(ic, 56, 58, 14)                                  # 82875P MCH
    for i in range(4):                                       # two channel pairs
        dimm_v(ic, 84 + i * 6, 26, 70, m="blue" if i % 2 == 0 else "panel")
    plcc(ic, 88, 80, 12)                                     # ICH5
    sata(ic, 88, 96)
    sata(ic, 95, 96)
    ide(ic, 102, 78, 104)
    return light(ic)


def ic7():
    """The Bitty IC7-MAX3 (2003), an 875P board with OTES cooling, top-down.
    Sources: HotHardware (875P and ICH5R, CSA gigabit; OTES draws the hot air
    off the CPU power MOSFETs; the north bridge under an orb-like fan;
    rounded board corners); 3DNews (four-channel Serial ATA RAID on top of
    the ICH5's two; four DDR DIMMs); Hexus (OTES on the left of the board).
    Landmarks: the OTES heatpipe and its black blower over the power stage,
    the orb fan on the north bridge, Socket 478 in its frame, four DIMMs,
    six SATA ports, AGP and five PCI. FLAG: board colour; OTES drawn from
    descriptions."""
    ic = Icon()
    board(ic, 18, 20, 110, 108)
    for cx, cy in ((18, 20), (109, 20), (18, 107), (109, 107)):   # rounded corners
        ic.put(cx, cy, "mask70", 0)
    atx_slots(ic, 0, 5)
    s478(ic, 54, 24)                                         # Socket 478
    bevel(ic, 22, 24, 50, 34, "black", 3)                    # OTES blower housing
    for x in range(24, 48, 2):
        ic.put(x, 29, "black", 0)
    for x in range(30, 56):                                  # the copper heatpipe
        ic.put(x, 37, "cu", 4)
        ic.put(x, 38, "cu", 2)
    for y in range(37, 54):
        ic.put(52, y, "cu", 4)
        ic.put(53, y, "cu", 2)
    fan_round(ic, 66, 66, 6, "silver")                       # orb north bridge fan
    for i in range(4):
        dimm_v(ic, 86 + i * 6, 26, 70, m="blue" if i % 2 == 0 else "panel")
    for i in range(3):                                       # six SATA ports
        sata(ic, 86 + i * 7, 80)
        sata(ic, 86 + i * 7, 90, "red" if i == 0 else "black")
    plcc(ic, 92, 98, 8)                                      # ICH5R
    return light(ic)


# ------------------------------------------- Part B mini-batch 4 (2003-2007)
R.update({
    # DFI LANParty black board (AnandTech, Legit Reviews: a black PCB with
    # UV-reactive yellow and orange plastics)
    "pcbblk": [(4, 4, 8), (10, 10, 16), (18, 18, 26), (28, 28, 38), (42, 42, 54), (62, 62, 76), (92, 92, 108)],
    "uvy": [(70, 54, 6), (140, 112, 14), (206, 176, 30), (240, 216, 70), (252, 240, 150), (255, 252, 210)],
    # Gigabyte's sea-blue board of the P35 years (bit-tech, Legit Reviews)
    "seablue": [(4, 16, 30), (8, 30, 54), (14, 48, 82), (24, 70, 112), (40, 98, 144), (70, 134, 176), (120, 176, 206)],
})


def pcie_v(ic, x0, y0, y1, m="panel", latch=True):
    """A PCI Express slot running front to back: the slot, its contact slit,
    and (x16) the retention latch at the back end."""
    slot_v(ic, x0, y0, x0 + 4, y1, m)
    if latch:
        bevel(ic, x0 - 1, y1 - 1, x0 + 5, y1 + 3, m, 4)


def k8sock(ic, x0, y0):
    """An Athlon 64 socket (754 or 939): the black heatsink retention frame
    with its two clip tabs, the white socket and the Athlon 64 under its
    rounded heat spreader."""
    cast(ic, x0, y0 - 3, x0 + 28, y0 + 27, "mask70", 0, 2)
    bevel(ic, x0, y0 - 3, x0 + 28, y0 + 27, "panel", 3)
    fill(ic, x0 + 2, y0 - 1, x0 + 26, y0 + 25, "mask70", 1)
    bevel(ic, x0 + 9, y0 - 5, x0 + 19, y0 - 2, "panel", 5)       # clip tabs
    bevel(ic, x0 + 9, y0 + 26, x0 + 19, y0 + 29, "panel", 5)
    zif(ic, x0 + 3, y0 + 1, 21, chip_in=False)
    bevel(ic, x0 + 5, y0 + 3, x0 + 22, y0 + 20, "mask70", 4)
    bevel(ic, x0 + 7, y0 + 5, x0 + 20, y0 + 18, "alu", 4)
    for cx, cy in ((7, 5), (19, 5), (7, 17), (19, 17)):          # rounded corners
        ic.put(x0 + cx, y0 + cy, "mask70", 4)


def lga775(ic, x0, y0):
    """LGA775 with its steel load plate closed over the processor: the
    plate's frame, the heat spreader showing through, the lever down the
    right side."""
    cast(ic, x0, y0, x0 + 26, y0 + 26, "mask70", 0, 2)
    bevel(ic, x0, y0, x0 + 24, y0 + 26, "panel", 2)              # socket body
    bevel(ic, x0 + 1, y0 + 1, x0 + 23, y0 + 25, "steel", 4)      # load plate
    bevel(ic, x0 + 5, y0 + 5, x0 + 19, y0 + 21, "alu", 4)        # heat spreader
    for y in range(y0 + 1, y0 + 25):                             # the lever
        ic.put(x0 + 25, y, "steel", 5)
        ic.put(x0 + 26, y, "steel", 2)
    ic.put(x0 + 12, y0 + 2, "steel", 1)                          # plate's tongue


def heatpipe(ic, pts, m="cu"):
    """A heat pipe along a path of points."""
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        for t in range(max(abs(bx - ax), abs(by - ay)) + 1):
            x = ax + (bx - ax) * t // max(1, abs(bx - ax), abs(by - ay))
            y = ay + (by - ay) * t // max(1, abs(bx - ax), abs(by - ay))
            ic.put(x, y, m, 4)
            ic.put(x + (1 if ay == by else 0), y + (1 if ax == bx else 0), m, 2)


def k8t800():
    """A VIA K8T800 board (2003), Socket 754, top-down. Sources: Hexus (VIA
    keeps a north and south bridge pair for Athlon 64 where NVIDIA went to
    one chip; Epox 8HDA3+); Ace's Hardware (Socket 754, single-channel
    memory on the CPU); AnandTech (Abit KV8 PRO: Socket 754, a little
    smaller than ATX). Landmarks: the Athlon 64 in its black K8 retention
    frame, the north bridge heatsink and separate south bridge, three
    DIMMs, AGP, five PCI. FLAG: board colour; layout."""
    ic = Icon()
    board(ic, 18, 20, 110, 108)
    atx_slots(ic, 0, 5)
    k8sock(ic, 56, 28)                                       # Socket 754
    nb_sink(ic, 60, 62, 12)                                  # K8T800
    for i in range(3):
        dimm_v(ic, 92 + i * 6, 26, 70)
    plcc(ic, 90, 82, 11)                                     # VT8237
    ide(ic, 22, 26, 52)
    ide(ic, 30, 26, 52)
    return light(ic)


def nf3():
    """A Raster nFuse3 Ultra board (2004), Socket 939, top-down. Sources:
    Hexus (nForce3 250: one chip; the 250Gb/Ultra brings Socket 939);
    AnandTech (an nForce3-250 on Socket 939 is the Ultra; dual-channel
    memory comes from the 939 processor). Landmarks: the Athlon 64 in its
    K8 frame, the single chipset under a small fan beside the AGP slot,
    four DIMMs in two coloured channel pairs, five PCI. FLAG: board colour;
    DIMM colours."""
    ic = Icon()
    board(ic, 18, 20, 110, 108)
    atx_slots(ic, 0, 5)
    k8sock(ic, 56, 28)                                       # Socket 939
    fan_round(ic, 68, 70, 6)                                 # nForce3 Ultra, one chip
    for i in range(4):
        dimm_v(ic, 86 + i * 6, 26, 70, m="pred" if i % 2 == 0 else "panel")
    ide(ic, 22, 26, 52)
    ide(ic, 30, 26, 52)
    sata(ic, 90, 84)
    sata(ic, 97, 84)
    return light(ic)


def nf4():
    """A Raster nFuse4 board (2004), Socket 939 with PCI Express, top-down.
    Sources: AnandTech (nForce4 is a single chip; Socket 939 Athlon 64,
    four DDR DIMMs in dual channel); HotHardware nForce4 roundup (x16 and
    x1 PCI Express slots beside plain PCI). Landmarks: the K8 frame round
    the Athlon 64, the long PCI Express x16 slot with its latch, two x1
    slots, three PCI, the chipset fan, four DIMMs, four SATA ports.
    FLAG: board colour (drawn green to stand apart from the black DFI
    LanFiesta); layout."""
    ic = Icon()
    board(ic, 18, 20, 110, 108)
    x = 22
    for _ in range(3):                                       # PCI
        slot_v(ic, x, 66, x + 4, 100, "white")
        x += 7
    pcie_v(ic, x, 88, 104)                                   # x1
    x += 7
    pcie_v(ic, x, 60, 100, "pblue")                          # x16
    x += 7
    pcie_v(ic, x, 88, 104, latch=False)                      # x1
    k8sock(ic, 58, 28)                                       # Socket 939
    fan_round(ic, 72, 72, 6)                                 # nForce4
    for i in range(4):
        dimm_v(ic, 90 + i * 5, 26, 70, m="uvy" if i % 2 == 0 else "panel")
    for i in range(2):
        sata(ic, 88 + i * 7, 82)
        sata(ic, 88 + i * 7, 92)
    ide(ic, 22, 26, 52)
    return light(ic)


def btx915():
    """A Chipwright D915GUX board (2004), on the game's BTX form, top-down.
    Sources: AnandTech BTX preview (BTX moves the graphics slot toward the
    middle, in line with the CPU and chipset, cooled by one thermal module);
    Hexus (three strips across a BTX board: the slots, the core logic and
    processor in the thermal module's airflow, the memory); HotHardware
    (915G and LGA775 debut). Landmarks: the LGA775 load plate, the big
    thermal module retention plate round it, the PCI Express x16 slot,
    the 915G graphics chipset and its blue VGA port, four DIMMs, SATA.
    FLAG: Intel's own D915GUX was ATX; drawn as BTX to match the game."""
    ic = Icon()
    board(ic, 18, 20, 110, 108)
    for x in range(84, 106, 7):                              # slots on the right
        slot_v(ic, x, 24, x + 4, 60, "white")
    pcie_v(ic, 77, 24, 62, "panel")                          # x16 in line with the CPU
    bevel(ic, 22, 18, 34, 24, "pblue", 3)                    # VGA
    bevel(ic, 30, 26, 70, 60, "panel", 2)                    # thermal module plate
    fill(ic, 32, 28, 68, 58, "mask70", 2)
    lga775(ic, 38, 30)
    nb_sink(ic, 46, 66, 12)                                  # 915G GMCH
    plcc(ic, 64, 68, 10)                                     # ICH6
    sata(ic, 64, 82)
    sata(ic, 71, 82)
    for i in range(4):                                       # memory at the far edge
        bevel(ic, 22, 90 + i * 4, 104, 93 + i * 4, "panel", 2)
        for x in range(24, 102, 6):
            ic.put(x, 91 + i * 4, "chipb", 4)
    return light(ic)


def nf3gb():
    """The Raster nFuse3 250Gb board (2004), Socket 754, top-down. Sources:
    AnandTech (the Gb versions carry gigabit LAN and a firewall on the chip;
    one chip in all); Hexus (plain 250 is Socket 754 only, AGP); Ace's
    Hardware (MSI K8N Neo: gigabit on chip, eight USB). Landmarks: the
    Athlon 64 in its K8 frame, the single chipset under its heatsink with
    no south bridge, the gigabit PHY chip and RJ45 jack on the port row,
    three DIMMs, AGP, five PCI. FLAG: board colour; layout."""
    ic = Icon()
    board(ic, 18, 24, 110, 108)
    bevel(ic, 22, 18, 32, 26, "shield", 4)                   # RJ45 jack
    fill(ic, 25, 20, 29, 24, "panel", 1)
    bevel(ic, 36, 18, 44, 24, "panel", 3)                    # USB pair
    atx_slots(ic, 0, 5)
    k8sock(ic, 56, 32)                                       # Socket 754
    heatsink(ic, 60, 66, 76, 80, 2)                          # nForce3 250Gb, one chip
    plcc(ic, 24, 32, 9)                                      # gigabit PHY
    for i in range(3):
        dimm_v(ic, 92 + i * 6, 30, 72)
    ide(ic, 38, 30, 54)
    sata(ic, 90, 84)
    sata(ic, 97, 84)
    return light(ic)


def lanparty():
    """The DFY LanFiesta nF4 (2005), top-down. Sources: AnandTech (a black
    board with UV-reactive yellow slots and IDE and floppy connectors,
    yellow and orange DIMM slots; the CPU top centre and the DIMMs at the
    top; two x16, one x4, one x1 and two PCI slots; IDE on the right);
    Legit Reviews (the memory slots turned to lie across the top); Newegg
    data sheet (a chipset heatsink with a fan; the socket between the
    slots and the DIMMs). Landmarks: the black board, four yellow and
    orange DIMMs across the top, the CPU in its frame below them, two
    yellow x16 slots, the chipset fan, the yellow IDE headers on the right.
    FLAG: chipset and SATA positions."""
    ic = Icon()
    board(ic, 18, 20, 110, 108, m="pcbblk")
    for i in range(4):                                       # DIMMs across the top
        y = 24 + i * 5
        m = "uvy" if i % 2 == 0 else "amber"
        cast(ic, 40, y, 104, y + 4, "mask70", 0)
        bevel(ic, 40, y, 104, y + 4, m, 2)
        bevel(ic, 38, y, 41, y + 4, "white", 3)
        bevel(ic, 103, y, 106, y + 4, "white", 3)
        for x in range(42, 102):
            ic.put(x, y + 2, "mask70", 5 if (x - 42) % 6 > 1 else 3)
    k8sock(ic, 50, 50)                                       # Socket 939, top centre
    x = 22
    for kind in ("pci", "x16", "x1", "x16", "pci"):          # yellow slots
        if kind == "pci":
            slot_v(ic, x, 70, x + 4, 104, "uvy")
        elif kind == "x16":
            pcie_v(ic, x, 62, 100, "uvy")
        else:
            pcie_v(ic, x, 90, 104, "uvy", latch=False)
        x += 7
    fan_round(ic, 66, 92, 6, "uvy")                          # chipset fan
    ide(ic, 96, 56, 82, "uvy")                               # IDE on the right
    ide(ic, 103, 56, 82, "uvy")
    for i in range(2):
        sata(ic, 84 + i * 7, 92, "amber")
    return light(ic)


def i945p():
    """A Chipwright 945P board (2005), LGA775 with DDR2, top-down. Sources:
    PCStats chipset table (the 955X/945 generation: LGA775, dual-channel
    DDR2, one PCI Express x16); Intel ICH7 (SATA plus one IDE channel).
    Landmarks: the LGA775 load plate and lever, four DDR2 DIMMs in channel
    colours, the x16 slot, two x1 and three PCI, the MCH heatsink, the ICH7
    with four SATA ports and an IDE header. FLAG: board colour; layout."""
    ic = Icon()
    board(ic, 18, 20, 110, 108)
    x = 22
    for kind in ("pci", "pci", "pci", "x1", "x16", "x1"):
        if kind == "pci":
            slot_v(ic, x, 66, x + 4, 100, "white")
        elif kind == "x16":
            pcie_v(ic, x, 60, 100)
        else:
            pcie_v(ic, x, 88, 104, latch=False)
        x += 7
    lga775(ic, 58, 26)
    nb_sink(ic, 62, 60, 12)                                  # 945P MCH
    for i in range(4):
        dimm_v(ic, 88 + i * 5, 26, 70, m="pblue" if i % 2 == 0 else "panel")
    for i in range(2):
        sata(ic, 86 + i * 7, 82, "red")
        sata(ic, 86 + i * 7, 92, "red")
    ide(ic, 102, 78, 104)
    ide(ic, 22, 26, 52)
    return light(ic)


def p965():
    """A Chipwright P965 board (2006), top-down. Sources: PCStats (Intel
    dropped IDE from the ICH8, so boards add a separate IDE chip); The
    Register (a P965-class board with no IDE at all); AnandTech (four DDR2
    DIMMs, one x16, three x1 and three PCI; four yellow ICH8 SATA ports,
    two lavender JMicron ports beside the IDE header). Landmarks: the
    LGA775, the heatpipe joining the north and south bridge coolers, four
    DDR2 DIMMs, the slots, yellow SATA, the add-on IDE chip with its own
    header. FLAG: board colour; heatpipe drawn as on high-end P965 boards."""
    ic = Icon()
    board(ic, 18, 20, 110, 108)
    x = 22
    for kind in ("pci", "pci", "pci", "x1", "x16", "x1", "x1"):
        if kind == "pci":
            slot_v(ic, x, 68, x + 4, 102, "white")
        elif kind == "x16":
            pcie_v(ic, x, 60, 100, "pblue")
        else:
            pcie_v(ic, x, 90, 104, latch=False)
        x += 7
    lga775(ic, 58, 24)
    heatpipe(ic, [(70, 60), (84, 60), (84, 84)], "cu")
    heatsink(ic, 62, 56, 76, 66, 2)                          # P965 MCH
    heatsink(ic, 80, 82, 90, 92, 2)                          # ICH8
    for i in range(4):
        dimm_v(ic, 88 + i * 5, 24, 68, m="amber" if i % 2 == 0 else "panel")
    for i in range(4):
        sata(ic, 94 + (i % 2) * 7, 74 + (i // 2) * 9, "uvy")
    sata(ic, 94, 94, "magenta")                              # JMicron ports
    sata(ic, 101, 94, "magenta")
    plcc(ic, 24, 30, 8)                                      # add-on IDE chip
    ide(ic, 36, 26, 52, "lime")
    return light(ic)


def p35():
    """A Chipwright P35 board (2007) on a sea-blue board, top-down. Sources:
    bit-tech (Gigabyte's sea-blue P35 boards); Legit Reviews (a large north
    bridge heatsink; four DDR2 DIMMs; PCI and PCI Express at bottom left:
    three PCI, three x1, one x16); PCStats (eight SATA, six orange from the
    ICH9R and two purple from an extra controller; black x1 slots).
    Landmarks: the blue board, the LGA775, the big north bridge heatsink,
    four DIMMs in two colour pairs, one x16, three black x1 and three PCI,
    eight SATA ports. FLAG: DIMM colours."""
    ic = Icon()
    board(ic, 18, 20, 110, 108, m="seablue")
    x = 22
    for kind in ("pci", "x1", "pci", "x1", "pci", "x16", "x1"):
        if kind == "pci":
            slot_v(ic, x, 68, x + 4, 102, "white")
        elif kind == "x16":
            pcie_v(ic, x, 60, 100, "pblue")
        else:
            pcie_v(ic, x, 90, 104, latch=False)
        x += 7
    lga775(ic, 56, 24)
    nb_sink(ic, 62, 56, 16)                                  # big P35 heatsink
    for i in range(4):
        dimm_v(ic, 88 + i * 5, 24, 68, m="uvy" if i % 2 == 0 else "amber")
    for i in range(8):                                       # eight SATA
        sata(ic, 84 + (i % 3) * 7 if i < 6 else 84 + (i - 6) * 7, 74 + (i // 3) * 9 if i < 6 else 94,
             "amber" if i < 6 else "magenta")
    return light(ic)


# ------------------------------------------- Part B mini-batch 5 (2007-2008)
# In release order (owner, Dec 9: oldest first): 790FX (Nov 2007), X48
# (Mar 2008), P45 (Jun 2008), X58 (Nov 2008).
def lga1366(ic, x0, y0):
    """LGA1366: a bigger, squarer load plate than LGA775 over the Core i7's
    heat spreader, with the lever down the right side."""
    cast(ic, x0, y0, x0 + 30, y0 + 30, "mask70", 0, 2)
    bevel(ic, x0, y0, x0 + 28, y0 + 30, "panel", 2)
    bevel(ic, x0 + 1, y0 + 1, x0 + 27, y0 + 29, "steel", 4)
    bevel(ic, x0 + 5, y0 + 4, x0 + 23, y0 + 26, "alu", 4)
    for y in range(y0 + 1, y0 + 29):
        ic.put(x0 + 29, y, "steel", 5)
        ic.put(x0 + 30, y, "steel", 2)
    bevel(ic, x0 + 11, y0 + 1, x0 + 17, y0 + 3, "steel", 2)  # the plate's tongue


def b790fx():
    """An Alder 790FX board (Nov 2007), Socket AM2+, top-down. Sources:
    bit-tech (Gigabyte MA790FX-DQ6: the 790FX north bridge with the SB600,
    four DDR2 slots, four PCI Express 2.0 x16 slots, two blue for full x16
    and two orange; only four SATA from the SB600); TechSpot (Asus
    M3A32-MVP: four x16 slots for CrossFireX); TechRadar (four graphics
    slots, AM2+). Landmarks: the four long x16 slots, two blue and two
    orange, the AM2+ socket in its black frame, the 790FX heatsink tied by
    a heat pipe to the SB600, four DDR2 slots, four SATA. FLAG: board
    colour; slot spacing."""
    ic = Icon()
    board(ic, 18, 20, 110, 108)
    x = 22
    for i in range(4):                                       # four x16 slots
        pcie_v(ic, x, 60, 100, "pblue" if i % 2 == 0 else "amber")
        x += 8
    slot_v(ic, x, 68, x + 4, 102, "white")                   # one PCI
    k8sock(ic, 56, 28)                                       # AM2+
    heatpipe(ic, [(74, 66), (86, 66), (86, 88)], "cu")
    heatsink(ic, 64, 62, 78, 74, 2)                          # 790FX
    heatsink(ic, 82, 86, 92, 96, 2)                          # SB600
    for i in range(4):
        dimm_v(ic, 88 + i * 5, 26, 66, m="pblue" if i % 2 == 0 else "amber")
    for i in range(4):
        sata(ic, 96 + (i % 2) * 7, 74 + (i // 2) * 9, "red")
    return light(ic)


def x48():
    """A Chipwright X48 board (Mar 2008), LGA775, top-down. Sources: Intel X48
    MCH specification update (March 2008); TechPowerUp and PC Perspective
    (the X48 slipped from January to mid-March 2008); AnandTech CeBIT 2008
    (X48 boards beside the first P45s). Landmarks: the LGA775 load plate,
    the heat-pipe cooler running from the north bridge over the power stage
    and down to the ICH9R, two x16 slots for CrossFire, four DIMMs in channel
    pairs, six SATA ports. FLAG: board colour; the heat-pipe cooler is drawn
    as on high-end X48 boards."""
    ic = Icon()
    board(ic, 18, 20, 110, 108)
    x = 22
    for kind in ("pci", "x16", "x1", "x16", "pci"):
        if kind == "pci":
            slot_v(ic, x, 68, x + 4, 102, "white")
        elif kind == "x16":
            pcie_v(ic, x, 60, 100, "pblue")
        else:
            pcie_v(ic, x, 90, 104, latch=False)
        x += 8
    lga775(ic, 56, 26)
    heatsink(ic, 40, 24, 52, 52, 2)                          # VRM sink, left of socket
    heatpipe(ic, [(46, 54), (46, 64), (72, 64), (72, 86)], "cu")
    heatsink(ic, 62, 58, 78, 70, 2)                          # X48 MCH
    heatsink(ic, 66, 84, 78, 96, 2)                          # ICH9R
    for i in range(4):
        dimm_v(ic, 88 + i * 5, 26, 70, m="pblue" if i % 2 == 0 else "panel")
    for i in range(6):
        sata(ic, 86 + (i % 3) * 7, 78 + (i // 3) * 10, "red")
    return light(ic)


def p45():
    """A Chipwright P45 board (Jun 2008), LGA775, top-down. Sources:
    Wikipedia (P45 Eaglelake, released June 5, 2008, the P35's successor; a
    65 nm chipset, cooler than the 90 nm P35, X38 and X48); AnandTech (the
    4 Series launch at Computex 2008; P45 boards with one x16 or two x8 Gen2
    slots). Landmarks: the LGA775, small separate passive heatsinks (no heat
    pipe), the long x16 slot with x1 slots and PCI, four DIMMs, six SATA on
    the ICH10. FLAG: board colour; layout."""
    ic = Icon()
    board(ic, 18, 20, 110, 108)
    x = 22
    for kind in ("pci", "x1", "pci", "x1", "x16", "x1"):
        if kind == "pci":
            slot_v(ic, x, 68, x + 4, 102, "white")
        elif kind == "x16":
            pcie_v(ic, x, 60, 100, "panel")
        else:
            pcie_v(ic, x, 90, 104, latch=False)
        x += 8
    lga775(ic, 56, 26)
    nb_sink(ic, 62, 60, 11)                                  # P45, small and passive
    nb_sink(ic, 70, 84, 9)                                   # ICH10
    for i in range(4):
        dimm_v(ic, 88 + i * 5, 26, 70, m="amber" if i % 2 == 0 else "panel")
    for i in range(6):
        sata(ic, 86 + (i % 3) * 7, 78 + (i // 3) * 10, "black")
    return light(ic)


def x58():
    """A Chipwright X58 board (Nov 2008), LGA1366, top-down. Sources:
    AnandTech Core i7 launch (the larger LGA1366 socket and six DIMM slots
    crowd the CPU area); TweakTown (six DDR3 slots coloured blue for one
    channel and black for the other, the X58 IOH and ICH10R, six SATA);
    PC Perspective (a heat-pipe cooler round the socket over the X58 and the
    power stage; six red ICH10R SATA ports on the Asus P6T). Landmarks: the
    big LGA1366, six DIMMs in three blue and three black, the heat pipe
    round the socket to the IOH, three x16 slots, six red SATA.
    FLAG: board colour; Intel's own X58 board had four DIMMs."""
    ic = Icon()
    board(ic, 18, 20, 110, 108)
    x = 22
    for kind in ("x16", "x1", "x16", "pci", "x16"):
        if kind == "pci":
            slot_v(ic, x, 70, x + 4, 102, "white")
        elif kind == "x16":
            pcie_v(ic, x, 62, 100, "pblue")
        else:
            pcie_v(ic, x, 90, 104, latch=False)
        x += 8
    lga1366(ic, 52, 24)
    heatsink(ic, 36, 22, 48, 50, 2)                          # VRM sink
    heatpipe(ic, [(42, 52), (42, 60), (66, 60), (66, 66)], "cu")
    heatsink(ic, 58, 64, 74, 76, 2)                          # X58 IOH
    for i in range(6):                                       # six DIMMs, triple channel
        dimm_v(ic, 85 + i * 4, 24, 70, m="pblue" if i % 2 == 0 else "panel", chips=False)
    nb_sink(ic, 64, 86, 9)                                   # ICH10R
    for i in range(6):
        sata(ic, 86 + (i % 3) * 7, 78 + (i // 3) * 10, "red")
    return light(ic)

# ------------------------------------------ Part C (2009), at their years
def lga1156(ic, x0, y0):
    """LGA1156: a smaller square load plate than LGA1366 over the spreader
    with its front and back tabs, the lever down the right side."""
    cast(ic, x0, y0, x0 + 26, y0 + 26, "mask70", 0, 2)
    bevel(ic, x0, y0, x0 + 24, y0 + 26, "panel", 2)
    bevel(ic, x0 + 1, y0 + 1, x0 + 23, y0 + 25, "steel", 4)
    bevel(ic, x0 + 9, y0 + 3, x0 + 15, y0 + 6, "alu", 3)       # tabs
    bevel(ic, x0 + 9, y0 + 20, x0 + 15, y0 + 23, "alu", 3)
    bevel(ic, x0 + 5, y0 + 6, x0 + 19, y0 + 20, "alu", 4)
    for y in range(y0 + 1, y0 + 25):
        ic.put(x0 + 25, y, "steel", 5)
        ic.put(x0 + 26, y, "steel", 2)


def x58c():
    """EVBA X58 Redacted (2009), LGA1366, E-ATX, top-down. Sources: EVGA X58
    Classified (E760) reviews, AnandTech and TweakTown (a black E-ATX board
    for four-way graphics: four x16 slots, six DIMMs, the X58 and power
    stage under black heat-pipe coolers, red and black slots). Landmarks:
    the black board, four long x16 slots in red and black, the LGA1366
    load plate, six DIMMs, the heat-pipe cooler round the socket.
    FLAG: slot colours."""
    ic = Icon()
    board(ic, 18, 18, 110, 110, "pcbblk")
    x = 22
    for i in range(4):
        pcie_v(ic, x, 60, 104, "red" if i % 2 == 0 else "panel")
        x += 8
    pcie_v(ic, x, 92, 106, latch=False)
    lga_empty(ic, 56, 24, 30)
    heatsink(ic, 40, 22, 52, 52, 2)                          # VRM sink
    heatpipe(ic, [(46, 54), (46, 60), (66, 60), (72, 66)], "cu")
    heatsink(ic, 62, 66, 78, 78, 2)                          # X58 IOH
    nb_sink(ic, 66, 88, 9)                                   # ICH10R
    for i in range(6):
        dimm_v(ic, 88 + i * 3, 24, 70, m="red" if i % 2 == 0 else "panel", chips=False)
    for i in range(6):
        sata(ic, 84 + (i % 3) * 7, 80 + (i // 3) * 10, "black")
    return light(ic)


def p55():
    """A Chipwright P55 board (Sep 2009), LGA1156, top-down. Sources: Intel
    P55 launch coverage, AnandTech and TechSpot (the first desktop board
    with no northbridge: the processor holds the memory controller and
    graphics PCI Express, leaving one P55 hub; LGA1156; four DDR3).
    Landmarks: the smaller LGA1156 load plate, no northbridge heatsink
    beside it (only the power-stage sink), the lone P55 heatsink low on the
    board, one x16 slot, four DIMMs, six SATA. FLAG: board colour; layout."""
    ic = Icon()
    board(ic, 18, 20, 110, 108)
    x = 22
    for kind in ("pci", "x1", "x16", "x1", "pci", "x16"):
        if kind == "pci":
            slot_v(ic, x, 68, x + 4, 102, "white")
        elif kind == "x16":
            pcie_v(ic, x, 60, 100, "pblue")
        else:
            pcie_v(ic, x, 90, 104, latch=False)
        x += 8
    lga_empty(ic, 60, 28)
    heatsink(ic, 64, 22, 84, 27, 2)                          # VRM sink above
    nb_sink(ic, 72, 78, 13)                                  # the P55 hub
    for i in range(4):
        dimm_v(ic, 90 + i * 5, 26, 70, m="pblue" if i % 2 == 0 else "panel")
    for i in range(6):
        sata(ic, 90 + (i % 2) * 8, 76 + (i // 2) * 9, "blue")
    return light(ic)


def b790fx_am3():
    """An Alder 790FX AM3 board (2009), top-down. Sources: AnandTech and
    bit-tech on the AM3 launch (Phenom II X4 955, Feb 2009: 790FX boards
    with the new AM3 socket and DDR3, like Gigabyte's blue MA790FXT-UD5P;
    four x16 slots for CrossFireX; SB750). Landmarks: the blue board, the
    AM3 socket in its black frame, four DDR3 slots, the 790FX and SB750
    heatsinks joined by a heat pipe, the four x16 slots in blue and white.
    FLAG: board colour (the 2007 790FX board is green)."""
    ic = Icon()
    board(ic, 18, 20, 110, 108, "seablue")
    x = 22
    for i in range(4):
        pcie_v(ic, x, 60, 100, "pblue" if i % 2 == 0 else "white")
        x += 8
    slot_v(ic, x, 68, x + 4, 102, "white")
    am3sock(ic, 56, 28)                                      # AM3, empty
    heatsink(ic, 42, 24, 52, 54, 2)                          # VRM sink
    heatpipe(ic, [(48, 56), (48, 62), (74, 62), (86, 86)], "cu")
    heatsink(ic, 64, 64, 78, 76, 2)                          # 790FX
    heatsink(ic, 80, 86, 92, 98, 2)                          # SB750
    for i in range(4):
        dimm_v(ic, 88 + i * 5, 26, 66, m="pblue" if i % 2 == 0 else "white")
    for i in range(6):
        sata(ic, 96 + (i % 2) * 7, 70 + (i // 2) * 8, "pblue")
    return light(ic)

# ------------------------------------ Part C (2010-2017), at their years
def lga_empty(ic, x0, y0, s=26):
    """An empty LGA socket (1156/1155/1150/1151/1366): the steel load plate
    closed over the black pick-and-place cover, no processor in it, the
    lever down the right side (owner, Dec 9: boards drawn on their own)."""
    cast(ic, x0, y0, x0 + s, y0 + s, "mask70", 0, 2)
    bevel(ic, x0, y0, x0 + s - 2, y0 + s, "panel", 2)
    bevel(ic, x0 + 1, y0 + 1, x0 + s - 3, y0 + s - 1, "steel", 4)
    bevel(ic, x0 + 5, y0 + 5, x0 + s - 7, y0 + s - 5, "black", 3)      # the cover
    fill(ic, x0 + 8, y0 + 8, x0 + s - 10, y0 + 10, "black", 4)
    for y in range(y0 + 1, y0 + s - 1):
        ic.put(x0 + s - 1, y, "steel", 5)
        ic.put(x0 + s, y, "steel", 2)


def am_empty(ic, x0, y0, m="white"):
    """An empty PGA socket (AM3 white, AM3+ and AM4 black): the socket body
    and its grid of pin holes, the lever down the right side."""
    cast(ic, x0, y0, x0 + 26, y0 + 24, "mask70", 0, 2)
    bevel(ic, x0, y0, x0 + 24, y0 + 24, m, 3)
    for y in range(y0 + 3, y0 + 22, 2):
        for x in range(x0 + 3, x0 + 22, 2):
            if not (x0 + 9 < x < x0 + 15 and y0 + 9 < y < y0 + 15):
                ic.put(x, y, m, 0)
    for y in range(y0 + 1, y0 + 23):
        ic.put(x0 + 25, y, "steel", 5)
        ic.put(x0 + 26, y, "steel", 2)


def am3sock(ic, x0, y0, black=False):
    """AM3 (white socket) or AM3+ (black, "AM3b"), empty, with the black
    cooler retention frame round it."""
    bevel(ic, x0 - 2, y0 - 4, x0 + 30, y0 + 28, "panel", 3)
    fill(ic, x0, y0 - 2, x0 + 28, y0 + 26, "mask70", 1)
    am_empty(ic, x0 + 2, y0, "panel" if black else "white")


def am4sock(ic, x0, y0):
    """AM4, empty: the black socket and its pin holes between two black
    plastic cooler brackets."""
    for yb in (y0 - 6, y0 + 26):
        bevel(ic, x0 - 2, yb, x0 + 28, yb + 4, "black", 3)
    am_empty(ic, x0, y0, "panel")


def tr4sock(ic, x0, y0):
    """TR4, empty: the big socket under its three-screw steel force frame,
    the orange-tabbed rail frame inside and the black cover where the
    processor goes."""
    cast(ic, x0, y0, x0 + 34, y0 + 40, "mask70", 0, 2)
    bevel(ic, x0, y0, x0 + 34, y0 + 40, "steel", 3)
    bevel(ic, x0 + 5, y0 + 5, x0 + 29, y0 + 35, "black", 3)
    fill(ic, x0 + 8, y0 + 8, x0 + 26, y0 + 10, "black", 4)
    for (cx, cy) in ((x0 + 2, y0 + 2), (x0 + 30, y0 + 2), (x0 + 16, y0 + 36)):
        bevel(ic, cx, cy, cx + 3, cy + 3, "chipb", 4)


def m2(ic, x0, y0, length, shield=None):
    """An M.2 slot lying along the board, with its standoff, or under a
    heatsink cover."""
    if shield:
        bevel(ic, x0, y0, x0 + length, y0 + 5, shield, 3)
        return
    bevel(ic, x0, y0, x0 + 4, y0 + 5, "panel", 2)
    fill(ic, x0 + 4, y0 + 2, x0 + length, y0 + 3, "mask70", 1)
    bevel(ic, x0 + length - 1, y0 + 1, x0 + length + 2, y0 + 4, "gold", 3)


def modern(ic, socket, slots, dimms, form="atx", board_m="mask70", dimm_m=("panel", "panel"),
           pch=("alu", 11), vrm="alu", sata_m="panel", m2s=(), video=False, ext=None):
    """A 2010s desktop board from above. socket: lga, am3, am3b, am4, tr4;
    slots: x16, x8, x1, pci from the back panel side; dimms: count; form:
    atx, matx, itx or eatx; the PCH heatsink colour and size; VRM heatsinks
    by the socket; M.2 slots; video: the I/O shield shows the display
    outputs of a board for on-chip graphics."""
    # sizes to real proportion against the ATX boards (92x88 drawn): micro-ATX
    # is 244 mm square, 0.8 of ATX's 305 mm, so about 76x76; mini-ITX is
    # 170 mm square, so about 60x60 (owner, Dec 9: scale check)
    x1, y1 = {"atx": (110, 108), "eatx": (110, 110), "matx": (94, 96), "itx": (78, 80)}[form]
    board(ic, 18, 20, x1, y1, board_m)
    bevel(ic, 20, 22, 32, 52 if form != "itx" else 44, "steel", 3)      # I/O shield
    if video:
        bevel(ic, 22, 26, 30, 31, "pblue", 3)                         # VGA
        bevel(ic, 22, 34, 30, 38, "white", 3)                         # DVI
    x = 22
    top = 60 if form in ("atx", "eatx") else 58
    for kind in slots:
        if kind in ("x16", "x8"):
            pcie_v(ic, x, top, y1 - 6, "panel" if kind == "x8" else slots_m(ic, kind))
        elif kind == "x1":
            pcie_v(ic, x, y1 - 18, y1 - 4, latch=False)
        elif kind == "pci":
            slot_v(ic, x, top + 8, x + 4, y1 - 6, "white")
        x += 8 if form != "itx" else 0
    sx, sy = (56, 26) if form != "itx" else (34, 28)
    if socket == "lga":
        lga_empty(ic, sx, sy)
    elif socket in ("am3", "am3b"):
        am3sock(ic, sx, sy + 2, socket == "am3b")
    elif socket == "am4":
        am4sock(ic, sx, sy + 6)
    elif socket == "tr4":
        tr4sock(ic, sx - 4, sy)
    if vrm and form == "itx":
        bevel(ic, 34, 21, 60, 25, vrm, 3)                     # one low VRM sink along the top
    elif vrm:
        heatsink(ic, 38, 24, 50, 50, 2) if vrm == "alu" else bevel(ic, 38, 24, 50, 50, vrm, 3)
        bevel(ic, 54, 21, 84, 25, vrm if vrm != "alu" else "alu", 3)
    dx = x1 - 6 - dimms * (5 if dimms <= 4 else 3)
    if socket == "tr4":                                        # four DIMMs each side
        for i in range(4):
            dimm_v(ic, 44 + i * 3, 26, 66, m=dimm_m[i % 2], chips=False)
            dimm_v(ic, 90 + i * 4, 26, 66, m=dimm_m[i % 2], chips=False)
    else:
        for i in range(dimms):
            dimm_v(ic, dx + i * (5 if dimms <= 4 else 3), 26, 66 if form != "itx" else 56,
                   m=dimm_m[i % 2], chips=False)
    pc, ps = pch
    px, py = (x1 - 30, y1 - 32) if form != "itx" else (36, 62)
    if pc:
        cast(ic, px, py, px + ps, py + ps, "mask70", 0, 2)
        bevel(ic, px, py, px + ps, py + ps, pc, 3)
        bevel(ic, px + 2, py + 2, px + ps - 2, py + ps - 2, pc, 4)
    for i, mm in enumerate(m2s):
        m2(ic, 48, top + 6 + i * 16, 22, mm)
    n = 6 if form in ("atx", "eatx") else 4
    for i in range(n):
        sata(ic, x1 - 10 - (i % 2) * 7, y1 - 50 + (i // 2) * 9 if form != "itx" else y1 - 26 + (i // 2) * 9, sata_m)
    if ext:
        ext(ic)
    return light(ic)


def slots_m(ic, kind):
    return "panel"


def b890fx():
    """An Alder 890FX board (2010), AM3, top-down. Sources: Tom's Hardware
    and The Tech Report (890FX with the SB850 and SATA 6 Gb/s; the 990FX a
    year later used the same silicon); forum and maker notes on the AM3
    socket (white, 941 pins; AM3+ boards switched to a black socket).
    Landmarks: the blue board, the white AM3 socket, four x16 slots, four
    DDR3 slots in blue and white, the heat-pipe-joined 890FX and SB850
    sinks. FLAG: board colour; slot count."""
    ic = Icon()
    return modern(ic, "am3", ["x16", "x1", "x16", "pci", "x16", "x16"], 4, board_m="pcbb",
                  dimm_m=("pblue", "white"), pch=("alu", 12), sata_m="white")


def h55():
    """A Chipwright H55 board (2010), LGA1156, top-down. Sources: AnandTech
    and Tom's Hardware on H55 (the Clarkdale Core i3/i5 with graphics on the
    package; H55 boards carry VGA and DVI on the back panel; no
    northbridge, one PCH; one x16 slot). Landmarks: the green board, the
    LGA1156 plate, the blue VGA and white DVI on the I/O shield, one x16
    slot, the small PCH sink. FLAG: layout."""
    ic = Icon()
    return modern(ic, "lga", ["pci", "x1", "x16", "x1", "pci"], 4, video=True, pch=("alu", 9),
                  dimm_m=("pblue", "panel"), vrm=None)


def p67():
    """A Chipwright P67 board (2011), LGA1155, top-down. Sources: AnandTech
    Sandy Bridge launch coverage (P67: the overclocking chipset with no
    display outputs, two x16 slots run x8/x8, UEFI firmware, SATA 6 Gb/s).
    Landmarks: the sea-blue board, the LGA1155 plate, two x16 slots, no
    display outputs, a finned PCH sink, white SATA ports. FLAG: colour."""
    ic = Icon()
    return modern(ic, "lga", ["x1", "x16", "x1", "pci", "x16", "x1"], 4, board_m="seablue",
                  dimm_m=("pblue", "white"), pch=("alu", 12), sata_m="white")


def h67():
    """A Chipwright H67 board (2011), LGA1155, micro-ATX, top-down. Sources:
    AnandTech on the 6-series (H67: on-chip graphics with display outputs, one
    x16 slot, no overclocking; mostly micro-ATX). Landmarks: the smaller
    green micro-ATX board, the VGA and DVI on the shield, one x16, a small
    PCH sink."""
    ic = Icon()
    return modern(ic, "lga", ["x1", "x16", "x1", "pci"], 4, form="matx", video=True,
                  pch=("alu", 9), vrm=None)


def z68():
    """A Chipwright Z68 board (2011), LGA1155, top-down. Sources: AnandTech
    Z68 review (overclocking together with the on-chip graphics and SSD
    caching; display outputs on the back panel; two x16 slots). Landmarks:
    the black board, the display outputs on the shield, two x16 slots, the
    blue heatsinks. FLAG: colour."""
    ic = Icon()
    return modern(ic, "lga", ["x1", "x16", "x1", "x16", "pci", "pci"], 4, board_m="pcbblk",
                  dimm_m=("pblue", "panel"), pch=("pblue", 12), vrm="pblue", video=True, sata_m="pblue")


def b990fx():
    """An Alder 990FX board (2011), AM3+, top-down. Sources: Tom's Hardware
    and The Tech Report (990FX: the 890FX silicon with HT 3.1 and SLI);
    ASRock, Gigabyte and ECS notes (the AM3+ socket is black, marked AM3b;
    the AM3 socket was white); KitGuru on a red-and-black 990FX board.
    Landmarks: the black board, the black AM3+ socket, four x16 slots in
    red and black, red heatsinks. FLAG: colour scheme."""
    ic = Icon()
    return modern(ic, "am3b", ["x16", "x1", "x16", "x1", "x16", "x16"], 4, board_m="pcbblk",
                  dimm_m=("red", "panel"), pch=("red", 12), vrm="red", sata_m="red")


def z77():
    """A Chipwright Z77 board (2012), LGA1155, top-down. Sources: AnandTech
    Z77 coverage (PCI Express 3.0 from Ivy Bridge processors, native USB
    3.0, x8/x8 for two cards, display outputs). Landmarks: the black board,
    gold-tinted heatsinks, two x16 slots, display outputs. FLAG: colours."""
    ic = Icon()
    return modern(ic, "lga", ["x1", "x16", "x1", "x16", "x1", "pci"], 4, board_m="pcbblk",
                  dimm_m=("amber", "panel"), pch=("gold", 12), vrm="gold", video=True, sata_m="panel")


def z87():
    """A Chipwright Z87 board (2013), LGA1150, top-down. Sources: AnandTech
    Haswell and Z87 coverage (LGA1150, six SATA 6 Gb/s and USB 3.0 from the
    PCH, display outputs; most boards black with grey or white trim).
    Landmarks: the black board, the LGA1150 plate, grey and white slots,
    a big flat PCH sink. FLAG: colours."""
    ic = Icon()
    return modern(ic, "lga", ["x1", "x16", "x1", "x16", "x1", "x16"], 4, board_m="pcbblk",
                  dimm_m=("white", "panel"), pch=("case_g", 13), vrm="case_g", video=True, sata_m="white")


def h87():
    """A Chipwright H87 board (2013), LGA1150, micro-ATX, top-down. Sources:
    AnandTech 8-series coverage (H87: no overclocking, one x16, on-chip
    graphics outputs). Landmarks: the green micro-ATX board, one x16, the
    display outputs, a small PCH sink."""
    ic = Icon()
    return modern(ic, "lga", ["x1", "x16", "x1", "x1"], 4, form="matx", video=True,
                  pch=("alu", 9), vrm="alu", board_m="mask70", dimm_m=("pblue", "panel"))


def z97():
    """A Chipwright Z97 board (2014), LGA1150, top-down. Sources: Hexus,
    PC Gamer and Puget Systems (May 2014: Z97 adds M.2 for PCIe SSDs and
    SATA Express; the first desktop boards with an M.2 slot). Landmarks:
    the black board, the M.2 slot between the x16 slots, the SATA Express
    block, two x16 slots, red trim. FLAG: colours."""
    ic = Icon()

    def satae(ic):
        bevel(ic, 94, 82, 106, 90, "panel", 3)                 # SATA Express block
    return modern(ic, "lga", ["x1", "x16", "x1", "x16", "x1", "pci"], 4, board_m="pcbblk",
                  dimm_m=("red", "panel"), pch=("red", 12), vrm="red", m2s=(None,), ext=satae, sata_m="red")


def z170():
    """A Chipwright Z170 board (2015), LGA1151, top-down. Sources: AnandTech
    Skylake and Z170 coverage (LGA1151, DDR4, M.2 slots on PCIe 3.0 x4 from
    the PCH, three x16-length slots). Landmarks: the black board, the DDR4
    slots, two M.2 slots, the steel-reinforced x16 slots, white trim.
    FLAG: colours."""
    ic = Icon()
    return modern(ic, "lga", ["x1", "x16", "x1", "x16", "x1", "x16"], 4, board_m="pcbblk",
                  dimm_m=("white", "steel"), pch=("steel", 13), vrm="steel", m2s=(None, None), sata_m="white")


def z170i():
    """An Abacus Z170I mini-ITX board (2015), LGA1151, top-down. Sources:
    the game's note (the whole board in 17 cm square, two memory slots, one
    card slot) and mini-ITX Z170 board photos (the socket crowded by the two
    DIMMs, one x16, an M.2 on the back or front). Landmarks: the small
    square black board, two DIMMs, one x16 slot, the socket close to them."""
    ic = Icon()
    return modern(ic, "lga", ["x16"], 2, form="itx", board_m="pcbblk", dimm_m=("red", "red"),
                  pch=("red", 9), vrm="red", sata_m="red")


def b150():
    """A Chipwright B150 board (2015), LGA1151, micro-ATX, top-down. Sources:
    Intel 100-series coverage (B150: business and budget, DDR4, no
    overclocking, display outputs). Landmarks: the green micro-ATX board,
    one x16, DDR4 slots, display outputs, a small plain PCH sink."""
    ic = Icon()
    return modern(ic, "lga", ["x1", "x16", "x1", "pci"], 4, form="matx", video=True, board_m="mask70",
                  pch=("alu", 9), vrm=None, dimm_m=("panel", "panel"))


def z270():
    """A Chipwright Z270 board (2017), LGA1151, top-down. Sources: AnandTech
    Kaby Lake and Z270 coverage (more PCH lanes, two or three M.2, Optane
    support, RGB lighting on most boards). Landmarks: the black board, the
    M.2 slots under silver covers, the steel x16 slots, the light strip.
    FLAG: colours."""
    ic = Icon()

    def glow(ic):
        for y in range(70, 104):
            ic.put(108, y, "magenta", 3)
    return modern(ic, "lga", ["x1", "x16", "x1", "x16", "x1", "x16"], 4, board_m="pcbblk",
                  dimm_m=("steel", "panel"), pch=("steel", 13), vrm="steel", m2s=("steel", "steel"),
                  ext=glow, sata_m="panel")


def a320():
    """An Alder A320 board (2017), AM4, micro-ATX, top-down. Sources: the
    game's note (two memory slots) and AM4 entry board photos (a small
    green or black micro-ATX board, two DIMMs, one x16, no overclocking).
    Landmarks: the small board, the AM4 socket between its black brackets,
    two DIMMs, one x16. FLAG: colour."""
    ic = Icon()
    return modern(ic, "am4", ["x1", "x16", "x1"], 2, form="matx", board_m="mask70", video=True,
                  pch=("alu", 9), vrm=None)


def b350():
    """An Alder B350 board (2017), AM4, top-down. Sources: AnandTech Ryzen
    launch coverage (B350: overclocking allowed, one full x16, four DDR4).
    Landmarks: the black board, the AM4 socket and brackets, one steel x16,
    four DIMMs, an M.2. FLAG: colours."""
    ic = Icon()
    return modern(ic, "am4", ["x1", "x16", "x1", "x16", "x1", "pci"], 4, board_m="pcbblk",
                  dimm_m=("case_g", "panel"), pch=("case_g", 12), vrm="case_g", m2s=(None,))


def x370():
    """An Alder X370 board (2017), AM4, top-down. Sources: AnandTech Ryzen
    launch coverage (X370: two x16 slots run x8/x8 for SLI or CrossFire,
    four DDR4, M.2). Landmarks: the black board, the AM4 socket, two steel
    x16 slots, red trim, an M.2 under a cover. FLAG: colours."""
    ic = Icon()
    return modern(ic, "am4", ["x1", "x16", "x1", "x16", "x1", "x16"], 4, board_m="pcbblk",
                  dimm_m=("red", "panel"), pch=("red", 12), vrm="red", m2s=("red",), sata_m="red")


def x399():
    """An Alder X399 board (2017), TR4, top-down. Sources: AnandTech X399
    overview (TR4, eight DDR4 slots in two sets of four either side of the
    socket for quad-channel memory, four x16 slots). Landmarks: the huge TR4
    socket with its screwed steel frame, four DIMMs on each side, four x16
    slots. FLAG: colours."""
    ic = Icon()
    return modern(ic, "tr4", ["x16", "x1", "x16", "x16", "x1", "x16"], 8, board_m="pcbblk",
                  dimm_m=("case_g", "panel"), pch=("case_g", 12), vrm=None, m2s=(None,))


def zenith():
    """Abacus Summit Extreme (2017), TR4, E-ATX, top-down. Sources: AnandTech
    review of the ASUS ROG Zenith Extreme (E-ATX, an all-black board with
    black and grey parts, eight DDR4 slots, TR4, a PCH heatsink with an M.2
    under it, six SATA). Landmarks: the full-size black board, the TR4
    frame, eight DIMMs, four steel x16 slots, the big grey PCH-and-M.2
    heatsink."""
    ic = Icon()
    return modern(ic, "tr4", ["x16", "x8", "x16", "x8", "x16"], 8, form="eatx", board_m="pcbblk",
                  dimm_m=("steel", "panel"), pch=("case_g", 18), vrm=None, m2s=("case_g",), sata_m="panel")


def z370():
    """A Chipwright Z370 board (2017), LGA1151 v2, top-down. Sources:
    AnandTech Coffee Lake coverage (Z370: a new LGA1151 socket keyed for
    the six-core chips, DDR4, two M.2, steel x16 slots). Landmarks: the
    black board, the white-trimmed DIMMs, steel x16 slots, two M.2 under
    covers, a lit PCH. FLAG: colours."""
    ic = Icon()

    def lit(ic):
        for x in range(82, 104):
            ic.put(x, 74, "cyan", 3)
    return modern(ic, "lga", ["x1", "x16", "x1", "x16", "x1", "x16"], 4, board_m="pcbblk",
                  dimm_m=("white", "panel"), pch=("steel", 13), vrm="steel", m2s=("steel", "steel"),
                  ext=lit, sata_m="white")


# ---------------------------- Part C (2018-2021), with 5-category batch D
DEEP_GROUND = {(13, 14, 32), (7, 8, 20), (15, 17, 37), (18, 21, 44), (21, 26, 52), (25, 31, 61),
               (30, 37, 72), (5, 5, 14), (9, 10, 24)}           # ground, bounce pool, contact shadow
DEEP_KEY = (253, 251, 247)          # warm key light, never brighter than #FDFBF7
DEEP_RECESS = (16, 12, 34)          # violet-black for grooves and recesses
DEEP_BOUNCE = (96, 132, 200)        # cool bounce on lower-right edges


def _mix(c, t, a):
    return tuple(int(round(c[i] + (t[i] - c[i]) * a)) for i in range(3))


def _lum(c):
    return c[0] * 0.30 + c[1] * 0.59 + c[2] * 0.11


def deepen(im):
    """The Dark Hero craft pass for batch D (owner, Dec 9): clear value
    steps on top of the lit icon. Where a raised part meets the surface
    below it, the pixel down and to the right of the edge drops into a
    violet-black groove; the part's own top-left edge gets a crisp warm
    bevel pixel; the outer silhouette gets the warm key on its upper-left
    rim and a cool bounce on its lower-right rim. Contact shadows and the
    ground pool are left as they are. Applied only to the batch D icons,
    so every approved icon stays byte-identical."""
    im = im.convert("RGB")
    src = im.copy().load()
    px = im.load()
    w, h = im.size

    def solid(x, y):
        return 0 <= x < w and 0 <= y < h and src[x, y] not in DEEP_GROUND and _lum(src[x, y]) > 14

    for y in range(1, h - 1):
        for x in range(1, w - 1):
            c = src[x, y]
            if not solid(x, y):
                continue
            a, b = src[x - 1, y - 1], src[x + 1, y + 1]
            if not solid(x - 1, y - 1) and not solid(x - 1, y) and not solid(x, y - 1):
                px[x, y] = _mix(c, DEEP_KEY, 0.30)              # outer rim, lit
                continue
            if not solid(x + 1, y + 1) and not solid(x + 1, y) and not solid(x, y + 1):
                px[x, y] = _mix(c, DEEP_BOUNCE, 0.28)           # outer rim, bounce
                continue
            la, lc, lb = _lum(a), _lum(c), _lum(b)
            if la - lc > 70:                                    # below a raised edge: groove
                px[x, y] = _mix(c, DEEP_RECESS, 0.45)
            elif lc - la > 70 and lc - lb > 25:                 # a raised part's top-left edge
                px[x, y] = _mix(c, DEEP_KEY, 0.22)
    return im


def _cap_keep_accents(im, limit=64):
    """The 64-colour cap, but saturated accent colours (an emblem, an LED,
    a coloured stripe) are kept ahead of near-duplicate greys, so a small
    accent is not folded into the grey around it."""
    cols = sorted(im.getcolors(4096), reverse=True)
    if len(cols) <= limit:
        return im
    sat = [c for n, c in cols if n >= 3 and max(c) - min(c) >= 50]
    keep = (sat[:16] + [c for _, c in cols if c not in sat[:16]])[:limit]
    ks = set(keep)
    fold = {c: min(keep, key=lambda k: sum((a - b) ** 2 for a, b in zip(k, c))) for _, c in cols if c not in ks}
    px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            c = px[x, y]
            if c in fold:
                px[x, y] = fold[c]
    return im


def deep(fn):
    """Wrap an icon function with the craft pass, then hold the 64-colour
    cap and the #FDFBF7 ceiling."""
    def run():
        im = _cap_keep_accents(deepen(fn()), 64)
        p = im.load()
        for y in range(im.height):
            for x in range(im.width):
                r, g, b = p[x, y][:3]
                if r >= 250 and g >= 250 and b >= 250:
                    p[x, y] = DEEP_KEY
        return im
    run.__name__ = getattr(fn, "__name__", "deep")
    return run

# ------------------------------------------- batch D craft layer (Dec 9)
R.update({
    # the Dark Hero accent (owner's quality target): a cool violet
    "dhviolet": [(28, 16, 52), (58, 34, 110), (104, 66, 186), (150, 112, 232), (204, 178, 250)],
})


def caps_row(ic, x, y, n, horiz=True, gap=5, m="alu"):
    """Solid polymer capacitors from above: a dark rim, a bright scored top."""
    for i in range(n):
        cx, cy = (x + i * gap, y) if horiz else (x, y + i * gap)
        bevel(ic, cx, cy, cx + 3, cy + 3, m, 2)
        ic.put(cx + 1, cy + 1, m, 5)
        ic.put(cx + 2, cy + 2, m, 1)


def chokes_row(ic, x, y, n, horiz=True, gap=5):
    """VRM chokes: small dark squares with a lit corner."""
    for i in range(n):
        cx, cy = (x + i * gap, y) if horiz else (x, y + i * gap)
        bevel(ic, cx, cy, cx + 4, cy + 4, "chipb", 3)
        ic.put(cx + 1, cy + 1, "chipb", 5)


def traces(ic, x0, y0, x1, y1, m, v=4, step=7):
    """Fine copper traces under the solder mask: broken runs and vias."""
    for y in range(y0, y1, step):
        for x in range(x0, x1):
            if ic.p.get((x, y)) is None:
                continue
            if (x // 9 + y // step) % 3:
                if (x + y) % 2 == 0 and ic.p.get((x, y)) == R[m][3]:
                    ic.put(x, y, m, v)
            elif x % 9 == 4 and ic.p.get((x, y)) == R[m][3]:
                ic.put(x, y, "gold", 2)


def screw(ic, x, y, m="steel"):
    bevel(ic, x, y, x + 3, y + 3, m, 4)
    ic.put(x + 1, y + 1, m, 1)


def diag_stripes(ic, x0, y0, x1, y1, m, v=4, every=6):
    """Fine diagonal accent lines across a cover (the Dark Hero look)."""
    for y in range(y0, y1):
        for x in range(x0, x1):
            if (x - y) % every == 0:
                ic.put(x, y, m, v)


def chevron(ic, x, y, m="dhviolet"):
    """The game's ">" emblem: a chevron, no letters (the owner's
    quality target keeps a ">_" mark where the real board has its logo)."""
    for d in range(5):
        ic.put(x + d, y + d, m, 4)
        ic.put(x + d, y + 8 - d, m, 4)
        ic.put(x + d + 1, y + d, m, 3)
        ic.put(x + d + 1, y + 8 - d, m, 2)
    fill(ic, x + 9, y + 8, x + 14, y + 9, m, 4)


def io_cover(ic, m, y1=56):
    """The plastic or metal shroud over the back-panel connectors that
    late-2010s boards carry, from above."""
    cast(ic, 20, 21, 36, y1, "mask70", 0, 2)
    bevel(ic, 20, 21, 36, y1, m, 3)
    bevel(ic, 22, 23, 34, y1 - 2, m, 4)


# ---------------------------- Part C (2018-2021), with 5-category batch D
def io_cover(ic, m, y1=56):
    """The plastic or metal shroud over the back-panel connectors that
    late-2010s boards carry, from above."""
    cast(ic, 20, 21, 36, y1, "mask70", 0, 2)
    bevel(ic, 20, 21, 36, y1, m, 3)
    bevel(ic, 22, 23, 34, y1 - 2, m, 4)


def lga1700_empty(ic, x0, y0):
    """An empty LGA1700 socket: the taller rectangular load plate and its
    lever down the right side, the black cover (owner, Dec 9: boards drawn
    on their own)."""
    cast(ic, x0, y0, x0 + 24, y0 + 32, "mask70", 0, 2)
    bevel(ic, x0, y0, x0 + 22, y0 + 32, "panel", 2)
    bevel(ic, x0 + 1, y0 + 1, x0 + 21, y0 + 31, "steel", 4)
    bevel(ic, x0 + 5, y0 + 6, x0 + 17, y0 + 26, "black", 3)
    fill(ic, x0 + 7, y0 + 8, x0 + 15, y0 + 10, "black", 4)
    for y in range(y0 + 1, y0 + 31):
        ic.put(x0 + 23, y, "steel", 5)
        ic.put(x0 + 24, y, "steel", 2)


def vrm_sink(ic, x0, y0, x1, y1, m, style):
    """A VRM heatsink block from above, with a hard shadow and a profile
    that reads at 64 px: fins (deep vertical fins), ribs (horizontal ribs),
    slats (diagonal cuts), chunky (a thick block with a raised top and
    deep grooves), stepped (a two-level block)."""
    cast(ic, x0, y0, x1, y1, "mask70", 0, 3)
    bevel(ic, x0, y0, x1, y1, m, 2)
    if style == "fins":
        for x in range(x0 + 1, x1 - 1):
            for y in range(y0 + 1, y1 - 1):
                ic.put(x, y, m, 5 if (x - x0) % 3 == 0 else (3 if (x - x0) % 3 == 1 else 0))
    elif style == "ribs":
        for y in range(y0 + 1, y1 - 1):
            for x in range(x0 + 1, x1 - 1):
                ic.put(x, y, m, 5 if (y - y0) % 3 == 0 else (3 if (y - y0) % 3 == 1 else 0))
    elif style == "slats":
        bevel(ic, x0 + 1, y0 + 1, x1 - 1, y1 - 1, m, 4)
        for y in range(y0 + 2, y1 - 2):
            for x in range(x0 + 2, x1 - 2):
                if (x + y) % 5 == 0:
                    ic.put(x, y, m, 1)
                elif (x + y) % 5 == 1:
                    ic.put(x, y, m, 6 if len(R[m]) > 6 else 5)
    elif style == "chunky":
        bevel(ic, x0 + 2, y0 + 2, x1 - 2, y1 - 2, m, 5)
        step = 6 if (x1 - x0) > (y1 - y0) else 0
        if step:
            for x in range(x0 + 6, x1 - 3, 6):
                fill(ic, x, y0 + 1, x + 1, y1 - 1, m, 0)
        else:
            for y in range(y0 + 6, y1 - 3, 6):
                fill(ic, x0 + 1, y, x1 - 1, y + 1, m, 0)
    elif style == "stepped":
        bevel(ic, x0 + 1, y0 + 1, x1 - 1, y1 - 1, m, 3)
        w, h = x1 - x0, y1 - y0
        bevel(ic, x0 + w // 4, y0 + h // 4, x1 - w // 4, y1 - h // 4, m, 5)


def pch_cover(ic, x0, y0, s, m, style):
    """The chipset heatsink or cover, by family: square (a plain plate with
    a lit bevel), chamfer (a plate with its corners cut at 45 degrees),
    wide (a long low cover running toward the slots), ringed (a plate with
    a raised ring)."""
    cast(ic, x0, y0, x0 + s, y0 + s, "mask70", 0, 3)
    if style == "wide":
        cast(ic, x0 - 14, y0, x0 + s, y0 + s, "mask70", 0, 3)
        bevel(ic, x0 - 14, y0, x0 + s, y0 + s, m, 3)
        bevel(ic, x0 - 12, y0 + 2, x0 + s - 2, y0 + s - 2, m, 5)
        for x in range(x0 - 10, x0 + s - 3, 4):
            fill(ic, x, y0 + 3, x + 1, y0 + s - 3, m, 1)
        return
    bevel(ic, x0, y0, x0 + s, y0 + s, m, 3)
    bevel(ic, x0 + 2, y0 + 2, x0 + s - 2, y0 + s - 2, m, 5)
    if style == "chamfer":
        for d in range(5):
            for k in range(5 - d):
                for (cx, cy, sx, sy) in ((x0, y0, 1, 1), (x0 + s - 1, y0, -1, 1),
                                         (x0, y0 + s - 1, 1, -1), (x0 + s - 1, y0 + s - 1, -1, -1)):
                    ic.put(cx + sx * d, cy + sy * k, "pcbblk", 2)
    elif style == "ringed":
        c = s / 2
        for y in range(y0 + 2, y0 + s - 2):
            for x in range(x0 + 2, x0 + s - 2):
                d = ((x - x0 - c) ** 2 + (y - y0 - c) ** 2) ** 0.5
                if c - 5 < d < c - 3:
                    ic.put(x, y, m, 1)
                elif c - 3 <= d < c - 2 and x + y > x0 + y0 + s:
                    ic.put(x, y, m, 6 if len(R[m]) > 6 else 4)


def board_craft(ic, m, caps=True):
    """The batch D board finish: copper traces in the mask, a row of
    polymer caps below the chipset, screws on the big heatsinks."""
    traces(ic, 20, 22, 108, 106, m)
    if caps:
        caps_row(ic, 72, 98, 6)


def b360():
    """A Chipwright B360 board (2018), LGA1151 v2, top-down. Sources: the
    reference sheet (LGA1151, four DDR4, one x16 with steel armour) and
    AnandTech's B360 coverage (no overclocking, display outputs for the
    on-chip graphics). Landmarks: the green board with its traces, one
    steel x16, the VGA and DVI on the shield, no VRM sinks (bare chokes
    instead), a small PCH. FLAG: colour."""
    ic = Icon()

    def extras(ic):
        chokes_row(ic, 40, 26, 4, horiz=False, gap=6)
        board_craft(ic, "mask70")
    return modern(ic, "lga", ["x1", "x16", "x1", "x1", "pci"], 4, board_m="mask70", video=True,
                  dimm_m=("panel", "case_g"), pch=("alu", 9), vrm=None, m2s=(None,), ext=extras)


def z390():
    """A Chipwright Z390 board (2018), LGA1151 v2, top-down. Sources: the
    reference sheet (two thick M.2 heat spreaders, a pre-mounted I/O
    shield); AnandTech Z390 coverage (overclocking, big VRM sinks).
    Landmarks: the black board, the grey shroud over the back panel, the
    big ribbed VRM blocks with screws, two M.2 covers, steel x16 slots.
    FLAG: colours."""
    ic = Icon()

    def extras(ic):
        io_cover(ic, "case_g")
        vrm_sink(ic, 37, 22, 51, 54, "case_g", "ribs")
        vrm_sink(ic, 52, 20, 82, 27, "case_g", "ribs")
        for (sx, sy) in ((39, 24), (39, 49), (77, 21)):
            screw(ic, sx, sy)
        board_craft(ic, "pcbblk")
    return modern(ic, "lga", ["x1", "x16", "x1", "x16", "x1", "x16"], 4, board_m="pcbblk",
                  dimm_m=("steel", "panel"), pch=("case_g", 14), vrm=None, m2s=("case_g", "case_g"),
                  sata_m="panel", ext=extras)


def b450():
    """An Alder B450 board (2018), AM4, top-down. Sources: the reference
    sheet (AM4, an extended VRM heatsink, a dark grey brushed finish) and
    AnandTech's B450 coverage (display outputs for the APUs, one x16).
    Landmarks: the charcoal board with brushed lines, the AM4 socket and
    brackets, the two deep-finned steel VRM sinks in an L, the square
    finned PCH sink, the VGA and DVI on the shield. Kept apart from b-b350
    (all black, two x16) by the brushed grey, the fins and the outputs."""
    ic = Icon()

    def extras(ic):
        for y in range(70, 104, 3):
            for x in range(60, 80):
                if (x + y) % 4 == 0:
                    ic.put(x, y, "case_g", 3)
        vrm_sink(ic, 36, 24, 50, 54, "steel", "fins")
        vrm_sink(ic, 52, 20, 82, 27, "steel", "fins")
        pch_cover(ic, 80, 76, 12, "steel", "square")
        for y in range(79, 86, 2):
            fill(ic, 82, y, 90, y + 1, "steel", 1)
        board_craft(ic, "panel")
    return modern(ic, "am4", ["x1", "x16", "x1", "x1", "pci"], 4, board_m="panel", video=True,
                  dimm_m=("panel", "steel"), pch=(None, 0), vrm=None, m2s=(None,), ext=extras)


def x470():
    """An Alder X470 board (2018), AM4, top-down. Sources: the reference
    sheet (multi-zone VRM heatsinks, an integrated I/O shroud); AnandTech's
    X470 coverage (two x16 slots for x8/x8). Landmarks: the black board,
    the tall bronze shroud over the back panel, the two stepped bronze VRM
    blocks, the chamfered bronze PCH plate, two x16 slots, an M.2 cover.
    FLAG: colours (bronze trim per one maker's line; others used silver or
    red)."""
    ic = Icon()

    def extras(ic):
        io_cover(ic, "copper", 60)
        vrm_sink(ic, 37, 22, 51, 54, "copper", "stepped")
        vrm_sink(ic, 52, 20, 82, 28, "copper", "stepped")
        pch_cover(ic, 78, 74, 16, "copper", "chamfer")
        for (sx, sy) in ((39, 24), (39, 49), (77, 22)):
            screw(ic, sx, sy)
        board_craft(ic, "pcbblk")
    return modern(ic, "am4", ["x1", "x16", "x1", "x16", "x1", "x1"], 4, board_m="pcbblk",
                  dimm_m=("copper", "panel"), pch=(None, 0), vrm=None, m2s=("copper",),
                  sata_m="panel", ext=extras)


def x570():
    """Abacus ROC Bullseye VIII Shadow Hero (2019), X570, AM4, top-down.
    Sources: the reference sheet (X570: an active mini-fan over the chipset
    heatsink, PCIe 4.0); the owner's quality target (the Nov 30 Dark Hero
    art: an all-black board, a big black I/O shroud and heatsinks scored
    with fine diagonal lines, a violet ">" emblem where the real board has
    its logo, no letters). Landmarks: the black board, the diagonally
    scored black shroud and VRM blocks, the big diagonally scored
    cover over the chipset and M.2 slots with its bright accent line and
    violet ">" emblem, the round chipset fan. FLAG: the fan (kept, owner Dec 9; the
    2020 refresh of this line went fanless)."""
    ic = Icon()

    def extras(ic):
        io_cover(ic, "black", 58)
        diag_stripes(ic, 22, 23, 34, 56, "black", 4)
        vrm_sink(ic, 37, 22, 51, 54, "black", "chunky")
        vrm_sink(ic, 52, 20, 82, 28, "black", "chunky")
        diag_stripes(ic, 54, 22, 80, 26, "black", 5, 5)
        cast(ic, 60, 66, 106, 104, "mask70", 0, 3)
        bevel(ic, 60, 66, 106, 104, "black", 3)              # the big chipset and M.2 cover
        bevel(ic, 62, 68, 104, 102, "black", 2)
        diag_stripes(ic, 63, 69, 103, 101, "black", 4, 4)
        for d in range(30):                                   # the bright diagonal accent
            ic.put(66 + d, 98 - d, "steel", 5)
            ic.put(67 + d, 98 - d, "steel", 3)
        fan_round(ic, 95, 93, 7, "case_g")
        for k in range(2):                                    # violet ">" emblem, two pixels thick
            chevron(ic, 66 + k, 72)
        board_craft(ic, "pcbblk", caps=False)
    return modern(ic, "am4", ["x16", "x1", "x16", "x1", "x16"], 4, board_m="pcbblk",
                  dimm_m=("case_g", "panel"), pch=(None, 0), vrm=None, m2s=("black", "black"),
                  sata_m="panel", ext=extras)


def b550():
    """An Alder B550 board (2020), AM4, top-down. Sources: the reference
    sheet (a passive, silent PCH sink; the top x16 at PCIe 4.0 and a bottom
    x16 at 3.0). Landmarks: the black board, the white shroud, the white
    VRM sinks cut with diagonal slats, the long low white PCH cover running
    toward the slots, the top steel x16 and the plain bottom x16. FLAG:
    colours."""
    ic = Icon()

    def extras(ic):
        io_cover(ic, "offwhite", 50)
        vrm_sink(ic, 37, 24, 50, 54, "offwhite", "slats")
        vrm_sink(ic, 52, 20, 82, 27, "offwhite", "slats")
        pch_cover(ic, 84, 78, 12, "offwhite", "wide")
        board_craft(ic, "pcbblk")
    return modern(ic, "am4", ["x16", "x1", "x1", "x16", "x1"], 4, board_m="pcbblk",
                  dimm_m=("white", "panel"), pch=(None, 0), vrm=None, m2s=("offwhite",),
                  sata_m="white", ext=extras)


def b550i():
    """An Alder B550-I mini-ITX board (2020), AM4, top-down. Sources: the
    reference sheet (a 170 mm board, the stacked M.2 and audio heatsink
    tower, two DDR4 slots, Wi-Fi antenna sockets). Landmarks: the small
    square black board, the AM4 socket, two DIMMs, one x16, the tall
    finned heatsink block in front of the socket, the two antenna posts on
    the shield. Sized against ATX like b-z170i (about 60x60)."""
    ic = Icon()

    def extras(ic):
        bevel(ic, 22, 46, 30, 50, "gold", 3)                   # antenna posts
        bevel(ic, 22, 40, 30, 44, "gold", 3)
        vrm_sink(ic, 52, 58, 74, 74, "case_g", "fins")         # the heatsink tower
        screw(ic, 54, 60)
        traces(ic, 20, 22, 76, 78, "pcbblk")
    return modern(ic, "am4", ["x16"], 2, form="itx", board_m="pcbblk", dimm_m=("case_g", "case_g"),
                  pch=(None, 0), vrm="case_g", sata_m="panel", ext=extras)


def z690():
    """A Chipwright Z690 board (2021), LGA1700, top-down. Sources: the
    reference sheet (the long LGA1700 socket, four DDR5, huge aluminium VRM
    blocks); AnandTech's Z690 coverage. Landmarks: the black board, the
    tall rectangular socket plate, the chunky grooved steel VRM blocks
    joined to the steel shroud, the big ringed steel PCH plate, two M.2
    covers, steel x16. FLAG: colours."""
    ic = Icon()

    def extras(ic):
        io_cover(ic, "steel", 58)
        vrm_sink(ic, 37, 21, 54, 58, "steel", "chunky")
        vrm_sink(ic, 54, 20, 82, 29, "steel", "chunky")
        lga1700_empty(ic, 58, 30)
        pch_cover(ic, 78, 72, 18, "steel", "ringed")
        for (sx, sy) in ((39, 23), (39, 53), (78, 22)):
            screw(ic, sx, sy, "alu")
        board_craft(ic, "pcbblk")
    return modern(ic, None, ["x16", "x1", "x16", "x1", "x16"], 4, board_m="pcbblk",
                  dimm_m=("steel", "panel"), pch=(None, 0), vrm=None,
                  m2s=("steel", "steel"), sata_m="panel", ext=extras)


def z690d4():
    """A Chipwright Z690 DDR4 board (2021), LGA1700, top-down. Sources: the
    reference sheet (LGA1700, four DDR4 slots, triple armoured M.2 covers).
    Landmarks: the black board, the tall LGA1700 plate, the dark grey
    horizontally ribbed VRM sinks (no shroud), three M.2 covers, a plain
    square PCH plate, grey DIMM slots. Same Z690 family as b-z690 (chunky
    steel blocks and shroud): the ribbed dark sinks and the third M.2 cover
    tell it apart."""
    ic = Icon()

    def extras(ic):
        vrm_sink(ic, 36, 22, 50, 56, "case_g", "ribs")
        vrm_sink(ic, 52, 20, 82, 27, "case_g", "ribs")
        lga1700_empty(ic, 58, 30)
        bevel(ic, 48, 98, 70, 103, "case_g", 3)                # third M.2 cover
        pch_cover(ic, 80, 76, 13, "case_g", "square")
        chokes_row(ic, 22, 26, 5, horiz=False, gap=6)
        board_craft(ic, "pcbblk")
    return modern(ic, None, ["x16", "x1", "x16", "x1", "x1"], 4, board_m="pcbblk",
                  dimm_m=("case_g", "panel"), pch=(None, 0), vrm=None,
                  m2s=("case_g", "case_g"), sata_m="panel", ext=extras)


ICONS = {
    "bench/b-altair": altair, "bench/b-altair680": altair680, "bench/b-imsai": imsai,
    "bench/b-orchard1": orchard1, "bench/b-orchard2": orchard2, "bench/b-orchard2p": orchard2p,
    "bench/b-pet": pet, "bench/b-trs80": trs80, "bench/b-ti994": ti994,
    "bench/b-trs80m3": trs80m3, "bench/b-vic20": vic20, "bench/b-c64": c64,
    "bench/b-orchard2e": orchard2e, "bench/b-5150": ibm5150, "bench/b-5160": ibm5160,
    "bench/b-at": ibm5170, "bench/b-deskpro86": deskpro86, "bench/b-mac128": mac128,
    "bench/b-amiga1000": amiga1000, "bench/b-520st": st520, "bench/b-ps2m30": ps2m30,
    "bench/b-deskpro": deskpro386, "bench/b-deskpro386s": deskpro386s, "bench/b-deskpro486": deskpro486,
    "bench/b-coco": coco, "bench/b-zx81": zx81, "bench/b-ti994a": ti994a,
    "bench/b-bbcb": bbcb, "bench/b-pc9801": pc9801, "bench/b-zxspectrum": zxspectrum,
    "bench/b-800xl": atari800xl, "bench/b-lisa": lisa, "bench/b-portable": compaq_portable,
    "bench/b-tandy1000": tandy1000, "bench/b-pcjr": pcjr, "bench/b-cpc464": cpc464,
    "bench/b-c128": c128, "bench/b-turbopc": turbopc, "bench/b-iigs": iigs,
    "bench/b-macplus": macplus, "bench/b-1040st": st1040, "bench/b-pc1512": pc1512,
    "bench/b-neat": neat286, "bench/b-a500": a500, "bench/b-mac2": mac2,
    "bench/b-ps2m50": ps2m50, "bench/b-a310": a310, "bench/b-4dx2": gw4dx2,
    "bench/b-420tx": b420tx, "bench/b-vlb": vlb486, "bench/b-a1200": a1200,
    "bench/b-a2000": a2000, "bench/b-nextcube": nextcube, "bench/b-a4000": a4000,
    "bench/b-430lx": b430lx, "bench/b-nxvl": nxvl, "bench/b-430nx": b430nx,
    "bench/b-pm6100": pm6100, "bench/b-430fx": b430fx, "bench/b-440fx": b440fx,
    "bench/b-430tx": b430tx, "bench/b-440lx": b440lx, "bench/b-mvp3": mvp3,
    "bench/b-440bx": b440bx, "bench/b-imac": imac_g3, "bench/b-be6": be6,
    "bench/b-amd750": amd750, "bench/b-820": i820, "bench/b-bp6": bp6,
    "bench/b-kt7": kt7, "bench/b-815e": i815e, "bench/b-pro133a": pro133a,
    "bench/b-845": i845, "bench/b-kt266a": kt266a, "bench/b-850": i850,
    "bench/b-8rda": rda8, "bench/b-875p": i875p, "bench/b-ic7": ic7,
    "bench/b-k8t800": k8t800, "bench/b-nf3": nf3, "bench/b-nf4": nf4,
    "bench/b-915btx": btx915, "bench/b-nf3gb": nf3gb, "bench/b-lanparty": lanparty,
    "bench/b-945p": i945p, "bench/b-p965": p965, "bench/b-p35": p35,
    "bench/b-790fx": b790fx, "bench/b-x48": x48, "bench/b-p45": p45,
    "bench/b-x58": x58,
    # Part C (2009), drawn with the 5-category batch B as CPUs and cards reached 2009
    "bench/b-x58c": x58c, "bench/b-p55": p55, "bench/b-790fx-am3": b790fx_am3,
    # Part C (2010-2017), with 5-category batch C
    "bench/b-890fx": b890fx, "bench/b-h55": h55, "bench/b-p67": p67, "bench/b-h67": h67,
    "bench/b-z68": z68, "bench/b-990fx": b990fx, "bench/b-z77": z77, "bench/b-z87": z87,
    "bench/b-h87": h87, "bench/b-z97": z97, "bench/b-z170": z170, "bench/b-z170i": z170i,
    "bench/b-b150": b150, "bench/b-z270": z270, "bench/b-a320": a320, "bench/b-b350": b350,
    "bench/b-x370": x370, "bench/b-x399": x399, "bench/b-zenith": zenith, "bench/b-z370": z370,
    # Part C (2018-2021), with 5-category batch D
    "bench/b-b360": b360, "bench/b-z390": z390, "bench/b-b450": b450, "bench/b-x470": x470,
    "bench/b-x570": x570, "bench/b-b550": b550, "bench/b-b550i": b550i, "bench/b-z690": z690,
    "bench/b-z690d4": z690d4,
}
# the batch D craft pass (owner, Dec 9: Dark Hero depth), batch D only
BATCH_D = ["b-b360", "b-z390", "b-b450", "b-x470", "b-x570", "b-b550", "b-b550i", "b-z690", "b-z690d4"]
for _id in BATCH_D:
    ICONS["bench/" + _id] = deep(ICONS["bench/" + _id])


def main(root, only=None):
    for name, fn in ICONS.items():
        if only and name not in only:
            continue
        save_small(cap_colours(fn(), 64), os.path.join(root, f"{name}.png"))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "public", "icons"))
