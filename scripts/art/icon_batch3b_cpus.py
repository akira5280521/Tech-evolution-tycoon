"""Icon batch 3b, CPUs part A (owner, Dec 8, 2026): the 1974-1992 bench CPUs
and the four maths coprocessors, redrawn with no text to the quality target
and the per-item photo rule in docs/game-rules.md (Art). One real chip per
part id; the package, size and finish follow that chip. Sources: datasheets
and package lists (cpu-collection.de package table, WikiChip, the pc-hardware
FAQ chip list, Wikipedia's 68000-series table, CPU Shack chip pages) and
seller photos. "Flag" marks a colour or finish that no source confirmed; the
batch PR lists them.

Part A
- c-8080 (1974): C8080A, side-brazed ceramic DIP40 in the darker
  violet-grey ceramic, gold lid, gold leads. Flag: ceramic body tint.
- c-6800 (1974): MC6800, ceramic DIP40 with gold lid. Flag: body tint.
- c-6502 (1975): the 1975 ceramic "MCS" 6502, white ceramic DIP40, plain top.
- c-z80 (1976): Z80, black plastic DIP40, tinned leads.
- c-tms9900 (1976): TMS9900, 64-pin 0.9 in wide ceramic DIP, gold-plated
  pins, gold lid. Flag: body colour (white ceramic was the rare one, so it
  is drawn dark).
- c-8086 (1978): 8086, side-brazed ceramic DIP40, gold lid.
- c-6809 (1978): MC6809, black plastic DIP40, drawn in a turned-pin socket
  so it reads apart from the Z80. Flag: package (ceramic also existed).
- c-8088 (1979): 8088 as in the IBM PC, CERDIP40: two dark ceramic halves
  with the glass seal line, no lid. Flag: tint.
- c-68000 (1979): MC68000, white ceramic DIP64 with the gold cover.
- c-286 (1982): 80286 in the 68-pin plastic chip carrier (PLCC), in its
  socket on the board. Flag: the same part also came as a ceramic PGA.
- c-6510 (1982): 6510 (Commodore 64), plastic DIP40 on a strip of the green
  board. Flag: plastic colour.
- c-v20 (1982): NEC V20, black plastic DIP40, drawn sitting in a DIP socket:
  it was sold as a drop-in swap for the 8088.
- c-386sx (1988): 386SX in the 100-pin plastic quad flat pack.
- c-386 (1985): 386DX, 132-pin ceramic PGA, cavity down (plain ceramic top),
  in a black PGA socket on the board.
- c-68020 (1984): MC68020, 114-pin ceramic PGA with the gold top.
- c-65c816 (1984): W65C816 in a 44-pin PLCC. Flag: the Apple IIGS part's
  package not confirmed.
- c-8502 (1985): 8502 (Commodore 128), black plastic DIP40 with a small
  stick-on heatsink. Flag: heatsink fitted on some boards only.
- c-arm2 (1986): ARM2 (VLSI VL86C010), 84-pin plastic PLCC.
- c-68030 (1987): MC68030, 128-pin ceramic PGA with its gold lid.
- c-486 (1989): i486DX, 168-pin ceramic PGA (A80486DX), plain top, in a
  cream zero-force socket with its lever. Flag: early 1989 boards used
  plain sockets; the lever socket came a little later.
- c-68040 (1990): MC68040, 179-pin ceramic PGA, cavity down, larger than
  the 486. Flag: top finish.
- c-am386 (1991): Am386DX-40 in its common 132-pin plastic quad flat pack.
- c-486sx (1991): 486SX in the plastic quad flat pack (KU80486SX).
- c-cx486dlc (1992): Cx486DLC, 132-pin ceramic PGA (the 386 socket), drawn
  on its pin side tilted up to show the 386-style pin rows.
- c-486dx2 (1992): 486DX2-66, 168-pin ceramic PGA with the black finned
  heatsink many shipped with.
- f-8087 (1980): 8087, 40-pin CERDIP. Flag: tint.
- f-287 (1983): 80287, 40-pin CERDIP with gold lid variant. Flag: tint.
- f-387 (1987): 80387DX, 68-pin two-row ceramic PGA (small square).
- f-fasmath (1989): Cyrix FasMath 83D87, 68-pin ceramic PGA, darker body.
  Flag: body colour.

Usage: python3 scripts/art/icon_batch3b_cpus.py [public/icons]
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from icon_batch0 import R, Icon  # noqa: E402
from icon_batch1 import box3, cap_colours, dip_package, ellipse, finish, floor_shadow  # noqa: E402
import icon_batch2  # noqa: E402,F401
import icon_batch3  # noqa: E402,F401
import icon_batch3c  # noqa: E402,F401  (black, keycap ramps)
from shrink_icons import save_small  # noqa: E402

R.update({
    "cerdip": [(24, 20, 34), (44, 38, 58), (70, 62, 88), (100, 92, 118), (138, 130, 152), (182, 176, 192)],
    "brownp": [(18, 12, 10), (34, 24, 20), (54, 40, 32), (80, 62, 50), (112, 92, 76)],
    "plastic": [(10, 10, 14), (20, 20, 28), (34, 34, 44), (52, 52, 66), (78, 78, 96), (116, 116, 134)],
})


# ---------------------------------------------------------------- pieces
def gold_lid(ic, x0, y0, w, k0, k1, off=0):
    """A gold lid on a package top whose face runs back up and to the right."""
    for k in range(k0, k1):
        for xx in range(x0 + k + off, x0 + k + off + w):
            s = 3 if k > k0 + 1 else 4
            if xx == x0 + k + off:
                s = 4
            if k == k0 or xx == x0 + k + off + w - 1:
                s = 1
            ic.put(xx, y0 - 1 - k, "gold", s)
    for t in range(4):                      # shine band
        ic.put(x0 + off + k0 + 5 + t, y0 - 1 - k0 - 2 - t, "gold", 4)


def gold_leads(ic, y_from):
    for (x, y), c in list(ic.p.items()):
        if c in R["steel"] and y > y_from:
            ic.put(x, y, "gold", min(4, max(1, R["steel"].index(c) - 1)))


def dip(ic, pins, body, base, L=84, D=22, x0=None, y0=80, lid=None, gold=False, seal=None):
    x0 = x0 if x0 is not None else (128 - L - D) // 2
    dip_package(ic, x0, y0, L, D, pins, body, base)
    for p in range(pins // 2):                  # bright lead roots where they leave the body
        lx = int(x0 + 5 + p * ((L - 10) / (pins // 2 - 1)))
        ic.put(lx, y0 + 6, "alu", 5)
        ic.put(lx + 1, y0 + 15, "alu", 3 if p % 2 else 4)   # solder-dipped tips catch the light unevenly
        ic.put(lx, y0 + 16, "alu", 2)
    if body in ("plastic", "brownp", "black"):  # the two round ejector-pin marks of a moulded body
        for fx in (0.22, 0.78):
            cx = x0 + int(L * fx) + D // 2
            ellipse(ic, cx, y0 - D // 2, 3, 2, body, base - 1, shade=False)
            ic.put(cx - 1, y0 - D // 2 + 1, body, base + 1)
    if seal:
        for x in range(x0, x0 + L):
            ic.put(x, y0 + 3, seal, 3)
        for k in range(D):
            ic.put(x0 + L + k, y0 + 3 - k, seal, 2)
    if lid:
        lw = lid
        gold_lid(ic, x0 + (L - lw) // 2 - D // 4, y0, lw, 4, D - 4)
    if gold:
        gold_leads(ic, y0 - D)
    return x0


def quad(ic, x0, y0, w, d, h, body, base, lead="steel", gull=True, pitch=3):
    """A square package with leads on all four sides (PLCC: J-leads tucked
    under; QFP: gull-wing leads out on the floor)."""
    # back leads first
    for p in range(3, w - 2, pitch):
        if gull:
            for t in range(3):
                ic.put(x0 + p + d, y0 - d - t + 1, lead, 2)
    box3(ic, x0, y0, w, h, d, body, base)
    for p in range(3, w - 2, pitch):           # front leads
        if gull:
            for t in range(4):
                ic.put(x0 + p, y0 + h + t - 1, lead, 4 if t == 0 else 3)
                ic.put(x0 + p + 1, y0 + h + t - 1, lead, 2)
        else:
            for yy in range(y0 + 1, y0 + h - 1):
                ic.put(x0 + p, yy, lead, 4 if yy == y0 + 1 else 3)
                ic.put(x0 + p + 1, yy, lead, 2)
    for k in range(2, d - 1, pitch):           # right-side leads
        if gull:
            for t in range(4):
                ic.put(x0 + w + k + t, y0 + h - 1 - k + (1 if t > 1 else 0), lead, 3)
        else:
            for yy in range(y0 - k + 1, y0 + h - k - 1):
                ic.put(x0 + w + k, yy, lead, 3 if yy == y0 - k + 1 else 2)
    ellipse(ic, x0 + 6 + 3, y0 - 5, 1.6, 1.2, body, base - 1, shade=False)   # pin-1 dot
    for p in range(3, w - 2, pitch * 2):        # tinned foot tips catch the light unevenly
        ic.put(x0 + p, y0 + h + (2 if gull else -2), "alu", 4)


def pga(ic, x0, y0, w, d, h, body, base, pin="gold", rows=3, pitch=3):
    """A pin grid array seen from above: a square slab, its pins standing
    under the front and right edges."""
    for r in range(rows):                       # pins under the right edge
        for k in range(2, d - 1, pitch):
            px = x0 + w + k - 2 - r * 3
            for t in range(5):
                ic.put(px, y0 + h - k + t, pin, 2 if t else 3)
    box3(ic, x0, y0, w, h, d, body, base)
    for r in range(rows):                       # pins under the front edge
        for p in range(2, w - 1, pitch):
            px = x0 + p + r
            for t in range(6 - r):
                ic.put(px, y0 + h + t, pin, 4 if t == 0 else (3 if r == 0 else 2))
    ic.put(x0 + 3, y0 - 3, body, base + 2)     # the pin-1 corner mark
    ic.put(x0 + 4, y0 - 3, body, base + 2)


def heatsink(ic, x0, y0, w, d, h, fins=7):
    """A black finned heatsink glued to a package top."""
    box3(ic, x0, y0, w, 3, d, "plastic", 2)
    for f in range(fins):
        fx = x0 + 2 + f * ((w - 4) // (fins - 1))
        box3(ic, fx, y0 - 3, 2, h, d - 2, "plastic", 3 if f % 2 else 2)


def board(ic, x0, y0, w, d, ramp="pcbg"):
    """A slab of circuit board under a soldered or socketed part, with traces."""
    box3(ic, x0, y0, w, 4, d, ramp, 2)
    for k in range(3, d - 2, 5):
        for xx in range(x0 + k + 2, x0 + w + k - 2):
            if (xx * 3 + k) % 11 < 6:
                ic.put(xx, y0 - 1 - k, ramp, 4)
    for k in range(4, d - 3, 9):                 # vias
        for xx in range(x0 + k + 6, x0 + w + k - 6, 13):
            ic.put(xx, y0 - 1 - k, "gold", 3)


def plcc_socket(ic, x0, y0, w, d):
    box3(ic, x0 - 4, y0 + 4, w + 8, 6, d + 6, "brownp", 3)


def socket(ic, x0, y0, L, D):
    """A plain dual-row DIP socket on the floor, a little longer than the chip."""
    box3(ic, x0 - 3, y0 + 8, L + 6, 4, D + 4, "plastic", 2)
    for p in range(0, L, 4):
        ic.put(x0 + p, y0 + 9, "steel", 4)


# ---------------------------------------------------------------- the chips
def c8080():
    ic = Icon(); floor_shadow(ic, 64, 96, 54, 8)
    dip(ic, 40, "cerdip", 4, lid=26, gold=True)
    return finish(ic)


def c6800():
    ic = Icon(); floor_shadow(ic, 64, 96, 54, 8)
    dip(ic, 40, "ceram", 4, L=82, D=24, lid=22, gold=True)
    return finish(ic)


def c6502():
    ic = Icon(); floor_shadow(ic, 64, 96, 54, 8)
    dip(ic, 40, "ceram", 4, L=84, D=22)
    return finish(ic)


def cz80():
    ic = Icon(); floor_shadow(ic, 64, 96, 54, 8)
    dip(ic, 40, "plastic", 3)
    return finish(ic)


def ctms9900():
    ic = Icon(); floor_shadow(ic, 64, 100, 60, 9)
    dip(ic, 64, "case", 3, L=104, D=30, x0=4, y0=84, lid=30, gold=True)
    return finish(ic)


def c8086():
    ic = Icon(); floor_shadow(ic, 64, 96, 54, 8)
    dip(ic, 40, "ceram", 2, L=84, D=24, lid=30, gold=True, seal="case")
    return finish(ic)


def c6809():
    ic = Icon(); floor_shadow(ic, 64, 98, 58, 8)
    x0 = (128 - 84 - 22) // 2
    socket(ic, x0, 80, 84, 22)
    dip(ic, 40, "plastic", 3, x0=x0, y0=78)
    return finish(ic)


def c8088():
    ic = Icon(); floor_shadow(ic, 64, 96, 54, 8)
    dip(ic, 40, "cerdip", 3, seal="glassb")
    return finish(ic)


def c68000():
    ic = Icon(); floor_shadow(ic, 64, 100, 60, 9)
    dip(ic, 64, "ceram", 4, L=106, D=28, x0=4, y0=84, lid=34, gold=True)
    return finish(ic)


def c286():
    ic = Icon(); floor_shadow(ic, 64, 96, 46, 8)
    board(ic, 6, 98, 96, 46)
    plcc_socket(ic, 26, 84, 56, 40)
    quad(ic, 26, 84, 56, 40, 8, "plastic", 3, gull=False)
    return finish(ic)


def c6510():
    ic = Icon(); floor_shadow(ic, 64, 100, 60, 8)
    box3(ic, 4, 92, 104, 4, 30, "pcbg", 2)           # a strip of the board
    for k in range(3, 28, 6):
        for xx in range(8 + k, 104 + k):
            if (xx + k) % 9 < 5:
                ic.put(xx, 91 - k, "pcbg", 4)
    dip(ic, 40, "brownp", 3, x0=12, y0=78)
    return finish(ic)


def cv20():
    ic = Icon(); floor_shadow(ic, 64, 98, 58, 8)
    x0 = (128 - 84 - 22) // 2
    box3(ic, x0 - 4, 90, 92, 5, 30, "beige", 3)      # the 8088's DIP socket
    for p in range(0, 84, 4):
        ic.put(x0 + p, 91, "gold", 3)
    dip(ic, 40, "plastic", 2, x0=x0, y0=76)
    return finish(ic)


def c386sx():
    ic = Icon(); floor_shadow(ic, 64, 96, 50, 8)
    board(ic, 6, 96, 100, 48)
    quad(ic, 22, 84, 60, 40, 4, "plastic", 3, gull=True)
    return finish(ic)


def c386():
    ic = Icon(); floor_shadow(ic, 64, 100, 52, 8)
    board(ic, 4, 98, 100, 48)
    box3(ic, 14, 90, 74, 5, 46, "black", 3)            # the black PGA socket
    pga(ic, 18, 82, 66, 40, 5, "ceram", 3, rows=3)
    return finish(ic)


def c68020():
    ic = Icon(); floor_shadow(ic, 64, 100, 50, 8)
    pga(ic, 22, 82, 60, 36, 5, "ceram", 3, rows=3)
    gold_lid(ic, 22 + 14, 82, 32, 7, 30)
    return finish(ic)


def c65c816():
    ic = Icon(); floor_shadow(ic, 64, 96, 42, 8)
    board(ic, 8, 98, 92, 46, "pcbb")
    plcc_socket(ic, 32, 84, 44, 32)
    quad(ic, 32, 84, 44, 32, 8, "plastic", 3, gull=False, pitch=4)
    return finish(ic)


def c8502():
    ic = Icon(); floor_shadow(ic, 64, 96, 54, 8)
    x0 = dip(ic, 40, "plastic", 3)
    heatsink(ic, x0 + 24, 79 - 4, 36, 16, 6, fins=6)
    return finish(ic)


def carm2():
    ic = Icon(); floor_shadow(ic, 64, 98, 50, 8)
    board(ic, 4, 100, 100, 50, "pcbb")
    quad(ic, 22, 88, 64, 44, 8, "plastic", 3, gull=False)
    return finish(ic)


def c68030():
    ic = Icon(); floor_shadow(ic, 64, 100, 54, 8)
    pga(ic, 18, 84, 64, 40, 5, "ceram", 2, rows=4)
    gold_lid(ic, 18 + 18, 84, 26, 10, 30)
    return finish(ic)


def c486():
    ic = Icon(); floor_shadow(ic, 64, 102, 56, 8)
    board(ic, 2, 100, 104, 54)
    box3(ic, 8, 96, 84, 6, 50, "white", 3)               # the cream zero-force socket
    for k in range(2, 48):
        ic.put(8 + 84 + k - 1, 96 - k + 3, "steel", 5)    # its lever along the right side
    pga(ic, 14, 88, 72, 44, 5, "ceram", 4, rows=4)
    return finish(ic)


def c68040():
    ic = Icon(); floor_shadow(ic, 64, 104, 60, 8)
    pga(ic, 8, 90, 80, 50, 6, "ceram", 2, rows=5)
    for k in range(3, 7):                               # gold pin-1 index triangle
        for xx in range(8 + k + 2, 8 + k + 9 - k):
            ic.put(xx, 90 - 1 - k, "gold", 3)
    return finish(ic)


def cam386():
    ic = Icon(); floor_shadow(ic, 64, 96, 50, 8)
    board(ic, 6, 98, 100, 48)
    quad(ic, 22, 86, 62, 42, 5, "case", 3, gull=True)
    return finish(ic)


def c486sx():
    ic = Icon(); floor_shadow(ic, 64, 98, 54, 8)
    board(ic, 2, 100, 104, 54, "pcbb")
    quad(ic, 18, 88, 68, 46, 4, "plastic", 2, gull=True, pitch=2)
    return finish(ic)


def ccx486dlc():
    """Seen on its pin side: the 386-pattern rows of pins standing up."""
    ic = Icon(); floor_shadow(ic, 64, 98, 52, 8)
    x0, y0, w, d = 18, 84, 66, 40
    box3(ic, x0, y0, w, 5, d, "ceram", 2)
    for k in range(10, d - 10):                           # the gold cavity lid in the middle of the pin side
        for xx in range(x0 + k + 22, x0 + k + w - 22):
            ic.put(xx, y0 - 1 - k, "gold", 3 if k > 11 else 4)
    for r in range(3):                                  # outer rows of pins, inset 2
        for k in range(2 + r * 4, d - 2 - r * 4, 3):
            for p in (2 + r * 4, w - 3 - r * 4):
                for t in range(5):
                    ic.put(x0 + p + k, y0 - 1 - k - t, "gold", 4 if t == 4 else 3 - (t > 2))
        for p in range(2 + r * 4, w - 2 - r * 4, 3):
            for k in (2 + r * 4, d - 3 - r * 4):
                for t in range(5):
                    ic.put(x0 + p + k, y0 - 1 - k - t, "gold", 4 if t == 4 else 3 - (t > 2))
    return finish(ic)


def c486dx2():
    ic = Icon(); floor_shadow(ic, 64, 102, 56, 8)
    pga(ic, 14, 90, 72, 44, 5, "ceram", 4, rows=4)
    heatsink(ic, 20, 89 - 6, 60, 36, 12, fins=9)
    return finish(ic)


def f8087():
    ic = Icon(); floor_shadow(ic, 64, 96, 54, 8)
    dip(ic, 40, "cerdip", 4, seal="glassb", gold=True)
    return finish(ic)


def f287():
    ic = Icon(); floor_shadow(ic, 64, 96, 54, 8)
    dip(ic, 40, "cerdip", 2, lid=20, seal="glassb")
    return finish(ic)


def f387():
    ic = Icon(); floor_shadow(ic, 64, 96, 40, 8)
    board(ic, 10, 98, 84, 40)
    pga(ic, 34, 86, 40, 26, 5, "ceram", 3, rows=2)
    return finish(ic)


def ffasmath():
    ic = Icon(); floor_shadow(ic, 64, 96, 40, 8)
    board(ic, 10, 98, 84, 40, "pcbb")
    pga(ic, 34, 86, 40, 26, 5, "case", 3, rows=2)
    return finish(ic)


ICONS = {
    "bench/c-8080": c8080, "bench/c-6800": c6800, "bench/c-6502": c6502,
    "bench/c-z80": cz80, "bench/c-tms9900": ctms9900, "bench/c-8086": c8086,
    "bench/c-6809": c6809, "bench/c-8088": c8088, "bench/c-68000": c68000,
    "bench/c-286": c286, "bench/c-6510": c6510, "bench/c-v20": cv20,
    "bench/c-386sx": c386sx, "bench/c-386": c386, "bench/c-68020": c68020,
    "bench/c-65c816": c65c816, "bench/c-8502": c8502, "bench/c-arm2": carm2,
    "bench/c-68030": c68030, "bench/c-486": c486, "bench/c-68040": c68040,
    "bench/c-am386": cam386, "bench/c-486sx": c486sx, "bench/c-cx486dlc": ccx486dlc,
    "bench/c-486dx2": c486dx2,
    "bench/f-8087": f8087, "bench/f-287": f287, "bench/f-387": f387, "bench/f-fasmath": ffasmath,
}


def main(root, only=None):
    for name, fn in ICONS.items():
        if only and name not in only:
            continue
        save_small(cap_colours(fn()), os.path.join(root, f"{name}.png"))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "public", "icons"))
