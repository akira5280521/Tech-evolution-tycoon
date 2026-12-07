"""HQ caution tape (Dec 6, 2026): the strip on the NEXT AVAILABLE EXPANSION
card. A 16x8 tile that repeats sideways: hard-edged diagonal stripes in the
game's warning yellow and its deepest shadow, a lit top row and a shadowed
bottom row. Strict 1:1 grid, no anti-aliasing; shown with
image-rendering: pixelated.
"""
import sys
from PIL import Image

OUT = sys.argv[1] if len(sys.argv) > 1 else "public/rooms/hq/caution-tape.png"
W, H = 16, 8
YEL = [(150, 104, 34), (236, 200, 78), (252, 230, 140)]   # shadow, mid, lit
INK = [(13, 11, 30), (34, 28, 56)]                       # deep, lit
im = Image.new("RGB", (W, H))
px = im.load()
for y in range(H):
    for x in range(W):
        yellow = ((x + y) // 4) % 2 == 0   # 4 px stripes, 45 degrees, clean 1-1 steps
        if yellow:
            c = YEL[2] if y == 0 else YEL[0] if y == H - 1 else YEL[1]
        else:
            c = INK[1] if y == 0 else INK[0]
        px[x, y] = c
im.save(OUT)
print(OUT, im.size, len(im.getcolors()))
