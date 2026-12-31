"""2F R&D Lab: layers over the approved lab picture (owner, Dec 18, 2026).

The approved picture is kept in scripts/art/approved/3f-rd-lab.png
(360 x 200). The room's shell, public/rooms/hq/3f-rd-lab.png, is that
picture with its door at the HQ house scale (Andrew, Dec 31, 2026: the door
was 82 px next to the 49 px scientist; the 17 rows of its panels that
repeat the row above are taken out, 82 -> 65 px, and the wall above
carries on). Nothing else moves, and with little research done and
nothing running, the room is that shell pixel for pixel. Every layer uses only colours already in the
picture (its clean, light, flat style), hard edges, no blur or glow, no text:

  tier 1-3   the lab fills up with research done (25/50/75% of the tech
             tree): a multimeter and a gooseneck lamp on the bench (1),
             a breadboard and a parts cabinet under the bench (2), a wall
             shelf of instruments and crates under the bench (3)
  running    while a tech research job runs: green traces sweep both
             oscilloscopes (4 frames), the bench lamp is lit (from tier 1),
             and a scientist works at the bench (looks down at the work and
             back up, 2 frames). Idle: the scopes are dark, the lamp is off,
             nobody is there.
  crt        (Dec 31, 2026) while research runs, the terminal by the cat
             types: lines of text fill the green screen, the cursor
             blinks and the bezel's power LED ticks (10 frames over a
             5.9 s loop; frame 0 is the picture, so with ROOM ANIMATIONS
             off or reduced motion nothing changes).

Usage:
  python3 scripts/art/rd_lab.py preview <outdir>
  python3 scripts/art/rd_lab.py install
"""
import json
import math
import os
import sys

from PIL import Image

SRC = "public/rooms/hq/3f-rd-lab.png"
APPROVED = "scripts/art/approved/3f-rd-lab.png"
DOOR = (18, 57)                     # the door and its frame (columns)
DOOR_TOP, DOOR_BOTTOM = 59, 140     # rows of the approved door
FLOOR = 172                         # feet of a figure standing in front of the bench

# picture colours by role (all from the picture)
OUT = (24, 35, 46)
OUT2 = (31, 43, 55)
STEEL = [(42, 59, 68), (106, 121, 130), (137, 156, 170), (167, 186, 197), (209, 220, 225), (231, 237, 239)]
CREAM = [(145, 139, 104), (181, 180, 145), (212, 209, 169), (237, 232, 198), (252, 250, 229)]
WOOD = [(74, 46, 32), (87, 50, 26), (163, 121, 81), (190, 143, 103)]
GREEN = [(30, 120, 37), (24, 151, 45), (38, 198, 61), (47, 207, 63), (69, 235, 97), (96, 244, 125)]
PCB = [(34, 124, 43), (30, 120, 37)]
RED = [(190, 124, 136), (211, 165, 171)]
BLUE = [(107, 145, 203), (137, 169, 218), (191, 211, 238)]
AMBER = [(196, 86, 40), (245, 175, 75)]
WHITE = (254, 254, 254)
SKIN = [(163, 121, 81), (181, 137, 100), (190, 143, 103)]
SCOPES = [(91, 115, 105, 129), (166, 115, 181, 129)]      # screen rects x0, y0, x1, y1


def reshape(src=APPROVED):
    """The approved picture with the door at house scale (see above)."""
    im = Image.open(src).convert("RGB")
    x0, x1 = DOOR
    row = lambda y: [im.getpixel((x, y)) for x in range(x0, x1 + 1)]
    cut = {y for y in range(DOOR_TOP + 6, DOOR_BOTTOM - 4) if row(y) == row(y - 1)}
    out = im.copy()
    for x in range(x0, x1 + 1):
        keep = [im.getpixel((x, y)) for y in range(DOOR_BOTTOM + 1) if y not in cut]
        new = keep[:DOOR_TOP] + [keep[DOOR_TOP - 1]] * len(cut) + keep[DOOR_TOP:]
        for y in range(DOOR_BOTTOM + 1):
            out.putpixel((x, y), new[y])
    return out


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

CRT = (302, 107, 17, 14)            # the terminal's green screen: x, y, w, h
CRT_INK, CRT_LED = (47, 207, 63), (69, 235, 97)


def crt_frames(base):
    """10 frames of the screen plus the bezel row below it (17 x 18)."""
    sx, sy, sw, sh = CRT
    rest = base.crop((sx, sy, sx + sw, sy + sh + 4)).convert("RGBA")
    rows = []
    seed = 1951
    for _ in range(4):                  # fixed "text": dashes, no letters
        row = []
        for _ in range(11):
            seed = (seed * 1103515245 + 12345) % 2 ** 31
            row.append(seed % 10 < 7)
        rows.append(row)

    def frame(lines, cursor, led):
        f = rest.copy()
        for li in range(lines):
            for i, on in enumerate(rows[li]):
                if on:
                    f.putpixel((3 + i, 3 + li * 2), CRT_INK + (255,))
        cy = 3 + lines * 2
        if cursor and cy < sh - 2:
            f.putpixel((3, cy), CRT_INK + (255,))
            f.putpixel((4, cy), CRT_INK + (255,))
        if led:
            f.putpixel((sw - 3, sh + 2), CRT_LED + (255,))
        return f
    return [rest] + [frame(k // 2, k % 2 == 0, k % 3 == 0) for k in range(9)]


CRT_SEQ = [0, 0] + [k for k in range(1, 10) for _ in range(2)] + [9, 8] * 8 + [9] * 28 + [0] * 20


def blank(w, h):
    return Image.new("RGBA", (w, h), (0, 0, 0, 0))


def put(im, x, y, c):
    if 0 <= x < im.width and 0 <= y < im.height:
        im.putpixel((x, y), tuple(c) + (255,))


def boxed(w, h, ramp, lit=True):
    """A flat instrument box: 1 px outline, lit top edge, darker right edge."""
    im = blank(w, h)
    for y in range(h):
        for x in range(w):
            if x in (0, w - 1) or y in (0, h - 1):
                put(im, x, y, OUT)
            elif y == 1 and lit:
                put(im, x, y, ramp[-1])
            elif x >= w - 2:
                put(im, x, y, ramp[1])
            else:
                put(im, x, y, ramp[2] if (x + y) % 7 else ramp[3])
    return im


def multimeter():
    im = boxed(10, 12, STEEL[1:])
    for x in range(2, 8):
        for y in range(2, 5):
            put(im, x, y, GREEN[0] if y != 3 else GREEN[1])    # unlit display
    for x, y in ((3, 7), (6, 7), (4, 9), (5, 9)):
        put(im, x, y, OUT2)                                     # dial and jacks
    put(im, 2, 9, RED[0])
    put(im, 7, 9, OUT)
    return im


def lamp(on):
    """Gooseneck bench lamp: weighted foot, bent arm, shade over the bench.
    On: the shade's mouth and bulb are lit amber-white."""
    im = blank(14, 28)
    for x in range(3, 11):                     # foot
        put(im, x, 26, STEEL[1])
        put(im, x, 27, OUT)
    for x in range(4, 10):
        put(im, x, 25, STEEL[3])
    arm = [(7, 24), (7, 23), (7, 22), (7, 21), (7, 20), (7, 19), (7, 18), (6, 17), (6, 16), (5, 15), (5, 14), (4, 13), (4, 12), (4, 11), (4, 10), (5, 9), (5, 8), (6, 7), (7, 6), (8, 5), (9, 5)]
    for x, y in arm:
        put(im, x, y, STEEL[2])
        put(im, x + 1, y, OUT2)
    for y in range(2, 8):                      # shade, opening down-left
        for x in range(8, 13):
            if x - 8 >= y - 2 - 1:
                put(im, x, y, STEEL[3] if y < 4 else STEEL[2])
    for x in range(8, 13):
        put(im, x, 1, OUT)
    put(im, 13, 2, OUT)
    for x, y in ((8, 7), (9, 7), (10, 7), (11, 6), (12, 5)):
        put(im, x, y, AMBER[1] if on else STEEL[1])
    if on:
        put(im, 10, 6, WHITE)
    return im


def breadboard():
    im = blank(15, 7)
    for y in range(7):
        for x in range(15):
            put(im, x, y, OUT if (x in (0, 14) or y == 6) else (CREAM[4] if y == 0 else CREAM[3]))
    for x in range(2, 13, 2):
        put(im, x, 2, CREAM[1])
        put(im, x, 4, CREAM[1])
    for x, y, c in ((3, 1, RED[0]), (4, 1, RED[0]), (5, 1, RED[0]), (8, 3, BLUE[0]), (9, 3, BLUE[0]), (10, 2, GREEN[2]), (11, 1, GREEN[2])):
        put(im, x, y, c)
    for x in range(5, 9):
        put(im, x, 3, OUT2)                    # a chip across the middle
    return im


def parts_cabinet():
    im = boxed(26, 16, STEEL[1:])
    for row in range(3):
        for col in range(4):
            x0, y0 = 2 + col * 6, 2 + row * 4
            for x in range(x0, x0 + 5):
                put(im, x, y0, STEEL[4])
                put(im, x, y0 + 2, STEEL[1])
            put(im, x0 + 2, y0 + 1, OUT2)      # drawer pulls
    return im


def wall_shelf():
    """A plank shelf with a signal generator and a power supply on it."""
    im = blank(40, 22)
    for x in range(40):
        put(im, x, 18, WOOD[3])
        put(im, x, 19, WOOD[2])
        put(im, x, 20, OUT)
    for x in (4, 35):                          # brackets
        put(im, x, 21, OUT)
    gen = boxed(20, 14, STEEL[1:])
    for x in range(3, 10):
        for y in range(3, 7):
            put(gen, x, y, GREEN[0])
    for x, y in ((13, 4), (16, 4), (13, 9), (16, 9)):
        put(gen, x, y, OUT2)
    im.alpha_composite(gen, (1, 4))
    psu = boxed(16, 11, CREAM)
    for x, y in ((4, 4), (8, 4)):
        put(psu, x, y, RED[0])
        put(psu, x, y + 1, OUT2)
    put(psu, 12, 3, AMBER[0])
    im.alpha_composite(psu, (23, 7))
    return im


def crates():
    im = blank(34, 14)
    for i, (x0, w) in enumerate(((0, 16), (17, 17))):
        b = boxed(w, 14 - i * 3, CREAM)
        for x in range(2, w - 2):
            put(b, x, 4, CREAM[1])
        im.alpha_composite(b, (x0, i * 3))
    return im


def trace(frame, w=15, h=15):
    """An oscilloscope screen: a green trace and a dim grid, sweeping one
    phase step each frame (frame 0 is the first sweep)."""
    im = blank(w, h)
    for y in range(h):
        for x in range(w):
            if x % 5 == 2 or y % 5 == 2:
                put(im, x, y, PCB[1])           # graticule, dim green
            else:
                put(im, x, y, OUT2)
    for x in range(w):
        y = round(h / 2 - 0.5 + math.sin((x + frame * 4) * 2 * math.pi / w) * (h / 2 - 3))
        put(im, x, y, GREEN[5])
        put(im, x, y + 1, GREEN[2])
    return im


# Hand-drawn scientist head (rows 0-9, 20 wide): short dark hair, safety
# glasses; light from the top left. Frame 1 looks down at the bench.
HEAD = [
    "......OOOOO.........",
    ".....OhhhhhO........",
    "....OhHHHhhhO.......",
    "....OhHhhhhhhO......",
    "....OhhsssshhO......",
    "....OhsSSSSssO......",
    "....OsGLWGLLGO......",
    ".....OsSSSnsO.......",
    ".....OsSSnSsO.......",
    "......OsmmsO........",
]
HEAD_DOWN = [
    "......OOOOO.........",
    ".....OhhhhhO........",
    "....OhHHHhhhO.......",
    "....OhHhhhhhhO......",
    "....OhhhhhhhhO......",
    "....OhssssshhO......",
    "....OhsSSSSssO......",
    "....OsGLLGLLGO......",
    ".....OsSSSnsO.......",
    "......OsmmsO........",
]
HEAD_COLOURS = {
    "O": OUT, "h": WOOD[0], "H": WOOD[1],
    "s": SKIN[0], "S": SKIN[2], "n": SKIN[1], "m": WOOD[2],
    "G": OUT2, "L": BLUE[2], "W": WHITE,
}


def scientist(pal, down=False):
    """Lab-coated scientist: the 4F operator's body from the collar down,
    recoloured into this picture's palette, with a hand-drawn head."""
    op = Image.open("public/rooms/hq/v5/4f/operator.png").convert("RGBA")
    plist = list(pal)

    # the coat: the operator's grey ramp becomes the lab's whites; the navy
    # undershirt a steel blue; then nearest picture colour for the rest
    swap = {(192, 184, 164): (254, 254, 254), (140, 134, 122): (209, 220, 225), (88, 84, 80): (137, 156, 170),
            (62, 76, 118): (106, 121, 130), (40, 50, 86): (42, 59, 68), (24, 30, 56): (31, 43, 55)}

    def near(c):
        if c in swap:
            return swap[c]
        return min(plist, key=lambda p: (p[0] - c[0]) ** 2 * 3 + (p[1] - c[1]) ** 2 * 4 + (p[2] - c[2]) ** 2 * 2)
    out = blank(op.width, op.height)
    for y in range(10, op.height):
        for x in range(op.width):
            r, g, b, a = op.getpixel((x, y))
            if a:
                put(out, x, y, near((r, g, b)))
    for y, row in enumerate(HEAD_DOWN if down else HEAD):
        for x, ch in enumerate(row):
            if ch != ".":
                put(out, x, y, HEAD_COLOURS[ch])
    return out


def palette_lock(im, pal):
    for p in im.get_flattened_data():
        if p[3]:
            assert p[:3] in pal, p


def layers():
    base = reshape()
    # The approved picture's colours, gathered in its own order (figures
    # recolour by nearest colour, so the order settles ties). The reshape
    # only moves rows, so the shell has every one of them.
    pal = set(Image.open(APPROVED).convert("RGB").get_flattened_data())
    L = []

    def add(name, im, x, y, note, frames=None, seq=None, **cond):
        for f in [im] + (frames or []):
            palette_lock(f, pal)
        L.append({"name": name, "im": im, "x": x, "y": y, "note": note, "frames": frames, "seq": seq, **cond})

    add("shelf", wall_shelf(), 56, 84, "wall shelf: signal generator and bench supply", tier=[3])
    add("crates", crates(), 188, 146, "crates under the bench", tier=[3])
    add("cabinet", parts_cabinet(), 84, 144, "parts cabinet under the bench", tier=[2, 3])
    add("breadboard", breadboard(), 201, 125, "breadboard with jumper wires", tier=[2, 3])
    add("multimeter", multimeter(), 129, 120, "bench multimeter", tier=[1, 2, 3])
    add("lamp-off", lamp(False), 271, 104, "gooseneck bench lamp, off", tier=[1, 2, 3], running=0)
    add("lamp-on", lamp(True), 271, 104, "gooseneck bench lamp, lit while research runs", tier=[1, 2, 3], running=1)
    tr = [trace(k) for k in range(4)]
    for i, (x0, y0, x1, y1) in enumerate(SCOPES):
        add(f"scope-{i + 1}", tr[0], x0, y0, "oscilloscope trace while research runs", frames=tr, seq=[0] * 3 + [1] * 3 + [2] * 3 + [3] * 3, running=1)
    cf = crt_frames(base)
    add("crt", cf[0], CRT[0], CRT[1], "the terminal types while research runs", frames=cf, seq=CRT_SEQ, running=1)
    sc = [scientist(pal), scientist(pal, True)]
    add("scientist", sc[0], 222, FLOOR - sc[0].height, "scientist at the bench while research runs", frames=sc,
        seq=[0] * 30 + [1] * 24 + [0] * 18 + [1] * 12, running=1)
    return base, L


def compose(base, L, tier=0, running=False, frame=0):
    im = base.convert("RGBA")
    for l in L:
        if "tier" in l and tier not in l["tier"]:
            continue
        if "running" in l and l["running"] != (1 if running else 0):
            continue
        src = l["frames"][frame % len(l["frames"])] if l.get("frames") else l["im"]
        im.alpha_composite(src, (l["x"], l["y"]))
    return im.convert("RGB")


def install(repo="."):
    base, L = layers()
    save_if_changed(base, os.path.join(repo, SRC))
    out = os.path.join(repo, "public/rooms/hq/2f")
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
        e = {"src": f"/rooms/hq/2f/{fn}", "x": l["x"], "y": l["y"], "w": im.width, "h": im.height}
        if "tier" in l:
            e["tiers"] = l["tier"]
        if "running" in l:
            e["state"] = {"running": l["running"]}
        if l.get("frames"):
            e["frames"] = len(l["frames"])
            e["seq"] = l["seq"]
        recs.append(e)
    lines = ["// Generated by scripts/art/rd_lab.py (owner approved Dec 18, 2026).",
             "// Don't edit by hand: rerun the script. The 2F R&D Lab room: the",
             "// approved picture (door at house scale) as its shell plus layers in picture colours only.",
             "// tiers: the lab fills with research done (0-3); state running: a",
             "// tech research job is running (scopes, lamp lit, the scientist).",
             "export const RD_LAYERS = {",
             '  shell: "/rooms/hq/3f-rd-lab.png",',
             "  layers: ["]
    for e in recs:
        lines.append("    " + json.dumps(e) + ",")
    lines += ["  ],", "};", ""]
    with open(os.path.join(repo, "src/lib/rdLayers.js"), "w") as f:
        f.write("\n".join(lines))
    return recs


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "preview"
    if mode == "install":
        for e in install():
            print(e["src"], e["x"], e["y"], e["w"], e["h"])
        sys.exit(0)
    out = sys.argv[2] if len(sys.argv) > 2 else "/tmp/rd"
    os.makedirs(out, exist_ok=True)
    base, L = layers()
    for l in L:
        print(f"{l['name']:11s} x {l['x']}-{l['x'] + l['im'].width - 1}  y {l['y']}-{l['y'] + l['im'].height - 1}")
    for t in range(4):
        compose(base, L, tier=t).save(f"{out}/rd-tier{t}.png")
        compose(base, L, tier=t, running=True).save(f"{out}/rd-tier{t}-run.png")
    for k in range(4):
        compose(base, L, tier=3, running=True, frame=k).save(f"{out}/rd-run-f{k}.png")
    assert compose(base, L).tobytes() == base.tobytes(), "tier 0, idle = the picture"
    print("tier 0 idle is the picture, byte for byte")
