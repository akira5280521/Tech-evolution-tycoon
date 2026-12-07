"""B2 Warehouse & Supply Vault: one bay of steel pallet rack, as a strip of
four frames (64x40 each): empty, a few crates, half full, full.

The warehouse page draws one bay per material and picks the frame from how
full that material's bins are; the bin level shows as tiers under it.

Drawn new in the game's Dec 5 standard (16/32-bit console look): hand-picked
hue-shifted ramps, warm key light from the top left, a cold rim light on the
right and bottom edges, tinted selective outlines with #0d0b1e at the darkest,
a strict 1:1 grid and no anti-aliasing on the outer edge. Generic rack and
cardboard; no brands or text.

Real look: welded-frame pallet rack (blue uprights punched with slots, orange
step beams), the standard warehouse rack from the 1960s on; corrugated
cardboard cartons with a tape seam.

Usage: python3 scripts/art/warehouse_shelves.py [out.png]
"""

import sys
from PIL import Image

W, H, FRAMES = 64, 40, 4
CLEAR = (0, 0, 0, 0)

INK = (13, 11, 30, 255)          # #0d0b1e, darkest outline
EDGE = (22, 16, 40, 255)         # violet edge
LIT_EDGE = (70, 58, 92, 255)     # outline where the key light hits
RIM = (120, 170, 230, 255)       # cold rim light
RIM_DK = (70, 104, 168, 255)

STEEL = [(30, 34, 86, 255), (44, 62, 132, 255), (66, 98, 178, 255), (110, 146, 214, 255), (184, 206, 240, 255)]
BEAM = [(92, 40, 36, 255), (160, 70, 34, 255), (214, 112, 44, 255), (244, 160, 74, 255), (255, 214, 140, 255)]
BOX = [(70, 40, 46, 255), (122, 74, 56, 255), (166, 112, 72, 255), (204, 152, 98, 255), (238, 200, 142, 255)]
TAPE = [(150, 120, 96, 255), (206, 184, 150, 255), (240, 226, 196, 255)]
SHADE = (40, 28, 52, 255)        # shadow a carton casts on the beam

# Crate slots, filled in this order: bottom shelf left to right, then top.
# (x, y) is the carton's top-left; cartons are 11x10.
SLOTS = [(7, 26), (20, 26), (33, 26), (46, 26), (7, 7), (20, 7), (33, 7), (46, 7)]
FILL = [0, 3, 6, 8]  # cartons shown in frames 0..3


def put(px, x, y, c):
    if 0 <= x < W * FRAMES and 0 <= y < H:
        px[x, y] = c


def upright(px, ox, x):
    """A 4-px blue upright from top to floor, slots punched down its face."""
    for y in range(0, H - 1):
        put(px, ox + x, y, EDGE)            # outer edge (left)
        put(px, ox + x + 1, y, STEEL[3])    # lit face
        put(px, ox + x + 2, y, STEEL[2])
        put(px, ox + x + 3, y, STEEL[1])    # turned face, in shade
        put(px, ox + x + 4, y, INK)
        if y % 4 == 2 and 1 < y < H - 3:   # punched slot
            put(px, ox + x + 2, y, STEEL[0])
    put(px, ox + x + 1, 0, STEEL[4])        # top cap catches the light
    put(px, ox + x + 2, 0, STEEL[3])
    # footplate
    for dx in range(-1, 6):
        put(px, ox + x + dx, H - 1, INK if dx in (-1, 5) else STEEL[0])
    put(px, ox + x + 3, H - 2, RIM_DK)      # rim light on the right edge
    put(px, ox + x + 3, H - 3, RIM_DK)


def beam(px, ox, y):
    """Orange step beam between the uprights: lit top, shadowed lip."""
    for x in range(6, 58):
        put(px, ox + x, y, LIT_EDGE)
        put(px, ox + x, y + 1, BEAM[4] if x < 20 else BEAM[3])
        put(px, ox + x, y + 2, BEAM[2])
        put(px, ox + x, y + 3, BEAM[1])
        put(px, ox + x, y + 4, INK)
    for x in range(44, 58, 2):              # rim light far end of the lip
        put(px, ox + x, y + 3, RIM_DK)


def carton(px, ox, x, y, shade=0):
    """11x10 carton: lit top, front face, tape seam, rim light right/bottom."""
    w, h = 11, 10
    face = BOX[2 - shade] if shade < 2 else BOX[1]
    for dx in range(w):
        for dy in range(h):
            X, Y = ox + x + dx, y + dy
            if dy == 0:
                put(px, X, Y, LIT_EDGE if dx < w - 1 else EDGE)
            elif dy in (1, 2):
                put(px, X, Y, BOX[4] if dy == 1 else BOX[3])
            elif dx == 0:
                put(px, X, Y, EDGE)
            elif dx == w - 1:
                put(px, X, Y, (RIM_DK if dy >= 5 else BOX[0]) if dy < h - 1 else INK)
            elif dy == h - 1:
                put(px, X, Y, INK)
            else:
                put(px, X, Y, face)
    # tape seam down the middle, across the lid
    for dy in range(1, h - 1):
        put(px, ox + x + 5, y + dy, TAPE[2] if dy < 3 else TAPE[1])
    put(px, ox + x + 5, y + h - 2, TAPE[0])
    # cardboard texture: a sparse dither on the shaded half of the face
    for dx in range(6, w - 1):
        for dy in range(4, h - 1):
            if (dx + dy) % 3 == 0:
                put(px, ox + x + dx, y + dy, BOX[1])
    # handling label, plain (no text)
    put(px, ox + x + 2, y + 5, TAPE[2])
    put(px, ox + x + 3, y + 5, TAPE[2])
    put(px, ox + x + 2, y + 6, TAPE[1])
    put(px, ox + x + 3, y + 6, TAPE[1])
    # rim light catches the lower right corner
    put(px, ox + x + w - 2, y + h - 2, RIM)
    # its shadow on the beam below, down-right
    for dx in range(2, w + 1):
        put(px, ox + x + dx, y + h, SHADE)


def draw():
    im = Image.new("RGBA", (W * FRAMES, H), CLEAR)
    px = im.load()
    for f in range(FRAMES):
        ox = f * W
        # back wall of the bay: faint diagonal mesh so empty shelves read
        for x in range(6, 58):
            for y in range(1, H - 1):
                if (x + y) % 6 == 0:
                    put(px, ox + x, y, (34, 28, 66, 255))
        beam(px, ox, 17)
        beam(px, ox, 36 - 1)
        for i, (x, y) in enumerate(SLOTS[: FILL[f]]):
            carton(px, ox, x, y, shade=1 if i % 2 else 0)
        upright(px, ox, 1)
        upright(px, ox, 58)
    return im


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "public/rooms/hq/warehouse-shelf.png"
    draw().save(out)
    print(out)
