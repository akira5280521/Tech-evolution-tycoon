#!/usr/bin/env python3
"""Animated 1970s era card icons: Home Computers (green CRT) and Game Consoles (Pong TV).

The GAME row icons themselves (public/icons/homepc.png and
public/icons/eras/consoles.png) are locked v5 art and are never written.
Each animation is a vertical strip of full 128 x 128 frames laid over the
still icon while the row works (src/lib/iconMotion.js, drawn by IconTile):

  public/icons/motion/homepc-strip.png     8 frames: a block cursor blinks
      after the last prompt line, and a faint phosphor scanline (background
      pixels one ramp step lighter) rolls down the glass.
  public/icons/motion/consoles-strip.png  20 frames: the ball rallies between
      the two paddles, bouncing off the top and bottom court lines and off
      each paddle, while both paddles track it. A dashed centre net is added.

Every frame starts from the still icon's own pixels, so the silhouette,
palette, lighting and bezel are unchanged; only pixels inside the CRT / TV
glass change. Frame 0 of the Home Computers strip is the still icon itself.
Colours come from the still icon's own palette (plus at most the still
icon's own light greys for the net), so no new hues, no #FFFFFF / #000000.

Usage (from the repo root):
  python3 scripts/art/era_1970s_icon_motion.py           # write the strips
  python3 scripts/art/era_1970s_icon_motion.py --check   # rebuild in memory,
      compare byte-for-byte with the committed strips, run the invariants
"""
import hashlib
import io
import os
import sys

from PIL import Image

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
HOMEPC = "public/icons/homepc.png"
CONSOLES = "public/icons/eras/consoles.png"
OUT = {
    "homepc": "public/icons/motion/homepc-strip.png",
    "consoles": "public/icons/motion/consoles-strip.png",
}
FRAMES = {"homepc": 8, "consoles": 20}
GROUND = (0x0D, 0x0E, 0x20)

# ---- Home Computers: green phosphor CRT -------------------------------------
# Glass inside the bezel (measured from the still icon).
HP_GLASS = (40, 32, 87, 63)  # x0, y0, x1, y1 inclusive
HP_BG = {(0x21, 0x5D, 0x35), (0x1B, 0x57, 0x30), (0x1D, 0x5A, 0x31)}
HP_LIFT = {  # scanline: background pixels take the text shadow green already on the glass
    (0x21, 0x5D, 0x35): (0x1D, 0x5A, 0x31),
    (0x1B, 0x57, 0x30): (0x1D, 0x5A, 0x31),
    (0x1D, 0x5A, 0x31): (0x1B, 0x57, 0x30),
}
HP_CURSOR = (69, 59, 2, 3)  # x, y, w, h: right after the last prompt line (ends x 67, row 60)
HP_CURSOR_COLOR = (0x50, 0xD2, 0x5F)
HP_SCAN_ROWS = [33, 37, 41, 45, 49, 53, 57, 61]


def homepc_frames(base):
    out = []
    for f in range(FRAMES["homepc"]):
        im = base.copy()
        px = im.load()
        if f > 0:
            y = HP_SCAN_ROWS[f]
            for x in range(HP_GLASS[0], HP_GLASS[2] + 1):
                c = px[x, y]
                if c in HP_LIFT:
                    px[x, y] = HP_LIFT[c]
        if 1 <= f <= 4:
            cx, cy, cw, ch = HP_CURSOR
            for y in range(cy, cy + ch):
                for x in range(cx, cx + cw):
                    px[x, y] = HP_CURSOR_COLOR
        out.append(im)
    return out


# ---- Game Consoles: Pong TV ---------------------------------------------------
TV_GLASS = (32, 35, 70, 72)
TV_BG = (0x3E, 0x42, 0x4A)
LEFT_PADDLE = (36, 44, 3, 13)   # x, y, w, h on the still icon
RIGHT_PADDLE = (64, 50, 3, 13)
BALL = (50, 52, 3, 3)
BALL_PATH = [
    (50, 52), (52, 56), (54, 60), (56, 64), (58, 60), (60, 56), (58, 52), (56, 48),
    (54, 44), (52, 48), (50, 52), (48, 56), (46, 60), (44, 64), (42, 60), (40, 56),
    (42, 52), (44, 48), (46, 44), (48, 48),
]
NET_X = 51
NET_ROWS = [42, 43, 46, 47, 50, 51, 54, 55, 58, 59, 62, 63, 66, 67]
NET_COLOR = (0x74, 0x74, 0x80)  # the TV's own bezel grey, readable on the slate glass
PADDLE_TOP_MIN, PADDLE_TOP_MAX = 41, 57  # keep paddles between the court lines (40 / 70)


def _clamp(v, lo, hi):
    return max(lo, min(hi, v))


def consoles_frames(base):
    bpx = base.load()
    # Sprites copied from the still icon.
    def cut(box):
        x, y, w, h = box
        return [[bpx[x + i, y + j] for i in range(w)] for j in range(h)]

    left_sprite = cut(LEFT_PADDLE)
    right_sprite = cut(RIGHT_PADDLE)
    ball_sprite = cut(BALL)

    # Clean glass: restore what sits under the baked paddles and ball.
    clean = base.copy()
    cpx = clean.load()
    for (x, y, w, h) in (LEFT_PADDLE, BALL):
        for j in range(h):
            for i in range(w):
                cpx[x + i, y + j] = TV_BG
    rx, ry, rw, rh = RIGHT_PADDLE
    for j in range(rh):
        y = ry + j
        for i in range(rw):
            x = rx + i
            left = bpx[rx - 1, y]
            right = bpx[rx + rw, y]
            # The glass dither beside the paddle: use the neighbour that is a
            # glass tone; when they differ, follow the left one (lit side).
            cpx[x, y] = left if left in (TV_BG, (0x38, 0x3C, 0x44)) else right

    out = []
    for f, (bx, by) in enumerate(BALL_PATH):
        im = clean.copy()
        px = im.load()
        # dashed centre net
        for y in NET_ROWS:
            if not (by <= y < by + 3 and bx <= NET_X < bx + 3):
                px[NET_X, y] = NET_COLOR
        ball_c = by + 1
        if f == 0:
            lt, rt = LEFT_PADDLE[1], RIGHT_PADDLE[1]
        else:
            lt = _clamp(ball_c - 6 - 3, PADDLE_TOP_MIN, PADDLE_TOP_MAX)
            rt = _clamp(ball_c - 6 + 3, PADDLE_TOP_MIN, PADDLE_TOP_MAX)
        for sprite, x0, top in ((left_sprite, LEFT_PADDLE[0], lt), (right_sprite, RIGHT_PADDLE[0], rt)):
            for j, row in enumerate(sprite):
                for i, c in enumerate(row):
                    px[x0 + i, top + j] = c
        for j, row in enumerate(ball_sprite):
            for i, c in enumerate(row):
                px[bx + i, by + j] = c
        # net drawn over the glass but under nothing else; redraw net pixels
        # that a paddle never covers (paddles sit at x 36-38 and 64-66).
        out.append(im)
    return out


def strip_of(frames):
    w, h = frames[0].size
    strip = Image.new("RGB", (w, h * len(frames)), GROUND)
    for i, fr in enumerate(frames):
        strip.paste(fr, (0, i * h))
    return strip


def png_bytes(im):
    buf = io.BytesIO()
    im.save(buf, format="PNG", optimize=False, compress_level=9)
    return buf.getvalue()


def build():
    hp = Image.open(os.path.join(ROOT, HOMEPC)).convert("RGB")
    co = Image.open(os.path.join(ROOT, CONSOLES)).convert("RGB")
    frames = {"homepc": homepc_frames(hp), "consoles": consoles_frames(co)}
    bases = {"homepc": hp, "consoles": co}
    return bases, frames


def luma(c):
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def invariants(bases, frames):
    problems = []
    report = []
    for key, glass in (("homepc", HP_GLASS), ("consoles", TV_GLASS)):
        base = bases[key]
        bpx = base.load()
        base_colors = set(base.get_flattened_data())
        allowed_extra = set()
        n = len(frames[key])
        if n != FRAMES[key]:
            problems.append(f"{key}: {n} frames")
        if key == "homepc" and frames[key][0].tobytes() != base.tobytes():
            problems.append("homepc: frame 0 differs from the still icon")
        max_colors = 0
        for i, fr in enumerate(frames[key]):
            if fr.size != (128, 128) or fr.mode != "RGB":
                problems.append(f"{key} frame {i}: size/mode {fr.size} {fr.mode}")
            px = fr.load()
            cols = set(fr.get_flattened_data())
            max_colors = max(max_colors, len(cols))
            if len(cols) > 64:
                problems.append(f"{key} frame {i}: {len(cols)} colors")
            if (255, 255, 255) in cols or (0, 0, 0) in cols:
                problems.append(f"{key} frame {i}: pure white/black")
            if max(luma(c) for c in cols) >= luma((0xFD, 0xFB, 0xF7)):
                problems.append(f"{key} frame {i}: pixel brighter than #FDFBF7")
            extra = cols - base_colors - allowed_extra
            if extra:
                problems.append(f"{key} frame {i}: colors outside the still palette {sorted(extra)}")
            if fr.getpixel((0, 0)) != GROUND:
                problems.append(f"{key} frame {i}: ground changed")
            # nothing outside the glass changes
            for y in range(128):
                for x in range(128):
                    if not (glass[0] <= x <= glass[2] and glass[1] <= y <= glass[3]):
                        if px[x, y] != bpx[x, y]:
                            problems.append(f"{key} frame {i}: change outside glass at {x},{y}")
                            break
        # loop: last frame -> frame 0 changes no more pixels than a typical step
        def diff(a, b):
            pa, pb = a.load(), b.load()
            return sum(1 for y in range(128) for x in range(128) if pa[x, y] != pb[x, y])
        steps = [diff(frames[key][i], frames[key][(i + 1) % n]) for i in range(n)]
        if steps[-1] > max(steps[:-1]):
            problems.append(f"{key}: loop seam {steps[-1]} > max step {max(steps[:-1])}")
        if min(steps) == 0:
            problems.append(f"{key}: two consecutive frames identical")
        report.append(f"{key}: {n} frames 128x128 RGB, max {max_colors} colors, step diffs {steps}")
    return problems, report


def main(argv):
    bases, frames = build()
    blobs = {k: png_bytes(strip_of(v)) for k, v in frames.items()}
    problems, report = invariants(bases, frames)
    if "--check" in argv:
        for k, rel in OUT.items():
            p = os.path.join(ROOT, rel)
            if not os.path.exists(p):
                problems.append(f"missing {rel}")
            elif open(p, "rb").read() != blobs[k]:
                problems.append(f"{rel} differs from a fresh rebuild")
    else:
        os.makedirs(os.path.join(ROOT, "public/icons/motion"), exist_ok=True)
        for k, rel in OUT.items():
            with open(os.path.join(ROOT, rel), "wb") as fh:
                fh.write(blobs[k])
    for line in report:
        print(line)
    for k, b in blobs.items():
        print(f"{OUT[k]} sha256 {hashlib.sha256(b).hexdigest()} {len(b)} bytes")
    if problems:
        for p in problems:
            print("FAIL", p)
        return 1
    print("OK" + (" (check: strips byte-identical to rebuild, invariants pass)" if "--check" in argv else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
