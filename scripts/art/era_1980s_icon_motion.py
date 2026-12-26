#!/usr/bin/env python3
"""Animated 1980s era card icons: Supercomputers (Cray-style column gleam),
Workstations (GUI pointer + tower LED) and Laptops (LCD block cursor + LED).

The GAME row icons (public/icons/eras/supercomputers.png,
public/icons/eras/workstations.png, public/icons/eras/laptops.png) are locked
v5 art and are never written. Each animation is a vertical strip of full
128 x 128 frames laid over the still icon while the row works
(src/lib/iconMotion.js, drawn by IconTile), the same mechanism as the 1970s
strips from scripts/art/era_1970s_icon_motion.py:

  public/icons/motion/supercomputers-strip.png  16 frames: a soft gleam
      travels down the polished column panels and bench cushions and back
      up (ping-pong), each panel pixel in the band stepping up to two
      ramp steps lighter, with dithered shoulders.
  public/icons/motion/workstations-strip.png    12 frames: the arrow pointer
      glides from the desktop into the front window and back, and the
      tower's green activity LED flickers.
  public/icons/motion/laptops-strip.png          8 frames: a dark block
      cursor blinks after the last text line on the LCD, a faint
      refresh row rolls down the glass, and the base's green power LED
      dips once per loop.

Every frame starts from the still icon's own pixels, so the silhouette,
palette, lighting and bezels are unchanged; only pixels inside the column
panels / bench cushions, the CRT glass, the LCD glass and the two existing
green LEDs change. Frame 0 of the Supercomputers and Laptops strips
is the still icon itself; the Workstations pointer is drawn on every
frame (it glides back to its start on the loop).
Colours come only from the still icon's own palette.

Usage (from the repo root):
  python3 scripts/art/era_1980s_icon_motion.py           # write the strips
  python3 scripts/art/era_1980s_icon_motion.py --check   # rebuild in memory,
      compare byte-for-byte with the committed strips, run the invariants
"""
import hashlib
import io
import os
import sys

from PIL import Image

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
BASE = {
    "supercomputers": "public/icons/eras/supercomputers.png",
    "workstations": "public/icons/eras/workstations.png",
    "laptops": "public/icons/eras/laptops.png",
}
OUT = {k: "public/icons/motion/%s-strip.png" % k for k in BASE}
FRAMES = {"supercomputers": 16, "workstations": 12, "laptops": 8}
GROUND = (0x0D, 0x0E, 0x20)


def C(h):
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def pingpong(f, n):
    span = 2 * n - 2
    k = f % span
    return k if k < n else span - k


# ---- Supercomputers: gleam down the column panels ---------------------------
SC_TOP = (26, 81)     # upper column panels, rows inclusive
SC_BENCH = (85, 97)   # padded bench cushions, rows inclusive
SC_X = (21, 107)
# One ramp step lighter, staying inside each material's own ramp.
SC_LIFT = {C(h): C(v) for h, v in {
    # silver panels: two ramp steps lighter in the core
    "ADB3BB": "DEE0E2", "A7ADB5": "DEE0E2", "A0A6AE": "CCD0D3", "9CA3AA": "ADB3BB",
    "A4A9B3": "CCD0D3", "A9B0B7": "DEE0E2", "ABB0BA": "DEE0E2", "B4BABF": "DEE0E2",
    "B3B1B9": "DEE0E2", "B6B6BB": "DEE0E2", "BCBABD": "DEE0E2", "B2B3B7": "DEE0E2",
    "CCD0D3": "E2E3E7", "DEE0E2": "E2E3E7",
    # blue panels and bench cushions
    "2B53AD": "7692CC", "254DA7": "7692CC", "1E46A0": "4668A8", "214AA3": "4668A8",
    "2249A5": "4668A8", "1D479F": "4668A8", "1F44A3": "4668A8", "244FAB": "4668A8",
    "284DA7": "4668A8", "274EA5": "4668A8", "2950AC": "7692CC", "2F5AB4": "7692CC",
    "4668A8": "A8BADE", "7692CC": "ACBDE3", "A8BADE": "ACBDE3", "A4B7DA": "ACBDE3",
    "A0B4D6": "ACBDE3", "A9B8E1": "ACBDE3",
}.items()}
SC_BANDS = 12  # gleam positions, top to bottom


def supercomputers_frames(base):
    out = []
    y0, y1 = SC_TOP[0], SC_BENCH[1]
    for f in range(FRAMES["supercomputers"]):
        im = base.copy()
        if f == 0:
            out.append(im)
            continue
        px = im.load()
        k = pingpong(f, SC_BANDS)
        yc = y0 + 2 + (y1 - y0 - 4) * k / (SC_BANDS - 1)
        for y in range(y0, y1 + 1):
            if SC_TOP[1] < y < SC_BENCH[0]:
                continue
            d = abs(y - yc)
            if d > 2.5:
                continue
            for x in range(SC_X[0], SC_X[1] + 1):
                c = px[x, y]
                if c not in SC_LIFT:
                    continue
                # core rows always lift; the 2 px shoulders dither 50%.
                if d <= 1.0 or (x + y) % 2 == 0:
                    px[x, y] = SC_LIFT[c]
        out.append(im)
    return out


# ---- Workstations: arrow pointer glides across the GUI, tower LED flickers ---
WS_GLASS = (27, 48, 61, 77)
WS_LED = [(76, 92), (77, 92), (76, 93), (77, 93)]  # the tower's existing green LED
WS_LED_BOX = (76, 92, 77, 93)
WS_LED_DIM = C("3E4048")  # the tower panel grey around the LED
WS_LED_LIT = {0, 1, 2, 6, 7, 10}
ARROW = [
    "K......",
    "KWK....",
    "KWWK...",
    "KWWWK..",
    "KWWWWK.",
    "KWWWWWK",
    "KWWWKKK",
    "KWKKWK.",
    "KK..KWK",
    ".....KK",
]
ARROW_INK = C("0B0D14")
ARROW_FILL = C("F2F1F0")
# Tip positions: from the lower-left desktop up into the front window and back.
WS_PATH = [(30, 66), (32, 65), (34, 64), (36, 63), (38, 62), (40, 61), (42, 60)]


def draw_arrow(px, x0, y0):
    for j, row in enumerate(ARROW):
        for i, ch in enumerate(row):
            if ch == "K":
                px[x0 + i, y0 + j] = ARROW_INK
            elif ch == "W":
                px[x0 + i, y0 + j] = ARROW_FILL


def workstations_frames(base):
    out = []
    for f in range(FRAMES["workstations"]):
        im = base.copy()
        px = im.load()
        x, y = WS_PATH[pingpong(f, len(WS_PATH))]
        draw_arrow(px, x, y)
        if f not in WS_LED_LIT:
            for lx, ly in WS_LED:
                px[lx, ly] = WS_LED_DIM
        out.append(im)
    return out


# ---- Laptops: LCD block cursor blinks, base power LED dips ------------------
LP_GLASS = (30, 30, 97, 75)
LP_CURSOR = (56, 59, 2, 3)  # x, y, w, h: right after the short text line at row 60
LP_CURSOR_COLOR = C("495D49")  # the LCD's own text green
LP_LED = [(30, 90), (31, 90), (30, 91), (31, 91)]  # the base's existing green LED
LP_LED_BOX = (30, 90, 31, 91)
# LCD refresh: one faint row of background pixels one ramp step darker rolls
# down the glass (frames 1-7), so every frame differs.
LP_SCAN_X = (32, 95)
LP_SCAN_ROWS = [None, 33, 39, 45, 51, 57, 63, 69]
LP_SCAN = {C(h): C(v) for h, v in {
    "7B8F71": "75896B", "75896B": "6E8264", "778C6D": "75896B",
    "798C70": "75896B", "75896C": "6E8264", "828F78": "7B8F71",
}.items()}


def laptops_frames(base):
    bpx = base.load()
    out = []
    for f in range(FRAMES["laptops"]):
        im = base.copy()
        px = im.load()
        if 1 <= f <= 4:
            cx, cy, cw, ch = LP_CURSOR
            for y in range(cy, cy + ch):
                for x in range(cx, cx + cw):
                    px[x, y] = LP_CURSOR_COLOR
        sy = LP_SCAN_ROWS[f]
        if sy is not None:
            cx, cy, cw, ch = LP_CURSOR
            for x in range(LP_SCAN_X[0], LP_SCAN_X[1] + 1):
                if 1 <= f <= 4 and cx <= x < cx + cw and cy <= sy < cy + ch:
                    continue  # the lit cursor stays solid
                c = px[x, sy]
                if c in LP_SCAN:
                    px[x, sy] = LP_SCAN[c]
        if f in (5, 6):
            # LED off: the base plastic two pixels to the left.
            for x, y in LP_LED:
                px[x, y] = bpx[x - 2, y]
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
    bases = {k: Image.open(os.path.join(ROOT, p)).convert("RGB") for k, p in BASE.items()}
    frames = {
        "supercomputers": supercomputers_frames(bases["supercomputers"]),
        "workstations": workstations_frames(bases["workstations"]),
        "laptops": laptops_frames(bases["laptops"]),
    }
    return bases, frames


def luma(c):
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def inside(x, y, box):
    return box[0] <= x <= box[2] and box[1] <= y <= box[3]


def allowed(key, x, y):
    if key == "supercomputers":
        return SC_X[0] <= x <= SC_X[1] and (SC_TOP[0] <= y <= SC_TOP[1] or SC_BENCH[0] <= y <= SC_BENCH[1])
    if key == "workstations":
        return inside(x, y, WS_GLASS) or inside(x, y, WS_LED_BOX)
    return inside(x, y, LP_GLASS) or inside(x, y, LP_LED_BOX)


def invariants(bases, frames):
    problems = []
    report = []
    for key in BASE:
        base = bases[key]
        bpx = base.load()
        base_colors = set(base.get_flattened_data())
        n = len(frames[key])
        if n != FRAMES[key]:
            problems.append(f"{key}: {n} frames")
        if key != "workstations" and frames[key][0].tobytes() != base.tobytes():
            problems.append(f"{key}: frame 0 differs from the still icon")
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
            extra = cols - base_colors
            if extra:
                problems.append(f"{key} frame {i}: colors outside the still palette {sorted(extra)}")
            if fr.getpixel((0, 0)) != GROUND:
                problems.append(f"{key} frame {i}: ground changed")
            bad = [(x, y) for y in range(128) for x in range(128) if px[x, y] != bpx[x, y] and not allowed(key, x, y)]
            if bad:
                problems.append(f"{key} frame {i}: {len(bad)} changes outside the motion area, first {bad[0]}")

        def diff(a, b):
            pa, pb = a.load(), b.load()
            return sum(1 for y in range(128) for x in range(128) if pa[x, y] != pb[x, y])
        steps = [diff(frames[key][i], frames[key][(i + 1) % n]) for i in range(n)]
        if steps[-1] > max(steps[:-1]):
            problems.append(f"{key}: loop seam {steps[-1]} > max step {max(steps[:-1])}")
        if min(steps) == 0:
            problems.append(f"{key}: two consecutive frames identical")
        report.append(f"{key}: {n} frames 128x128 RGB, max {max_colors} colors of {len(base_colors)} on the still, step diffs {steps}")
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
