"""5F Executive Suite / Boost: layers over the boardroom picture (Dec 18, 2026).

The approved picture (public/rooms/hq/4f-boardroom.png, 360 x 200) stays the
room's shell, untouched: with no boost running the room is that picture
pixel for pixel. Every layer uses only colours already in the picture, hard
edges, no blur or glow, no text beyond the picture's own ticker digits:

  ticker      the wall ticker board updates while a boost runs: its digit
              cells stay at their own pixels and change in place, 1-2 per
              beat in a scattered order (off, dimmed, back), never a sweep
              or scroll (8 frames, frame 0 the picture; Dec 22, 2026)
  lamp-off/on a brass banker's lamp on the far end of the table; lit while a
              boost runs, with a stepped pool of light on the table top
              (each table pixel in the pool moves one step up the table's own
              ramp; no blur)

Usage:
  python3 scripts/art/exec_suite.py preview <outdir>
  python3 scripts/art/exec_suite.py install
"""
import json
import math
import os
import sys

from PIL import Image

SRC = "public/rooms/hq/4f-boardroom.png"
BOARD = (290, 70, 360, 124)          # the ticker board's box
SLOPE = 0.29                          # the board runs down to the right
TICKER_FRAMES = 8
# Ticks each frame is held (sums to 24, the old loop): uneven, so the board
# feels like quotes coming in, not a metronome.
TICKER_HOLD = [4, 3, 3, 2, 3, 3, 3, 3]


def lum(c):
    return c[0] * 0.3 + c[1] * 0.59 + c[2] * 0.11


def blank(w, h):
    return Image.new("RGBA", (w, h), (0, 0, 0, 0))


def put(im, x, y, c):
    if 0 <= x < im.width and 0 <= y < im.height:
        im.putpixel((x, y), tuple(c[:3]) + (255,))


def ticker_lit(base):
    """The board's lit digit pixels: bright and warm, beside its near-black
    display. Returns {(x, y): colour}."""
    px = base.load()
    x0, y0, x1, y1 = BOARD
    dark = lambda c: lum(c) < 25
    disp = set()
    for y in range(y0, y1):
        for x in range(x0, x1):
            if dark(px[x, y]):
                disp.add((x, y))
    lit = {}
    for y in range(y0, y1):
        for x in range(x0, x1):
            c = px[x, y]
            if lum(c) > 120 and (c[0] - c[2]) > 60:
                near = sum(1 for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (2, 0), (-2, 0), (0, 2), (0, -2)) if (x + dx, y + dy) in disp)
                if near >= 3:
                    lit[(x, y)] = c
    return lit


def ticker_cells(lit):
    """Fixed digit cells: lit pixels within 2 px of each other form a group;
    a group wider than CELL_W splits into CELL_W-wide cells by x, one taller
    than CELL_H by row. Each cell keeps its own pixel spot for good. Sorted
    left to right."""
    seen, groups = set(), []
    for p in sorted(lit):
        if p in seen:
            continue
        st, comp = [p], []
        seen.add(p)
        while st:
            q = st.pop()
            comp.append(q)
            for dx in range(-2, 3):
                for dy in range(-2, 3):
                    r = (q[0] + dx, q[1] + dy)
                    if r in lit and r not in seen:
                        seen.add(r)
                        st.append(r)
        groups.append(comp)
    cells = []
    for g in groups:
        lo = min(x for x, _ in g)
        by = {}
        for (x, y) in g:
            by.setdefault((x - lo) // CELL_W, []).append((x, y))
        cells.extend(by.values())
    # A cell taller than CELL_H is two digits stacked: split it by row.
    split = []
    for c in cells:
        top = min(y for _, y in c)
        by = {}
        for (x, y) in c:
            by.setdefault((y - top) // CELL_H, []).append((x, y))
        split.extend(by.values())
    # Only digits: a thin run 1-3 px high along the board's slant is the
    # display's lit lower rim, not a figure, and stays as it is.
    tall = lambda c: max(y for _, y in c) - min(y for _, y in c) + 1 >= 4
    cells = [c for c in split if len(c) >= CELL_MIN and tall(c)]
    cells.sort(key=lambda c: (sum(x for x, _ in c) / len(c), min(y for _, y in c)))
    return cells


# Which cells change on each frame (Andrew, Dec 22, 2026: no marquee; lamps
# change in place, 1-2 per beat, like a quote board updating). Each frame
# lists the cells that are off ("x") or dimmed ("d"); frame 0 is the
# picture. Picks are fractions along the board, deliberately out of order so
# no change runs steadily left or right.
TICKER_PLAN = [
    {},
    {0.66: "x"},
    {0.66: "x", 0.2: "d"},
    {0.2: "d", 0.94: "x"},
    {0.94: "x"},
    {0.94: "x", 0.78: "x"},
    {0.78: "x", 0.4: "d"},
    {0.4: "d"},
]
CELL_W = 5
CELL_H = 7
CELL_MIN = 3


def ticker_plan(cells):
    """TICKER_PLAN with each fraction turned into a cell index."""
    n = len(cells)
    pick = lambda f: min(n - 1, int(f * n))
    return [{pick(f): how for f, how in frame.items()} for frame in TICKER_PLAN]


def ticker_frames(base):
    """8 frames of the ticker board. Every frame is the picture with some
    digit cells, each at its own fixed pixels, switched off (the display's
    own near-black) or dimmed (the board's own colour nearest halfway to it).
    Nothing slides: only those pixels change colour, in place."""
    lit = ticker_lit(base)
    cells = ticker_cells(lit)
    plan = ticker_plan(cells)
    bg = (24, 5, 1)
    x0, y0, x1, y1 = BOARD
    crop = base.crop(BOARD).convert("RGB")
    board = {crop.getpixel((x, y)) for y in range(crop.height) for x in range(crop.width)}
    def dim(c):
        want = tuple((a + b) // 2 for a, b in zip(c[:3], bg))
        return min(board, key=lambda q: sum((q[i] - want[i]) ** 2 for i in range(3)))
    frames = []
    for state in plan:
        f = base.copy()
        p = f.load()
        for i, how in state.items():
            for (x, y) in cells[i]:
                p[x, y] = tuple(bg) + (255,) if how == "x" else tuple(dim(lit[(x, y)])) + (255,)
        frames.append(f)
    return frames


def lamp(on, pal):
    """Banker's lamp (16 x 14): a long brass-trimmed shade on a stem over a
    weighted base, lit from the top left; on, the shade's mouth and the bulb
    glow in the picture's brightest creams (hard pixels, no glow)."""
    D, B1, B2, B3, S1, S2, S3, BULB, MOUTH = (
        (24, 5, 1), (101, 32, 8), (140, 63, 23), (204, 120, 55), (75, 21, 4), (111, 39, 11), (160, 78, 30),
        (254, 245, 202), (252, 210, 131))
    rows = [
        "...DDDDDDDDDD...",
        "..D333332222S1D..",
        ".D3332222221111D",
        ".D2222211111111D",
        ".DDmmmmmmmmmmDD.",
        "......DbD.......",
        "......DbD.......",
        "......DcD.......",
        "......DbD.......",
        "...DDDDbDDDDD...",
        "..DccccbbbbbbD..",
        "..DcbbbbaaaaaD..",
        "..DDDDDDDDDDDD..",
        "................",
    ]
    col = {"D": D, "S": S2, "3": S3, "2": S2, "1": S1, "a": B1, "b": B2, "c": B3,
           "m": MOUTH if on else D}
    im = blank(16, 14)
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch != ".":
                put(im, x, y, col[ch])
    if on:
        put(im, 7, 4, BULB)
        put(im, 8, 4, BULB)
    for c in col.values():
        assert c in pal, c
    return im


def light_pool(base, cx, cy, rx, ry):
    """Table pixels inside a small ellipse step one up the picture's warm
    ramp (nearest brighter colour of a close hue): a pool of lamplight drawn
    in hard steps, two rings (inner +2, outer +1)."""
    import colorsys
    px = base.load()
    pal = sorted(set(base.get_flattened_data()), key=lum)
    hsv = {c: colorsys.rgb_to_hsv(*[v / 255 for v in c]) for c in pal}

    def up(c, n):
        for _ in range(n):
            cand = [o for o in pal if lum(o) > lum(c) + 3 and abs(hsv[o][0] - hsv[c][0]) < 0.03 and hsv[o][1] >= hsv[c][1] - 0.06]
            if not cand:
                break
            c = min(cand, key=lum)
        return c
    im = blank(2 * rx + 1, 2 * ry + 1)
    for y in range(-ry, ry + 1):
        for x in range(-rx, rx + 1):
            d = (x / rx) ** 2 + (y / ry) ** 2
            if d > 1:
                continue
            c = px[cx + x, cy + y]
            n = 2 if d < 0.35 else 1
            if (x + y) % 2 and 0.8 < d:
                continue                            # checker edge, no soft falloff
            nc = up(c, n)
            if nc != c:
                put(im, x + rx, y + ry, nc)
    return im, cx - rx, cy - ry


def layers():
    base = Image.open(SRC).convert("RGB")
    pal = set(base.get_flattened_data())
    L = []
    tf = ticker_frames(base)
    x0, y0, x1, y1 = BOARD
    crops = [f.crop(BOARD).convert("RGBA") for f in tf]
    # keep only pixels that change in some frame (the strip is the board box)
    L.append({"name": "ticker", "frames": crops, "x": x0, "y": y0, "boost": 1,
              "seq": [k for k, hold in enumerate(TICKER_HOLD) for _ in range(hold)]})
    pool, px0, py0 = light_pool(base, 186, 112, 13, 5)
    L.append({"name": "lamp-pool", "im": pool, "x": px0, "y": py0, "boost": 1})
    L.append({"name": "lamp-off", "im": lamp(False, pal), "x": 178, "y": 96, "boost": 0})
    L.append({"name": "lamp-on", "im": lamp(True, pal), "x": 178, "y": 96, "boost": 1})
    for l in L:
        for f in l.get("frames") or [l["im"]]:
            for p in f.get_flattened_data():
                if p[3]:
                    assert p[:3] in pal, (l["name"], p)
    return base, L


def compose(base, L, boost=False, frame=0, lamp_always=True):
    im = base.convert("RGBA")
    for l in L:
        if l["boost"] != (1 if boost else 0):
            continue
        src = l["frames"][frame % len(l["frames"])] if l.get("frames") else l["im"]
        im.alpha_composite(src, (l["x"], l["y"]))
    return im.convert("RGB")


def install(repo="."):
    """Write the layers to public/rooms/hq/5f/ and src/lib/execLayers.js."""
    base, L = layers()
    out = os.path.join(repo, "public/rooms/hq/5f")
    os.makedirs(out, exist_ok=True)
    recs = []
    for l in L:
        fn = f"{l['name']}.png"
        if l.get("frames"):
            fw, fh = l["frames"][0].size
            strip = blank(fw * len(l["frames"]), fh)
            for i, f in enumerate(l["frames"]):
                strip.alpha_composite(f, (i * fw, 0))
            strip.save(os.path.join(out, fn))
            im = l["frames"][0]
        else:
            l["im"].save(os.path.join(out, fn))
            im = l["im"]
        e = {"src": f"/rooms/hq/5f/{fn}", "x": l["x"], "y": l["y"], "w": im.width, "h": im.height, "state": {"boosting": l["boost"]}}
        if l.get("frames"):
            e["frames"] = len(l["frames"])
            e["seq"] = l["seq"]
        recs.append(e)
    lines = ["// Generated by scripts/art/exec_suite.py (owner approved Dec 18, 2026).",
             "// Don't edit by hand: rerun the script. The 5F Executive Suite: the",
             "// approved boardroom picture as its shell plus layers in its colours",
             "// only. state boosting: a boost is running (ticker cells change in place, lamp lit).",
             "export const EXEC_LAYERS = {",
             '  shell: "/rooms/hq/4f-boardroom.png",',
             "  layers: ["]
    for e in recs:
        lines.append("    " + json.dumps(e) + ",")
    lines += ["  ],", "};", ""]
    with open(os.path.join(repo, "src/lib/execLayers.js"), "w") as f:
        f.write("\n".join(lines))
    return recs


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "preview"
    if mode == "install":
        for e in install():
            print(e["src"], e["x"], e["y"], e["w"], e["h"])
        sys.exit(0)
    out = sys.argv[2] if len(sys.argv) > 2 else "/tmp/exec"
    os.makedirs(out, exist_ok=True)
    base, L = layers()
    for l in L:
        im = (l.get("frames") or [l.get("im")])[0]
        print(f"{l['name']:10s} x {l['x']}-{l['x'] + im.width - 1}  y {l['y']}-{l['y'] + im.height - 1}")
    for k in range(TICKER_FRAMES):
        compose(base, L, boost=True, frame=k).save(f"{out}/exec-boost-f{k}.png")
    compose(base, L).save(f"{out}/exec-idle.png")
    assert L[0]["frames"][0].tobytes() == base.crop(BOARD).convert("RGBA").tobytes(), "ticker frame 0 = the picture"
    print("ticker frame 0 is the picture")
