#!/usr/bin/env python3
"""Flat front sprites of the two whole-computer Macs that have no case part.

The PC Build Bench room shows the case the player built with
(scripts/art/bench_case_fronts.py). The Orchard iMac (b-imac, 1998 Bondi Blue)
and the Orchard Power Macintosh 6100 (b-pm6100, 1994 pizza-box) are boards
with a built-in case, so they had nothing to show on the desk.

Both sprites are hand-drawn in Python from reference photos (no Retro
Diffusion), then area-averaged down to room size. The iMac silhouette, corner
radius, bowed edges and Bondi CD trim match the Dec 2, 2026 approved front
(next-five-5). The 6100 layout is measured on a straight-on 6100/66 front;
the badge reads 6100/60 to match the game's 60 MHz 1994 model.

Run from the repo root: python3 scripts/art/bench_mac_fronts.py
Prints the CASE_FRONTS entries for src/lib/rooms/benchCases.js.
"""
from __future__ import annotations

import math
import os
from collections import deque

import numpy as np
from PIL import Image

OUT = "public/rooms/bench/sprites/cases"
# Room units (the room is 360x200; the desk top is y=112). Width is capped so
# the sprite stays in the same desk slot as the other fronts (x in 60..190).
# iMac: nearly square all-in-one, a little shorter than a mid-tower.
# 6100: pizza-box, photo width/height including feet is about 5:1; 124x26 is
# 4.77, close to Apple's 15.3 x 3.23 in (4.74) and inside the 124 px cap.
SIZE = {"imac": (60, 60), "pm6100": (124, 26)}
SCALE = 8  # draw this many times larger, then BOX down
# Temporary backdrop used while drawing the iMac (punched out afterwards).
# Same grey as the approved museum picture, and not a colour used in the case.
IM_BG = (14, 14, 16, 255)

# --- tiny drawing canvas (transparent-friendly) -----------------------------


class C:
    def __init__(self, w, h, bg=(0, 0, 0, 0)):
        self.im = Image.new("RGBA", (w, h), bg)
        self.px = self.im.load()
        self.w, self.h, self.bg = w, h, bg

    def put(self, x, y, col):
        if 0 <= x < self.w and 0 <= y < self.h:
            if len(col) == 3:
                col = (*col, 255)
            self.px[x, y] = col

    def get(self, x, y):
        if 0 <= x < self.w and 0 <= y < self.h:
            return self.px[x, y]
        return self.bg

    def fill(self, x0, y0, x1, y1, col):
        for y in range(min(y0, y1), max(y0, y1)):
            for x in range(min(x0, x1), max(x0, x1)):
                self.put(x, y, col)

    def disc(self, cx, cy, r, col):
        for y in range(int(cy - r - 1), int(cy + r + 2)):
            for x in range(int(cx - r - 1), int(cx + r + 2)):
                if (x + 0.5 - cx) ** 2 + (y + 0.5 - cy) ** 2 <= r * r:
                    self.put(x, y, col)

    def save(self, path):
        self.im.save(path)


class M:
    def __init__(self, sc, ox, oy):
        self.sc, self.ox, self.oy = sc, ox, oy

    def x(self, v):
        return int(round(self.ox + v * self.sc))

    def y(self, v):
        return int(round(self.oy + v * self.sc))

    def r(self, x, y, w, h, mw=1, mh=1):
        X0, Y0 = self.x(x), self.y(y)
        X1, Y1 = max(X0 + mw, self.x(x + w)), max(Y0 + mh, self.y(y + h))
        return X0, Y0, X1, Y1


def fillm(c, m, x, y, w, h, col, mw=1, mh=1):
    X0, Y0, X1, Y1 = m.r(x, y, w, h, mw, mh)
    c.fill(X0, Y0, X1, Y1, col)
    return X0, Y0, X1, Y1


def rr(c, m, x, y, w, h, r, ramp, outline=None, bevel=True, bandcols=None, aa=False):
    X0, Y0, X1, Y1 = m.r(x, y, w, h, 2, 2)
    R = max(0.0, r * m.sc)
    for yy in range(Y0, Y1):
        for xx in range(X0, X1):
            dx = max(X0 + R - (xx + 0.5), 0, (xx + 0.5) - (X1 - R))
            dy = max(Y0 + R - (yy + 0.5), 0, (yy + 0.5) - (Y1 - R))
            if dx * dx + dy * dy > R * R + 0.2:
                continue
            col = ramp[1]
            if bandcols:
                col = bandcols[min(len(bandcols) - 1, (yy - Y0) * len(bandcols) // max(1, Y1 - Y0))]
            c.put(xx, yy, col)
    if (bevel or outline) and (X1 - X0) >= 5 and (Y1 - Y0) >= 5:
        for xx in range(X0, X1):
            for yy in range(Y0, Y1):
                if c.get(xx, yy)[:3] == c.bg[:3]:
                    continue
                up = c.get(xx, yy - 1)[:3] == c.bg[:3]
                lf = c.get(xx - 1, yy)[:3] == c.bg[:3]
                dn = c.get(xx, yy + 1)[:3] == c.bg[:3]
                rt = c.get(xx + 1, yy)[:3] == c.bg[:3]
                if outline and (up or lf or dn or rt):
                    c.put(xx, yy, outline)
                elif bevel and (up or lf):
                    c.put(xx, yy, ramp[2] if len(ramp) > 2 else ramp[1])
                elif bevel and (dn or rt):
                    c.put(xx, yy, ramp[0])
    if aa and (X1 - X0) >= 6 and (Y1 - Y0) >= 6:
        oc = outline if outline is not None else ramp[0]
        mid = tuple(int(round(oc[i] * 0.4 + ramp[1][i] * 0.6)) for i in range(3))
        bg = c.bg[:3]
        for yy in range(Y0 + 1, Y1 - 1):
            for xx in range(X0 + 1, X1 - 1):
                if c.get(xx, yy)[:3] in (bg, oc[:3] if outline else bg):
                    continue
                diag = sum(c.get(xx + dx, yy + dy)[:3] == bg for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)))
                ortho = sum(c.get(xx + dx, yy + dy)[:3] == bg for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0)))
                if diag == 1 and ortho == 0:
                    c.put(xx, yy, mid)
    return X0, Y0, X1, Y1


def ell(c, m, cx, cy, rx, ry, col):
    X, Y = m.ox + cx * m.sc, m.oy + cy * m.sc
    RX, RY = max(0.6, rx * m.sc), max(0.6, ry * m.sc)
    for yy in range(int(Y - RY - 1), int(Y + RY + 2)):
        for xx in range(int(X - RX - 1), int(X + RX + 2)):
            if ((xx + 0.5 - X) / RX) ** 2 + ((yy + 0.5 - Y) / RY) ** 2 <= 1.0:
                c.put(xx, yy, col)


def mesh(c, m, cx, cy, rx, ry, col, pitch=9):
    X, Y = m.ox + cx * m.sc, m.oy + cy * m.sc
    RX, RY = max(0.6, rx * m.sc), max(0.6, ry * m.sc)
    p = max(2, int(round(pitch * m.sc)))
    for yy in range(int(Y - RY), int(Y + RY) + 1, p):
        for xx in range(int(X - RX), int(X + RX) + 1, p):
            if RX and RY and ((xx - X) / RX) ** 2 + ((yy - Y) / RY) ** 2 <= 0.8:
                c.put(xx, yy, col)


def disc_part(c, m, cx, cy, r, ramp, ring=None):
    X, Y, R = m.ox + cx * m.sc, m.oy + cy * m.sc, max(1.0, r * m.sc)
    c.disc(X, Y, R, ramp[1])
    if R >= 2.5 and len(ramp) > 2:
        c.disc(X - 0.6, Y - 0.6, R * 0.55, ramp[2])


# --- 3x5 font for labels that must survive the downscale --------------------
FONT3 = {
    "0": ["111", "101", "101", "101", "111"],
    "1": ["010", "110", "010", "010", "111"],
    "2": ["111", "001", "111", "100", "111"],
    "3": ["111", "001", "111", "001", "111"],
    "4": ["101", "101", "111", "001", "001"],
    "5": ["111", "100", "111", "001", "111"],
    "6": ["111", "100", "111", "101", "111"],
    "7": ["111", "001", "010", "010", "010"],
    "8": ["111", "101", "111", "101", "111"],
    "9": ["111", "101", "111", "001", "111"],
    "/": ["001", "001", "010", "100", "100"],
    "P": ["111", "101", "111", "100", "100"],
    "O": ["111", "101", "101", "101", "111"],
    "W": ["101", "101", "101", "111", "101"],
    "E": ["111", "100", "111", "100", "111"],
    "R": ["111", "101", "111", "110", "101"],
    "C": ["111", "100", "100", "100", "111"],
    "M": ["101", "111", "111", "101", "101"],
    "A": ["010", "101", "111", "101", "101"],
    "N": ["110", "101", "101", "101", "101"],
    "T": ["111", "010", "010", "010", "010"],
    "I": ["111", "010", "010", "010", "111"],
    "S": ["111", "100", "111", "001", "111"],
    "H": ["101", "101", "111", "101", "101"],
    " ": ["000", "000", "000", "000", "000"],
}


def text3(c, x, y, s, col, scale=1, gap=1):
    x0 = x
    for ch in s:
        glyph = FONT3.get(ch, FONT3[" "])
        for j, row in enumerate(glyph):
            for i, bit in enumerate(row):
                if bit == "1":
                    for dy in range(scale):
                        for dx in range(scale):
                            c.put(x0 + i * scale + dx, y + j * scale + dy, col)
        x0 += (3 * scale) + gap


def text3_w(s, scale=1, gap=1):
    return len(s) * (3 * scale + gap) - gap


# --- downscale / punch / quantize ------------------------------------------

def punch_bg(im, bg=(14, 14, 16), tol=2):
    """Flood the backdrop from the border to transparent. Leaves enclosed dark glass alone."""
    arr = np.array(im)
    h, w = arr.shape[:2]
    seen = np.zeros((h, w), dtype=bool)
    q = deque()

    def near(x, y):
        p = arr[y, x]
        return (
            abs(int(p[0]) - bg[0]) <= tol
            and abs(int(p[1]) - bg[1]) <= tol
            and abs(int(p[2]) - bg[2]) <= tol
            and int(p[3]) > 0
        )

    for x in range(w):
        for y in (0, h - 1):
            if near(x, y):
                q.append((x, y))
                seen[y, x] = True
    for y in range(h):
        for x in (0, w - 1):
            if not seen[y, x] and near(x, y):
                q.append((x, y))
                seen[y, x] = True
    while q:
        x, y = q.popleft()
        arr[y, x] = (0, 0, 0, 0)
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nx, ny = x + dx, y + dy
            if 0 <= nx < w and 0 <= ny < h and not seen[ny, nx] and near(nx, ny):
                seen[ny, nx] = True
                q.append((nx, ny))
    return Image.fromarray(arr)


def content_bbox(im):
    arr = np.array(im)
    ys, xs = np.where(arr[..., 3] > 0)
    return int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1


def box_down(im, w, h):
    """Area-average to (w,h) with premultiplied alpha, then binary alpha."""
    a = np.array(im).astype(np.float32)
    alpha = a[..., 3:4] / 255.0
    a[..., :3] *= alpha
    small = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA").resize((w, h), Image.Resampling.BOX)
    b = np.array(small).astype(np.float32)
    al = b[..., 3:4]
    nz = al[..., 0] > 0
    with np.errstate(divide="ignore", invalid="ignore"):
        b[nz, :3] = np.clip(b[nz, :3] * 255.0 / al[nz, 0:1], 0, 255)
    out = np.zeros_like(b, dtype=np.uint8)
    opaque = al[..., 0] >= 96
    out[opaque, :3] = np.round(b[opaque, :3]).astype(np.uint8)
    out[opaque, 3] = 255
    return Image.fromarray(out, "RGBA")


def quantize_opaque(im, colors=24):
    arr = np.array(im)
    mask = arr[..., 3] > 0
    if mask.sum() == 0:
        return im
    rgb = Image.fromarray(arr[..., :3], "RGB").quantize(colors=colors, method=Image.Quantize.MEDIANCUT)
    pal = rgb.convert("RGB")
    out = arr.copy()
    p = np.array(pal)
    out[mask, :3] = p[mask]
    return Image.fromarray(out, "RGBA")


# --- iMac G3 (approved Dec 2, 2026 geometry) --------------------------------
# Measured on IMac_G3_blueberry_front.jpg (786x786). Bondi Blue tray-loading
# lower front inferred from the 1998 Bondi 3/4 photos + blueberry silhouette.

_IM_CX = 392.0
_IM_YBOT = 706.0
_IM_FR = 100.0
_IM_CL, _IM_RL = (4151.9, 488.4), 4104.1
_IM_CR = (2 * _IM_CX - _IM_CL[0], _IM_CL[1])
_IM_RR = _IM_RL
_IM_RT = 2886.1
_IM_CT = (_IM_CX, 45.8 + _IM_RT)
_IM_FTL = (161.67624714903695, 155.3366243730993)
_IM_FTR = (2 * _IM_CX - _IM_FTL[0], _IM_FTL[1])
_IM_FBL = (149.52732244984372, 606.0)
_IM_FBR = (2 * _IM_CX - _IM_FBL[0], _IM_FBL[1])
_IM_YTOP = 45.8
_IM_Y_TL_TOP = 55.678917340800126
_IM_Y_TL_SIDE = 147.0185659922672
_IM_Y_BL_SIDE = 608.9369895856747

IM_CASE = [(150, 160, 176), (204, 208, 218), (226, 230, 238), (242, 244, 248)]
IM_BANDS = [(226, 230, 238), (214, 218, 228), (206, 210, 220), (200, 205, 216), (206, 210, 220)]
IM_BEZ = [(120, 130, 146), (176, 184, 196), (204, 210, 220), (226, 230, 238)]
IM_TEAL = [(10, 96, 100), (22, 150, 150), (70, 196, 192), (150, 230, 224)]
IM_SCR = [(6, 8, 8), (16, 20, 18), (30, 36, 34)]


def _im_circ_xl(Cxy, R, y):
    d = R * R - (y - Cxy[1]) ** 2
    if d < 0:
        return None
    return Cxy[0] - math.sqrt(d)


def _im_circ_xr(Cxy, R, y):
    d = R * R - (y - Cxy[1]) ** 2
    if d < 0:
        return None
    return Cxy[0] + math.sqrt(d)


def imac_x_range(y):
    if y < _IM_YTOP - 0.51 or y > _IM_YBOT + 0.51:
        return None
    if y <= _IM_Y_TL_TOP:
        xl, xr = _im_circ_xl(_IM_CT, _IM_RT, y), _im_circ_xr(_IM_CT, _IM_RT, y)
    elif y <= _IM_Y_TL_SIDE:
        xl, xr = _im_circ_xl(_IM_FTL, _IM_FR, y), _im_circ_xr(_IM_FTR, _IM_FR, y)
    elif y < _IM_Y_BL_SIDE:
        xl, xr = _im_circ_xl(_IM_CL, _IM_RL, y), _im_circ_xr(_IM_CR, _IM_RR, y)
    else:
        xl, xr = _im_circ_xl(_IM_FBL, _IM_FR, y), _im_circ_xr(_IM_FBR, _IM_FR, y)
    if xl is None or xr is None:
        return None
    return xl, xr


def imac_inside(x, y):
    r = imac_x_range(y)
    return r is not None and r[0] <= x <= r[1]


def fill_imac_case(c, m, ramp, outline, bandcols=None, aa=True):
    X0, Y0, X1, Y1 = m.r(46, 44, 692, 664, 2, 2)
    bg = c.bg[:3]
    oc = outline
    for yy in range(Y0, Y1):
        py = (yy + 0.5 - m.oy) / m.sc
        xr = imac_x_range(py)
        if xr is None:
            continue
        col = ramp[1]
        if bandcols:
            col = bandcols[min(len(bandcols) - 1, (yy - Y0) * len(bandcols) // max(1, Y1 - Y0))]
        xL = int(math.floor(m.ox + xr[0] * m.sc))
        xR = int(math.ceil(m.ox + xr[1] * m.sc))
        for xx in range(max(X0, xL), min(X1, xR + 1)):
            px = (xx + 0.5 - m.ox) / m.sc
            if xr[0] <= px <= xr[1]:
                c.put(xx, yy, col)
    if outline and (X1 - X0) >= 5 and (Y1 - Y0) >= 5:
        for yy in range(Y0, Y1):
            for xx in range(X0, X1):
                if c.get(xx, yy)[:3] == bg:
                    continue
                if (
                    c.get(xx, yy - 1)[:3] == bg
                    or c.get(xx - 1, yy)[:3] == bg
                    or c.get(xx, yy + 1)[:3] == bg
                    or c.get(xx + 1, yy)[:3] == bg
                ):
                    c.put(xx, yy, outline)
    if aa and (X1 - X0) >= 6 and (Y1 - Y0) >= 6:
        mid = tuple(int(round(oc[i] * 0.4 + ramp[1][i] * 0.6)) for i in range(3))
        for yy in range(Y0 + 1, Y1 - 1):
            for xx in range(X0 + 1, X1 - 1):
                if c.get(xx, yy)[:3] in (bg, oc[:3]):
                    continue
                diag = sum(c.get(xx + dx, yy + dy)[:3] == bg for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)))
                ortho = sum(c.get(xx + dx, yy + dy)[:3] == bg for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0)))
                if diag == 1 and ortho == 0:
                    c.put(xx, yy, mid)
    return X0, Y0, X1, Y1


def draw_imac(c, m):
    """Approved Bondi iMac front, museum-detail features that still read at room size."""
    cs = IM_CASE
    rr(c, m, 150, 696, 486, 36, 8, IM_TEAL, outline=(6, 70, 74))
    for fx in (96, 690):
        rr(c, m, fx, 698, 30, 22, 8, [(120, 124, 132), (196, 200, 208), (236, 238, 242)])
    fill_imac_case(c, m, cs, outline=(120, 130, 148), bandcols=IM_BANDS, aa=True)
    teal_cols = [(30, 110, 140), (44, 140, 168), (60, 150, 176), (40, 120, 150)]
    y0, y1, twid = 156, 600, 14
    for yi in range(y0, y1):
        rng = imac_x_range(yi)
        if rng is None:
            continue
        col = teal_cols[min(len(teal_cols) - 1, (yi - y0) * len(teal_cols) // max(1, y1 - y0))]
        fillm(c, m, rng[0] + 2, yi, twid, 1, col, 1, 1)
        fillm(c, m, rng[1] - 2 - twid, yi, twid, 1, col, 1, 1)
    rr(c, m, 112, 106, 562, 434, 14, IM_BEZ, outline=(110, 120, 136))
    rr(c, m, 124, 118, 538, 410, 6, IM_SCR, outline=(4, 6, 6), bevel=False)
    fillm(c, m, 130, 124, 520, 8, (34, 42, 40), 1, 1)
    ell(c, m, 393, 68, 6, 6, (40, 44, 52))
    _seam = imac_x_range(575)
    if _seam:
        fillm(c, m, _seam[0] + 6, 575, _seam[1] - _seam[0] - 12, 4, (176, 182, 196), 1, 1)
    # left speaker + IR window
    rr(c, m, 98, 596, 90, 72, 34, IM_TEAL, outline=(6, 70, 74))
    mesh(c, m, 140, 632, 34, 26, IM_TEAL[0], 8)
    ell(c, m, 168, 632, 8, 20, (10, 18, 22))
    # CD tray: Bondi Blue pill trim around the closed tray door
    rr(c, m, 254, 586, 282, 56, 28, IM_TEAL, outline=(6, 70, 74))
    fillm(c, m, 266, 598, 258, 3, IM_TEAL[3], 1, 1)
    rr(c, m, 268, 600, 254, 28, 12, [(150, 158, 174), (198, 204, 216), (232, 236, 244)], outline=(90, 110, 118), bevel=False)
    fillm(c, m, 280, 620, 230, 4, (130, 140, 158), 1, 1)
    fillm(c, m, 270, 604, 250, 3, (236, 240, 248), 1, 1)
    disc_part(c, m, 566, 636, 14, [(120, 130, 146), (206, 212, 222), (240, 244, 248)])
    disc_part(c, m, 566, 636, 5, [(40, 160, 90), (90, 220, 130), (150, 240, 180)])
    # right speaker + two headphone jacks
    rr(c, m, 596, 594, 102, 76, 36, IM_TEAL, outline=(6, 70, 74))
    mesh(c, m, 660, 632, 34, 26, IM_TEAL[0], 8)
    disc_part(c, m, 618, 624, 8, [(10, 14, 16), (24, 28, 30), (60, 66, 70)])
    disc_part(c, m, 618, 648, 8, [(10, 14, 16), (24, 28, 30), (60, 66, 70)])


def render_imac(w, h):
    # Same source crop as the approved museum picture (build53.py, sc=1).
    X0, Y0, X1, Y1 = 40, 40, 744, 740
    pad = 16
    cw = (X1 - X0) + 2 * pad
    ch = (Y1 - Y0) + 2 * pad
    c = C(cw, ch, IM_BG)
    draw_imac(c, M(1.0, pad - X0, pad - Y0))
    cut = punch_bg(c.im, bg=IM_BG[:3], tol=2)
    bx0, by0, bx1, by1 = content_bbox(cut)
    cropped = cut.crop((bx0, by0, bx1, by1))
    return quantize_opaque(box_down(cropped, w, h), 28)


# --- Power Macintosh 6100 pizza-box front ----------------------------------
# Layout measured on File:610066AV.jpg (front elevation, 1076x326, CC BY 4.0)
# as fractions of the case front (x=33..1038, y=80..247, 1006x167), then
# converted to the 124x24 face (sprite is 124x26 with 2 px feet). 66a was
# used only to confirm horizontal fractions (it is slightly angled, so its
# vertical fractions are stretched). Round slots down so they stay thin.
# Andrew rejected the first tray as too thick (Dec 4, 2026, 1:08 PM CT).
# Palette sampled from the AV photo (even mid of the left and centre panels;
# the brown cast on the right is lighting, not a different plastic).

# Platinum ramp, hue-shifted (cool shadow, warm highlight), photo mid (184,177,172)
PT = [
    (96, 88, 86),       # deep shadow / outline
    (132, 124, 116),    # shadow
    (168, 160, 152),    # mid-dark
    (188, 180, 172),    # mid (badge panel)
    (210, 202, 192),    # light (CD bezel)
    (236, 230, 220),    # highlight
]
PT_SLOT = (18, 18, 24)          # floppy opening
PT_TRAY = (232, 232, 228)       # CD tray door
PT_TRAY_EDGE = (150, 148, 142)
PT_LED = (40, 36, 34)           # unlit activity LED
PT_JACK = (40, 36, 32)
# Rainbow tile, no apple shape (parody rule). Classic top-to-bottom bars.
RAINBOW = [
    (40, 160, 70),
    (230, 200, 40),
    (230, 120, 30),
    (200, 40, 40),
    (120, 50, 150),
    (40, 80, 180),
]


def _rr_px(px, x, y, w, h, r, fill, outline=None):
    """Rounded rect in pixel space on a PIL RGBA image (px is put-like)."""
    for yy in range(y, y + h):
        for xx in range(x, x + w):
            dx = max((x + r) - (xx + 0.5), 0, (xx + 0.5) - (x + w - r))
            dy = max((y + r) - (yy + 0.5), 0, (yy + 0.5) - (y + h - r))
            if dx * dx + dy * dy <= r * r + 0.2:
                px.put(xx, yy, fill)
    if outline:
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                if px.get(xx, yy)[3] == 0:
                    continue
                if (
                    px.get(xx, yy - 1)[3] == 0
                    or px.get(xx - 1, yy)[3] == 0
                    or px.get(xx, yy + 1)[3] == 0
                    or px.get(xx + 1, yy)[3] == 0
                ):
                    # only colour the outer edge, not internal holes
                    if (
                        xx < x + 2
                        or yy < y + 2
                        or xx >= x + w - 2
                        or yy >= y + h - 2
                        or px.get(xx, yy - 1)[3] == 0
                        or px.get(xx - 1, yy)[3] == 0
                        or px.get(xx, yy + 1)[3] == 0
                        or px.get(xx + 1, yy)[3] == 0
                    ):
                        # If a neighbour is empty, this is an outline pixel of the body.
                        empty = False
                        for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0)):
                            if px.get(xx + dx, yy + dy)[3] == 0:
                                empty = True
                        if empty:
                            px.put(xx, yy, outline)


def render_pm6100(w, h):
    S = SCALE
    W, H = w * S, h * S
    c = C(W, H, (0, 0, 0, 0))
    # Geometry in 1x units, then *S. Body is h-2 tall (2 px feet).
    feet = 2
    bh = h - feet
    # Bezel
    body_y0 = 0
    body_h = bh
    # Subtle top-left light: fill with horizontal bands, then features on top.
    # Corner radius ~1.5 px at 1x.
    r = int(1.6 * S)
    # Paint the body as a rounded rect with vertical-ish bands (lighter at top).
    bands = [PT[5], PT[4], PT[3], PT[3], PT[2]]
    for yy in range(0, body_h * S):
        col = bands[min(len(bands) - 1, yy * len(bands) // (body_h * S))]
        for xx in range(0, W):
            dx = max(r - (xx + 0.5), 0, (xx + 0.5) - (W - r))
            dy = max(r - (yy + 0.5), 0, (yy + 0.5) - (body_h * S - r))
            if dx * dx + dy * dy <= r * r + 0.2:
                c.put(xx, yy, col)
    # Darker right side (light from the left): a soft 8-12% dip on the right 30%.
    arr = np.array(c.im)
    for yy in range(0, body_h * S):
        for xx in range(int(W * 0.70), W):
            if arr[yy, xx, 3] == 0:
                continue
            t = (xx - W * 0.70) / (W * 0.30)
            fade = 1 - 0.10 * t
            arr[yy, xx, :3] = np.clip(arr[yy, xx, :3] * fade, 0, 255)
    c.im = Image.fromarray(arr, "RGBA").copy()
    c.px = c.im.load()

    def sx(f):
        return int(round(f * W))

    def sy(f):
        return int(round(f * body_h * S))

    # Panel seams at 0.2922 and 0.6998 of width (AV, converted to x=36 and 87).
    seam_col = PT[1]
    for frac in (0.2922, 0.6998):
        x = sx(frac)
        for yy in range(sy(0.04), sy(0.96)):
            c.put(x, yy, seam_col)
            c.put(x + 1, yy, PT[2])

    # --- left badge panel ------------------------------------------------
    # Rainbow tile is a small 3x4 mark (photo is ~2.4x2.4 px at this size;
    # 3x4 is the smallest tile that still reads as a rainbow). No apple.
    tile_w, tile_h = 3 * S, 4 * S
    tile_x, tile_y = 16 * S, 4 * S
    bar = tile_h // 4
    for i, col in enumerate((RAINBOW[0], RAINBOW[1], RAINBOW[3], RAINBOW[5])):
        for dy in range(bar):
            for dx in range(tile_w):
                c.put(tile_x + dx, tile_y + i * bar + dy, col)
    # Light plate with "6100/60" under the tile (game model is the 60 MHz 1994 unit).
    # Real sticker is ~3.5 px tall at this size; 5 px type is the smallest 3x5 font.
    plate = "6100/60"
    fs = 3
    tw = text3_w(plate, scale=fs, gap=1)
    th = 5 * fs
    px = int(round(17.5 * S)) - tw // 2
    py = 12 * S
    pad_x, pad_y = 4, 3
    for yy in range(py - pad_y, py + th + pad_y):
        for xx in range(px - pad_x, px + tw + pad_x):
            c.put(xx, yy, (228, 224, 216))
    text3(c, px, py, plate, (70, 64, 58), scale=fs, gap=1)
    # Headphone jack, lower left of the badge panel (frac 0.0348, 0.7784 -> 4, 19).
    jx, jy, jr = int(round(4.3 * S)), int(round(18.7 * S)), max(2, S // 3)
    c.disc(jx, jy, jr, PT[1])
    c.disc(jx, jy, max(1, jr - 2), PT_JACK)

    # --- CD bay ----------------------------------------------------------
    # Outer opening 0.3509-0.6730 x 0.1497-0.4431 (39.94 x 7.04 px).
    # Inner door   0.3539-0.6700 x 0.1976-0.4251 (39.20 x 5.46 px).
    # Rounded to a 40x7 opening at (44, 4) with a 38x5 door, 1 px dark gap.
    tx0, ty0 = 44 * S, 4 * S
    tw_, th_ = 40 * S, 7 * S
    for yy in range(ty0, ty0 + th_):
        for xx in range(tx0, tx0 + tw_):
            c.put(xx, yy, PT_TRAY_EDGE)
    ix0, iy0, iw, ih = tx0 + S, ty0 + S, tw_ - 2 * S, th_ - 2 * S
    for yy in range(iy0, iy0 + ih):
        for xx in range(ix0, ix0 + iw):
            c.put(xx, yy, PT_TRAY)
    for xx in range(ix0, ix0 + iw):
        c.put(xx, iy0, (242, 240, 236))
        c.put(xx, iy0 + ih - 1, (214, 212, 206))
    # Eject pill + LED under the right of the tray (LED 0.611, 0.569 -> 76, 14;
    # eject ~0.630-0.649, 0.61 -> 78-81, 14).
    ex, ey = int(round(79.2 * S)), 14 * S
    ew, eh = int(4.0 * S), int(1.2 * S)
    _rr_px(c, ex - ew // 2, ey - eh // 2, ew, eh, eh // 2, PT[4], outline=PT[1])
    lx, ly = 76 * S, 14 * S
    c.disc(lx, ly, max(2, S // 3), PT_LED)

    # --- floppy / power panel --------------------------------------------
    # Slot 0.7237-0.9483 x 0.2635-0.3832 (27.85 x 2.87 px) -> 28x3 at (90, 6).
    # Thin dark slit with a centred platinum oval; the slit runs through it.
    fx0, fy0 = 90 * S, 6 * S
    fw, fh = 28 * S, 3 * S
    for yy in range(fy0, fy0 + fh):
        for xx in range(fx0, fx0 + fw):
            c.put(xx, yy, PT[1])
    # slit on the middle third of the 3 px
    for yy in range(fy0 + S, fy0 + 2 * S):
        for xx in range(fx0, fx0 + fw):
            c.put(xx, yy, PT_SLOT)
    # centred oval ~9 px wide, same plastic, slit still through the middle
    ox0 = fx0 + int(round((fw - 9 * S) / 2))
    for yy in range(fy0, fy0 + fh):
        for xx in range(ox0, ox0 + 9 * S):
            # round the 9x3 oval slightly at the ends
            end = min(xx - ox0, ox0 + 9 * S - 1 - xx)
            if end == 0 and (yy == fy0 or yy == fy0 + fh - 1):
                continue
            if fy0 + S <= yy < fy0 + 2 * S:
                c.put(xx, yy, PT_SLOT)
            else:
                c.put(xx, yy, PT[2])
    # Tiny eject pinhole just to the right of the slot
    c.disc(119 * S, 7 * S, max(1, S // 4), PT[1])
    # "PowerPC" is placed crisp at 1x in polish_pm6100; an 8x 3x5 label only smears.

    # Power button, lower right (0.9315, 0.8456 -> 116, 20): recessed ring with a | mark.
    bx, by, br = int(round(115.5 * S)), int(round(20.3 * S)), int(2.2 * S)
    c.disc(bx, by, br + 2, PT[1])
    c.disc(bx, by, br, PT[4])
    c.disc(bx - 1, by - 1, int(br * 0.55), PT[5])
    stem_h = int(1.4 * S)
    stem_w = max(2, S // 2)
    for dy in range(-stem_h, 0):
        for dx in range(-stem_w // 2, stem_w // 2 + 1):
            c.put(bx + dx, by + dy, PT[1])

        # Bottom lip: slightly lighter edge along the last 1 px (at 1x) of the body.
    for xx in range(0, W):
        for yy in range(body_h * S - S, body_h * S):
            if c.get(xx, yy)[3]:
                c.put(xx, yy, PT[2])

    # Selective outline around the body
    arr = np.array(c.im)
    out = arr.copy()
    Hn, Wn = arr.shape[:2]
    for yy in range(0, body_h * S):
        for xx in range(0, W):
            if arr[yy, xx, 3] == 0:
                continue
            edge = False
            for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0)):
                nx, ny = xx + dx, yy + dy
                if not (0 <= nx < Wn and 0 <= ny < Hn) or arr[ny, nx, 3] == 0:
                    edge = True
            if edge:
                out[yy, xx, :3] = PT[0]
    c.im = Image.fromarray(out, "RGBA").copy()
    c.px = c.im.load()

    # Feet: two short platinum pads under the front corners, as in the AV photo.
    foot_w, foot_h = int(4.0 * S), feet * S
    for fx in (int(2.5 * S), W - int(2.5 * S) - foot_w):
        for yy in range(body_h * S, H):
            for xx in range(fx, fx + foot_w):
                # rounded-ish top already in body; feet are short blocks
                col = PT[2] if yy < body_h * S + S else PT[1]
                c.put(xx, yy, col)
        # darker underside
        for xx in range(fx, fx + foot_w):
            c.put(xx, H - 1, PT[0])

    return quantize_opaque(box_down(c.im, w, h), 22)


# --- 1x crisp pass for the 6100 (slots, button, rainbow must read at 26 px) -

def polish_imac(im):
    """Punch a 2 px Bondi power LED so it still reads at 60 px."""
    a = np.array(im)
    h, w = a.shape[:2]
    # LED sits between the CD door and the right speaker, mid-chin.
    lx, ly = int(round(w * 0.72)), int(round(h * 0.84))
    led = (90, 220, 130)
    led_d = (40, 150, 90)
    if 0 <= ly < h and 0 <= lx < w and a[ly, lx, 3]:
        a[ly, lx, :3] = led
        if lx + 1 < w and a[ly, lx + 1, 3]:
            a[ly, lx + 1, :3] = led_d
    return Image.fromarray(a, "RGBA")


def polish_pm6100(im):
    """After BOX-down, re-place 1x features from measured 124x24 fractions."""
    a = np.array(im)
    h, w = a.shape[:2]
    body = h - 2
    # Seams: 0.2922*124 = 36.23, 0.6998*124 = 86.78 -> 36 and 87.
    seam1, seam2 = 36, 87

    def setp(x, y, col):
        if 0 <= x < w and 0 <= y < h:
            a[y, x, :3] = col
            a[y, x, 3] = 255

    def rect(x0, y0, x1, y1, col):
        for y in range(y0, y1):
            for x in range(x0, x1):
                setp(x, y, col)

    def shade_right(x):
        t = (x - seam2) / max(1, (w - 1 - seam2))
        return tuple(int(PT[3][i] * (1 - 0.08 * t) + PT[2][i] * (0.08 * t)) for i in range(3))

    # Leave the area-averaged body (top-light banding, right-side shade,
    # bottom lip). Only the 1x marks below are punched on top; they now
    # sit on the same fractions as the 8x pass, so leftover smear is gone.

    # Panel seams
    for x in (seam1, seam2):
        for y in range(1, body - 1):
            if a[y, x, 3]:
                setp(x, y, PT[1])

    # Rainbow tile, 3x4 at (16, 4). Photo bbox is 16.1-18.5 x 4.6-7.0;
    # 3x4 is the smallest tile that still shows a four-bar rainbow.
    tw, th = 3, 4
    tx, ty = 16, 4
    for i, col in enumerate((RAINBOW[0], RAINBOW[1], RAINBOW[3], RAINBOW[5])):
        for x in range(tx, tx + tw):
            setp(x, ty + i, col)

    # 6100/60 plate. Photo sticker is y 12.5-16 (~3.5 px) and ~12 px wide;
    # 3x5 type cannot shrink further, so this stays a readability compromise.
    plate = "6100/60"
    twt = text3_w(plate, scale=1, gap=1)
    px = 18 - twt // 2
    py = 12
    for y in range(py - 1, py + 6):
        for x in range(px - 1, px + twt + 1):
            setp(x, y, (228, 224, 216))
    tmp = C(w, h, (0, 0, 0, 0))
    tmp.im = Image.fromarray(a, "RGBA").copy()
    tmp.px = tmp.im.load()
    text3(tmp, px, py, plate, (70, 64, 58), scale=1, gap=1)
    a = np.array(tmp.im)

    # Headphone jack (0.0348, 0.7784) -> (4, 19)
    setp(4, 19, PT_JACK)

    # CD tray: 40x7 outer opening at (44, 4), 38x5 door inset 1 px.
    # Outer 0.3509-0.6730 x 0.1497-0.4431 (39.94 x 7.04) -> pixels 44-83, 4-10.
    # Inner 0.3539-0.6700 x 0.1976-0.4251 (39.20 x 5.46) -> pixels 45-82, 5-9.
    # Height rounded down so the slot stays thin (not a block).
    x0, x1, y0, y1 = 44, 84, 4, 11
    rect(x0, y0, x1, y1, PT_TRAY_EDGE)
    rect(x0 + 1, y0 + 1, x1 - 1, y1 - 1, PT_TRAY)
    for x in range(x0 + 1, x1 - 1):
        setp(x, y0 + 1, (242, 240, 236))
        setp(x, y1 - 2, (214, 212, 206))

    # LED (76, 14) and eject pill (78-81, 14) under the right of the tray.
    setp(76, 14, PT_LED)
    for x in range(78, 82):
        setp(x, 14, PT[2])
    setp(78, 14, PT[1])
    setp(81, 14, PT[1])

    # Floppy slot: 28x3 at (90, 6). Photo 0.7237-0.9483 x 0.2635-0.3832
    # (27.85 x 2.87) — a thin slit, not a 6 px block. Centred oval in the
    # same plastic, with the slit running through it.
    x0, x1, y0, y1 = 90, 118, 6, 9
    for x in range(x0, x1):
        setp(x, 6, PT[1])
        setp(x, 7, PT_SLOT)
        setp(x, 8, PT[1])
    ox0, ox1 = 100, 109
    for x in range(ox0, ox1):
        setp(x, 6, PT[2])
        setp(x, 8, PT[2])
        setp(x, 7, PT_SLOT)
    setp(ox0, 6, PT[1])
    setp(ox1 - 1, 6, PT[1])
    setp(ox0, 8, PT[1])
    setp(ox1 - 1, 8, PT[1])
    # Eject pinhole just right of the slot
    setp(119, 7, PT[1])

    # Compact "PPC" under the left of the slot (PowerPC, readable at 1x).
    # Photo word sits below the slit in the lower-left of the right panel.
    tmp = C(w, h, (0, 0, 0, 0))
    tmp.im = Image.fromarray(a, "RGBA").copy()
    tmp.px = tmp.im.load()
    text3(tmp, 90, 12, "PPC", (70, 80, 110), scale=1, gap=1)
    a = np.array(tmp.im)

    # Power button: 5 px recessed disc at (116, 20) (0.9315, 0.8456).
    bx, by = 116, 20
    for y in range(by - 3, by + 4):
        for x in range(bx - 3, bx + 4):
            if 0 <= x < w - 1 and 0 <= y < body:
                setp(x, y, shade_right(x))
    for y in range(by - 2, by + 3):
        for x in range(bx - 2, bx + 3):
            d2 = (x - bx) ** 2 + (y - by) ** 2
            if d2 == 4 or d2 == 5:
                setp(x, y, PT[1])
            elif d2 <= 2:
                setp(x, y, PT[4])
    setp(bx, by, PT[5])          # centre highlight
    setp(bx, by - 1, PT[0])      # stem

    return Image.fromarray(a, "RGBA")


def main():
    os.makedirs(OUT, exist_ok=True)
    table = {}
    # iMac
    w, h = SIZE["imac"]
    im = polish_imac(render_imac(w, h))
    path = os.path.join(OUT, "imac.png")
    im.save(path, optimize=True)
    table["b-imac"] = (w, h)
    print(f"wrote {path} {im.size} colors={len(im.getcolors(256) or [])}")
    # 6100
    w, h = SIZE["pm6100"]
    im = polish_pm6100(render_pm6100(w, h))
    path = os.path.join(OUT, "pm6100.png")
    im.save(path, optimize=True)
    table["b-pm6100"] = (w, h)
    print(f"wrote {path} {im.size} colors={len(im.getcolors(256) or [])}")
    for cid, (ww, hh) in table.items():
        print(f'  "{cid}": [{ww}, {hh}],')


if __name__ == "__main__":
    main()
