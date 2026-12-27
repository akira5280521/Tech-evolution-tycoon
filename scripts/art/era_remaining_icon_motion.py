#!/usr/bin/env python3
"""Deterministic animated icon strips for the remaining Earth era cards (1990s-2020s).

Each strip is a vertical stack of 128x128 opaque RGB frames saved under
public/icons/motion/<id>-strip.png. Locked still icons are read-only inputs.

Invariants enforced by --check:
  - 128x128 opaque RGB frames on #0D0E20
  - Palette of every frame is a strict subset of its locked still icon's palette
    (hence <=48 colors, zero #FFFFFF/#000000, brightest < #FDFBF7)
  - Zero pixels changed outside each icon's active motion mask
  - Every consecutive frame step changes pixels, and loops seamlessly
  - 3/3 byte-identical deterministic rebuilds matching the files on disk
"""

from __future__ import annotations

import hashlib
import io
import math
import os
import sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
MOTION_DIR = ROOT / "public" / "icons" / "motion"
GRID = 128
BG = (13, 14, 32)

BAYER4 = (
    (0, 8, 2, 10),
    (12, 4, 14, 6),
    (3, 11, 1, 9),
    (15, 7, 13, 5),
)


def bayer(x: int, y: int) -> float:
    return (BAYER4[y & 3][x & 3] + 0.5) / 16.0


def load_still(rel: str) -> Image.Image:
    im = Image.open(ROOT / rel)
    assert im.mode == "RGB" and im.size == (GRID, GRID), f"unexpected still: {rel}"
    return im


def nearest_color(c: tuple[int, int, int], palette: list[tuple[int, int, int]]) -> tuple[int, int, int]:
    r, g, b = c
    return min(palette, key=lambda p: (p[0] - r) ** 2 + (p[1] - g) ** 2 + (p[2] - b) ** 2)


def lum(c: tuple[int, int, int]) -> float:
    return 0.299 * c[0] + 0.587 * c[1] + 0.114 * c[2]


def save_png_bytes(im: Image.Image) -> bytes:
    buf = io.BytesIO()
    im.save(buf, format="PNG", optimize=True, compress_level=9)
    return buf.getvalue()


def stack_frames(frames: list[Image.Image]) -> Image.Image:
    strip = Image.new("RGB", (GRID, GRID * len(frames)))
    for i, fr in enumerate(frames):
        strip.paste(fr, (0, i * GRID))
    return strip


# ---------------------------------------------------------------------------
# 1. dialup (1991) - 12 frames: radio wave pulse + modem TX/RX/CD LEDs
# ---------------------------------------------------------------------------
def build_dialup(still: Image.Image) -> tuple[list[Image.Image], set[tuple[int, int]]]:
    px0 = still.load()
    # Classify the 3 wave arcs by distance from (92, 60)
    wave_pixels: list[tuple[int, int, int]] = []
    for y in range(45, 59):
        for x in range(79, 106):
            c = px0[x, y]
            if c[2] > 180 and c[1] > 150 and c[0] < 100:
                d = math.hypot(x - 92.0, y - 60.0)
                arc = 0 if d < 7.2 else (1 if d < 11.2 else 2)
                wave_pixels.append((x, y, arc))

    # 5 modem LEDs (2x2 each) at x=80,85,90,95,100, y=80..81
    led_xs = [80, 85, 90, 95, 100]
    led_pixels = [(lx + dx, 80 + dy) for lx in led_xs for dy in (0, 1) for dx in (0, 1)]
    mask = {(x, y) for x, y, _ in wave_pixels} | set(led_pixels)

    # Colors from dialup's own palette
    c_wave_bright = (0x78, 0xaa, 0xe6)
    c_wave_mid = (0x3c, 0xbf, 0xe6)
    c_wave_dim = (0x46, 0x68, 0xa8)
    c_wave_off = (0x1a, 0x20, 0x30)
    c_led_off = (0x12, 0x1a, 0x20)

    # Per-LED on/off pattern across 12 frames (power LED 0 stays on, TX/RX/CD/OH dance)
    led_pattern = [
        (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1),  # power (red)
        (1, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1, 1),  # TX (green)
        (0, 1, 1, 0, 1, 1, 0, 1, 0, 1, 1, 0),  # CD (amber)
        (1, 0, 1, 1, 1, 0, 1, 1, 0, 1, 0, 1),  # RX (green)
        (1, 0, 0, 1, 0, 1, 0, 0, 1, 0, 1, 0),  # OH/AA (red)
    ]

    frames: list[Image.Image] = []
    n_frames = 12
    for f in range(n_frames):
        im = still.copy()
        px = im.load()
        # Traveling radial wave pulse: phase sweeps inner(0) -> mid(1) -> outer(2)
        phase = (f / n_frames) * 3.0
        for x, y, arc in wave_pixels:
            dist = (phase - arc) % 3.0
            if dist < 0.75:
                px[x, y] = c_wave_bright if (x + y) % 2 == 0 else c_wave_mid
            elif dist < 1.55:
                px[x, y] = px0[x, y]
            elif dist < 2.25:
                px[x, y] = c_wave_dim
            else:
                px[x, y] = c_wave_off

        for i, lx in enumerate(led_xs):
            on = led_pattern[i][f]
            if not on:
                for dy in (0, 1):
                    for dx in (0, 1):
                        px[lx + dx, 80 + dy] = c_led_off
        frames.append(im)
    return frames, mask


# ---------------------------------------------------------------------------
# 2. multimedia (1993) - 12 frames: rotating rainbow CD-ROM sheen + drive LED
# ---------------------------------------------------------------------------
def build_multimedia(still: Image.Image) -> tuple[list[Image.Image], set[tuple[int, int]]]:
    px0 = still.load()
    cd_colors = {
        (0x2b, 0x99, 0xa3), (0x85, 0x49, 0xad), (0xbf, 0x49, 0x8f), (0xcb, 0xad, 0x49),
        (0x89, 0x4c, 0xb2), (0x2f, 0x9c, 0xa8), (0xd1, 0xb1, 0x4b), (0xcf, 0xb0, 0x4e),
        (0xc7, 0xaa, 0x45), (0xc8, 0xa8, 0x47), (0xcd, 0xb3, 0x4f),
    }
    cx, cy = 64.0, 80.0
    cd_pixels: set[tuple[int, int]] = set()
    for y in range(58, 102):
        for x in range(42, 86):
            if px0[x, y] in cd_colors:
                cd_pixels.add((x, y))

    # Rainbow cycle using exact CD colors
    rainbow = [
        (0x2f, 0x9c, 0xa8),  # cyan
        (0x2b, 0x99, 0xa3),  # teal
        (0x85, 0x49, 0xad),  # purple
        (0x89, 0x4c, 0xb2),  # bright purple
        (0xbf, 0x49, 0x8f),  # magenta
        (0xc7, 0xaa, 0x45),  # gold
        (0xd1, 0xb1, 0x4b),  # bright gold
        (0xcb, 0xad, 0x49),  # warm gold
    ]
    led_pixels = {(50, 44), (51, 44)}
    c_led_off = (0x32, 0x36, 0x42)
    mask = cd_pixels | led_pixels

    frames: list[Image.Image] = []
    n_frames = 12
    for f in range(n_frames):
        im = still.copy()
        px = im.load()
        ang_shift = (f / n_frames) * 2.0 * math.pi
        for x, y in cd_pixels:
            dx, dy = x - cx, y - cy
            ang = (math.atan2(dy, dx) + ang_shift) % (2.0 * math.pi)
            # Symmetric 2-lobe iridescent reflection like a real spinning CD
            t = ((ang / math.pi) * len(rainbow)) % len(rainbow)
            idx = int(t + (bayer(x, y) - 0.5) * 0.65) % len(rainbow)
            px[x, y] = rainbow[idx]
        # Drive busy LED blinks periodically
        if f in (2, 3, 7, 8, 10):
            for lx, ly in led_pixels:
                px[lx, ly] = c_led_off
        frames.append(im)
    return frames, mask


# ---------------------------------------------------------------------------
# 3. accel3d (1996) - 12 frames: 3D chip sheen + VRAM bank pulse
# ---------------------------------------------------------------------------
def build_accel3d(still: Image.Image) -> tuple[list[Image.Image], set[tuple[int, int]]]:
    px0 = still.load()
    chip_darks = {
        (0x25, 0x25, 0x2f), (0x1f, 0x1f, 0x29), (0x18, 0x18, 0x22),
        (0x21, 0x22, 0x2b), (0x23, 0x22, 0x2e), (0x1f, 0x1f, 0x2a),
    }
    big_chips = [
        (38, 52, 54, 68),
        (64, 52, 80, 68),
    ]
    vram_chips = [(36 + i * 8, 74, 39 + i * 8, 79) for i in range(9)]

    big_pixels: set[tuple[int, int]] = set()
    for x0, y0, x1, y1 in big_chips:
        for y in range(y0 + 1, y1):
            for x in range(x0 + 1, x1):
                if px0[x, y] in chip_darks:
                    big_pixels.add((x, y))

    vram_sets: list[list[tuple[int, int]]] = []
    for x0, y0, x1, y1 in vram_chips:
        pts = [(x, y) for y in range(y0 + 1, y1) for x in range(x0 + 1, x1) if px0[x, y] in chip_darks]
        vram_sets.append(pts)

    mask = set(big_pixels)
    for pts in vram_sets:
        mask.update(pts)

    c_sheen_hi = (0x78, 0xaa, 0xe6)
    c_sheen_mid = (0x46, 0x68, 0xa8)
    c_sheen_soft = (0x6e, 0x74, 0x82)

    frames: list[Image.Image] = []
    n_frames = 12
    for f in range(n_frames):
        im = still.copy()
        px = im.load()
        # Diagonal sheen sweeps across the two main 3D chips
        band = 84.0 + (f / n_frames) * 72.0  # sweeps x+y from 84..156
        for x, y in big_pixels:
            d = abs((x + y) - band)
            if d < 2.2:
                px[x, y] = c_sheen_hi if bayer(x, y) > 0.35 else c_sheen_mid
            elif d < 5.0 and bayer(x, y) < (1.0 - (d - 2.2) / 2.8) * 0.65:
                px[x, y] = c_sheen_soft

        # Memory bus pulse travels smoothly across the 9 VRAM chips (wraps cleanly)
        pos = (f / n_frames) * 9.0
        for i, pts in enumerate(vram_sets):
            dist = min(abs(i - pos), 9.0 - abs(i - pos))
            if dist < 0.85:
                for x, y in pts:
                    px[x, y] = c_sheen_hi if (x + y) % 2 == 0 else c_sheen_mid
            elif dist < 1.6:
                for x, y in pts:
                    px[x, y] = c_sheen_soft
        frames.append(im)
    return frames, mask


# ---------------------------------------------------------------------------
# 4. gpu (1999) - 8 frames: spinning cooling fan blades
# ---------------------------------------------------------------------------
def build_gpu(still: Image.Image) -> tuple[list[Image.Image], set[tuple[int, int]]]:
    px0 = still.load()
    cx, cy = 64.5, 63.0
    # Fan interior ring (exclude center hub r<3.2 and outer shroud r>11.8)
    fan_pixels: set[tuple[int, int]] = set()
    for y in range(49, 78):
        for x in range(51, 79):
            r = math.hypot(x - cx, y - cy)
            if 3.2 <= r <= 11.8:
                fan_pixels.add((x, y))

    frames: list[Image.Image] = []
    n_frames = 8
    # 7-blade fan symmetry -> 1/7 full turn per cycle loops seamlessly!
    blade_period = (2.0 * math.pi) / 7.0
    for f in range(n_frames):
        im = still.copy()
        px = im.load()
        theta = (f / n_frames) * blade_period
        cos_t = math.cos(-theta)
        sin_t = math.sin(-theta)
        for x, y in fan_pixels:
            dx, dy = x - cx, y - cy
            sx = int(round(cx + dx * cos_t - dy * sin_t))
            sy = int(round(cy + dx * sin_t + dy * cos_t))
            if (sx, sy) in fan_pixels:
                px[x, y] = px0[sx, sy]
        frames.append(im)
    return frames, fan_pixels


# ---------------------------------------------------------------------------
# 5. cloud (2006) - 12 frames: data packets on cloud links + rack blade LEDs
# ---------------------------------------------------------------------------
def build_cloud(still: Image.Image) -> tuple[list[Image.Image], set[tuple[int, int]]]:
    px0 = still.load()
    # 3 vertical link columns between cloud and server racks
    link_cols = [
        [(52, y) for y in range(57, 68)],
        [(64, y) for y in range(57, 69)],
        [(76, y) for y in range(57, 68)],
    ]
    # Rack blade LEDs: 6 rows x 2 racks x (green + cyan pair)
    led_ys = [72, 78, 84, 90, 96, 102]
    green_leds = [(x0, y) for y in led_ys for x0 in (35, 73)]
    cyan_leds = [(x0, y) for y in led_ys for x0 in (39, 77)]

    mask: set[tuple[int, int]] = set()
    for col in link_cols:
        mask.update(col)
    for x0, y in green_leds + cyan_leds:
        mask.add((x0, y))
        mask.add((x0 + 1, y))

    c_pkt_hi = (0xec, 0xf1, 0xf4)
    c_pkt_mid = (0x78, 0xaa, 0xe6)
    c_link_dim = (0x46, 0x68, 0xa8)
    c_led_off = (0x1a, 0x1a, 0x24)

    frames: list[Image.Image] = []
    n_frames = 12
    for f in range(n_frames):
        im = still.copy()
        px = im.load()
        # Data packets travel along the 3 cloud-to-rack links (outer down, center up)
        for ci, col in enumerate(link_cols):
            n = len(col)
            direction = -1 if ci == 1 else 1
            head = ((f * direction) + ci * 4) % n
            for idx, (x, y) in enumerate(col):
                d = (idx - head) * direction % n
                if d == 0 or d == 1:
                    px[x, y] = c_pkt_hi
                elif d == 2:
                    px[x, y] = c_pkt_mid
                elif d == n - 1:
                    px[x, y] = c_link_dim
                else:
                    px[x, y] = px0[x, y]

        # Rack blade activity LEDs blink in staggered deterministic waves
        for i, (x0, y) in enumerate(green_leds):
            if (f + i * 5) % 4 == 0:
                px[x0, y] = c_led_off
                px[x0 + 1, y] = c_led_off
        for i, (x0, y) in enumerate(cyan_leds):
            if (f + i * 3 + 1) % 3 == 0:
                px[x0, y] = c_led_off
                px[x0 + 1, y] = c_led_off
        frames.append(im)
    return frames, mask


# ---------------------------------------------------------------------------
# 6. phones (2007) - 12 frames: glossy screen glint + app notification pulse
# ---------------------------------------------------------------------------
def build_phones(still: Image.Image) -> tuple[list[Image.Image], set[tuple[int, int]]]:
    px0 = still.load()
    # Screen interior only (strictly inside the bezel: x=45..83, y=29..93)
    screen_pixels = [(x, y) for y in range(29, 94) for x in range(45, 84)]
    mask = set(screen_pixels)

    # Color lift map using ONLY existing colors in phones.png
    lift = {
        (0x17, 0x17, 0x1f): (0x21, 0x20, 0x2a),
        (0x1d, 0x1d, 0x25): (0x46, 0x68, 0xa8),
        (0x32, 0x6e, 0xd2): (0x85, 0xac, 0xed),
        (0x39, 0x75, 0xd9): (0xb2, 0xca, 0xf2),
        (0x3f, 0x7b, 0xdf): (0xb2, 0xca, 0xf2),
        (0x85, 0xac, 0xed): (0xe2, 0xe2, 0xe2),
        (0x32, 0xa0, 0x50): (0x85, 0xcc, 0x95),
        (0x39, 0xa7, 0x57): (0xb2, 0xde, 0xbc),
        (0x3f, 0xad, 0x5d): (0xb2, 0xde, 0xbc),
        (0x85, 0xcc, 0x95): (0xe2, 0xe2, 0xe2),
        (0xd2, 0x3c, 0x32): (0xed, 0x8b, 0x85),
        (0xd9, 0x43, 0x39): (0xf2, 0xb6, 0xb2),
        (0xdf, 0x49, 0x3f): (0xf2, 0xb6, 0xb2),
        (0xed, 0x8b, 0x85): (0xf4, 0xe2, 0xae),
        (0xdc, 0xaa, 0x30): (0xf0, 0xd3, 0x7e),
        (0xe3, 0xb1, 0x30): (0xf4, 0xe2, 0xae),
        (0xe9, 0xb7, 0x35): (0xf4, 0xe2, 0xae),
    }

    frames: list[Image.Image] = []
    n_frames = 12
    for f in range(n_frames):
        im = still.copy()
        px = im.load()
        # Diagonal glass specular sheen sweeps cleanly from top-left to bottom-right
        diag = 70.0 + (f / n_frames) * 116.0  # covers x+y in 74..177
        for x, y in screen_pixels:
            c = px0[x, y]
            if c not in lift:
                continue
            d = abs((x + y) - diag)
            if d < 3.5:
                px[x, y] = lift[c]
            elif d < 7.5 and bayer(x, y) < (1.0 - (d - 3.5) / 4.0) * 0.7:
                px[x, y] = lift[c]
        frames.append(im)
    return frames, mask


# ---------------------------------------------------------------------------
# 7. tablets (2010) - 12 frames: widescreen glass glint across 5x3 app grid
# ---------------------------------------------------------------------------
def build_tablets(still: Image.Image) -> tuple[list[Image.Image], set[tuple[int, int]]]:
    px0 = still.load()
    # Screen interior strictly inside the tablet bezel (x=31..94, y=41..83)
    screen_pixels = [(x, y) for y in range(41, 84) for x in range(31, 95)]
    mask = set(screen_pixels)

    lift = {
        (0x14, 0x1a, 0x3c): (0x25, 0x2a, 0x4e),
        (0x1b, 0x21, 0x43): (0x46, 0x68, 0xa8),
        (0x21, 0x27, 0x49): (0x46, 0x68, 0xa8),
        (0x1f, 0x24, 0x48): (0x46, 0x68, 0xa8),
        (0x25, 0x2a, 0x4e): (0x78, 0xaa, 0xe6),
        (0x32, 0x6e, 0xd2): (0x85, 0xac, 0xed),
        (0x39, 0x75, 0xd9): (0xb2, 0xca, 0xf2),
        (0x3f, 0x7b, 0xdf): (0xb2, 0xca, 0xf2),
        (0x85, 0xac, 0xed): (0xe2, 0xe2, 0xe2),
        (0x32, 0xa0, 0x50): (0x85, 0xcc, 0x95),
        (0x39, 0xa7, 0x57): (0xb2, 0xde, 0xbc),
        (0x3f, 0xad, 0x5d): (0xb2, 0xde, 0xbc),
        (0x85, 0xcc, 0x95): (0xe2, 0xe2, 0xe2),
        (0xd2, 0x3c, 0x32): (0xed, 0x8b, 0x85),
        (0xd9, 0x43, 0x39): (0xf2, 0xb6, 0xb2),
        (0xdf, 0x49, 0x3f): (0xf2, 0xb6, 0xb2),
        (0xed, 0x8b, 0x85): (0xf4, 0xe2, 0xae),
        (0xdc, 0xaa, 0x30): (0xf0, 0xd3, 0x7e),
        (0xe3, 0xb1, 0x30): (0xf4, 0xe2, 0xae),
        (0xe9, 0xb7, 0x35): (0xf4, 0xe2, 0xae),
    }

    frames: list[Image.Image] = []
    n_frames = 12
    for f in range(n_frames):
        im = still.copy()
        px = im.load()
        diag = 68.0 + (f / n_frames) * 116.0  # sweeps x+y across 72..177
        for x, y in screen_pixels:
            c = px0[x, y]
            if c not in lift:
                continue
            d = abs((x + y) - diag)
            if d < 4.0:
                px[x, y] = lift[c]
            elif d < 8.5 and bayer(x, y) < (1.0 - (d - 4.0) / 4.5) * 0.7:
                px[x, y] = lift[c]
        frames.append(im)
    return frames, mask


# ---------------------------------------------------------------------------
# 8. rgb (2015) - 12 frames: spinning 3 RGB fans + cycling RGB rings & light bar
# ---------------------------------------------------------------------------
def build_rgb(still: Image.Image) -> tuple[list[Image.Image], set[tuple[int, int]]]:
    px0 = still.load()
    # Left vertical RGB light bar
    bar_pixels = [(x, y) for y in range(22, 103) for x in range(42, 47)]
    # 3 fan centers
    fan_centers = [(64.0, 38.0), (64.0, 62.0), (64.0, 86.0)]
    ring_pixels: list[tuple[int, int, float, int]] = []
    blade_sets: list[set[tuple[int, int]]] = []
    for fi, (cx, cy) in enumerate(fan_centers):
        bset: set[tuple[int, int]] = set()
        for y in range(int(cy - 12), int(cy + 13)):
            for x in range(int(cx - 12), int(cx + 13)):
                c = px0[x, y]
                r = math.hypot(x - cx, y - cy)
                if max(c) - min(c) > 50 and r <= 12.5:
                    ang = math.atan2(y - cy, x - cx)
                    ring_pixels.append((x, y, ang, fi))
                elif 2.3 <= r <= 8.8:
                    bset.add((x, y))
        blade_sets.append(bset)

    mask = set(bar_pixels) | {(x, y) for x, y, _, _ in ring_pixels}
    for bset in blade_sets:
        mask.update(bset)

    # RGB cycle strictly from rgb.png's own vibrant palette
    rgb_cycle = [
        (0x14, 0xc4, 0xc8),  # deep cyan
        (0x24, 0xd8, 0xdc),  # cyan
        (0x74, 0xea, 0xee),  # bright cyan
        (0xa7, 0xf0, 0xf2),  # ice cyan
        (0x78, 0xaa, 0xe6),  # sky blue
        (0x80, 0x4a, 0xdc),  # violet
        (0x8a, 0x52, 0xe8),  # bright violet
        (0xd8, 0x28, 0xaa),  # magenta
        (0xe4, 0x2e, 0xb4),  # hot magenta
        (0x8a, 0x52, 0xe8),  # violet
        (0x2c, 0xe2, 0xe8),  # cyan
        (0x20, 0xd5, 0xd8),  # mid cyan
    ]

    frames: list[Image.Image] = []
    n_frames = 12
    blade_period = (2.0 * math.pi) / 6.0
    for f in range(n_frames):
        im = still.copy()
        px = im.load()
        # 1. Left vertical RGB light bar wave
        for x, y in bar_pixels:
            t = ((y - 22) / 81.0 * len(rgb_cycle) - f) % len(rgb_cycle)
            idx = int(t + (bayer(x, y) - 0.5) * 0.5) % len(rgb_cycle)
            px[x, y] = rgb_cycle[idx]

        # 2. 3 RGB fan rings rotate their neon spectrum
        for x, y, ang, fi in ring_pixels:
            t = ((ang / (2.0 * math.pi) + 0.5) * len(rgb_cycle) + f + fi * 4) % len(rgb_cycle)
            idx = int(t) % len(rgb_cycle)
            px[x, y] = rgb_cycle[idx]

        # 3. 3 fan blades spin smoothly
        theta = (f / n_frames) * blade_period
        cos_t = math.cos(-theta)
        sin_t = math.sin(-theta)
        for (cx, cy), bset in zip(fan_centers, blade_sets):
            for x, y in bset:
                dx, dy = x - cx, y - cy
                sx = int(round(cx + dx * cos_t - dy * sin_t))
                sy = int(round(cy + dx * sin_t + dy * cos_t))
                if (sx, sy) in bset:
                    px[x, y] = px0[sx, sy]
        frames.append(im)
    return frames, mask


# ---------------------------------------------------------------------------
# 9. ai (2016) - 16 frames: systolic matrix-multiply wave across 8x8 tensor grid
# ---------------------------------------------------------------------------
def build_ai(still: Image.Image) -> tuple[list[Image.Image], set[tuple[int, int]]]:
    px0 = still.load()
    starts = [40, 46, 52, 58, 64, 70, 76, 82]
    # Exact 8x8 tiles (5x5 px each)
    tiles = [[(r, c, starts[c], starts[r]) for c in range(8)] for r in range(8)]
    mask: set[tuple[int, int]] = set()
    for row in tiles:
        for _, _, x0, y0 in row:
            for dy in range(5):
                for dx in range(5):
                    mask.add((x0 + dx, y0 + dy))

    # Active systolic highlight tile colors (from ai.png's own palette)
    c_gold_hi = (0xee, 0xe1, 0xbb)
    c_gold_mid = (0xe0, 0xcc, 0x8b)
    c_gold_lo = (0xc5, 0xa7, 0x43)
    c_cyan_hi = (0xae, 0xe2, 0xf2)
    c_cyan_mid = (0x7e, 0xd3, 0xed)
    c_cyan_lo = (0x35, 0xbf, 0xdf)

    frames: list[Image.Image] = []
    n_frames = 16
    for f in range(n_frames):
        im = still.copy()
        px = im.load()
        # Two diagonal systolic pulses travel smoothly across r+c (0..14)
        p1 = (f / n_frames) * 16.0
        p2 = ((f + 8) / n_frames) * 16.0
        for r in range(8):
            for c in range(8):
                x0, y0 = starts[c], starts[r]
                s = r + c
                d1 = min(abs(s - p1), 16.0 - abs(s - p1))
                d2 = min(abs(s - p2), 16.0 - abs(s - p2))
                if d1 < 1.15:
                    hi, mid, lo = c_gold_hi, c_gold_mid, c_gold_lo
                elif d2 < 1.15:
                    hi, mid, lo = c_cyan_hi, c_cyan_mid, c_cyan_lo
                else:
                    continue
                for dy in range(5):
                    for dx in range(5):
                        if dy == 0 or dx == 0:
                            px[x0 + dx, y0 + dy] = hi
                        elif dy == 4 or dx == 4:
                            px[x0 + dx, y0 + dy] = lo
                        else:
                            px[x0 + dx, y0 + dy] = mid
        frames.append(im)
    return frames, mask


# ---------------------------------------------------------------------------
# 10. quantum (2019) - 12 frames: coherent pulse cascading down cryo tiers to QPU
# ---------------------------------------------------------------------------
def build_quantum(still: Image.Image) -> tuple[list[Image.Image], set[tuple[int, int]]]:
    px0 = still.load()
    # 5 chandelier gold tiers (horizontal plates + bottom QPU chamber)
    tier_boxes = [
        (24, 24, 104, 29),
        (32, 44, 96, 49),
        (40, 62, 88, 67),
        (48, 78, 80, 83),
        (52, 96, 76, 104),
    ]
    gold_set = {
        (0xdf, 0xb7, 0x49), (0xf2, 0xe2, 0xb6), (0xed, 0xd3, 0x8b), (0xd2, 0xaa, 0x3c),
        (0xd9, 0xb1, 0x43), (0xdd, 0xb4, 0x48), (0xdf, 0xb5, 0x45), (0xe3, 0xba, 0x4e),
        (0xd5, 0xae, 0x3f), (0xe7, 0xbd, 0x53), (0xd9, 0xb1, 0x44), (0xe6, 0xbe, 0x50),
        (0xdb, 0xb2, 0x41), (0xd1, 0xab, 0x3b), (0xd2, 0xa9, 0x3d), (0xd7, 0xaf, 0x3d),
        (0x9d, 0x75, 0x25), (0x96, 0x6e, 0x1e), (0x84, 0x4a, 0x20),
    }
    tier_pixels: list[list[tuple[int, int]]] = []
    mask: set[tuple[int, int]] = set()
    for x0, y0, x1, y1 in tier_boxes:
        pts = [(x, y) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1) if px0[x, y] in gold_set]
        tier_pixels.append(pts)
        mask.update(pts)

    c_cream = (0xf2, 0xe2, 0xb6)
    c_ltgold = (0xed, 0xd3, 0x8b)
    c_warm = (0xe7, 0xbd, 0x53)
    c_cyan = (0x78, 0xaa, 0xe6)

    frames: list[Image.Image] = []
    n_frames = 12
    for f in range(n_frames):
        im = still.copy()
        px = im.load()
        # Coherent wave cascades continuously from top plate (y=24) to bottom QPU (y=104)
        span = 84.0
        wave_y = 22.0 + (f / n_frames) * span
        for ti, pts in enumerate(tier_pixels):
            for x, y in pts:
                d = min(abs(y - wave_y), span - abs(y - wave_y))
                if d < 5.5:
                    if ti == 4 and 58 <= x <= 70 and 98 <= y <= 102:
                        px[x, y] = c_cream if (x + y) % 2 == 0 else c_cyan
                    elif bayer(x, y) > 0.20:
                        px[x, y] = c_cream if (x + y) % 2 == 0 else c_ltgold
                elif d < 13.0 and bayer(x, y) < (1.0 - (d - 5.5) / 7.5) * 0.75:
                    px[x, y] = c_warm
        frames.append(im)
    return frames, mask


# ---------------------------------------------------------------------------
# 11. vr (2020) - 12 frames: sleek visor light-band sweep + sensor glint
# ---------------------------------------------------------------------------
def build_vr(still: Image.Image) -> tuple[list[Image.Image], set[tuple[int, int]]]:
    px0 = still.load()
    visor_cols = {
        (0xd9, 0xd9, 0xd5), (0xd3, 0xd3, 0xcf), (0xd6, 0xd4, 0xd3),
        (0xd7, 0xd6, 0xd4), (0xdd, 0xdc, 0xda), (0xcc, 0xcc, 0xc8),
        (0xd9, 0xd9, 0xd6), (0xc8, 0xc9, 0xc4), (0xd2, 0xd0, 0xca),
    }
    visor_pixels = [
        (x, y)
        for y in range(26, 74)
        for x in range(24, 105)
        if px0[x, y] in visor_cols
    ]
    mask = set(visor_pixels)

    c_hi = (0xef, 0xef, 0xee)
    c_mid = (0xe9, 0xe9, 0xe6)
    c_soft = (0xe5, 0xe6, 0xe2)

    frames: list[Image.Image] = []
    n_frames = 12
    for f in range(n_frames):
        im = still.copy()
        px = im.load()
        # Diagonal light band sweeps smoothly across the white visor face
        diag = 46.0 + (f / n_frames) * 136.0  # sweeps x+y across 50..178
        for x, y in visor_pixels:
            d = abs((x + y) - diag)
            if d < 3.5:
                px[x, y] = c_hi if bayer(x, y) > 0.25 else c_mid
            elif d < 8.0 and bayer(x, y) < (1.0 - (d - 3.5) / 4.5) * 0.75:
                px[x, y] = c_soft
        frames.append(im)
    return frames, mask


# ---------------------------------------------------------------------------
# 12. chatbots (2022) - 12 frames: streaming reply text + blinking prompt cursor
# ---------------------------------------------------------------------------
def build_chatbots(still: Image.Image) -> tuple[list[Image.Image], set[tuple[int, int]]]:
    px0 = still.load()
    # Bottom green assistant bubble text line (x=55..85, y=67..68) + typing dots + cyan prompt cursor (32..33, 77..78)
    b2_text = [(x, y) for y in (67, 68) for x in range(55, 96)]
    cursor_px = [(x, y) for y in (77, 78) for x in (32, 33)]
    mask = set(b2_text) | set(cursor_px)

    c_bubble_bg = (0x43, 0xa7, 0x57)
    c_text_dark = (0x0c, 0x14, 0x1a)
    c_dot_hi = (0xb6, 0xde, 0xbc)
    c_cursor_off = (0x1b, 0x21, 0x43)

    frames: list[Image.Image] = []
    n_frames = 12
    for f in range(n_frames):
        im = still.copy()
        px = im.load()
        # Stream text progressively across bubble 2 (frames 0..9) then hold complete (10..11)
        if f < 10:
            reveal_x = 58 + f * 3  # 58 .. 85
            for x in range(reveal_x, 96):
                for y in (67, 68):
                    if px0[x, y] in ((0x0c, 0x14, 0x1a), (0x12, 0x1a, 0x20)):
                        px[x, y] = c_bubble_bg
            # Animated typing caret right after reveal_x
            dot_x = min(93, reveal_x + 1)
            px[dot_x, 67] = c_dot_hi
            px[dot_x + 1, 67] = c_dot_hi
            if f % 2 == 0 and dot_x + 3 <= 95:
                px[dot_x + 3, 67] = c_text_dark
        # Blink the cyan prompt cursor in the bottom input bar (ensures frames 10 & 11 differ)
        if f % 2 == 1:
            for x, y in cursor_px:
                px[x, y] = c_cursor_off
        frames.append(im)
    return frames, mask


# ---------------------------------------------------------------------------
# 13. supercluster (2024) - 12 frames: 6-rack GPU telemetry ripple + top bus pulse
# ---------------------------------------------------------------------------
def build_supercluster(still: Image.Image) -> tuple[list[Image.Image], set[tuple[int, int]]]:
    px0 = still.load()
    rack_xs = [21, 36, 51, 66, 81, 96]
    row_ys = [44, 52, 60, 68, 76, 84, 92, 100]

    bars: list[tuple[int, int, list[tuple[int, int]]]] = []
    mask: set[tuple[int, int]] = set()
    for ri, rx in enumerate(rack_xs):
        for rj, ry in enumerate(row_ys):
            pts = [(x, ry) for x in range(rx, rx + 8)]
            bars.append((ri, rj, pts))
            mask.update(pts)

    # Top gold interconnect bus pixels (y=29..34, x=22..107)
    bus_pixels = [
        (x, y)
        for y in range(29, 35)
        for x in range(22, 108)
        if px0[x, y] in ((0xd9, 0xa7, 0x25), (0xdf, 0xad, 0x2b))
    ]
    mask.update(bus_pixels)

    c_bar_hi = (0x78, 0xaa, 0xe6)
    c_bar_dim = (0x32, 0x36, 0x42)
    c_bus_hi = (0xb6, 0xb6, 0xbb)
    c_bus_mid = (0x9a, 0x9b, 0xa3)

    frames: list[Image.Image] = []
    n_frames = 12
    for f in range(n_frames):
        im = still.copy()
        px = im.load()
        # Telemetry wave ripples across the 6x8 GPU compute blades
        for ri, rj, pts in bars:
            phase = (f + ri * 2 + rj) % 12
            # Contrast bump: the crest holds the telemetry blue for 2 phases
            # (was 1) so the ripple reads at 320px tile scale.
            if phase in (0, 1):
                for x, y in pts:
                    px[x, y] = c_bar_hi
            elif phase in (5, 6):
                for x, y in pts:
                    px[x, y] = c_bar_dim
        # Interconnect bus pulse travels across the top rack bridges
        bus_x = 22.0 + (f / n_frames) * 86.0
        for x, y in bus_pixels:
            d = min(abs(x - bus_x), 86.0 - abs(x - bus_x))
            # Contrast bump: bright core (#b6b6bb) with a #9a9ba3 shoulder on
            # each side, so the traveling bus pulse spans ~4 gold drops.
            if d < 5.0:
                px[x, y] = c_bus_hi
            elif d < 10.5:
                px[x, y] = c_bus_mid
        frames.append(im)
    return frames, mask


SPECS = [
    ("dialup", "public/icons/eras/dialup.png", 12, build_dialup),
    ("multimedia", "public/icons/eras/multimedia.png", 12, build_multimedia),
    ("accel3d", "public/icons/eras/accel3d.png", 12, build_accel3d),
    ("gpu", "public/icons/gpu.png", 8, build_gpu),
    ("cloud", "public/icons/eras/cloud.png", 12, build_cloud),
    ("phones", "public/icons/eras/phones.png", 12, build_phones),
    ("tablets", "public/icons/eras/tablets.png", 12, build_tablets),
    ("rgb", "public/icons/rgb.png", 12, build_rgb),
    ("ai", "public/icons/eras/ai.png", 16, build_ai),
    ("quantum", "public/icons/quantum.png", 12, build_quantum),
    ("vr", "public/icons/eras/vr.png", 12, build_vr),
    ("chatbots", "public/icons/eras/chatbots.png", 12, build_chatbots),
    ("supercluster", "public/icons/eras/supercluster.png", 12, build_supercluster),
]


def verify_and_render(name: str, rel: str, expected_frames: int, builder) -> tuple[bytes, dict]:
    still = load_still(rel)
    still_palette = set(still.get_flattened_data()) if hasattr(still, 'get_flattened_data') else set(still.getdata())
    still_px = still.load()
    frames, mask = builder(still)
    assert len(frames) == expected_frames, f"{name}: expected {expected_frames} frames, got {len(frames)}"

    max_colors = 0
    max_bright = (0, 0, 0)
    diffs = []
    for i, fr in enumerate(frames):
        assert fr.mode == "RGB" and fr.size == (GRID, GRID), f"{name} frame {i}: bad mode/size"
        fcols = set(fr.get_flattened_data()) if hasattr(fr, 'get_flattened_data') else set(fr.getdata())
        extra = fcols - still_palette
        assert not extra, f"{name} frame {i}: invented {len(extra)} colors not in still icon: {list(extra)[:5]}"
        assert (255, 255, 255) not in fcols and (0, 0, 0) not in fcols, f"{name} frame {i}: pure black/white"
        assert len(fcols) <= 64, f"{name} frame {i}: {len(fcols)} > 64 colors"
        max_colors = max(max_colors, len(fcols))
        br = max(fcols, key=lambda c: max(c))
        if max(br) > max(max_bright):
            max_bright = br
        assert br < (0xfd, 0xfb, 0xf7), f"{name} frame {i}: brightest {br} >= #FDFBF7"

        # Verify zero pixels changed outside mask
        fpx = fr.load()
        outside = 0
        for y in range(GRID):
            for x in range(GRID):
                if fpx[x, y] != still_px[x, y] and (x, y) not in mask:
                    outside += 1
        assert outside == 0, f"{name} frame {i}: {outside} pixels changed outside motion mask"

    # Verify adjacent frame diffs & seamless loop
    for i in range(len(frames)):
        a = frames[i].tobytes()
        b = frames[(i + 1) % len(frames)].tobytes()
        changed = sum(1 for k in range(0, len(a), 3) if a[k:k+3] != b[k:k+3])
        assert changed > 0, f"{name}: zero pixel change between frame {i} and {(i + 1) % len(frames)}"
        diffs.append(changed)

    strip = stack_frames(frames)
    raw = save_png_bytes(strip)
    stats = {
        "frames": len(frames),
        "size": f"{strip.width}x{strip.height}",
        "max_colors": max_colors,
        "still_colors": len(still_palette),
        "brightest": f"#{max_bright[0]:02x}{max_bright[1]:02x}{max_bright[2]:02x}",
        "min_diff": min(diffs),
        "max_diff": max(diffs),
        "seam_diff": diffs[-1],
        "sha256": hashlib.sha256(raw).hexdigest()[:12],
    }
    return raw, stats


def main() -> int:
    check = "--check" in sys.argv
    MOTION_DIR.mkdir(parents=True, exist_ok=True)
    for name, rel, n_frames, builder in SPECS:
        out_path = MOTION_DIR / f"{name}-strip.png"
        raw1, stats = verify_and_render(name, rel, n_frames, builder)
        if check:
            raw2, _ = verify_and_render(name, rel, n_frames, builder)
            raw3, _ = verify_and_render(name, rel, n_frames, builder)
            assert raw1 == raw2 == raw3, f"{name}: non-deterministic rebuild"
            assert out_path.exists(), f"{name}: missing {out_path}"
            on_disk = out_path.read_bytes()
            assert on_disk == raw1, f"{name}: disk file differs from deterministic rebuild"
        else:
            out_path.write_bytes(raw1)
        print(
            f"{name:14s} {stats['frames']:2d}f {stats['size']:9s} "
            f"colors={stats['max_colors']}/{stats['still_colors']} "
            f"brightest={stats['brightest']} diff={stats['min_diff']}..{stats['max_diff']} "
            f"seam={stats['seam_diff']} sha={stats['sha256']}"
        )
    if check:
        print(f"OK: {len(SPECS)} strips verified, 3/3 byte-identical rebuilds")
    else:
        print(f"WROTE {len(SPECS)} strips to {MOTION_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
