"""G Lobby motion layers (owner, Dec 18, 2026).

Small animation strips laid over each decade's lobby picture
(public/rooms/hq/lobby/lobby-<decade>.png, 360 x 240). Frame 0 of every
strip is the picture's own pixels, so a still lobby is exactly today's art.
Every pixel any frame writes is a colour already in that decade's picture
(strict palette; no blur, no glow, no new text):

  cat        the desk cat blinks (all ten decades; the pictures have no
             receptionist, so the cat is the lobby's living thing)
  lamp-l/r   the elevator floor indicator: arrow or number lamp blinks
             (1950s-2020s, by rank-mapping the lit pixels onto that panel's
             own unlit colours)
  dial-l/r   the 1930s/1940s dial needles swing as the cars move
  clock      a thin second hand sweeps the 1940s wall clock and the 1950s
             sunburst clock (drawn in the clock's own hand colour)
  door       a band of light passes over the door glass, now and then
             (1970s has a solid door: none)

Strips are cropped to the pixels that change in any frame. The layout and
each strip's frame sequence (on the shared 70 ms room clock, loop 120) go
to src/lib/hqLobbyMotion.js.

Usage:
  python3 scripts/art/lobby_motion.py preview <outdir>   # strips + previews
  python3 scripts/art/lobby_motion.py install            # public/ + js
"""
import json
import math
import os
import sys

from PIL import Image

LOBBY = "public/rooms/hq/lobby"
DECADES = ["1930s", "1940s", "1950s", "1960s", "1970s", "1980s", "1990s", "2000s", "2010s", "2020s"]
LOOP = 120
# the cat (top-left of the head box) in each picture: the shared 25 px cat
# since Dec 22, 2026 (scripts/art/room_cat.py), head box 6 px up-left of it
CAT = {"1930s": (157, 88), "1940s": (157, 88), "1950s": (157, 88), "1960s": (157, 88), "1970s": (165, 91), "1980s": (159, 87), "1990s": (161, 87), "2000s": (161, 87), "2010s": (163, 87), "2020s": (165, 87)}
# indicator lamps: (lit rect, unlit rect to borrow colours from); x0, y0, x1, y1 inclusive
LAMPS = {
    "1950s": [("lamp-l", (209, 58, 216, 65), (218, 58, 225, 65))],
    "1960s": [("lamp-l", (206, 57, 212, 67), (233, 57, 238, 67))],
    "1970s": [("lamp-l", (219, 60, 226, 67), (278, 60, 285, 67))],
    "1980s": [("lamp-l", (209, 58, 217, 63), (231, 62, 239, 66))],
    "1990s": [("lamp-l", (209, 58, 217, 63), (231, 62, 239, 66))],
    "2000s": [("lamp-l", (209, 58, 217, 63), (231, 62, 239, 66))],
    "2010s": [("lamp-l", (207, 60, 215, 66), (229, 60, 237, 66))],
    "2020s": [("lamp-l", (207, 60, 215, 66), (229, 60, 237, 66))],
}
# dial needles (read off the pictures pixel by pixel): pivot, the needle's
# own pixels, a face pixel to paint over them with, and the two swing angles
# (degrees, screen space: 270 is straight up). Frame 0 is the picture.
DIALS = {
    "1930s": [
        ("dial-l", (223, 69), [(216, 62), (217, 63), (218, 64), (219, 65), (220, 66), (221, 67), (222, 68)], (219, 63), (247, 262)),
        ("dial-r", (281, 69), [(288, 62), (287, 63), (286, 64), (285, 65), (284, 66), (283, 67), (282, 68)], (285, 63), (293, 278)),
    ],
    "1940s": [
        ("dial-l", (224, 64), [(219, 61), (220, 61), (221, 62), (222, 62), (223, 63)], (222, 60), (235, 255)),
        ("dial-r", (281, 64), [(283, 60), (282, 61), (282, 62), (281, 63)], (280, 61), (275, 255)),
    ],
}
# clocks: centre and hand length
CLOCKS = {"1940s": [((137, 70), 8)], "1950s": [((160, 76), 3)]}
# door glass: inner rect
DOORS = {
    "1930s": (16, 76, 40, 122), "1940s": (22, 77, 37, 92), "1950s": (13, 70, 51, 148), "1960s": (16, 78, 19, 128),
    "1980s": (10, 68, 52, 150), "1990s": (16, 77, 21, 134), "2000s": (9, 68, 51, 150), "2010s": (11, 66, 51, 157),
    "2020s": (10, 66, 49, 159),
}

SEQ = {
    "cat": [0] * 57 + [1, 1, 0] + [0] * 60,                       # blink every ~4 s
    "lamp": ([0] * 8 + [1] * 8) * 7 + [0] * 8,                    # ~1.1 s blink
    "dial": ([0] * 10 + [1] * 10 + [2] * 10 + [1] * 10) * 3,      # sweep and back
    "clock": [k for k in range(12) for _ in range(10)],           # 12 ticks a turn
    "door": [0] * 96 + [k for k in range(1, 7) for _ in range(4)],  # a pass every 8 s
}


def lum(c):
    return c[0] * 0.3 + c[1] * 0.59 + c[2] * 0.11


def rank_map(src_cols, dst_cols):
    """Map each source colour to the destination colour at the same
    brightness rank (so a lit lamp takes on that panel's own dark tones)."""
    s = sorted(set(src_cols), key=lum)
    d = sorted(set(dst_cols), key=lum)
    out = {}
    for i, c in enumerate(s):
        j = round(i * (len(d) - 1) / max(1, len(s) - 1))
        out[c] = d[j]
    return out


def line(x0, y0, x1, y1):
    pts = []
    dx, dy = abs(x1 - x0), -abs(y1 - y0)
    sx, sy = (1 if x0 < x1 else -1), (1 if y0 < y1 else -1)
    err = dx + dy
    while True:
        pts.append((x0, y0))
        if x0 == x1 and y0 == y1:
            return pts
        e2 = 2 * err
        if e2 >= dy:
            err += dy
            x0 += sx
        if e2 <= dx:
            err += dx
            y0 += sy


def frames_cat(im, d):
    """Eyes: the dark pixels in the head with fur above and below; a blink
    paints each with the fur colour just above it."""
    px = im.load()
    x0, y0 = CAT[d]
    eyes = []
    for y in range(y0 + 9, y0 + 15):            # the eye band of the head
        for x in range(x0 + 10, x0 + 17):           # the two eyes of the 20 px cat
            c = px[x, y]
            up, dn = px[x, y - 1], px[x, y + 1]
            if lum(c) < 60 and lum(up) > 110 and lum(dn) > 110 and up[0] > up[2] + 40:
                eyes.append((x, y))
    eyes = sorted(eyes, key=lambda p: p[1])
    if eyes:
        top = eyes[0][1]
        eyes = [p for p in eyes if p[1] <= top + 1]      # the eye row(s), not nose or mouth
    f1 = im.copy()
    p1 = f1.load()
    for x, y in eyes:
        p1[x, y] = px[x, y - 1]
    return [im, f1], {"eyes": eyes}


def frames_lamp(im, lit, unlit):
    px = im.load()
    x0, y0, x1, y1 = lit
    u0, v0, u1, v1 = unlit
    src = [px[x, y] for y in range(y0, y1 + 1) for x in range(x0, x1 + 1)]
    dst = [px[x, y] for y in range(v0, v1 + 1) for x in range(u0, u1 + 1)]
    m = rank_map(src, dst)
    f1 = im.copy()
    p1 = f1.load()
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            p1[x, y] = m[px[x, y]]
    return [im, f1]


def frames_dial(im, pivot, needle, face_at, angles):
    """Paint the needle out with the face colour, then draw it again from
    the pivot at the same length and in its own colour at each angle."""
    px = im.load()
    face = px[face_at]
    ncol = max(set(px[p] for p in needle), key=lambda c: sum(1 for p in needle if px[p] == c))
    cx, cy = pivot
    length = max(math.hypot(x - cx, y - cy) for x, y in needle)
    out = [im]
    for deg in angles:
        f = im.copy()
        p = f.load()
        for q in needle:
            p[q] = face
        a = math.radians(deg)
        ex, ey = round(cx + math.cos(a) * length), round(cy + math.sin(a) * length)
        for q in line(cx, cy, ex, ey)[1:]:
            p[q] = ncol
        out.append(f)
    return out


def frames_clock(im, centre, length):
    """A second hand: 12 ticks round the face, 1 px wide, in the face's own
    darkest colour near the centre. Frame 0 is the picture (hand under the
    minute hand)."""
    px = im.load()
    cx, cy = centre
    near = [px[x, y] for y in range(cy - length, cy + length + 1) for x in range(cx - length, cx + length + 1)]
    hand = min(near, key=lum)
    out = [im]
    for k in range(1, 12):
        f = im.copy()
        p = f.load()
        a = -math.pi / 2 + k * math.pi / 6
        ex, ey = round(cx + math.cos(a) * length), round(cy + math.sin(a) * length)
        for q in line(cx, cy, ex, ey)[1:]:
            p[q] = hand
        out.append(f)
    return out


def frames_door(im, rect):
    """A diagonal band (3 px) of light crosses the glass in 6 steps: each
    glass pixel in the band moves one step up the glass's own brightness
    ramp. Glass = the colours making up most of the rect."""
    px = im.load()
    x0, y0, x1, y1 = rect
    cnt = {}
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            cnt[px[x, y]] = cnt.get(px[x, y], 0) + 1
    total = sum(cnt.values())
    glass, acc = [], 0
    for c, n in sorted(cnt.items(), key=lambda kv: -kv[1]):
        glass.append(c)
        acc += n
        if acc >= total * 0.9:
            break
    # each glass colour steps to the next brighter glass colour of a close
    # hue (so the glass never borrows the frame's wood or the sign's ink);
    # dark colours (lettering, frames) are left alone
    import colorsys
    hsv = {c: colorsys.rgb_to_hsv(*[v / 255 for v in c]) for c in glass}
    mean = sum(lum(c) * cnt[c] for c in glass) / sum(cnt[c] for c in glass)
    up = {}
    for c in glass:
        if lum(c) < mean - 50:
            continue
        brighter = [o for o in glass if lum(o) > lum(c) + 4 and lum(o) >= mean - 50
                    and min(abs(hsv[o][0] - hsv[c][0]), 1 - abs(hsv[o][0] - hsv[c][0])) < 0.08 and abs(hsv[o][1] - hsv[c][1]) < 0.25]
        if brighter:
            up[c] = min(brighter, key=lum)
    w, h = x1 - x0 + 1, y1 - y0 + 1
    out = [im]
    for k in range(1, 7):
        f = im.copy()
        p = f.load()
        pos = -h * 0.5 + (w + h) * k / 7               # band position along x + y/2
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                t = (x - x0) + (y - y0) * 0.5
                if pos <= t < pos + 3 and px[x, y] in up:
                    p[x, y] = up[px[x, y]]
        out.append(f)
    return out


def crop_strip(frames):
    """Crop all frames to the box of pixels that differ from frame 0 in any
    frame; frames side by side. Returns (strip, box) or (None, None)."""
    base = frames[0].load()
    W, H = frames[0].size
    xs, ys = [], []
    for f in frames[1:]:
        p = f.load()
        for y in range(H):
            for x in range(W):
                if p[x, y] != base[x, y]:
                    xs.append(x)
                    ys.append(y)
    if not xs:
        return None, None
    box = (min(xs), min(ys), max(xs) + 1, max(ys) + 1)
    fw, fh = box[2] - box[0], box[3] - box[1]
    strip = Image.new("RGB", (fw * len(frames), fh))
    for i, f in enumerate(frames):
        strip.paste(f.crop(box), (i * fw, 0))
    return strip, box


def build(outdir):
    os.makedirs(outdir, exist_ok=True)
    layout = {}
    for d in DECADES:
        im = Image.open(os.path.join(LOBBY, f"lobby-{d}.png")).convert("RGB")
        palette = set(im.get_flattened_data())
        jobs = []
        fr, info = frames_cat(im, d)
        jobs.append(("cat", fr, "cat"))
        for name, lit, unlit in LAMPS.get(d, []):
            jobs.append((name, frames_lamp(im, lit, unlit), "lamp"))
        for name, pivot, needle, face_at, angles in DIALS.get(d, []):
            jobs.append((name, frames_dial(im, pivot, needle, face_at, angles), "dial"))
        for i, (centre, length) in enumerate(CLOCKS.get(d, [])):
            jobs.append((f"clock{i or ''}", frames_clock(im, centre, length), "clock"))
        if d in DOORS:
            jobs.append(("door", frames_door(im, DOORS[d]), "door"))
        layout[d] = []
        for name, frames, kind in jobs:
            for f in frames:
                assert set(f.get_flattened_data()) <= palette, f"{d} {name}: a colour not in the picture"
            strip, box = crop_strip(frames)
            if strip is None:
                print(f"{d} {name}: nothing moves, skipped")
                continue
            fn = f"{d}-{name}-strip.png"
            strip.save(os.path.join(outdir, fn))
            layout[d].append({"name": name, "file": fn, "x": box[0], "y": box[1], "w": box[2] - box[0], "h": box[3] - box[1],
                              "frames": len(frames), "seq": SEQ[kind]})
    with open(os.path.join(outdir, "layout.json"), "w") as f:
        json.dump(layout, f, indent=1)
    return layout


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "preview"
    out = sys.argv[2] if len(sys.argv) > 2 else "/tmp/lobby-motion"
    if mode == "install":
        out = os.path.join(LOBBY, "motion")
    lay = build(out)
    for d, ls in lay.items():
        print(d, ", ".join(f"{l['name']}({l['x']},{l['y']} {l['w']}x{l['h']}, {l['frames']}f)" for l in ls))
