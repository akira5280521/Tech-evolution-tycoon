"""Icon batch 3c (owner, Dec 8, 2026): the five museum keyboards and mice and
the three multi-card bridges whose names went parody the same day, redrawn
with no text to the quality target and photo-colour rule in
docs/game-rules.md (Art). Each icon follows one real model, colours checked
against photos and reviews of that model:

- museum/kb-blackwidow: "Lazer Redback" (2010), after the 2010 BlackWidow:
  full-size black case, black keycaps, the column of five macro keys on the
  left, no backlight on the base model (the Ultimate's was blue), small
  status lights top right.
- museum/kb-magic: "Orchard Wonder Keyboard" (2015), after the 2015 Magic
  Keyboard (A1644): compact, no number pad, a thin silver aluminium wedge
  with white keys and the charging port at the back.
- museum/ms-deathadder: "Lazer DoomAdder" (2006), after the 2006 DeathAdder:
  matte black right-handed shell, two thumb buttons on the left, the wheel
  and a palm light glowing blue (a plain glow here, no emblem).
- museum/ms-mouseman: "Logiclick MouseMarshal" (1990), after the 1990
  MouseMan: a right-handed sculpted ball mouse with three buttons, pale grey
  shell and darker grey buttons, cord at the front.
- museum/ms-superlight: "Logiclick G Pro X Featherweight" (2020), after the
  2020 PRO X SUPERLIGHT: a small symmetrical wireless shell with no lights
  and no cord, in white (it launched in black and white).
- bench/br-sli: "Raster Duet bridge" (2004): the small rigid green board
  with a connector at each end that came with 2004 two-card boards.
- bench/br-cf: "Artix CrossFlame bridge" (2006): the X1950 Pro's internal
  bridge, a flexible strip between two connectors, a little wider than the
  2004 one. Its exact colour was not confirmed from photos: drawn as a dark
  flex strip with copper lines.
- bench/br-hbsli: "Raster Duet HB bridge" (2016): the rigid high-bandwidth
  bridge: black metal case with a bright trim and a green light that comes
  on with two cards linked.

Usage: python3 scripts/art/icon_batch3c.py [public/icons]
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from icon_batch0 import R, Icon  # noqa: E402
from icon_batch1 import box3, cap_colours, ellipse, finish, floor_shadow  # noqa: E402
import icon_batch2  # noqa: E402,F401  (ramps: white, pblue, foam ...)
from icon_batch3 import PARTS_GROUND, underglow  # noqa: E402  (also its ramps: silver, cloth, offwhite, ruby)
from shrink_icons import save_small  # noqa: E402

R.update({
    "black": [(6, 6, 10), (14, 14, 20), (24, 24, 32), (38, 38, 50), (58, 58, 74), (90, 92, 110)],
    "blueglow": [(10, 30, 90), (24, 70, 190), (60, 130, 245), (150, 200, 255), (220, 240, 255)],
    "keycap": [(12, 12, 18), (26, 26, 36), (42, 42, 56), (62, 62, 80), (90, 90, 110), (132, 134, 154)],
    "flex": [(20, 16, 18), (36, 30, 30), (58, 48, 44), (92, 74, 58), (150, 118, 76)],
})


# ---------------------------------------------------------------- keyboards
def keyboard(ic, x, y, w, d, h, body, key, cols, rows=6, lights=None, gaps=(), space=(4, 11),
             cap_h=2, lip=None):
    """A keyboard seen from the front and above, no skew: the deck (d pixels
    deep) above a front lip h pixels tall, rows of caps on the deck. Each cap
    has a lit top and a darker front face cap_h pixels tall; the key light
    falls off from left to right."""
    for yy in range(y - d, y):                   # deck, lighter at the back edge
        for xx in range(x, x + w):
            st = 4 if yy == y - d else (3 if xx < x + w * 0.33 else 2)
            if xx > x + w * 0.66:
                st = 1 if yy != y - d else 3
            ic.put(xx, yy, body, st)
    for yy in range(y, y + h):                   # front lip
        for xx in range(x, x + w):
            ic.put(xx, yy, lip or body, 4 if yy == y else (1 if yy == y + h - 1 else 2))
    pitch = (w - 6) / (cols + len(gaps) * 0.5)
    rh = (d - 4) / rows
    for r in range(rows):
        ky = int(y - d + 3 + r * rh)
        c_pos = 0.0
        for c in range(cols):
            if c in gaps:
                c_pos += 0.5
            kx = int(x + 3 + c_pos * pitch)
            c_pos += 1
            kw = max(2, int(pitch) - 1)
            if r == rows - 1 and space[0] < c < cols - space[1]:
                continue
            light = 1 if kx < x + w * 0.33 else (0 if kx < x + w * 0.66 else -1)
            th = max(2, int(rh) - cap_h - 1)
            for yy in range(ky, ky + th):          # cap top
                for xx in range(kx, kx + kw):
                    st = 4 + light if yy == ky else 3 + light
                    if xx == kx:
                        st += 1
                    if xx == kx + kw - 1:
                        st -= 1
                    ic.put(xx, yy, key, st)
            for yy in range(ky + th, ky + th + cap_h):   # cap front face
                for xx in range(kx, kx + kw):
                    ic.put(xx, yy, key, 2 + light if yy == ky + th else 1 + (light > 0))
    r = rows - 1                                 # the space bar
    ky = int(y - d + 3 + r * rh)
    a = int(x + 3 + (space[0] + 1) * pitch)
    b2 = int(x + 3 + (cols - space[1] + len(gaps) * 0.5) * pitch) - 1
    th = max(2, int(rh) - cap_h - 1)
    for yy in range(ky, ky + th):
        for xx in range(a, b2):
            ic.put(xx, yy, key, 4 if yy == ky else 3)
    for yy in range(ky + th, ky + th + cap_h):
        for xx in range(a, b2):
            ic.put(xx, yy, key, 1)
    if lights:
        for k in range(3):
            lx = x + w - 20 + k * 6
            ic.put(lx, y - d + 1, lights, 3)
            ic.put(lx + 1, y - d + 1, lights, 2)


def kb_blackwidow():
    ic = Icon()
    floor_shadow(ic, 66, 100, 62, 7)
    for i in range(60):                          # braided cable out of the back
        t = i / 60
        cx, cy = 80 + t * 20 + math.sin(t * 5) * 3, 38 - t * 30
        ic.put(cx, cy, "keycap", 5 if i % 3 == 0 else 3)
        ic.put(cx + 1, cy, "keycap", 2)
    # full size with the macro column, gaps before the F-row blocks, nav and number pad
    keyboard(ic, 4, 88, 120, 50, 7, "black", "keycap", 23, rows=6, lights="blueglow",
             gaps=(1, 16, 19), space=(5, 11), cap_h=2, lip="case")
    for k in range(2):                           # audio and USB pass-through on the right end
        for yy in range(90, 93):
            ic.put(118 - k * 7, yy, "steel", 4 if yy == 90 else 2)
            ic.put(119 - k * 7, yy, "steel", 3)
    return finish(ic)


def kb_magic():
    ic = Icon()
    floor_shadow(ic, 64, 98, 58, 6)
    # compact (no number pad), a thin wedge: low front, 15 key columns
    keyboard(ic, 8, 88, 112, 44, 3, "silver", "white", 15, rows=6, gaps=(), space=(3, 4), cap_h=1)
    for k in range(6):                            # the charging port in the back edge, right
        ic.put(100 + k, 44, "black", 1)
    return finish(ic)


# ---------------------------------------------------------------- mice
def mouse_body(ic, shell, top_y, bot_y, half_fn, lean_fn, shade_fn):
    body = set()
    for y in range(top_y, bot_y):
        t = (y - top_y) / (bot_y - top_y)
        half, c = half_fn(t), 64 + lean_fn(t)
        for x in range(int(c - half), int(c + half) + 1):
            u = (x - c) / max(1, half)
            m, s = shade_fn(u, t, y)
            ic.put(x, y, m or shell, s)
            body.add((x, y))
    return body


def pad(ic):
    for y in range(86, 112):
        off = (112 - y) // 2
        for x in range(14 + off, 116 - off // 2):
            ic.put(x, y, "cloth", 2 if y > 87 else 3)


def cord(ic, ramp, s=1):
    for i in range(60):
        t = i / 60
        cx = 64 + math.sin(t * 3.2) * 10
        cy = 30 - t * 26
        ic.put(cx, cy, ramp, s)
        ic.put(cx + 1, cy, ramp, s - 1)


def base_shade(u, t, y, top_y=30):
    s = 4 if u < -0.45 else (3 if u < 0.1 else (2 if u < 0.6 else 1))
    if y < top_y + 4:
        s += 1
    return None, s


def ms_deathadder():
    ic = Icon()
    floor_shadow(ic, 64, 104, 46, 7)
    pad(ic)
    cord(ic, "case", 4)

    def half(t):  # long right-handed body, wider at the palm
        return 19 + 9 * math.sin(min(1.0, t * 1.1) * math.pi / 2) - 7 * max(0, t - 0.85) / 0.15

    def lean(t):
        return 3 * math.sin(t * math.pi)            # hump leans to the right hand

    def shade(u, t, y):
        s = 4 if u < -0.45 else (3 if u < 0.05 else (2 if u < 0.55 else 1))
        if y < 33:
            s += 1
        return None, s
    mouse_body(ic, "black", 28, 100, half, lean, shade)
    for y in range(30, 60):                          # button split
        ic.put(65, y, "black", 0)
    for x in range(42, 90):
        ic.put(x, 60 + int(((x - 65) / 26) ** 2 * 4), "black", 1)
    for y in range(36, 52):                          # the wheel, lit blue
        for x in range(62, 69):
            ic.put(x, y, "blueglow", 2 if y % 3 else 3)
    ic.put(63, 37, "blueglow", 4)
    for y in range(34, 90):                          # satin highlight down the left of the hump
        for x in range(50, 54):
            if (x + y) % 2 == 0 or x == 51:
                ic.put(x + int(3 * math.sin((y - 28) / 72 * math.pi)), y, "black", 5)
    ellipse(ic, 66, 80, 6, 5, "blueglow", 1, shade=False)   # palm light, a plain glow
    ellipse(ic, 66, 80, 3, 2.5, "blueglow", 3, shade=False)
    for y in range(58, 72):                          # two thumb buttons on the left flank
        ic.put(43, y, "black", 5 if y in (58, 65) else 4)
        ic.put(44, y, "black", 3)
    return finish(ic)


def ms_mouseman():
    ic = Icon()
    floor_shadow(ic, 64, 104, 46, 7)
    pad(ic)
    cord(ic, "offwhite", 2)
    ellipse(ic, 64, 101, 9, 3, "cloth", 0, shade=False)     # the ball's shadow

    def half(t):  # sculpted for the right hand: broad, a thumb scoop on the left
        return 24 + 7 * math.sin(min(1.0, t * 1.5) * math.pi / 2) - 5 * max(0, t - 0.8) / 0.2

    def lean(t):
        return 4 * t

    def shade(u, t, y):
        m, s = base_shade(u, t, y)
        if y < 52:                                      # three darker grey buttons
            m = "steel"
            s = 3 if u < -0.3 else (2 if u < 0.4 else 1)
        if -0.95 < u < -0.7 and 58 < y < 80:
            s = 1                                       # thumb scoop
        return m, s
    mouse_body(ic, "offwhite", 30, 100, half, lean, shade)
    for x0 in (-11, 11):                                # splits between the three buttons
        for y in range(30, 52):
            ic.put(64 + x0 + int(4 * (y - 30) / 70 * 2), y, "steel", 0)
    for x in range(38, 92):
        ic.put(x, 52, "steel", 0)
    return finish(ic)


def ms_superlight():
    ic = Icon()
    floor_shadow(ic, 64, 104, 42, 7)
    pad(ic)

    def half(t):  # small and symmetrical, no cord
        return 18 + 7 * math.sin(min(1.0, t * 1.3) * math.pi / 2) - 6 * max(0, t - 0.82) / 0.18

    def shade(u, t, y):
        s = 4 if u < -0.45 else (3 if u < 0.1 else (2 if u < 0.6 else 1))
        if y < 40:
            s += 1
        return None, s
    mouse_body(ic, "white", 36, 100, half, lambda t: 0, shade)
    for y in range(37, 64):
        ic.put(64, y, "white", 1)
    for x in range(44, 85):
        ic.put(x, 64 + int(((x - 64) / 22) ** 2 * 3), "white", 2)
    for y in range(42, 54):                           # dark rubber wheel, no light
        for x in range(62, 67):
            ic.put(x, y, "black", 3 if y % 3 else 2)
    ic.put(63, 43, "black", 5)
    for y in range(62, 72):                           # two side buttons, left flank
        ic.put(46, y, "white", 1 if y != 66 else 0)
    return finish(ic)


# ---------------------------------------------------------------- bridges
def connectors(ic, xs, top, depth=12, width=24):
    for cx0 in xs:
        for yy in range(top, top + depth):
            for xx in range(cx0, cx0 + width):
                ic.put(xx, yy, "chip", 2 if xx < cx0 + 2 else (1 if xx > cx0 + width - 3 else 0))
        for xx in range(cx0 + 2, cx0 + width - 2):
            for yy in range(top + depth, top + depth + 5):
                ic.put(xx, yy, "gold", 4 if xx % 2 else 2)


def br_sli():
    ic = Icon()
    floor_shadow(ic, 64, 108, 54, 6)
    box3(ic, 10, 70, 90, 6, 22, "pcbg", 3)            # the small rigid green board
    for k in range(2, 20, 3):                         # traces along the top
        for xx in range(14 + k, 96 + k, 1):
            if (xx + k) % 7 < 4:
                ic.put(xx, 69 - k, "pcbg", 4)
    for x0 in (20, 76):                               # solder rows of the two connectors, seen through
        for k in range(4, 18, 2):
            ic.put(x0 + k, 68 - k, "gold", 3)
    connectors(ic, (16, 72), 76)
    return finish(ic, ground=PARTS_GROUND)


def br_cf():
    ic = Icon()
    floor_shadow(ic, 64, 108, 56, 6)
    connectors(ic, (8, 90), 78, depth=12, width=26)
    for x0 in (8, 90):                                # connector housings stand up a little
        box3(ic, x0, 78, 26, 4, 8, "chip", 2)
    # the flexible strip, bowed a little between them
    for i in range(0, 161):
        t = i / 160
        x = 26 + t * 74
        y = 76 - math.sin(t * math.pi) * 14
        for k in range(12):                            # strip width, seen going back
            st = 4 if k == 0 else (3 if k < 3 else (2 if k < 9 else 1))
            if t > 0.55:
                st = max(1, st - 1)                     # turning away from the light
            ic.put(x + k * 0.7, y - k * 0.7, "flex", st)
        if i % 3 == 0:
            ic.put(x + 4, y - 3, "flex", 4)            # copper lines inside the strip
            ic.put(x + 7, y - 5, "flex", 4)
    return finish(ic, ground=PARTS_GROUND)


def br_hbsli():
    ic = Icon()
    floor_shadow(ic, 64, 108, 58, 6)
    x, y, w, h, d = 6, 66, 98, 14, 22
    box3(ic, x, y, w, h, d, "black", 3)
    for xx in range(x, x + w):                         # bright trim along the front-top edge
        ic.put(xx, y, "silver", 5)
        ic.put(xx, y + h - 1, "silver", 2)
    for k in range(d):
        ic.put(x + w + k, y - k, "silver", 4)
    for k in range(3, d - 3):                          # brushed top
        for xx in range(x + k + 2, x + w + k - 2):
            if k % 3 == 0 and (xx * 5 + k) % 9 < 5:
                ic.put(xx, y - 1 - k, "black", 5)
    for xx in range(x + 30, x + w - 30):               # the green light, on
        for yy in (y + 6, y + 7):
            ic.put(xx, yy, "lime", 3 if yy == y + 6 else 2)
    connectors(ic, (x + 6, x + w - 30), y + h)
    return finish(ic, ground=PARTS_GROUND)


ICONS = {
    "museum/kb-blackwidow": kb_blackwidow,
    "museum/kb-magic": kb_magic,
    "museum/ms-deathadder": ms_deathadder,
    "museum/ms-mouseman": ms_mouseman,
    "museum/ms-superlight": ms_superlight,
    "bench/br-sli": br_sli,
    "bench/br-cf": br_cf,
    "bench/br-hbsli": br_hbsli,
}


def main(root):
    for name, fn in ICONS.items():
        save_small(cap_colours(fn()), os.path.join(root, f"{name}.png"))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "public", "icons"))
