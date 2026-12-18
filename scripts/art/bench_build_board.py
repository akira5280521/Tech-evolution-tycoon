"""3F PC Build Bench: the build board (owner, Dec 17, 2026).

A small pegboard on the wall below the window, right of the desk (room x
300-341, y 113-136: inside the phone crop, rows 76-167, and clear of every
other bench sprite in every build). Six chalk-dashed silhouettes show
which build parts are still missing (CPU, cooler, RAM, graphics card, storage,
power supply); a fitted part leaves its pegs bare. A 2 x 2 test lamp at the
top right reads the bench's state: off (no board), green (running), amber
(a bottleneck or limit), red (it can't run as built).

Layers (all transparent PNG at native size, room units):
  board.png                the pegboard alone (the still)
  sil-<kind>.png           one dashed silhouette, drawn on the board
  snap-<kind>-strip.png    3 frames: a part just fitted (bright, dim, gone)
  lamp-<state>-strip.png   2 frames: lamp on (frame 0, the still) and a
                           dimmer tick, for the testing / running blink

Style: v5 SotN rules. Hand-picked hue-shifted ramps (warm hardboard, cool
chalk), tinted dark outlines, checker dither on the board face, top-left
light, no blur or glow, no text or logos.

Usage: python3 bench_build_board.py <outdir>   (writes the PNGs + layout.json)
Install: write to public/rooms/bench/sprites/build/, then delete layout.json
there; its numbers live in BENCH_BUILD_BOARD (src/lib/rooms/benchSlots.js),
which tests/unit/benchBuild.test.js checks against the PNG sizes.
"""
import json
import os
import sys

from PIL import Image

# ---------------------------------------------------------------- palette
INK = (18, 14, 22)                     # tinted outline (#120E16)
INK_LIT = (40, 30, 34)                 # lighter outline on the lit side
BOARD = [(34, 24, 26), (56, 38, 34), (86, 60, 44), (116, 86, 60), (146, 112, 80)]
HOLE = (24, 18, 22)
FRAME = [(40, 26, 22), (72, 46, 30), (110, 74, 44), (150, 108, 64)]
CHALK = [(96, 98, 104), (150, 150, 146), (206, 202, 186)]
LAMP = {
    "green": [(14, 40, 24), (34, 110, 56), (96, 200, 110), (190, 246, 176)],
    "amber": [(60, 30, 10), (150, 84, 22), (230, 156, 48), (252, 222, 150)],
    "red": [(52, 14, 14), (140, 34, 28), (222, 72, 52), (250, 170, 140)],
    "off": [(22, 18, 22), (40, 34, 38), (62, 54, 56), (84, 74, 72)],
}

BW, BH = 42, 24                        # board size
BX, BY = 300, 113                      # where it hangs: the wall below the window, right of the desk
KINDS = ["cpu", "cooler", "ram", "gpu", "storage", "psu"]
# cell origin (board coords) for each kind: 3 columns x 2 rows
CELL = {k: (3 + (i % 3) * 13, 4 + (i // 3) * 10) for i, k in enumerate(KINDS)}
CELL_W, CELL_H = 11, 8
LAMP_XY = (BW - 4, 1)


def new(w, h):
    return Image.new("RGBA", (w, h), (0, 0, 0, 0))


def put(im, x, y, c):
    if 0 <= x < im.width and 0 <= y < im.height:
        im.putpixel((x, y), c + (255,) if len(c) == 3 else c)


def board():
    im = new(BW, BH)
    for y in range(BH):
        for x in range(BW):
            edge = x in (0, BW - 1) or y in (0, BH - 1)
            if edge:
                # selective outline: lighter on top/left, darkest bottom/right
                put(im, x, y, INK_LIT if (y == 0 or x == 0) and not (x == BW - 1 or y == BH - 1) else INK)
                continue
            if x in (1, BW - 2) or y in (1, BH - 2):
                # thin wooden frame, lit top-left
                s = 3 if (y == 1 or x == 1) else 1
                put(im, x, y, FRAME[s])
                continue
            # hardboard face: one flat tone with a fine checker grain; the
            # key light (top left) lifts a 2 px band along the frame, the
            # bottom right sinks a step. No banded gradient across the face.
            s = 2
            if x <= 3 or y <= 3:
                s = 3 if (x + y) % 2 else 2
            elif x >= BW - 4 or y >= BH - 4:
                s = 1 if (x + y) % 2 else 2
            in_cell = any(cx - 1 <= x <= cx + CELL_W and cy - 1 <= y <= cy + CELL_H for cx, cy in CELL.values())
            if s == 2 and not in_cell and (x * 3 + y * 5) % 7 == 0:
                s = 1                          # grain flecks, never inside a cell
            put(im, x, y, BOARD[s])
            # peg holes on a 3 px grid, kept out of the silhouette cells
            if x % 3 == 0 and y % 3 == 0 and 2 < x < BW - 3 and 2 < y < BH - 3 and not in_cell:
                put(im, x, y, HOLE)
    return im


def dashed(im, pts, ox, oy, phase=0):
    """Chalk outline: two pixels on, one off along the path, lit steps on the
    top/left edges, darker on bottom/right."""
    for i, (x, y, side) in enumerate(pts):
        if (i + phase) % 3 == 2:       # two on, one off: reads as a dash
            continue
        put(im, ox + x, oy + y, CHALK[2] if side == "lit" else CHALK[1])


def rect_path(x0, y0, x1, y1):
    pts = []
    for x in range(x0, x1 + 1):
        pts.append((x, y0, "lit"))
    for y in range(y0 + 1, y1 + 1):
        pts.append((x1, y, "dark"))
    for x in range(x1 - 1, x0 - 1, -1):
        pts.append((x, y1, "dark"))
    for y in range(y1 - 1, y0, -1):
        pts.append((x0, y, "lit"))
    return pts


def silhouette(kind):
    """The shape of a missing part, in a CELL_W x CELL_H cell."""
    im = new(CELL_W, CELL_H)
    if kind == "cpu":          # square package with a die and pin dots
        dashed(im, rect_path(2, 0, 8, 6), 0, 0)
        put(im, 5, 3, CHALK[1])
        for x in (1, 9):
            for y in (2, 4):
                put(im, x, y, CHALK[1])
    elif kind == "cooler":     # square shroud with a round fan
        dashed(im, rect_path(1, 0, 9, 7), 0, 0)
        for x, y in ((4, 2), (5, 2), (6, 3), (6, 4), (5, 5), (4, 5), (3, 4), (3, 3)):
            put(im, x, y, CHALK[1])
        put(im, 5, 3, CHALK[1])
    elif kind == "ram":        # long thin stick with a key notch and chips
        dashed(im, rect_path(0, 2, 10, 5), 0, 0)
        put(im, 6, 5, (0, 0, 0, 0))
        for x in (2, 4, 8):
            put(im, x, 3, CHALK[1])
    elif kind == "gpu":        # card with a fan and the bracket at the left
        dashed(im, rect_path(1, 1, 10, 5), 0, 0)
        for y in range(0, 7):
            put(im, 0, y, CHALK[1] if y % 2 == 0 else CHALK[1])
        for x, y in ((6, 2), (7, 3), (6, 4), (5, 3)):
            put(im, x, y, CHALK[1])
    elif kind == "storage":    # drive: box with a label stripe
        dashed(im, rect_path(1, 1, 9, 6), 0, 0)
        for x in range(3, 7):
            put(im, x, 3, CHALK[1])
    elif kind == "psu":        # box with a fan grille and a cable stub
        dashed(im, rect_path(0, 0, 8, 7), 0, 0)
        for x, y in ((3, 2), (5, 2), (2, 4), (4, 4), (6, 4), (3, 5), (5, 5)):
            put(im, x, y, CHALK[1])
        put(im, 9, 6, CHALK[1])
        put(im, 10, 7, CHALK[1])
    return im


def snap_frames(kind):
    """A part just fitted: the cell's corners flash in, then fade (3 frames).
    Hard steps only: bright chalk, mid chalk, then nothing."""
    out = []
    for f in range(3):
        im = new(CELL_W + 2, CELL_H + 2)
        if f < 2:
            c = CHALK[2] if f == 0 else CHALK[0]
            for (x, y) in ((0, 0), (1, 0), (0, 1), (CELL_W + 1, 0), (CELL_W, 0), (CELL_W + 1, 1),
                           (0, CELL_H + 1), (1, CELL_H + 1), (0, CELL_H), (CELL_W + 1, CELL_H + 1), (CELL_W, CELL_H + 1), (CELL_W + 1, CELL_H)):
                put(im, x, y, c)
            if f == 0:
                put(im, (CELL_W + 2) // 2, (CELL_H + 2) // 2, CHALK[1])
        out.append(im)
    return out


def lamp_frames(state):
    """2 x 2 lamp in a dark bezel: frame 0 lit (the still), frame 1 a step
    dimmer (the tick). 'off' has one frame only."""
    r = LAMP[state]
    frames = []
    for f in range(1 if state == "off" else 2):
        im = new(4, 4)
        for y in range(4):
            for x in range(4):
                if x in (0, 3) or y in (0, 3):
                    put(im, x, y, INK_LIT if (x == 0 or y == 0) else INK)
        hi, mid = (r[3], r[2]) if f == 0 else (r[2], r[1])
        put(im, 1, 1, hi)
        put(im, 2, 1, mid)
        put(im, 1, 2, mid)
        put(im, 2, 2, r[1] if f == 0 else r[0])
        frames.append(im)
    return frames


def strip(frames):
    w, h = frames[0].size
    out = new(w * len(frames), h)
    for i, f in enumerate(frames):
        out.paste(f, (i * w, 0))
    return out


def main(outdir):
    os.makedirs(outdir, exist_ok=True)
    layout = {"board": {"x": BX, "y": BY, "w": BW, "h": BH}, "kinds": {}, "lamps": {}}
    board().save(os.path.join(outdir, "board.png"))
    for k in KINDS:
        cx, cy = CELL[k]
        silhouette(k).save(os.path.join(outdir, f"sil-{k}.png"))
        snap = snap_frames(k)
        strip(snap).save(os.path.join(outdir, f"snap-{k}-strip.png"))
        layout["kinds"][k] = {
            "sil": {"x": BX + cx, "y": BY + cy, "w": CELL_W, "h": CELL_H},
            "snap": {"x": BX + cx - 1, "y": BY + cy - 1, "w": CELL_W + 2, "h": CELL_H + 2, "frames": len(snap)},
        }
    for s in LAMP:
        fr = lamp_frames(s)
        strip(fr).save(os.path.join(outdir, f"lamp-{s}{'-strip' if len(fr) > 1 else ''}.png"))
        layout["lamps"][s] = {"x": BX + LAMP_XY[0], "y": BY + LAMP_XY[1], "w": 4, "h": 4, "frames": len(fr)}
    with open(os.path.join(outdir, "layout.json"), "w") as f:
        json.dump(layout, f, indent=1)
    return layout


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "/tmp/bench-build-board")
