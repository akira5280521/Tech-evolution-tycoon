"""B1 Archives & Museum: layers over the archive picture (owner, Dec 18, 2026).

The approved picture is kept in scripts/art/approved/1f-archives.png
(360 x 200). The room's shell, public/rooms/hq/1f-archives.png, is that
picture reshaped to the HQ house scale (Andrew, Dec 31, 2026: the door,
bookcase and filing cabinets about 2x the 51 px archivist, as the Lobby
door): whole rows are taken out of the filing cabinets (one drawer row, a
few plain rows in the others: 143 -> 100 px), the door's panels (138 ->
101 px) and the bookcase (one shelf and a few repeated rows: 145 -> about
104 px); the wall above each carries on. Nothing else moves, and with
nothing collected and nothing waiting, the room is that shell pixel for
pixel. Every layer uses only colours already in the
picture (strict palette, the picture's own painted style), hard edges, no blur
or glow, no text:

  boxes-1..3    bankers' archive boxes stacked in front of the filing
                cabinets, three steps (tiers 1-3 of what's been collected:
                history cards + Museum exhibits, 25/50/75%)
  case-lamps    ten small lamps along the display table's edge, one per
                decade (1930s-2020s); a lamp is lit once that decade's
                history cards and Museum exhibits are all found. Drawn as
                layers lamp-<n> (n = 0..9), each a 2 x 2 lamp.
  cat-motion    (Dec 31, 2026) the cat by the display table blinks and flicks
                its tail tip: frame 0 is the picture itself, so with ROOM
                ANIMATIONS off or reduced motion nothing changes. Always on.
  lamp-<n>-flicker  (Dec 31, 2026) over each lit decade lamp: the bulb dips a
                step for a tick now and then (2 frames, frame 0 the steady
                lamp), each lamp at its own moment.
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
APPROVED = "scripts/art/approved/1f-archives.png"
# What the reshape changes (columns), for the unit check.
CABINETS = (204, 359)     # filing cabinets, the reels and binders on top
DOOR = (17, 81)           # the door and its frame
BOOKCASE = (84, 118)      # the bookcase by the door
WALL_X = 200              # a clean wall column between the case and the cabinets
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


def rows_out(im, x0, x1, cut, fill):
    """Take the rows in `cut` out of columns x0..x1; everything above them
    slides down by that many rows. `fill(x, keep, n)` gives the column's
    new pixels from the kept ones (n rows short)."""
    cut = set(cut)
    bottom = max(cut)
    out = im.copy()
    for x in range(x0, x1 + 1):
        keep = [im.getpixel((x, y)) for y in range(bottom + 1) if y not in cut]
        new = fill(x, keep, len(cut))
        for y in range(bottom + 1):
            out.putpixel((x, y), new[y])
    return out


def above(top):
    """Freed rows repeat the wall row just above the object's top, so the
    wall's own shading carries on unbroken."""
    return lambda x, keep, n: keep[:top] + [keep[top - 1]] * n + keep[top:]


def flattest(im, x0, x1, y0, y1, n):
    """The n rows in y0..y1 most like the row above them (the plain middle
    of binder spines): taking them out barely changes the picture."""
    row = lambda y: [im.getpixel((x, y)) for x in range(x0, x1 + 1)]
    diff = lambda y: sum(abs(a - b) for p, q in zip(row(y), row(y - 1)) for a, b in zip(p, q))
    return sorted(sorted(range(y0, y1 + 1), key=lambda y: (diff(y), y))[:n])


def save_if_changed(im, path):
    """Write a PNG only when its pixels differ from the file there."""
    if os.path.exists(path):
        old = Image.open(path)
        if old.mode == im.mode and old.size == im.size and old.tobytes() == im.tobytes():
            return False
    im.save(path)
    return True


def save_new(im, path):
    """Layers already in the game are kept as they are (Dec 31, 2026): the
    figures are recoloured from other rooms' sprites, which have changed
    since, so redrawing them would no longer give the same pixels. Only
    layers that don't exist yet are written; delete a file to redraw it."""
    if os.path.exists(path):
        return False
    im.save(path)
    return True

def reshape(src=APPROVED):
    """The approved picture at house scale (see the docstring)."""
    im = Image.open(src).convert("RGB")
    # Filing cabinets: drawer rows are 32 px (seams at 73, 105 and 139).
    # Drop the second one, and 4 plain rows under the handle of the three
    # others: 143 -> 100 px. Their binders reach the ceiling trim, so the
    # freed rows take the clean wall column, trim (rows 0-6) included.
    cab = list(range(74, 106)) + [68, 69, 70, 71] + [133, 134, 135, 136] + [167, 168, 169, 170]
    wall = [im.getpixel((WALL_X, y)) for y in range(len(cab) + 7)]
    im = rows_out(im, *CABINETS, cab, lambda x, keep, n: wall + keep[7:])
    # Door: 19 rows out of the middle of each panel: 138 -> 101 px.
    im = rows_out(im, *DOOR, list(range(62, 81)) + list(range(126, 145)), above(30))
    # Bookcase: shelves at rows 31-36, 59-65, 85-90, 113-118, 140-145 and
    # 169-176. Drop the middle shelf of binders (rows 91-118), then the
    # flattest rows of the other binder shelves (4, 4 and 5): 145 -> 104 px.
    shelf = list(range(91, 119))
    more = []
    for y0, y1, n in ((38, 57, 4), (120, 139, 4), (147, 167, 5)):
        more += flattest(im, 91, 112, y0, y1, n)
    im = rows_out(im, *BOOKCASE, shelf + more, above(30))
    return im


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


CAT_X, CAT_Y = 124, 156          # the cat in the picture (20 x 25, roomCast b1)
CAT_BLINK = "public/rooms/hq/cat/cat-sit-blink-strip.png"
CAT_SIT = "public/rooms/hq/cat/cat-sit.png"
MOTION_SEQ = 96                  # 96 room-clock ticks: 6.7 s


def cat_motion(base):
    """4 frames over the cat, 24 x 25 (4 px of floor to its right for the
    flick): 0 the picture, 1 eyes shut (the shared blink frame), 2 and 3
    the tail tip lifted 1 and 2 rows. Floor behind a moved tip is taken
    from 4 px further right on the same row."""
    rest = base.crop((CAT_X, CAT_Y, CAT_X + 24, CAT_Y + 25)).convert("RGBA")
    sit = Image.open(CAT_SIT).convert("RGBA")
    shut = rest.copy()
    shut.alpha_composite(Image.open(CAT_BLINK).convert("RGBA").crop((20, 0, 40, 25)), (0, 0))
    tip = [(x, y) for y in range(17, 24) for x in range(15, 20) if sit.getpixel((x, y))[3] and x + y >= 33]

    def lifted(n):
        f = rest.copy()
        for x, y in tip:
            f.putpixel((x, y), base.getpixel((CAT_X + min(x + 4, 23), CAT_Y + y)) + (255,))
        for x, y in tip:
            f.putpixel((x + (1 if n == 2 else 0), y - n), sit.getpixel((x, y)))
        return f
    return [rest, shut, lifted(1), lifted(2)]


CAT_SEQ = [0] * 30 + [1, 1] + [0] * 34 + [2, 3, 3, 2, 0, 0, 2, 3, 2] + [0] * 21


def lamp_flicker():
    """A lit lamp, then the same lamp one ramp step down (the darkest step
    drops to the unlit lamp's light colour)."""
    on = lamp(True)
    dim = blank(2, 2)
    step = {LAMP_ON[2]: LAMP_ON[1], LAMP_ON[1]: LAMP_ON[0], LAMP_ON[0]: LAMP_OFF[1]}
    for y in range(2):
        for x in range(2):
            put(dim, x, y, step[on.getpixel((x, y))[:3]])
    return [on, dim]


def lamp_seq(n):
    """Mostly steady; each lamp dips at its own moment in the 96-tick loop."""
    seq = [0] * MOTION_SEQ
    at = (n * 37 + 11) % (MOTION_SEQ - 4)
    seq[at] = seq[at + 2] = 1
    return seq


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
    base = reshape()
    # The approved picture's colours, gathered in its own order (figures
    # recolour by nearest colour, so the order settles ties). The reshape
    # only moves rows, so the shell has every one of them.
    pal = set(Image.open(APPROVED).convert("RGB").get_flattened_data())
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
    cm = cat_motion(base)
    add("cat-motion", cm[0], CAT_X, CAT_Y, "the cat blinks and flicks its tail", frames=cm, seq=CAT_SEQ)
    for n in range(10):
        add(f"lamp-{n}", lamp(True), 138 + n * 5, 128, f"display case lamp: the {1930 + n * 10}s all found", decade=1930 + n * 10)
        lf = lamp_flicker()
        add(f"lamp-{n}-flicker", lf[0], 138 + n * 5, 128, "the lit lamp's bulb dips now and then", frames=lf, seq=lamp_seq(n), decade=1930 + n * 10)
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
    save_if_changed(base, os.path.join(repo, SRC))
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
            save_new(strip, os.path.join(out, fn))
        else:
            save_new(l["im"], os.path.join(out, fn))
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
             "// the approved picture at house scale as its shell plus layers in picture colours only.",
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
