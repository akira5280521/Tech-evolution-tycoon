"""Cut the cat out of its leftover dark background, frame by frame.

Keeps the cat's warm fur, its eyes and the light-coloured bits inside it, plus
a one-pixel dark outline hugging them; clears every other pixel. A frame is
36 px wide; strips are 24 frames side by side.
"""
import colorsys
import sys
from PIL import Image

SRC, OUT, FRAMES = sys.argv[1], sys.argv[2], int(sys.argv[3])
# Run: python3 scripts/art/cut_cat.py <in.png> <out.png> <frames>
# Used on cat-later and cat-1950s (and their 24-frame strips).


def is_cat(c):
    r, g, b, a = c
    if a < 128:
        return False
    h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
    warm = (h < 0.14 or h > 0.95) and s > 0.25 and v > 0.25     # orange and brown fur
    light = v > 0.55 and s < 0.35                                 # paws, muzzle, eye glints
    return warm or light


im = Image.open(SRC).convert("RGBA")
fw = im.width // FRAMES
src = im.load()
out = Image.new("RGBA", im.size, (0, 0, 0, 0))
px = out.load()
for f in range(FRAMES):
    keep = set()
    for y in range(im.height):
        for x in range(fw):
            if is_cat(src[f * fw + x, y]):
                keep.add((x, y))
    # Fill small holes inside the cat (pupils, dark stripes): a dark pixel with
    # cat on both sides horizontally or vertically within 3 px.
    for y in range(im.height):
        for x in range(fw):
            if (x, y) in keep or src[f * fw + x, y][3] < 128:
                continue
            left = any((x - d, y) in keep for d in range(1, 4))
            right = any((x + d, y) in keep for d in range(1, 4))
            up = any((x, y - d) in keep for d in range(1, 4))
            down = any((x, y + d) in keep for d in range(1, 4))
            if (left and right) or (up and down):
                keep.add((x, y))
    body = set(keep)
    # One-pixel dark outline around the cat, taken from the sprite's own pixels.
    for (x, y) in list(body):
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (x + dx, y + dy)
            if 0 <= n[0] < fw and 0 <= n[1] < im.height and src[f * fw + n[0], n[1]][3] >= 128:
                keep.add(n)
    for (x, y) in keep:
        px[f * fw + x, y] = src[f * fw + x, y]
# Holes inside the cat (the nose was see-through): fill with a pink nose.
opx = out.load()
for f in range(FRAMES):
    for y in range(1, im.height // 2):            # the face only: upper half,
        for x in range(1, fw // 2):               # left half (the head; the tail is right)
            if opx[f * fw + x, y][3] >= 128:
                continue
            n = sum(opx[f * fw + x + dx, y + dy][3] >= 128 for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
            if n >= 3:
                opx[f * fw + x, y] = (214, 120, 122, 255)
out.save(OUT)
