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

Usage: python3 scripts/art/icon_cpus_topdown.py [public/icons root] [names]
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from icon_batch0 import R, Icon  # noqa: E402
from icon_batch1 import cap_colours  # noqa: E402
from icon_batch3b_boards import bevel, cast, fill, light, shine  # noqa: E402
from shrink_icons import save_small  # noqa: E402

R.update({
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


def finish(ic, shines=(), specs=()):
    """Light the icon, then the touches that make the SotN look on a small
    part: diagonal shine bands on polished metal and glossy plastic, a cool
    bounce pool on the ground off the lower-right edges (the key light is
    warm from the top left), warm-white glints, a 64-colour cap, and no
    pure white anywhere (#FDFBF7 at most)."""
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
    # without reading as stripes
    for (x, y) in pts:
        lit = (x - x0) + (y - y0) < ((x1 - x0) + (y1 - y0)) * 0.55
        if lit and (x + y) % 9 == 0 and BAYER4[y % 4][x % 4] < 12:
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


def dip(ic, body, legs, lid=None, seal=None, top=24, bottom=104, x0=46, x1=82, dimple=True):
    """A 40-pin DIP lying flat, top-down: twenty legs down each side, the
    pin-1 notch at the top end, the pin-1 dot, and (ceramic parts) a lid or
    the glass seal line of a CERDIP."""
    cast(ic, x0 - 3, top, x1 + 3, bottom, "mask70", 0, 3)
    pitch = (bottom - top - 4) / 20
    for i in range(20):                                       # the legs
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
        cast(ic, x0 + 7, top + 24, x1 - 7, bottom - 24, body, 0)
        bevel(ic, x0 + 7, top + 24, x1 - 7, bottom - 24, lid, 3)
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


ICONS = {
    "bench/c-8080": c8080, "bench/c-6502": c6502, "bench/c-z80": cz80,
    "bench/c-8088": c8088, "bench/c-286": c286, "bench/c-486": c486,
    "bench/c-p2": cp2, "bench/c-tbird": ctbird, "bench/c-e6600": ce6600,
}


def main(root, only=None):
    for name, fn in ICONS.items():
        if only and name not in only:
            continue
        save_small(fn(), os.path.join(root, f"{name}.png"))


if __name__ == "__main__":
    root = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "public", "icons")
    main(root, sys.argv[2].split(",") if len(sys.argv) > 2 else None)
