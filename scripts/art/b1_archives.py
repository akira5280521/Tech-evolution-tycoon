"""B1 Archives & Museum: layers over the archive picture (owner, Dec 18, 2026).

The approved picture (public/rooms/hq/1f-archives.png, 360 x 200) stays the
room's shell, untouched: with nothing collected and nothing waiting, the room
is that picture pixel for pixel. Every layer uses only colours already in the
picture (strict palette, the picture's own painted style), hard edges, no blur
or glow, no text:

  boxes-1..3    bankers' archive boxes stacked in front of the filing
                cabinets, three steps (tiers 1-3 of what's been collected:
                history cards + Museum exhibits, 25/50/75%)
  case-lamps    ten small lamps along the display table's edge, one per
                decade (1930s-2020s); a lamp is lit once that decade's
                history cards and Museum exhibits are all found. Drawn as
                layers lamp-<n> (n = 0..9), each a 2 x 2 lamp.
  reader        the archivist at a microfilm reader on a cart, in front of
                the left cabinets. Shown only while something new is
                waiting (a card or exhibit not yet looked at); its screen
                flickers (3 frames, frame 0 the steady screen).

Usage:
  python3 scripts/art/b1_archives.py preview <outdir>
  python3 scripts/art/b1_archives.py install
"""
import json
import os
import sys

from PIL import Image

SRC = "public/rooms/hq/1f-archives.png"
FLOOR = 181                       # the cabinets and the cat stand on this row

# picture colours by role (all taken from the picture)
OUT = (25, 17, 12)
OUT2 = (40, 24, 13)
BOX = [(110, 64, 31), (146, 109, 71), (171, 140, 101), (194, 163, 119), (222, 178, 127), (228, 201, 155)]
LABEL = [(196, 189, 166), (238, 231, 206)]
HOLE = (53, 46, 38)
METAL = [(32, 26, 20), (56, 52, 45), (80, 75, 64), (104, 96, 80), (127, 118, 100), (157, 148, 128), (184, 177, 155)]
SCREEN = [(55, 74, 79), (70, 94, 70), (68, 114, 80), (196, 189, 166), (212, 209, 186), (220, 232, 222)]
LAMP_OFF = [(32, 26, 20), (69, 52, 29)]
LAMP_ON = [(195, 123, 55), (237, 181, 89), (250, 193, 96)]
WOOD = [(40, 24, 13), (67, 38, 20), (92, 51, 26), (110, 64, 31)]


def blank(w, h):
    return Image.new("RGBA", (w, h), (0, 0, 0, 0))


def put(im, x, y, c):
    if 0 <= x < im.width and 0 <= y < im.height:
        im.putpixel((x, y), tuple(c) + (255,))


def box(w=22, h=14, label=True, shade=0):
    """A bankers' box seen front-on: lid rim on top, hand hole, a label;
    light from the top left (lit left edge, dark right and bottom)."""
    im = blank(w, h)
    for y in range(h):
        for x in range(w):
            if x in (0, w - 1) or y == h - 1 or y == 0:
                put(im, x, y, OUT if (x == w - 1 or y == h - 1) else OUT2)
                continue
            if y <= 3:                         # lid, a step lighter, rim line
                s = 5 if y == 1 else 4
                if y == 3:
                    s = 1
            else:
                s = 3 if x < 3 else (2 if x < w - 3 else 1)
                if (x + y) % 2 and x >= w - 4:
                    s = 1                       # checker into the shaded side
            put(im, x, y, BOX[max(0, s - shade)])
    # hand hole and label
    for x in range(w // 2 - 3, w // 2 + 3):
        put(im, x, 6, HOLE)
    if label:
        for y in range(8, 11):
            for x in range(4, 11):
                put(im, x, y, LABEL[1] if y == 8 or x == 4 else LABEL[0])
    return im


def stack(n, w=22, h=14, offs=(0, 1, -1, 2)):
    """n boxes stacked, each nudged a pixel or two so the pile reads as
    hand-stacked; ground contact shadow under the bottom box."""
    W, H = w + 4, n * (h - 1) + 2
    im = blank(W, H)
    for i in range(n):
        b = box(w, h, label=(i % 2 == 0), shade=(1 if i == 0 else 0))
        im.alpha_composite(b, (1 + offs[i % len(offs)], H - 2 - (i + 1) * (h - 1)))
    for x in range(1, W - 1):                  # contact shadow on the boards
        put(im, x, H - 1, WOOD[0] if 2 < x < W - 3 else WOOD[1])
    return im


def lamp(on):
    im = blank(2, 2)
    if on:
        put(im, 0, 0, LAMP_ON[2])
        put(im, 1, 0, LAMP_ON[1])
        put(im, 0, 1, LAMP_ON[1])
        put(im, 1, 1, LAMP_ON[0])
    else:
        put(im, 0, 0, LAMP_OFF[1])
        put(im, 1, 0, LAMP_OFF[1])
        put(im, 0, 1, LAMP_OFF[0])
        put(im, 1, 1, LAMP_OFF[0])
    return im


def reader(frame=0):
    """A microfilm reader on a steel cart, side-scroller front view. Screen
    frame 0 steady; 1 and 2 shift the bright scan bands (film advancing)."""
    W, H = 30, 49                              # cart + reader, feet on FLOOR
    im = blank(W, H)
    # cart: top shelf at y 22, legs to the floor, lower shelf
    for x in range(1, W - 1):
        put(im, x, 22, METAL[5])
        put(im, x, 23, METAL[3])
        put(im, x, 24, OUT2)
        put(im, x, 38, METAL[4])
        put(im, x, 39, METAL[2])
    for y in range(25, H - 1):
        for x in (2, W - 3):
            put(im, x, y, METAL[4] if x == 2 else METAL[2])
            put(im, x + 1, y, METAL[1])
    for x in (2, 3, W - 3, W - 2):
        put(im, x, H - 1, OUT)                 # casters
    # reader: body x 3..26, y 2..21, hood over the screen
    for y in range(2, 22):
        for x in range(4, 26):
            edge = x in (4, 25) or y in (2, 21)
            s = 5 if (y < 5) else (4 if x < 8 else 3)
            if (x + y) % 2 and x > 21:
                s = 2
            put(im, x, y, OUT2 if edge else METAL[s])
    # screen 14 x 10 at x 7..20, y 5..14
    for y in range(5, 15):
        for x in range(7, 21):
            band = (y + frame * 3) % 6
            s = 5 if band == 0 else (4 if band in (1, 5) else 3)
            if x in (7, 20) or y in (5, 14):
                s = 0
            put(im, x, y, SCREEN[s])
    # film reels on the deck and a knob
    for x in range(8, 12):
        put(im, x, 17, METAL[1])
        put(im, x, 18, METAL[0])
    for x in range(16, 20):
        put(im, x, 17, METAL[1])
        put(im, x, 18, METAL[0])
    put(im, 23, 18, LAMP_ON[1] if frame != 2 else LAMP_ON[0])
    # floor contact shadow
    for x in range(0, W):
        if im.getpixel((x, H - 1))[3] == 0:
            put(im, x, H - 1, WOOD[1])
    return im


def palette_lock(im, pal):
    """Every opaque pixel must already be a picture colour."""
    for p in im.get_flattened_data():
        if p[3]:
            assert p[:3] in pal, p


# Hand-drawn archivist head, rows 0-9 (row 10 on is the collar and neck).
ARCHIVIST_HEAD = [
    "......OOOOO.........",
    ".....O44433O........",
    "....O4443322O.......",
    "....O43332211O......",
    "....O3221sss1O......",
    "....O21sSSSSsO......",
    "....O1GLWGGLLGO.....",
    ".....OsSSSSnsO......",
    ".....OsSSSnSsO......",
    "......OsmmssO.......",
]
HEAD_COLOURS = {
    "O": (25, 17, 12),                       # outline (the picture's darkest brown)
    "1": (104, 96, 80), "2": (127, 118, 100), "3": (157, 148, 128), "4": (184, 177, 155),   # grey hair
    "s": (191, 149, 101), "S": (230, 188, 149), "n": (171, 140, 101), "m": (146, 109, 71),  # skin, nose, mouth
    "G": (53, 46, 38), "L": (196, 189, 166), "W": (238, 231, 206),                         # glasses frame, lens, glint
}


def archivist(pal):
    """The B2 logistics worker (v5 kit), recoloured into this picture's
    palette by nearest colour: same proportions (20 x 51) as every HQ
    figure, shading kept by brightness order."""
    w = Image.open("public/rooms/hq/v5/b2/worker.png").convert("RGBA")
    fw = 20
    w = w.crop((0, 0, fw, w.height))
    plist = list(pal)
    # hand-picked swaps first: the hard hat becomes grey hair, the hi-vis
    # vest a green cardigan, the navy jacket a brown tweed; then nearest
    swap = {
        (250, 232, 160): (184, 177, 155), (236, 196, 84): (157, 148, 128), (204, 150, 34): (127, 118, 100),
        (198, 156, 58): (127, 118, 100), (156, 104, 18): (104, 96, 80), (98, 58, 14): (80, 75, 64),
        (230, 236, 140): (68, 114, 80), (198, 210, 70): (68, 114, 80), (152, 166, 30): (70, 94, 70),
        (96, 104, 16): (55, 74, 79), (44, 44, 10): (50, 64, 67),
        (92, 106, 146): (127, 118, 100), (62, 76, 118): (104, 96, 80), (40, 50, 86): (80, 75, 64),
        (24, 30, 56): (56, 52, 45), (12, 14, 30): (32, 26, 20),
    }

    def near(c):
        if c in swap:
            return swap[c]
        return min(plist, key=lambda p: (p[0] - c[0]) ** 2 * 3 + (p[1] - c[1]) ** 2 * 4 + (p[2] - c[2]) ** 2 * 2)
    out = blank(w.width, w.height)
    # body from row 10 down (collar, cardigan, clipboard, trousers, shoes)
    for y in range(10, w.height):
        for x in range(w.width):
            r, g, b, a = w.getpixel((x, y))
            if a:
                put(out, x, y, near((r, g, b)))
    # the head, drawn by hand (owner, Dec 18): neat grey hair parted and
    # combed back, reading glasses, light from the top left; no hat
    for y, row in enumerate(ARCHIVIST_HEAD):
        for x, ch in enumerate(row):
            if ch != ".":
                put(out, x, y, HEAD_COLOURS[ch])
    return out


def layers():
    base = Image.open(SRC).convert("RGB")
    pal = set(base.get_flattened_data())
    L = []

    def add(name, im, x, y, note, frames=None, seq=None, **cond):
        palette_lock(im, pal)
        for f in frames or []:
            palette_lock(f, pal)
        L.append({"name": name, "im": im, "x": x, "y": y, "note": note, "frames": frames, "seq": seq, **cond})

    # Stacks stand on the boards (row 181), below the phone crop, so they
    # are tall enough to read inside rows 76-167.
    a = stack(3)
    add("boxes-1", a, 326, FLOOR - a.height + 1, "three boxes by the right cabinets", tier=[1, 2, 3])
    b = stack(4)
    add("boxes-2", b, 300, FLOOR - b.height + 1, "a stack of four", tier=[2, 3])
    c = stack(5)
    add("boxes-3", c, 274, FLOOR - c.height + 1, "the archive overflowing: five high", tier=[3])
    for n in range(10):
        add(f"lamp-{n}", lamp(True), 138 + n * 5, 128, f"display case lamp: the {1930 + n * 10}s all found", decade=1930 + n * 10)
    rd = [reader(k) for k in range(3)]
    add("reader", rd[0], 214, FLOOR - rd[0].height + 1, "microfilm reader: something new is waiting", frames=rd, seq=[0] * 6 + [1] * 2 + [0] * 4 + [2] * 2 + [0] * 10, waiting=True)
    fig = archivist(pal)
    add("archivist", fig, 245, FLOOR - fig.height, "the archivist reading the new arrival", waiting=True)
    return base, L


def compose(base, L, tier=0, decades=(), waiting=False, frame=0):
    im = base.convert("RGBA")
    for l in L:
        if "tier" in l and tier not in l["tier"]:
            continue
        if "decade" in l and l["decade"] not in decades:
            continue
        if l.get("waiting") and not waiting:
            continue
        src = l["frames"][frame] if l.get("frames") else l["im"]
        im.alpha_composite(src, (l["x"], l["y"]))
    return im.convert("RGB")


DECADES = list(range(1930, 2030, 10))


def install(repo="."):
    """Write the layers to public/rooms/hq/b1/ and src/lib/b1Layers.js."""
    base, L = layers()
    out = os.path.join(repo, "public/rooms/hq/b1")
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
        else:
            l["im"].save(os.path.join(out, fn))
        im = l["frames"][0] if l.get("frames") else l["im"]
        e = {"src": f"/rooms/hq/b1/{fn}", "x": l["x"], "y": l["y"], "w": im.width, "h": im.height}
        if "tier" in l:
            e["tiers"] = l["tier"]
        if "decade" in l:
            e["state"] = {f"d{l['decade']}": 1}
        if l.get("waiting"):
            e["state"] = {"waiting": 1}
        if l.get("frames"):
            e["frames"] = len(l["frames"])
            e["seq"] = l["seq"]
        recs.append(e)
    lines = ["// Generated by scripts/art/b1_archives.py (owner approved Dec 18, 2026).",
             "// Don't edit by hand: rerun the script. The B1 Archives & Museum room:",
             "// the approved picture as its shell plus layers in picture colours only.",
             "// tiers: archive boxes by share collected (0-3); state d<decade>: that",
             "// decade's display-case lamp; state waiting: the archivist and reader.",
             "export const B1_LAYERS = {",
             '  shell: "/rooms/hq/1f-archives.png",',
             "  layers: ["]
    for e in recs:
        lines.append("    " + json.dumps(e) + ",")
    lines += ["  ],", "};", ""]
    with open(os.path.join(repo, "src/lib/b1Layers.js"), "w") as f:
        f.write("\n".join(lines))
    return recs


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "preview"
    if mode == "install":
        for e in install():
            print(e["src"], e["x"], e["y"], e["w"], e["h"])
        sys.exit(0)
    out = sys.argv[2] if len(sys.argv) > 2 else "/tmp/b1"
    os.makedirs(out, exist_ok=True)
    base, L = layers()
    for l in L:
        y0, y1 = l["y"], l["y"] + l["im"].height
        print(f"{l['name']:10s} x {l['x']}-{l['x'] + l['im'].width - 1}  y {y0}-{y1 - 1}")
    for t in range(4):
        compose(base, L, tier=t).save(f"{out}/b1-tier{t}.png")
    compose(base, L, tier=3, decades=(1930, 1940, 1950), waiting=True).save(f"{out}/b1-busy.png")
    for k in range(3):
        compose(base, L, tier=1, waiting=True, frame=k).save(f"{out}/b1-reader-f{k}.png")
    assert compose(base, L).tobytes() == base.tobytes(), "tier 0, nothing found, nothing waiting = the picture"
    print("tier 0 with nothing waiting is the picture, byte for byte")
