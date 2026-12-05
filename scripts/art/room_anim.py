#!/usr/bin/env python3
"""Room animation strips (Dec 4, 2026). Hand-scripted, no Retro Diffusion.

Same recipe as the approved storage-room reel spin (storage_room.py): a strip of
24 frames, one sprite wide each, played at 70 ms a frame, frame 0 first.
Writes (run from the repo root, only Pillow needed):

  public/rooms/mine/tail-<card>-strip.png           fan blades (open-air) or exhaust pulse (blowers)
  public/rooms/mine/fan-2021-strip.png              wall fan, 2021 mine backdrop only
  public/rooms/bench/sprites/case-atdesk-open-strip.png   PSU fan turning
  public/rooms/bench/sprites/case-mid-strip.png           PSU fan turning
  public/rooms/bench/sprites/cases/haf932-strip.png       230 mm front fan turning
  public/rooms/bench/sprites/screens/<monitor>-<mode>-strip.png   CRT scan roll + phosphor drift

  python3 scripts/art/room_anim.py            # write everything
  python3 scripts/art/room_anim.py --check    # exit 1 if a file on disk differs from what the script makes
"""
import math, sys
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[2]
PUB = ROOT / "public" / "rooms"
FRAMES = 24
SS = 8  # supersampling for the fan blades


# ---------------------------------------------------------------- fans
def fan_overlay(w, h, cx, cy, r_out, r_hub, blades, frame, cols, sweep=0.55):
    """RGBA overlay of a fan seen face-on at frame `frame` (one full turn in 24 frames).
    Blades are curved wedges; 15 deg a frame is under half the blade pitch for 5+ blades,
    so there is no wagon-wheel."""
    big = Image.new("L", (w * SS, h * SS), 0)
    d = ImageDraw.Draw(big)
    ang0 = -90 + frame * (360 / FRAMES)
    for k in range(blades):
        a = math.radians(ang0 + k * 360 / blades)
        pts = []
        steps = 10
        for i in range(steps + 1):          # leading edge, hub to tip, swept back
            t = i / steps
            r = r_hub + (r_out - r_hub) * t
            aa = a + sweep * t
            pts.append(((cx + r * math.cos(aa)) * SS, (cy + r * math.sin(aa)) * SS))
        wid = (360 / blades) * 0.42
        for i in range(steps, -1, -1):      # trailing edge
            t = i / steps
            r = r_hub + (r_out - r_hub) * t
            aa = a + sweep * t + math.radians(wid) * (0.55 + 0.45 * (1 - t))
            pts.append(((cx + r * math.cos(aa)) * SS, (cy + r * math.sin(aa)) * SS))
        d.polygon(pts, fill=255)
    cov = big.resize((w, h), Image.BOX)
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    px = out.load()
    cv = cov.load()
    for y in range(h):
        for x in range(w):
            c = cv[x, y]
            dist = math.hypot(x + 0.5 - cx, y + 0.5 - cy)
            if dist > r_out + 0.2:
                continue
            if c >= 150:
                px[x, y] = cols["blade"] + (255,)
            elif c >= 70:
                px[x, y] = cols["edge"] + (255,)
    # hub
    d2 = ImageDraw.Draw(out)
    d2.ellipse([cx - r_hub, cy - r_hub, cx + r_hub - 1, cy + r_hub - 1], fill=cols["hub"] + (255,))
    return out


def disc_fill(img, cx, cy, r, color):
    px = img.load()
    for y in range(img.height):
        for x in range(img.width):
            if math.hypot(x + 0.5 - cx, y + 0.5 - cy) <= r:
                px[x, y] = color + (255,)


def strip_of(frames):
    w, h = frames[0].size
    strip = Image.new("RGBA", (w * len(frames), h), (0, 0, 0, 0))
    for i, fr in enumerate(frames):
        strip.paste(fr, (i * w, 0))   # no mask: keep every alpha value
    return strip


def psu_fan_strip(src, cx, cy, r_out, r_hub, blades, name_out):
    base = Image.open(src).convert("RGBA")
    cols = {"blade": (118, 120, 128), "edge": (78, 80, 88), "hub": (176, 178, 186)}
    frames = []
    for f in range(FRAMES):
        fr = base.copy()
        disc_fill(fr, cx, cy, r_out, (24, 24, 30))                  # dark well behind the blades
        fr.alpha_composite(fan_overlay(base.width, base.height, cx, cy, r_out - 0.3, r_hub, blades, f, cols))
        frames.append(fr)
    return name_out, strip_of(frames)


def haf_strip():
    src = PUB / "bench/sprites/cases/haf932.png"
    base = Image.open(src).convert("RGBA")
    cx, cy = 25.0, 27.0           # centre of the red LED ring (x 10-39, y 12-41)
    cols = {"blade": (84, 86, 96), "edge": (62, 64, 72), "hub": (150, 152, 160)}
    frames = []
    for f in range(FRAMES):
        fr = base.copy()
        disc_fill(fr, cx, cy, 12.3, (30, 30, 36))
        fr.alpha_composite(fan_overlay(base.width, base.height, cx, cy, 12.0, 3, 9, f, cols, sweep=0.5))
        # the LED ring stays; re-stamp its red pixels from the still on top
        bp, fp = base.load(), fr.load()
        for y in range(base.height):
            for x in range(base.width):
                r, g, b, a = bp[x, y]
                if a > 128 and r > 150 and g < 80:
                    fp[x, y] = (r, g, b, a)
        frames.append(fr)
    return PUB / "bench/sprites/cases/haf932-strip.png", strip_of(frames)


# ---------------------------------------------------------------- mine card tails
# [gap columns, y0, y1, glint colour, fin dark colour] measured on the 12x28 tail sprites
# (scripts/art/mine_rig.py tail_sprite): the rear fan's blade tips pass the fin gaps.
TAILS = {
    "raster3060": dict(cols=[5, 7], y0=8, y1=22, glint=(138, 144, 160)),
    "raster3090": dict(cols=[3, 5, 7, 9], y0=7, y1=21, glint=(150, 156, 172)),
    "raster4090": dict(cols=[4, 6, 8], y0=7, y1=23, glint=(112, 112, 160)),
    "alder6990":  dict(cols=list(range(3, 10)), y0=7, y1=23, glint=(104, 36, 42), rows="even"),
}


def _blend(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t + 0.5) for i in range(3)) + (255,)


def tail_strip(cid):
    """Seen from the tail the card is edge-on, so a fan on its face is an edge-on disc.
    Three blades, 120 deg apart, sweep through every fin gap as a 2-row tip (a bright
    glint plus a darker body row) so the rotation reads at phone size without flicker."""
    base = Image.open(PUB / f"mine/tail-{cid}.png").convert("RGBA")
    t = TAILS[cid]
    cy = (t["y0"] + t["y1"]) / 2
    rad = (t["y1"] - t["y0"]) / 2
    glint = t["glint"]
    body = tuple(max(0, int(v * 0.45)) for v in glint)
    frames = []
    for f in range(FRAMES):
        fr = base.copy()
        px = fr.load()
        th = 2 * math.pi * f / FRAMES
        # sub-pixel row so neighbouring frames share a 1-row fade and don't pop
        for k in range(3):
            yf = cy + rad * math.sin(th + k * 2 * math.pi / 3)
            if t.get("rows") == "even":
                yf = t["y0"] + ((yf - t["y0"]) / 2) * 2
            y0 = int(math.floor(yf))
            frac = yf - y0
            for x in t["cols"]:
                for yy, w in ((y0, 1 - frac), (y0 + 1, frac)):
                    if yy < t["y0"] or yy > t["y1"]:
                        continue
                    cur = px[x, yy][:3]
                    # 2-row tip: the nearer row is the glint, the other a darker body
                    col = _blend(cur, glint if w > 0.45 else body, 0.55 + 0.35 * w)
                    px[x, yy] = col
        frames.append(fr)
    return PUB / f"mine/tail-{cid}-strip.png", strip_of(frames)


# Closed-tail blower cards: no fan is visible from the tail, but the exhaust
# opening (or the rear grille slits) takes a slow shade pulse, like warm air
# leaving the shroud. No failing-device flicker.
BLOWERS = {
    "artix5870": {"cells": [(x, y) for y in list(range(8, 14)) + list(range(16, 23)) for x in range(3, 8)], "sheen": 28},
    "artix5970": {"cells": [(x, y) for y in range(7, 24) for x in range(3, 8) if True]},
    "alder7970": {"cells": [(x, y) for y in list(range(6, 8)) + list(range(9, 11)) for x in range(3, 8)]},
    "raster1080": {"cells": [(x, y) for y in range(8, 23) for x in range(3, 8)]},
}


def blower_strip(cid):
    """Subtle exhaust pulse on the closed tail: vent pixels ease +-8% over the loop.
    A card whose vents are nearly black (the 5870) also gets a wrapping sheen so
    the motion reads at phone size; other blowers keep the original pulse."""
    base = Image.open(PUB / f"mine/tail-{cid}.png").convert("RGBA")
    cells = BLOWERS[cid]["cells"]
    sheen = BLOWERS[cid].get("sheen", 0)
    frames = []
    ys = [y for _, y in cells]
    y0, y1 = (min(ys), max(ys)) if ys else (0, 0)
    span = (y1 - y0 + 1) or 1
    for f in range(FRAMES):
        fr = base.copy()
        px = fr.load()
        if sheen:
            pos = y0 + (f / FRAMES) * span
            breathe = 7 * (0.5 + 0.5 * math.sin(2 * math.pi * f / FRAMES))
            for x, y in cells:
                r, g, b, a = px[x, y]
                if a < 16:
                    continue
                d = abs(y - pos)
                d = min(d, span - d)
                add = sheen * max(0.0, 1.0 - d / 2.4) + breathe
                px[x, y] = (
                    min(255, int(r + add + 0.5)),
                    min(255, int(g + add * 0.9 + 0.5)),
                    min(255, int(b + add * 0.7 + 0.5)),
                    a,
                )
        else:
            gain = 1.0 + 0.08 * math.sin(2 * math.pi * f / FRAMES)
            for x, y in cells:
                r, g, b, a = px[x, y]
                if a < 16:
                    continue
                px[x, y] = (
                    max(0, min(255, int(r * gain + 0.5))),
                    max(0, min(255, int(g * gain + 0.5))),
                    max(0, min(255, int(b * gain + 0.5))),
                    a,
                )
        frames.append(fr)
    return PUB / f"mine/tail-{cid}-strip.png", strip_of(frames)


# 2021 Bitbark wall fan, measured on base-2021.png (square housing, 8 blades).
WALL_FAN = {
    "base": PUB / "mine/base-2021.png",
    "out": PUB / "mine/fan-2021-strip.png",
    "box": (302, 34, 42, 40),   # x, y, w, h
    "cx": 21.5, "cy": 20.0,     # centre in box space
    "r_out": 16.0, "r_hub": 3.5, "blades": 8,
}


def wall_fan_strip():
    """24-frame spin of the 2021 mine wall fan. Frame 0 is the still crop, so
    the overlay never pops. Later frames redraw the blade disc only; the
    housing and wall around it stay the still pixels."""
    info = WALL_FAN
    base = Image.open(info["base"]).convert("RGBA")
    x, y, w, h = info["box"]
    still = base.crop((x, y, x + w, y + h))
    cols = {"blade": (86, 96, 112), "edge": (50, 56, 68), "hub": (150, 156, 168)}
    # dark well behind the blades, sampled from the still disc
    well = (14, 16, 22)
    frames = [still.copy()]
    for f in range(1, FRAMES):
        fr = still.copy()
        disc_fill(fr, info["cx"], info["cy"], info["r_out"] - 0.2, well)
        fr.alpha_composite(fan_overlay(
            w, h, info["cx"], info["cy"], info["r_out"] - 0.4, info["r_hub"],
            info["blades"], f, cols, sweep=0.35,
        ))
        # re-stamp anything outside the blade disc (the square frame) from the still
        sp, fp = still.load(), fr.load()
        for yy in range(h):
            for xx in range(w):
                if math.hypot(xx + 0.5 - info["cx"], yy + 0.5 - info["cy"]) > info["r_out"] + 0.4:
                    fp[xx, yy] = sp[xx, yy]
        frames.append(fr)
    return info["out"], strip_of(frames)


# ---------------------------------------------------------------- CRT screens
def crt_strip(src):
    """Subtle: fixed scan lines (every other row 6% darker), a slow phosphor drift of +-3% over the loop,
    and one soft dark band that rolls down the glass in 18 of the 24 frames (centre row 12% darker, the
    rows beside it 6%). Nothing flashes; frame 0 has no band."""
    base = Image.open(src).convert("RGBA")
    w, h = base.size
    frames = []
    for f in range(FRAMES):
        gain = 1.0 + 0.03 * math.sin(2 * math.pi * f / FRAMES)
        band = None
        if 3 <= f < 21:
            band = -2 + (f - 3) * (h + 4) / 17.0
        fr = base.copy()
        px = fr.load()
        for y in range(h):
            row = gain * (0.94 if y % 2 else 1.0)
            if band is not None:
                dd = abs(y - band)
                if dd < 0.75:
                    row *= 0.88
                elif dd < 1.75:
                    row *= 0.94
            for x in range(w):
                r, g, b, a = px[x, y]
                px[x, y] = (min(255, int(r * row + 0.5)), min(255, int(g * row + 0.5)), min(255, int(b * row + 0.5)), a)
        frames.append(fr)
    return src.with_name(src.stem + "-strip.png"), strip_of(frames)


def all_outputs():
    outs = []
    for cid in TAILS:
        outs.append(tail_strip(cid))
    for cid in BLOWERS:
        outs.append(blower_strip(cid))
    outs.append(wall_fan_strip())
    for stem, cx, cy, ro, rh, nb in (("case-atdesk-open", 15.0, 15.0, 5.0, 1.5, 5), ("case-mid", 44.0, 15.0, 5.0, 1.5, 5)):
        name, im = psu_fan_strip(PUB / f"bench/sprites/{stem}.png", cx, cy, ro, rh, nb, PUB / f"bench/sprites/{stem}-strip.png")
        outs.append((name, im))
    outs.append(haf_strip())
    for p in sorted((PUB / "bench/sprites/screens").glob("*.png")):
        if p.stem.endswith("-strip"):
            continue
        outs.append(crt_strip(p))
    return outs


def main():
    check = "--check" in sys.argv
    bad = 0
    for path, im in all_outputs():
        if check:
            have = Image.open(path).convert("RGBA") if path.exists() else None
            if have is None or have.tobytes() != im.tobytes() or have.size != im.size:
                print("DIFFERS", path.relative_to(ROOT))
                bad += 1
        else:
            im.save(path, optimize=True)
            print(path.relative_to(ROOT), im.size)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
