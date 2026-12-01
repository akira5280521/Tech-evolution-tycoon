"""Clean the 1930s server room cat (curled up asleep), frame by frame.

The sprite carried leftovers from an older room: pale marks above the cat
(rows 0-8), a copy of the radiator's slats stuck to its right side (x >= 22),
a grey sliver of those slats on its cheek, and holes in its face and body
where the wall showed through. This clears the leftovers and fills each hole
with the middle tone of the fur around it. The soft shadow under the cat stays.

Run: python3 scripts/art/cut_cat_1930s.py <in.png> <out.png> <frames>
Used on cat-1930s.png (1 frame) and cat-1930s-strip.png (24 frames).
"""
import colorsys
import sys
from PIL import Image

SRC, OUT, FRAMES = sys.argv[1], sys.argv[2], int(sys.argv[3])
TOP = 9        # rows above this are leftovers, not cat
RIGHT = 22     # columns from here on are the radiator copy

im = Image.open(SRC).convert("RGBA")
fw = im.width // FRAMES
px = im.load()


def lum(c):
    return 0.3 * c[0] + 0.59 * c[1] + 0.11 * c[2]


for f in range(FRAMES):
    ox = f * fw
    for y in range(im.height):
        for x in range(fw):
            if y < TOP or x >= RIGHT:
                px[ox + x, y] = (0, 0, 0, 0)
                continue
            r, g, b, a = px[ox + x, y]
            sat = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)[1]
            if a == 255 and x >= RIGHT - 3 and sat < 0.3 and lum((r, g, b)) > 70:
                px[ox + x, y] = (0, 0, 0, 0)                 # grey slat sliver on the cheek
    # Fill holes inside the cat: a see-through pixel with fur on both sides of
    # it in its row and in its column (within 4 px) is a hole, not the outside.
    # It takes the middle tone of the fur touching it; repeat so wider holes
    # fill in from their edges.
    def solid(x, y):
        return 0 <= x < RIGHT and 0 <= y < im.height and px[ox + x, y][3] == 255

    for _ in range(6):
        fills = []
        for y in range(TOP + 1, im.height - 4):            # body rows, not the shadow rows
            for x in range(1, RIGHT - 1):
                if solid(x, y):
                    continue
                enclosed = (any(solid(x - d, y) for d in range(1, 5)) and any(solid(x + d, y) for d in range(1, 5))
                            and any(solid(x, y - d) for d in range(1, 5)) and any(solid(x, y + d) for d in range(1, 5)))
                touching = [px[ox + x + dx, y + dy] for dx in (-1, 0, 1) for dy in (-1, 0, 1)
                            if (dx or dy) and solid(x + dx, y + dy)]
                if enclosed and touching:
                    fills.append((x, y, sorted(touching, key=lum)[len(touching) // 2]))
        if not fills:
            break
        for x, y, c in fills:
            px[ox + x, y] = c
im.save(OUT)
