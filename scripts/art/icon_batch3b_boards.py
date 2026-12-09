"""Icon batch 3b, boards, redone in mini-batches of 8-10 (owner, Dec 8, 2026).
Each board is composed by hand in its own function, with its own camera,
from its checked layout: no shared board renderer, no auto-placed parts, no
text. The source notes for each board are in its docstring.

Mini-batch 1 (1975-1979): b-altair, b-altair680, b-imsai, b-orchard1,
b-orchard2, b-orchard2p, b-pet, b-trs80, b-ti994.

Light (Symphony of the Night): a warm key light from the top left that falls
off to the bottom right in dithered steps, deep shadow on far faces, a lit
upper edge where the key light grazes, and a cold rim light along the right
and lower right edges against the navy ground. Boards skip the generic
richness pass, which lifted the 1970s mask greens too bright.

Usage: python3 scripts/art/icon_batch3b_boards.py [public/icons]
"""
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
    "chipb": [(6, 6, 12), (12, 12, 20), (22, 22, 32), (36, 36, 50), (58, 58, 76), (92, 94, 112)],
    "cer": [(60, 46, 58), (110, 96, 100), (164, 150, 140), (212, 200, 180), (240, 232, 210), (252, 248, 236)],
    "case_g": [(26, 28, 40), (54, 58, 74), (88, 92, 106), (128, 132, 142), (170, 172, 176), (210, 210, 206), (238, 236, 226)],
    "shield": [(30, 32, 44), (62, 66, 82), (104, 108, 120), (150, 152, 158), (196, 196, 194), (232, 230, 220), (252, 250, 240)],
    "ribbon": [(60, 60, 70), (110, 110, 118), (160, 160, 164), (206, 206, 204)],
})

NOLIGHT = {"ledred"}
BAYER = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]


class Cam:
    """A three-quarter camera: u runs right, v runs back (s pixels across
    and q pixels up per pixel of depth, so each board picks how much of its
    depth shows), t runs up."""

    def __init__(self, x0, y0, s=0.5, q=1.0):
        self.x0, self.y0, self.s, self.q = x0, y0, s, q

    def xy(self, u, v, t=0):
        return int(round(self.x0 + u + v * self.s)), int(round(self.y0 - v * self.q - t))


def put(ic, c, u, v, t, m, st):
    x, y = c.xy(u, v, t)
    ic.put(x, y, m, st)


def block(ic, c, u, v, w, d, h, m, top=3, front=2, side=1):
    """A solid block: right side, then top, then front. Steps: top lit,
    front mid, side dark; back and left top edges catch the key light."""
    for k in range(d):
        for t in range(h):
            put(ic, c, u + w - 1, v + k, t, m, side - (1 if t == 0 else 0))
    for k in range(d - 1, -1, -1):
        for i in range(w):
            st = top + 1 if (k == d - 1 or i == 0) else top
            put(ic, c, u + i, v + k, h, m, st)
    for t in range(h):
        for i in range(w):
            put(ic, c, u + i, v, t, m, front + (1 if t == h - 1 else 0) - (1 if t == 0 else 0))


def slab(ic, c, w, d, h=2, m="mask70"):
    """A bare board of this board's own size."""
    block(ic, c, 0, 0, w, d, h, m, top=3, front=2, side=1)


def dip(ic, c, u, v, n, m="chipb", w=3, h=2, legs=True):
    """A DIP n pixels long lying along u: body, tinned legs on its front
    side, the pin-1 notch."""
    block(ic, c, u, v, n, w, h, m, top=3, front=2, side=1)
    if legs:
        for i in range(1, n, 2):
            x, y = c.xy(u + i, v, 0)
            ic.put(x, y + 1, "steel", 4)
    put(ic, c, u, v + w // 2, h, m, 1)


def card(ic, c, u, v, w, hgt, chips, m="mask70", fingers=True):
    """A card standing face-on in a left-right slot at depth v."""
    for t in range(hgt):
        for i in range(w):
            st = 3
            if t == hgt - 1:
                st = 5 if i < w // 2 else 4
            elif i == 0:
                st = 4
            elif i == w - 1:
                st = 1
            put(ic, c, u + i, v, 2 + t, m, st)
    for k in (1, 2):
        for i in range(w):
            put(ic, c, u + i, v + k, 2 + hgt - 1, m, 2)
    for (cu, ct, cw, ch, cm) in chips:
        for t in range(ch):
            for i in range(cw):
                st = 3 if t == ch - 1 else (1 if i == cw - 1 else 2)
                put(ic, c, u + cu + i, v - 1, 2 + ct + t, cm, st)
        for i in range(0, cw, 2):
            put(ic, c, u + cu + i, v - 1, 2 + ct - 1, "steel", 3)
    if fingers:
        for i in range(2, w - 2, 2):
            put(ic, c, u + i, v - 1, 2, "gold", 3)


def slot(ic, c, u, v, length, along="u"):
    """A black edge connector with a gold slit."""
    if along == "u":
        block(ic, c, u, v, length, 3, 3, "panel", top=3, front=2, side=1)
        for i in range(1, length - 1):
            put(ic, c, u + i, v + 1, 3, "gold" if i % 2 else "panel", 2 if i % 2 else 0)
    else:
        block(ic, c, u, v, 3, length, 3, "panel", top=3, front=2, side=1)
        for k in range(1, length - 1):
            put(ic, c, u + 1, v + k, 3, "gold" if k % 2 else "panel", 2 if k % 2 else 0)


def light(ic):
    """Key light from the top left with dithered falloff to the bottom
    right, a warm graze on upper edges, then the outline and the cold rim."""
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
        t = (x * 0.62 + y * 0.38) / N
        d = (0.46 - t) * 6.0                         # in half steps
        base = int(d // 1)
        frac = d - base
        hs = base + (1 if frac * 16 > BAYER[y % 4][x % 4] else 0)
        up = (x, y - 1) not in keep or keep[(x, y - 1)] == SHADOW
        if up and x < N * 0.6:
            hs += 2
        r = R[m]
        lo = max(0, min(len(r) - 1, i + hs // 2))
        if hs % 2 and lo + 1 < len(r):               # a half step: between two ramp colours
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
        px[x, y] = SHADOW
    for (x, y), col in ic.p.items():
        px[x, y] = col
    return im


def shine(im, box, colour_test, width=3, gap=9):
    """Diagonal shine bands (bottom-left to top-right) on polished metal,
    applied after the light pass: lift each matching pixel toward white."""
    px = im.load()
    x0, y0, x1, y1 = box
    for y in range(y0, y1):
        for x in range(x0, x1):
            if (x + y) % (width + gap) < width and colour_test(px[x, y]):
                r, g, b = px[x, y]
                k = 0.55 if (x + y) % (width + gap) == 1 else 0.35
                px[x, y] = (int(r + (252 - r) * k), int(g + (250 - g) * k), int(b + (236 - b) * k))
    return im


def toggle(ic, x, y, h=7):
    for t in range(h):
        ic.put(x, y - t, "steel", 6 if t >= h - 2 else (4 if t > 1 else 2))
        ic.put(x + 1, y - t, "steel", 3 if t >= h - 2 else 2)
    ic.put(x - 1, y, "steel", 1)
    ic.put(x + 2, y, "steel", 1)


# ---------------------------------------------------------------- mini-batch 1
def altair():
    """Altair 8800 (1975). Sources: Computer History Museum images (green
    boards); TechRepublic / Vintage-Computer.com (the original 4-slot
    backplane boards chained together); NeoTeo (the CPU card's 8080 is a
    white ceramic chip). Camera from the front so the cards face us: the
    8800 CPU card in front, a memory card taller behind it, the two 4-slot
    backplanes chained across the middle."""
    ic = Icon(); floor_shadow(ic, 66, 112, 56, 7)
    c = Cam(14, 108, s=0.55, q=0.7)
    slab(ic, c, 84, 58)
    for k in range(4):
        for i in range(84):
            if i % 6 < 4:
                put(ic, c, i, 29 + k, 2, "mask70", 4 if k == 0 else 3)
    for v in (50, 42, 34, 22, 14, 6):
        slot(ic, c, 6, v, 72)
    card(ic, c, 6, 43, 72, 52, [(6, 10, 14, 6, "chipb"), (24, 10, 14, 6, "chipb"), (44, 10, 14, 6, "chipb"),
                                 (6, 22, 14, 6, "chipb"), (24, 22, 14, 6, "chipb"), (44, 22, 14, 6, "chipb"),
                                 (6, 34, 14, 6, "chipb"), (24, 34, 14, 6, "chipb"), (44, 34, 14, 6, "chipb")])
    card(ic, c, 6, 15, 72, 38, [(8, 18, 26, 7, "cer"), (40, 18, 12, 6, "chipb"), (56, 18, 10, 6, "chipb"),
                                 (8, 6, 10, 6, "chipb"), (22, 6, 10, 6, "chipb"), (40, 6, 10, 6, "chipb")])
    for t in range(30):
        put(ic, c, 79, 15, 4 + t, "alu", 4 if t % 4 == 0 else 2)
    return light(ic)


def altair680():
    """Altair 680 (1975). Sources: Smithsonian (blue and grey cabinet, black
    face); MITS sheets (almost all circuitry on one large board, the front
    panel board on a 100-contact edge connector, switches and LEDs for 16
    address and 8 data lines); AtariAge (about 25 switches); owner, Dec 8
    (dark green mask on both boards). Camera low and frontal: the upright
    front-panel board leads, the main board runs back behind it."""
    ic = Icon(); floor_shadow(ic, 64, 112, 58, 7)
    c = Cam(8, 104, s=0.5, q=0.8)
    slab(ic, c, 98, 62)
    for v in (54, 46, 38):
        for i in range(7):
            dip(ic, c, 6 + i * 12, v, 9)
    dip(ic, c, 8, 28, 20, "cer", 4)
    dip(ic, c, 36, 28, 12, "chipb", 3)
    dip(ic, c, 56, 28, 16, "chipb", 3)
    block(ic, c, 80, 26, 12, 10, 12, "alu", top=4, front=3, side=1)
    for k in range(10):
        if k % 2:
            put(ic, c, 80, 26 + k, 12, "alu", 1)
    block(ic, c, 6, 16, 86, 4, 4, "panel", top=3, front=2, side=1)
    for t in range(34):
        for i in range(100):
            st = 2 if t < 32 else 4
            if i == 0:
                st = 3
            put(ic, c, -1 + i, 12, t, "mask70", st)
    for i in range(2, 98):
        for t in range(18, 23):
            put(ic, c, -1 + i, 11, t, "panel", 1)
    for i in range(24):
        x, y = c.xy(3 + i * 3.95, 11, 20)
        ic.put(x, y, "ledred", 2 if i % 8 in (0, 3, 6) else 1)
        x, y = c.xy(3 + i * 3.95, 11, 6)
        toggle(ic, x, y, 9)
    return light(ic)


def imsai():
    """IMSAI 8080 (1975). Sources: Bonhams (22 alternating red and blue
    switches, LEDs, a 22-slot motherboard); retrocmp.de (paddles in coloured
    groups, black-masked LEDs); IMSAI brochures (front panel board CP-A in
    the first slot, card cage). Camera close on the panel: the paddles lead,
    the cage of face-on cards rises behind."""
    ic = Icon(); floor_shadow(ic, 64, 114, 60, 7)
    c = Cam(4, 110, s=0.45, q=0.75)
    slab(ic, c, 108, 50)
    for v in (44, 38, 32, 26, 20):
        slot(ic, c, 8, v, 92)
    for v, h in ((39, 64), (33, 60), (27, 56), (21, 52)):
        card(ic, c, 8, v, 92, h, [(8, h - 20, 16, 6, "chipb"), (30, h - 20, 16, 6, "chipb"),
                                  (54, h - 20, 16, 6, "chipb"), (8, h - 34, 16, 6, "chipb"),
                                  (30, h - 34, 16, 6, "chipb")])
    for t in range(40):
        for i in range(110):
            st = 2 if t < 38 else 4
            if i == 0:
                st = 3
            put(ic, c, -1 + i, 6, t, "panel", st)
    for k in (1, 2, 3):
        for i in range(110):
            put(ic, c, -1 + i, 6 + k, 39, "panel", 3)
    for i in range(18):
        x, y = c.xy(4 + i * 5.6, 5, 30)
        ic.put(x, y, "ledred", 3 if i % 4 in (0, 2) else 2)
        ic.put(x + 1, y, "ledred", 1)
    grp = [0, 0, 1, 1, 1, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1, 1]
    for i in range(22):
        m = "paddle_r" if grp[i] == 0 else "paddle_b"
        x, y = c.xy(2 + i * 4.85, 5, 6)
        for t in range(14):
            ic.put(x, y - t, m, 4 if t > 10 else 3)
            ic.put(x + 1, y - t, m, 5 if t == 13 else 3)
            ic.put(x + 2, y - t, m, 1 if t < 12 else 2)
        ic.put(x + 1, y + 1, m, 0)
    return light(ic)


def orchard1():
    """Apple I (1976). Sources: Apple-1 registry / Wikipedia (a long board,
    23 x 11 in, chips in a neat grid; three big axial capacitors lying on
    their sides, usually blue Sprague; a prototyping area); owner, Dec 8
    (medium-dark green mask, yellow/tan tinned traces, white silkscreen
    outlines, the three capacitors in the top-left power corner, the
    prototyping patch on the right). Camera low and wide for its long,
    shallow shape."""
    ic = Icon(); floor_shadow(ic, 64, 100, 62, 6)
    c = Cam(2, 96, s=0.6, q=0.55)
    slab(ic, c, 112, 60)
    for v in range(4, 58, 3):
        for i in range(4, 108):
            if (i * 5 + v * 3) % 23 < 9:
                put(ic, c, i, v, 2, "tinned", 2)
    for col in range(8):
        for row in range(4):
            u, v = 8 + col * 10, 4 + row * 9
            if col < 3 and row == 3:
                continue
            for i in range(-1, 9):
                put(ic, c, u + i, v - 1, 2, "silk", 2)
            dip(ic, c, u, v, 8, "chipb", 4)
    dip(ic, c, 40, 31, 20, "cer", 5)
    for r in range(3):
        cv = 44 + r * 5
        for i in range(24):
            for tt in range(5):
                st = [1, 2, 3, 4, 3][tt]
                if i in (0, 23):
                    st = 1 if i == 23 else 4
                put(ic, c, 2 + i, cv, 2 + tt, "sprague", st)
        for i in range(2, 22, 7):
            put(ic, c, 2 + i, cv, 7, "sprague", 5)
    for k in range(4, 40, 2):
        for i in range(90, 108, 2):
            put(ic, c, i, k, 2, "tinned", 3)
    return light(ic)


def _apple2_board(ic, c):
    """The Apple II main board as the 1979 Reference Manual describes it:
    large and green, about eighty ICs, three rows of eight RAM sockets, and
    eight gold-toothed slots across the back, each running front to back.
    Seen from the left side, so the board's front is at the left, its back
    (the slots) at the right, and slot 0 nearest us."""
    slab(ic, c, 84, 60)
    for col in range(3):                                       # the 24 RAM sockets
        for i in range(8):
            dip(ic, c, 4 + col * 9, 3 + i * 7, 7, "chipb", 3)
    for col in range(2):                                       # logic
        for i in range(7):
            dip(ic, c, 32 + col * 9, 10 + i * 7, 7, "chipb", 3)
    dip(ic, c, 31, 2, 18, "cer", 4)                            # the 6502
    for s in range(8, 0, -1):                                  # the eight slots, back to front
        slot(ic, c, 52, 3 + (s - 1) * 7, 28)


def orchard2():
    """Apple II (1977), all eight slots empty as it shipped. Sources: the
    1979 Apple II Reference Manual; Wikipedia."""
    ic = Icon(); floor_shadow(ic, 64, 112, 58, 7)
    c = Cam(8, 106, s=0.55, q=0.8)
    _apple2_board(ic, c)
    return light(ic)


def orchard2p():
    """Apple II Plus (1979): the same main board (the Plus changed ROMs, not
    the board), drawn as usually filled: the 16 KB language card in slot 0
    (apple-history.com) and the disk controller card in slot 6 (Wikipedia),
    its grey ribbon cable running off the back."""
    ic = Icon(); floor_shadow(ic, 64, 112, 58, 7)
    c = Cam(8, 106, s=0.55, q=0.8)
    _apple2_board(ic, c)
    card(ic, c, 52, 3 + 6 * 7 + 1, 28, 30, [(4, 14, 10, 5, "chipb"), (16, 14, 8, 5, "chipb"), (4, 6, 8, 5, "chipb")])
    for k in range(16):                                        # the disk ribbon, over the back
        for i in range(4):
            put(ic, c, 60 + i * 1 + k, 3 + 6 * 7 + 2, 32 + (k // 2 if k < 8 else 4) - 0, "ribbon", 3 - (i == 3))
    card(ic, c, 52, 3 + 1, 28, 24, [(3, 10, 10, 5, "chipb"), (15, 10, 10, 5, "chipb"), (3, 3, 10, 5, "chipb"), (15, 3, 10, 5, "chipb")])
    return light(ic)


def pet():
    """PET 2001 (1977). Sources: Wikipedia (four card-edge ports on the main
    board: memory expansion, second cassette, user port, IEEE-488);
    vintagecomputers.sdfeu.org; owner, Dec 8 (deep 1970s green; early
    2001-8 board with 6550 static RAM in neat rows along the front edge, the
    40-pin MOS cluster, four card edges along the side and rear). Camera
    from the rear so the four card edges lead."""
    ic = Icon(); floor_shadow(ic, 64, 112, 60, 7)
    c = Cam(8, 104, s=0.5, q=0.75)
    slab(ic, c, 100, 70)
    for v in range(8, 68, 4):                                  # copper runs under the mask
        for i in range(2, 98):
            if (i * 7 + v * 5) % 19 < 6:
                put(ic, c, i, v, 2, "mask70", 4)
    for (u0, w) in ((4, 18), (26, 26), (56, 22), (82, 14)):
        for k in range(6):
            for i in range(w):
                put(ic, c, u0 + i, -k, 0, "mask70", 2)
                put(ic, c, u0 + i, -k, 1, "mask70", 3 if k < 5 else 1)
                if i % 2 and k < 5:
                    put(ic, c, u0 + i, -k, 2, "gold", 4 if k < 2 else 3)
    for i in range(4):
        dip(ic, c, 6 + i * 24, 18 + (i % 2) * 6, 20, "cer" if i == 0 else "chipb", 4)
    for row in range(3):
        for i in range(10):
            dip(ic, c, 4 + int(i * 9.5), 32 + row * 6, 7, "chipb", 3)
    for row in range(2):
        for i in range(8):
            dip(ic, c, 6 + int(i * 11.5), 54 + row * 7, 11, "chipb", 4)
    im = light(ic)
    return shine(im, (0, 80, 90, 112), lambda p: p[0] > 120, width=2, gap=7)


def trs80():
    """TRS-80 Model I (1977). Sources: Wikipedia (the computer is in the
    keyboard unit); Deskthority (Alps or Hi-Tek keyboard); classiccmp (no
    numeric keypad on early units); owner, Dec 8 (dark green board, the
    keyboard ribbon header along the top, Z80 and ROM/RAM rows, the rear
    card-edge expansion port, a silver-grey wedge keyboard unit). Drawn
    with the wedge's keyboard half in front and its lid off behind, so the
    board shows."""
    ic = Icon(); floor_shadow(ic, 64, 114, 60, 7)
    c = Cam(6, 112, s=0.5, q=0.7)
    slab(ic, c, 104, 74)
    for i in range(30):
        for k in range(5):
            put(ic, c, 60 + i, 74 + k, 1, "mask70", 3)
            if i % 2:
                put(ic, c, 60 + i, 74 + k, 2, "gold", 3)
    dip(ic, c, 8, 58, 20, "chipb", 4)
    for i in range(3):
        dip(ic, c, 34 + i * 14, 60, 12, "chipb", 4)
    for row in range(2):
        for i in range(8):
            dip(ic, c, 8 + i * 11, 44 + row * 7, 8, "chipb", 3)
    block(ic, c, 6, 34, 92, 3, 4, "white", top=3, front=2, side=1)
    for i in range(1, 92, 2):
        put(ic, c, 6 + i, 35, 4, "steel", 4)
    for k in range(30):
        h = 6 + k // 3
        for i in range(104):
            put(ic, c, i, k, h, "case_g", 4 if k > 26 else 3)
        for t in range(h):
            put(ic, c, 104, k, t, "case_g", 1)
    for t in range(6):
        for i in range(104):
            put(ic, c, i, 0, t, "case_g", 2 if t < 5 else 4)
    for r, n in enumerate((12, 12, 11, 10)):
        k = 24 - r * 6
        for j in range(n):
            block(ic, c, 6 + r * 2 + int(j * 6.5), k, 5, 4, 6 + k // 3 + 3, "keycap", top=4, front=2, side=1)
    block(ic, c, 22, 2, 46, 4, 9, "keycap", top=4, front=2, side=1)
    for k in range(6, 26, 4):
        for i in range(14):
            put(ic, c, 86 + i, k, 6 + k // 3 + 1, "alu", 4 if k == 22 else 3)
    return light(ic)


def ti994():
    """TI-99/4 (1979). Sources: oldcomputers.net (cartridges plug in at the
    front); ti994.com; AtariAge (RF shielding over the board); owner,
    Dec 8 (brushed silver tin-plate stamped steel shield over a dark green
    board, the dark cartridge port slot at the side, the rear peripheral
    edge connector out of the shield box). Camera turned to show the right
    side with the cartridge port, and from the back so the
    rear edge connector leads."""
    ic = Icon(); floor_shadow(ic, 62, 112, 58, 7)
    c = Cam(6, 104, s=0.8, q=0.8)
    slab(ic, c, 86, 56)
    for k in range(2, 4):                                      # the board lip: copper runs
        for i in range(2, 84):
            if (i * 3 + k) % 7 < 3:
                put(ic, c, i, k, 2, "mask70", 4)
    block(ic, c, 4, 4, 78, 48, 16, "shield", top=3, front=3, side=1)
    for k in range(10, 46, 6):
        for i in range(8, 74):
            put(ic, c, 4 + i, 4 + k, 16, "shield", 5 if i < 40 else 4)
            put(ic, c, 4 + i, 4 + k - 1, 16, "shield", 2)
    for i in range(10, 72, 10):
        for t in range(2, 14):
            if (t + i) % 3 == 0:
                put(ic, c, 4 + i, 4, t, "shield", 2)
    for k in range(8, 30):
        for t in range(4, 12):
            put(ic, c, 81, 4 + k, t, "panel", 0 if 6 <= t <= 9 else 2)
        if k % 2:                                              # its contacts, inside the opening
            put(ic, c, 81, 4 + k, 7, "gold", 2)
            put(ic, c, 81, 4 + k, 8, "gold", 3)
    for k in range(6, 32):
        put(ic, c, 81, 4 + k, 12, "shield", 6)
    for i in range(26):                                        # rear edge connector, out past the shield
        for k in range(1, 7):                                  # (camera from the back right)
            put(ic, c, 48 + i, -k, 0, "mask70", 2)
            put(ic, c, 48 + i, -k, 1, "mask70", 3 if k < 6 else 1)
            if i % 2 and k < 6:
                put(ic, c, 48 + i, -k, 2, "gold", 4 if k < 3 else 3)
    im = light(ic)
    return shine(im, (10, 40, 90, 70), lambda p: p[0] > 120 and abs(p[0] - p[2]) < 30, gap=14)


ICONS = {
    "bench/b-altair": altair, "bench/b-altair680": altair680, "bench/b-imsai": imsai,
    "bench/b-orchard1": orchard1, "bench/b-orchard2": orchard2, "bench/b-orchard2p": orchard2p,
    "bench/b-pet": pet, "bench/b-trs80": trs80, "bench/b-ti994": ti994,
}


def main(root, only=None):
    for name, fn in ICONS.items():
        if only and name not in only:
            continue
        save_small(cap_colours(fn(), 64), os.path.join(root, f"{name}.png"))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "public", "icons"))
