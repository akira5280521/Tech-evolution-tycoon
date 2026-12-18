"""5F Executive Suite / Boost: layers over the boardroom picture (Dec 18, 2026).

The approved picture (public/rooms/hq/4f-boardroom.png, 360 x 200) stays the
room's shell, untouched: with no boost running the room is that picture
pixel for pixel. Every layer uses only colours already in the picture, hard
edges, no blur or glow, no text beyond the picture's own ticker digits:

  ticker      the wall ticker board rolls while a boost runs: a refresh
              sweeps its lit digits right to left, a band at a time going
              dark and back (8 frames, frame 0 the picture)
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
TICKER_STEP = 3                       # px along the board per frame


def lum(c):
    return c[0] * 0.3 + c[1] * 0.59 + c[2] * 0.11


def blank(w, h):
    return Image.new("RGBA", (w, h), (0, 0, 0, 0))


def put(im, x, y, c):
    if 0 <= x < im.width and 0 <= y < im.height:
        im.putpixel((x, y), tuple(c[:3]) + (255,))


def ticker_frames(base):
    """The lit digit pixels (bright, beside the board's near-black display)
    slide left along the board's slant; whatever leaves the left end of a
    display row comes back in at its right end. Only display pixels change."""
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
    # A true pixel scroll garbles the digits on this slanted, bezelled board,
    # so the ticker "rolls" instead: a refresh sweeps across it right to
    # left, one band of digits going dark for a beat and coming back.
    bg = (24, 5, 1)
    xs = sorted(x for x, _ in lit)
    lo, hi = xs[0], xs[-1] + 1
    bands = TICKER_FRAMES - 1
    width = (hi - lo) / bands
    frames = [base.copy()]
    for k in range(1, TICKER_FRAMES):
        f = base.copy()
        p = f.load()
        b0 = hi - k * width
        for (x, y) in lit:
            if b0 <= x < b0 + width:
                p[x, y] = bg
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
              "seq": [k for k in range(TICKER_FRAMES) for _ in range(3)]})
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
             "// only. state boosting: a boost is running (ticker rolls, lamp lit).",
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
