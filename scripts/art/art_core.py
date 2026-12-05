#!/usr/bin/env python3
"""Shared foundation for Tech Evolution Tycoon icon art (Dec 5, 2026).

Every new or redrawn icon, hand-drawn or imported (scripts/art/import_raw.py),
uses this module:

  PALETTE       the locked 32-colour retro electronics palette
  RAMPS         the same colours by material: dark, mid, light
  PixelCanvas   a 64x64 logical canvas of crisp 1x1 pixels, in PALETTE only,
                with helpers for boards, pins, fins, fans and chips
  quantize()    maps any picture onto PALETTE
  save_icon()   saves at the drawn (native) size

Size rule. Icons are saved at the size they are drawn, never enlarged: a
64x64 drawing is stored as a 64x64 file (scripts/art/shrink_icons.py
save_small). The game draws every /icons/ picture with image-rendering:
pixelated, so on screen it looks the same as a 128x128 NEAREST copy, and
tests/unit/shrinkIcons.test.js fails on any stored exact enlargement.
to_display() gives the 128x128 NEAREST view for previews and reviews only.

Light. One warm key light from the top left; shadows lean violet, highlights
warm (hue-shifted ramps, as in the retro-pixel-sprites skill). Outlines are
the dark tinted #141824, never pure black.
"""
import math
import random
import sys
from pathlib import Path

from PIL import Image

ART_DIR = Path(__file__).resolve().parent
ROOT = ART_DIR.parents[1]
if str(ART_DIR) not in sys.path:
    sys.path.insert(0, str(ART_DIR))
from shrink_icons import save_small  # noqa: E402

LOGICAL = 64          # drawing grid
DISPLAY = 128         # how big the game shows an icon tile's art (previews only)


def _hex(c):
    return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))


# --- The locked palette ------------------------------------------------------
# Three shades per material, dark -> light. Hand-picked, hue-shifted: shadows
# toward blue-violet and more saturated, highlights toward warm and paler.
RAMPS = {
    "pcb_green": [_hex("#163c34"), _hex("#2a7046"), _hex("#6aaa58")],
    "pcb_blue": [_hex("#16244e"), _hex("#22508e"), _hex("#5a92c8")],
    "casing": [_hex("#2a2a3c"), _hex("#424460"), _hex("#5c5e7a")],       # dark charcoal
    "aluminum": [_hex("#7e86a4"), _hex("#a8aebc"), _hex("#e2e2dc")],     # brushed
    "copper": [_hex("#683022"), _hex("#b26034"), _hex("#e89c62")],
    "gold": [_hex("#7a4a1e"), _hex("#ce9634"), _hex("#f8dc80")],         # pins and contacts
    "silicon": [_hex("#36305e"), _hex("#6c5ea4"), _hex("#b0a8e0")],      # dies and wafers (violet sheen)
    "led_red": [_hex("#5e1420"), _hex("#d63030"), _hex("#ff9a82")],      # off, lit, glint
    "led_green": [_hex("#143c26"), _hex("#3cc858"), _hex("#baffaa")],
    "led_amber": [_hex("#6a2a0c"), _hex("#f07818"), _hex("#ffbe8a")],
}
OUTLINE = _hex("#141824")
GROUND = _hex("#0d0e20")      # the dark ground every icon tile sits on
PALETTE = [c for ramp in RAMPS.values() for c in ramp] + [OUTLINE, GROUND]
assert len(PALETTE) == 32 and len(set(PALETTE)) == 32, "PALETTE must be 32 distinct colours"
_IN_PALETTE = set(PALETTE)

# Shade names for colour arguments: "gold.light", "pcb_green.dark", "outline", "ground".
_SHADES = ("dark", "mid", "light")


def color(c):
    """A palette colour from a name ("copper.mid", "outline") or an RGB tuple.

    Raises ValueError for anything outside PALETTE: the palette is locked.
    """
    if c is None:
        return None
    if isinstance(c, str):
        if c == "outline":
            return OUTLINE
        if c == "ground":
            return GROUND
        name, _, shade = c.partition(".")
        if name not in RAMPS or shade not in _SHADES:
            raise ValueError(f"unknown palette colour {c!r}")
        return RAMPS[name][_SHADES.index(shade)]
    rgb = tuple(int(v) for v in c[:3])
    if rgb not in _IN_PALETTE:
        raise ValueError(f"{rgb} is not in PALETTE (the palette is locked; use quantize() for imports)")
    return rgb


# --- Matching colours to the palette -------------------------------------------
def _lab(rgb):
    """sRGB 0-255 -> CIELAB (D65), for perceptual nearest-colour matching."""
    def lin(v):
        v /= 255
        return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (lin(v) for v in rgb)
    x = (0.4124 * r + 0.3576 * g + 0.1805 * b) / 0.95047
    y = 0.2126 * r + 0.7152 * g + 0.0722 * b
    z = (0.0193 * r + 0.1192 * g + 0.9505 * b) / 1.08883

    def f(t):
        return t ** (1 / 3) if t > 216 / 24389 else (24389 / 27 * t + 16) / 116
    fx, fy, fz = f(x), f(y), f(z)
    return 116 * fy - 16, 500 * (fx - fy), 200 * (fy - fz)


_LAB = {c: _lab(c) for c in PALETTE}


def nearest(rgb, choices=None):
    """The palette colour that looks closest to rgb (CIELAB distance)."""
    pool = choices or PALETTE
    l0, a0, b0 = _lab(rgb[:3])
    return min(pool, key=lambda c: (_LAB[c][0] - l0) ** 2 + (_LAB[c][1] - a0) ** 2 + (_LAB[c][2] - b0) ** 2)


def quantize(im, alpha_cut=128, keep_outline=True):
    """Map every pixel of an RGBA picture onto PALETTE.

    Pixels under alpha_cut become fully transparent; the rest fully opaque
    (pixel art has no soft edges). GROUND is never chosen for an object pixel,
    so the object can't vanish into the tile; with keep_outline=False neither
    is OUTLINE (apply_outline() adds it around the edge instead).
    """
    pool = [c for c in PALETTE if c != GROUND and (keep_outline or c != OUTLINE)]
    src = im.convert("RGBA")
    out = Image.new("RGBA", src.size, (0, 0, 0, 0))
    sp, op = src.load(), out.load()
    cache = {}
    for y in range(src.height):
        for x in range(src.width):
            r, g, b, a = sp[x, y]
            if a < alpha_cut:
                continue
            key = (r, g, b)
            if key not in cache:
                cache[key] = nearest(key, pool)
            op[x, y] = cache[key] + (255,)
    return out


# --- The canvas ----------------------------------------------------------------
class PixelCanvas:
    """A logical canvas of crisp 1x1 pixels, PALETTE colours only.

    Drawn transparent; save_icon() puts it on the ground. Coordinates outside
    the canvas are ignored, so helpers can overhang an edge.
    """

    def __init__(self, width=LOGICAL, height=LOGICAL):
        self.w, self.h = width, height
        self.im = Image.new("RGBA", (width, height), (0, 0, 0, 0))
        self._px = self.im.load()

    # basic drawing
    def px(self, x, y, c):
        if c is None or not (0 <= x < self.w and 0 <= y < self.h):
            return
        self._px[x, y] = color(c) + (255,)

    def get(self, x, y):
        if not (0 <= x < self.w and 0 <= y < self.h):
            return None
        r, g, b, a = self._px[x, y]
        return (r, g, b) if a else None

    def clear(self, x, y):
        if 0 <= x < self.w and 0 <= y < self.h:
            self._px[x, y] = (0, 0, 0, 0)

    def rect(self, x, y, w, h, c):
        c = color(c)
        for j in range(y, y + h):
            for i in range(x, x + w):
                self.px(i, j, c)

    def hline(self, x, y, w, c):
        self.rect(x, y, w, 1, c)

    def vline(self, x, y, h, c):
        self.rect(x, y, 1, h, c)

    def line(self, x0, y0, x1, y1, c):
        """A 1 px line (Bresenham), no anti-aliasing."""
        c = color(c)
        dx, dy = abs(x1 - x0), -abs(y1 - y0)
        sx, sy = (1 if x0 < x1 else -1), (1 if y0 < y1 else -1)
        err = dx + dy
        while True:
            self.px(x0, y0, c)
            if x0 == x1 and y0 == y1:
                return
            e2 = 2 * err
            if e2 >= dy:
                err += dy
                x0 += sx
            if e2 <= dx:
                err += dx
                y0 += sy

    def bevel(self, x, y, w, h, ramp):
        """A flat panel in one material: mid face, light top and left edges,
        dark bottom and right edges (key light from the top left)."""
        dark, mid, light = RAMPS[ramp]
        self.rect(x, y, w, h, mid)
        self.hline(x, y, w, light)
        self.vline(x, y, h, light)
        self.hline(x, y + h - 1, w, dark)
        self.vline(x + w - 1, y, h, dark)

    # electronics helpers
    def draw_pcb(self, x, y, w, h, ramp="pcb_green", traces=12, vias=18, seed=1):
        """A circuit board: bevelled edges, straight traces and vias.

        `seed` makes the traces repeatable, so redrawing gives the same icon.
        """
        dark, mid, light = RAMPS[ramp]
        self.bevel(x, y, w, h, ramp)
        rnd = random.Random(seed)
        for _ in range(traces):
            if w < 6 or h < 6:
                break
            tx, ty = rnd.randrange(x + 2, x + w - 3), rnd.randrange(y + 2, y + h - 3)
            n = rnd.randrange(3, max(4, min(w, h) // 2))
            if rnd.random() < 0.5:
                self.hline(tx, ty, min(n, x + w - 2 - tx), dark)
            else:
                self.vline(tx, ty, min(n, y + h - 2 - ty), dark)
        for _ in range(vias):
            if w < 5 or h < 5:
                break
            self.px(rnd.randrange(x + 2, x + w - 2), rnd.randrange(y + 2, y + h - 2), "gold.dark" if rnd.random() < 0.3 else light)

    def draw_gold_pins(self, x, y, count, pitch=2, length=3, side="bottom"):
        """Edge-connector fingers or chip legs: `count` pins, one every `pitch`
        pixels, `length` long, sticking out of `side` (bottom/top/left/right)
        from (x, y). Lit end next to the body, dark tip."""
        dark, mid, light = RAMPS["gold"]
        for k in range(count):
            for d in range(length):
                c = light if d == 0 else dark if d == length - 1 else mid
                if side == "bottom":
                    self.px(x + k * pitch, y + d, c)
                elif side == "top":
                    self.px(x + k * pitch, y - d, c)
                elif side == "left":
                    self.px(x - d, y + k * pitch, c)
                elif side == "right":
                    self.px(x + d, y + k * pitch, c)
                else:
                    raise ValueError("side must be bottom, top, left or right")

    def draw_heatsink_fins(self, x, y, w, h, ramp="aluminum", pitch=2, vertical=True):
        """A finned heatsink: a solid base along the bottom (or left), fins
        every `pitch` px with a lit face and a dark gap between them."""
        dark, mid, light = RAMPS[ramp]
        if vertical:
            self.rect(x, y + h - 2, w, 2, mid)
            self.hline(x, y + h - 1, w, dark)
            for i in range(0, w, pitch):
                self.vline(x + i, y, h - 2, light if i == 0 else mid)
                if pitch > 1 and i + 1 < w:
                    self.vline(x + i + 1, y + 1, h - 3, dark)
                self.px(x + i, y, light)
        else:
            self.rect(x, y, 2, h, mid)
            self.vline(x, y, h, light)
            for j in range(0, h, pitch):
                self.hline(x + 2, y + j, w - 2, light if j == 0 else mid)
                if pitch > 1 and j + 1 < h:
                    self.hline(x + 2, y + j + 1, w - 3, dark)

    def draw_fan(self, cx, cy, r, blades=7, phase=0.0, frame="casing", blade="casing", hub="aluminum"):
        """A round fan seen face on: a frame ring, swept blades and a hub.
        `phase` (0-1) turns the blades, for animation frames."""
        fd, fm, fl = RAMPS[frame]
        bd, bm, bl = RAMPS[blade]
        hd, hm, hl = RAMPS[hub]
        hub_r = max(1.5, r * 0.3)
        for y in range(int(cy - r) - 1, int(cy + r) + 2):
            for x in range(int(cx - r) - 1, int(cx + r) + 2):
                dx, dy = x + 0.5 - cx, y + 0.5 - cy
                d = math.hypot(dx, dy)
                if d > r:
                    continue
                if d > r - 1:
                    self.px(x, y, fl if dx + dy < 0 else fd)          # ring, lit top left
                elif d <= hub_r:
                    self.px(x, y, hl if dx + dy < -hub_r * 0.5 else hm if d < hub_r - 0.5 else hd)
                else:
                    a = (math.atan2(dy, dx) / (2 * math.pi) + phase + d * 0.06) * blades
                    f = a - math.floor(a)
                    lit = dx + dy < 0
                    if f < 0.45:
                        self.px(x, y, bl if lit and f < 0.15 else bm)
                    else:
                        self.px(x, y, fd if f > 0.8 else bd)

    def draw_chip_die(self, x, y, w, h, package="casing", die="silicon", window=True):
        """A chip: a bevelled package and, when `window` is set, the silicon
        die showing in the middle with a sheen on its top-left corner."""
        self.bevel(x, y, w, h, package)
        if window and w >= 6 and h >= 6:
            dd, dm, dl = RAMPS[die]
            dw, dh = max(2, w // 2), max(2, h // 2)
            ix, iy = x + (w - dw) // 2, y + (h - dh) // 2
            self.rect(ix, iy, dw, dh, dm)
            self.hline(ix, iy + dh - 1, dw, dd)
            self.vline(ix + dw - 1, iy, dh, dd)
            self.px(ix, iy, dl)
            if dw > 3:
                self.px(ix + 1, iy, dl)

    def apply_outline(self, c=OUTLINE, diagonal=False):
        """A 1 px outline on every transparent pixel next to the drawing.

        Four-neighbour by default (clean pixel-art corners); diagonal=True
        also fills the corners.
        """
        c = color(c)
        src = self.im.copy().load()
        steps = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        if diagonal:
            steps += [(1, 1), (1, -1), (-1, 1), (-1, -1)]
        for y in range(self.h):
            for x in range(self.w):
                if src[x, y][3]:
                    continue
                for dx, dy in steps:
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < self.w and 0 <= ny < self.h and src[nx, ny][3]:
                        self._px[x, y] = c + (255,)
                        break

    # output
    def colours_used(self):
        """Every palette colour on the canvas (for the colour-count check)."""
        return {self._px[x, y][:3] for y in range(self.h) for x in range(self.w) if self._px[x, y][3]}

    def to_image(self, ground=True):
        """The finished icon at its drawn size: on GROUND, or transparent."""
        if not ground:
            return self.im.copy()
        out = Image.new("RGB", self.im.size, GROUND)
        out.paste(self.im, (0, 0), self.im)
        return out

    def to_display(self, ground=True, size=DISPLAY):
        """A NEAREST enlargement for previews and reviews. Never store this
        under public/icons (save_icon() saves the drawn size)."""
        return self.to_image(ground).resize((size, size * self.h // self.w), Image.Resampling.NEAREST)

    def save_icon(self, path, ground=True):
        """Save at the drawn size (save_small), never enlarged."""
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        return save_icon(self.to_image(ground), path)


def save_icon(im, path):
    """Save an icon at its drawn size: an exact NEAREST enlargement is stored
    at the size it was drawn (scripts/art/shrink_icons.py save_small)."""
    return save_small(im, str(path), optimize=True)


def preview(im, path, scale=8):
    """An enlarged NEAREST copy to look at (not for public/)."""
    im.resize((im.width * scale, im.height * scale), Image.Resampling.NEAREST).save(path)


if __name__ == "__main__":
    # A sample board, written to a preview path so it can be looked at:
    #   python3 scripts/art/art_core.py /tmp/sample.png
    out = sys.argv[1] if len(sys.argv) > 1 else "art_core_sample.png"
    cv = PixelCanvas()
    cv.draw_pcb(6, 14, 52, 34, "pcb_green", seed=3)
    cv.draw_gold_pins(9, 48, 23, pitch=2, length=4)
    cv.draw_chip_die(12, 20, 14, 14)
    cv.draw_heatsink_fins(32, 18, 20, 12)
    cv.draw_fan(42, 38, 7)
    cv.px(10, 16, "led_green.mid")
    cv.apply_outline()
    preview(cv.to_image(), out)
    print(f"{out}: {len(cv.colours_used())} colours")
