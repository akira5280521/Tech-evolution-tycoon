#!/usr/bin/env python3
"""Start Screen Option A — v5 SotN pixel art generator (320x200).

Generates deterministic, byte-identical 32-bit Castlevania SotN style pixel art
for the Tech Evolution Tycoon auto-advancing Start Screen:
  - public/start-screen/base.png            (320x200 opaque HQ workshop cross-section)
  - public/start-screen/logo.png            (320x64 transparent 8px-grid pixel logo)
  - public/start-screen/crt-strip.png       (12-frame 36x24 CRT terminal animation)
  - public/start-screen/leds-strip.png      (20-frame 320x80 mainframe & rack LED/tube strip)
  - public/start-screen/sky-strip.png       (24-frame 128x64 twilight stars & sparks strip)
  - public/start-screen/cat-strip.png       (15-frame 24x28 HQ tabby cat idle strip)
  - public/start-screen/seasonal/<id>.png   (8 transparent 320x200 seasonal overlays)

LCM(12, 20, 24, 15) = 120 unique frames on the shared room clock (70 ms/step).

Usage:
  python3 scripts/art/start_screen.py            # write all assets
  python3 scripts/art/start_screen.py --check    # verify byte-identical & palette rules
  python3 scripts/art/start_screen.py --previews /workspace/scratch/start-screen-previews
"""
import io
import math
import sys
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = ROOT / "public" / "start-screen"
SEASONAL_DIR = OUT_DIR / "seasonal"

W, H = 320, 200
HOLIDAYS = (
    "newyear",
    "valentine",
    "stpatrick",
    "easter",
    "july4",
    "halloween",
    "thanksgiving",
    "christmas",
)

# 4x4 Bayer threshold matrix (0..15)
BAYER4 = (
    (0, 8, 2, 10),
    (12, 4, 14, 6),
    (3, 11, 1, 9),
    (15, 7, 13, 5),
)


def rgb(hex_str):
    h = hex_str.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def rgba(hex_str, a=255):
    r, g, b = rgb(hex_str)
    return (r, g, b, a)


# Strict SotN palette: NO #000000, NO #FFFFFF, brightest pixel < #FDFBF7 (max #FAF0D4).
P = {
    # Deep indigo/obsidian outlines & shadows
    "void": rgba("0B0D18"),
    "ink": rgba("111326"),
    "ink_warm": rgba("1B1522"),
    # Stone / brick masonry (5-step cool slate-indigo)
    "st0": rgba("141729"),
    "st1": rgba("1D2238"),
    "st2": rgba("272E4A"),
    "st3": rgba("353E60"),
    "st4": rgba("475278"),
    "st5": rgba("5E6B94"),
    # Brick warm-weathered (5-step)
    "br0": rgba("1C1628"),
    "br1": rgba("2E2034"),
    "br2": rgba("462D3E"),
    "br3": rgba("613D48"),
    "br4": rgba("7D5054"),
    "br5": rgba("9A6962"),
    # Dark teal dado (5-step SotN standard #1D3B3A)
    "td0": rgba("0F2126"),
    "td1": rgba("163034"),
    "td2": rgba("1D3B3A"),
    "td3": rgba("284E4B"),
    "td4": rgba("396760"),
    # Iron / steel beams & racks (5-step)
    "ir0": rgba("131624"),
    "ir1": rgba("1F2438"),
    "ir2": rgba("303852"),
    "ir3": rgba("485370"),
    "ir4": rgba("6A7796"),
    "ir5": rgba("94A2BE"),
    # Aged brass / gold (6-step)
    "au0": rgba("362210"),
    "au1": rgba("5C3A16"),
    "au2": rgba("8A5A1E"),
    "au3": rgba("BE842A"),
    "au4": rgba("E4B44C"),
    "au5": rgba("F8DC88"),
    "au6": rgba("FAF0D4"),
    # Oak timber desk (5-step)
    "wd0": rgba("1D1214"),
    "wd1": rgba("331E18"),
    "wd2": rgba("4E2E20"),
    "wd3": rgba("6E432B"),
    "wd4": rgba("915D3B"),
    "wd5": rgba("B57D52"),
    # Warm beige/cream vintage computer housing (5-step)
    "bg0": rgba("362E34"),
    "bg1": rgba("5A4E4E"),
    "bg2": rgba("85756C"),
    "bg3": rgba("B09E8E"),
    "bg4": rgba("D4C3AE"),
    "bg5": rgba("EAE0CC"),
    # Twilight window sky (6-step indigo -> dusk plum -> amber horizon)
    "sk0": rgba("0D1022"),
    "sk1": rgba("141936"),
    "sk2": rgba("1D244B"),
    "sk3": rgba("2A3161"),
    "sk4": rgba("3D3866"),
    "sk5": rgba("5A4264"),
    "sk6": rgba("7C5260"),
    # Amber lamp / firebox glow (5-step)
    "am0": rgba("4A2512"),
    "am1": rgba("7E3E16"),
    "am2": rgba("B8621E"),
    "am3": rgba("E69632"),
    "am4": rgba("F8CA62"),
    "am5": rgba("FAF0D4"),
    # CRT emerald phosphor (5-step)
    "cr0": rgba("0E1E1C"),
    "cr1": rgba("15342A"),
    "cr2": rgba("1F583E"),
    "cr3": rgba("328E58"),
    "cr4": rgba("62C87E"),
    "cr5": rgba("A8F0B4"),
    # Status LEDs & tubes
    "rd0": rgba("4E1822"),
    "rd1": rgba("882C36"),  # Approved PR #308 Thanksgiving dim red bulb lift
    "rd2": rgba("C43C42"),
    "rd3": rgba("F06860"),
    "cy0": rgba("18384A"),
    "cy1": rgba("2C6E8A"),
    "cy2": rgba("52B4D4"),
    "cy3": rgba("9CE4F4"),
    # Tabby cat (warm ginger/orange ramp matching room_cat.py)
    "ct0": rgba("30181A"),
    "ct1": rgba("66301E"),
    "ct2": rgba("9E4E24"),
    "ct3": rgba("D07430"),
    "ct4": rgba("EB9E4C"),
    "ct5": rgba("F6CA7E"),
    "ct_cream": rgba("EADAC0"),
    "ct_eye": rgba("66C46A"),
    "ct_nose": rgba("D8747E"),
    # Seasonal bright high-contrast colors (1x readable against dark walls)
    "ny_gold": rgba("F4C852"),
    "ny_champ": rgba("F6E4B0"),
    "ny_silv": rgba("B8C8E0"),
    "val_r0": rgba("6E1A30"),
    "val_r1": rgba("B82848"),
    "val_r2": rgba("EC5878"),
    "val_pk": rgba("F89CB4"),
    "stp_g0": rgba("164E28"),
    "stp_g1": rgba("267E3E"),
    "stp_g2": rgba("46B85C"),
    "stp_g3": rgba("84E28A"),
    "eas_mint": rgba("6EE0A8"),
    "eas_yel": rgba("F6DC64"),
    "eas_lav": rgba("BA8CF0"),
    "eas_pnk": rgba("F68EB4"),
    "eas_sky": rgba("74C8F2"),
    "j4_r0": rgba("7E1C26"),
    "j4_r1": rgba("D4343E"),
    "j4_r2": rgba("F46868"),
    "j4_w": rgba("EFE6D2"),
    "j4_b0": rgba("1C306E"),
    "j4_b1": rgba("345CC0"),
    "j4_b2": rgba("6E98EE"),
    "hal_o0": rgba("7A3410"),
    "hal_o1": rgba("D4641A"),
    "hal_o2": rgba("F69834"),
    "hal_v0": rgba("3E2068"),
    "hal_v1": rgba("703EB0"),
    "hal_v2": rgba("A474E4"),
    "thx_pine0": rgba("1E4E2E"),
    "thx_pine1": rgba("327242"),
    "thx_pine2": rgba("529E5E"),
    "thx_rus": rgba("A84824"),
    "thx_org": rgba("E07A28"),
    "thx_gld": rgba("F2C24A"),
    "thx_red": rgba("882C36"),  # Exact approved Thanksgiving dim red bulb lift
    "thx_brn0": rgba("2E1C14"),
    "thx_brn1": rgba("5C3A24"),
    "xmas_g0": rgba("194A2A"),
    "xmas_g1": rgba("2F6E3C"),
    "xmas_g2": rgba("5AA262"),
    "xmas_r": rgba("E43C44"),
    "xmas_g": rgba("58D872"),
    "xmas_y": rgba("F8DC6C"),
    "xmas_b": rgba("64B4F2"),
}


def bayer_pick(x, y, t, ramp):
    """Pick color from ramp using 4x4 Bayer ordered dithering for t in [0, 1]."""
    n = len(ramp)
    if n == 1:
        return ramp[0]
    t = max(0.0, min(1.0, t))
    pos = t * (n - 1)
    idx = int(pos)
    if idx >= n - 1:
        return ramp[-1]
    frac = pos - idx
    thresh = (BAYER4[y & 3][x & 3] + 0.5) / 16.0
    return ramp[idx + 1] if frac > thresh else ramp[idx]


def put(px, x, y, col, w=W, h=H):
    if 0 <= x < w and 0 <= y < h:
        px[x, y] = col


def fill_rect(px, x0, y0, x1, y1, col, w=W, h=H):
    for y in range(max(0, y0), min(h, y1)):
        for x in range(max(0, x0), min(w, x1)):
            px[x, y] = col


def dither_rect_v(px, x0, y0, x1, y1, ramp, w=W, h=H):
    span = max(1, (y1 - y0) - 1)
    for y in range(max(0, y0), min(h, y1)):
        t = (y - y0) / span
        for x in range(max(0, x0), min(w, x1)):
            px[x, y] = bayer_pick(x, y, t, ramp)


def dither_rect_h(px, x0, y0, x1, y1, ramp, w=W, h=H):
    span = max(1, (x1 - x0) - 1)
    for y in range(max(0, y0), min(h, y1)):
        for x in range(max(0, x0), min(w, x1)):
            t = (x - x0) / span
            px[x, y] = bayer_pick(x, y, t, ramp)


def h_hash(x, y, seed=0):
    v = (x * 374761393 + y * 668265263 + seed * 1442695041) & 0xFFFFFFFF
    v = ((v ^ (v >> 13)) * 1274126177) & 0xFFFFFFFF
    return (v ^ (v >> 16)) & 0xFF


def draw_bevel_box(px, x0, y0, x1, y1, ramp, outline=None, w=W, h=H):
    """Draw a beveled SotN panel with warm top-left specular rim & cool lower-right shadow."""
    if outline is None:
        outline = P["ink"]
    for y in range(y0, y1):
        for x in range(x0, x1):
            if x == x0 or x == x1 - 1 or y == y0 or y == y1 - 1:
                put(px, x, y, outline, w, h)
            elif y == y0 + 1 or x == x0 + 1:
                put(px, x, y, ramp[-1], w, h)
            elif y == y1 - 2 or x == x1 - 2:
                put(px, x, y, ramp[0], w, h)
            else:
                ty = (y - y0) / max(1, y1 - y0)
                tx = (x - x0) / max(1, x1 - x0)
                # Warm top-left key light -> lower-right shadow
                t = max(0.0, min(1.0, 1.0 - (0.55 * ty + 0.45 * tx)))
                put(px, x, y, bayer_pick(x, y, t, ramp[1:-1] if len(ramp) >= 4 else ramp), w, h)


def draw_base_plate():
    img = Image.new("RGBA", (W, H), P["void"])
    px = img.load()

    # 1. Upper stone vault / frieze (y=0..70) — dark SotN masonry for logo contrast
    vault_ramp = (P["st0"], P["st1"], P["st2"])
    dither_rect_v(px, 0, 0, W, 68, vault_ramp)
    # Coffered stone courses in upper frieze
    for row in range(0, 66, 12):
        for x in range(W):
            put(px, x, row, P["void"])
            if row + 1 < 66:
                put(px, x, row + 1, P["st2"] if (x + row) % 3 else P["st1"])
        off = 16 if (row // 12) % 2 else 0
        for bx in range(off, W, 32):
            for dy in range(1, 11):
                put(px, bx, row + dy, P["void"])
                put(px, bx + 1, row + dy, P["st2"])

    # Corner stone pilasters framing left & right (x=0..11, x=308..319)
    stone_ramp = (P["st0"], P["st1"], P["st2"], P["st3"], P["st4"])
    for sx0, sx1 in ((0, 12), (308, 320)):
        dither_rect_h(px, sx0, 0, sx1, 186, stone_ramp if sx0 == 0 else tuple(reversed(stone_ramp)))
        for by in range(0, 186, 14):
            for x in range(sx0, sx1):
                put(px, x, by, P["void"])
                put(px, x, by + 1, P["st4"] if sx0 == 0 else P["st3"])
        for y in range(0, 186):
            put(px, sx1 - 1 if sx0 == 0 else sx0, y, P["ink"])

    # 2. Heavy riveted iron tie-beam across y=65..72
    beam_ramp = (P["ir0"], P["ir1"], P["ir2"], P["ir3"], P["ir4"])
    for x in range(W):
        put(px, x, 65, P["void"])
        put(px, x, 66, P["ir4"])
        put(px, x, 67, P["ir3"])
        put(px, x, 68, P["ir2"])
        put(px, x, 69, P["ir2"])
        put(px, x, 70, P["ir1"])
        put(px, x, 71, P["ir0"])
        put(px, x, 72, P["void"])
    for rx in range(16, W - 12, 16):
        put(px, rx, 68, P["ir5"])
        put(px, rx + 1, 68, P["ir3"])
        put(px, rx, 69, P["ir1"])
        put(px, rx + 1, 69, P["ir0"])

    # 3. Midground aged brick walls (y=73..132) + dark teal dado (y=132..166)
    brick_ramp = (P["br0"], P["br1"], P["br2"], P["br3"])
    for y in range(73, 132):
        # Subtle top shadow under iron beam
        shade_boost = 0.0 if y < 78 else min(1.0, (y - 76) / 48.0)
        for x in range(12, 308):
            row_i = (y - 73) // 6
            ry = (y - 73) % 6
            off = 6 if row_i % 2 else 0
            rx = (x + off) % 12
            if ry == 0 or rx == 0:
                put(px, x, y, P["ink_warm"])
            else:
                n = (h_hash(x // 12, row_i, 7) / 255.0) * 0.35 + shade_boost * 0.45
                if ry == 1:
                    n = min(1.0, n + 0.22)
                elif ry == 5:
                    n = max(0.0, n - 0.18)
                put(px, x, y, bayer_pick(x, y, n, brick_ramp))

    # Dark teal dado wainscoting (y=132..166)
    dado_ramp = (P["td0"], P["td1"], P["td2"], P["td3"], P["td4"])
    for x in range(12, 308):
        put(px, x, 132, P["ink"])
        put(px, x, 133, P["td4"])
        put(px, x, 134, P["td3"])
        put(px, x, 135, P["td1"])
    dither_rect_v(px, 12, 136, 308, 166, (P["td2"], P["td1"], P["td0"]))
    # Vertical dado panel flutes
    for px_x in range(18, 304, 14):
        for y in range(138, 162):
            put(px, px_x, y, P["td0"])
            put(px, px_x + 1, y, P["td3"])
            put(px, px_x + 10, y, P["td0"])

    # 4. Grand central gothic-industrial arched window (x=96..224, y=74..148)
    win_x0, win_x1 = 96, 224
    win_y0, win_y1 = 74, 148
    cx_w = (win_x0 + win_x1) // 2
    arch_r = (win_x1 - win_x0) // 2  # 64
    arch_cy = 104  # center for elliptical arch top

    sky_ramp = (P["sk0"], P["sk1"], P["sk2"], P["sk3"], P["sk4"], P["sk5"], P["sk6"])

    def in_window(x, y):
        if x < win_x0 or x >= win_x1 or y < win_y0 or y >= win_y1:
            return False
        if y >= arch_cy:
            return True
        dx = (x - cx_w) / float(arch_r)
        dy = (arch_cy - y) / float(arch_cy - win_y0)
        return (dx * dx + dy * dy) <= 1.0

    # Stone arch voussoirs around window
    for y in range(win_y0 - 4, win_y1 + 4):
        for x in range(win_x0 - 5, win_x1 + 5):
            if in_window(x, y):
                t = (y - win_y0) / float(win_y1 - win_y0)
                put(px, x, y, bayer_pick(x, y, t, sky_ramp))
            else:
                # Check if within 4px of window border for stone frame
                near = False
                for oy in (-4, -2, 0, 2, 4):
                    for ox in (-4, -2, 0, 2, 4):
                        if in_window(x + ox, y + oy):
                            near = True
                            break
                    if near:
                        break
                if near and y >= 73:
                    edge_t = 0.75 if x < cx_w else 0.35
                    put(px, x, y, bayer_pick(x, y, edge_t, (P["st1"], P["st2"], P["st3"], P["st4"])))

    # Crescent moon in upper-right twilight sky
    mx, my = 194, 92
    for dy in range(-6, 7):
        for dx in range(-6, 7):
            d1 = dx * dx + dy * dy
            d2 = (dx + 3) * (dx + 3) + (dy + 1) * (dy + 1)
            if d1 <= 30 and d2 >= 24 and in_window(mx + dx, my + dy):
                col = P["au6"] if d1 <= 18 else P["au5"]
                put(px, mx + dx, my + dy, col)

    # Distant city skyline silhouettes inside window (y=118..146)
    skyline = [
        (98, 114, 126, P["sk1"]),
        (112, 126, 119, P["sk0"]),
        (124, 140, 128, P["sk1"]),
        (138, 152, 114, P["sk0"]),  # tall tower
        (150, 168, 123, P["sk1"]),
        (166, 180, 116, P["sk0"]),  # spire building
        (178, 198, 125, P["sk1"]),
        (196, 212, 120, P["sk0"]),
        (210, 223, 129, P["sk1"]),
    ]
    for bx0, bx1, top_y, col in skyline:
        for y in range(top_y, win_y1):
            for x in range(bx0, bx1):
                if in_window(x, y):
                    put(px, x, y, col)
        # Tiny lit warm office windows on distant buildings
        for wy in range(top_y + 3, win_y1 - 3, 4):
            for wx in range(bx0 + 2, bx1 - 2, 4):
                if h_hash(wx, wy, 19) > 150 and in_window(wx, wy):
                    put(px, wx, wy, P["au4"] if (wx + wy) % 3 else P["au5"])
    # Radio mast spire on tower
    for y in range(106, 116):
        put(px, 173, y, P["st3"])
    put(px, 173, 105, P["rd3"])

    # Iron window mullions & transoms
    for mx_line in (128, 160, 192):
        for y in range(win_y0, win_y1):
            if in_window(mx_line, y):
                put(px, mx_line - 1, y, P["ir0"])
                put(px, mx_line, y, P["ir3"])
                put(px, mx_line + 1, y, P["ir1"])
    for my_line in (104, 126):
        for x in range(win_x0, win_x1):
            if in_window(x, my_line):
                put(px, x, my_line - 1, P["ir3"])
                put(px, x, my_line, P["ir1"])
                put(px, x, my_line + 1, P["ir0"])
    # Window sill (heavy beveled stone)
    draw_bevel_box(px, win_x0 - 4, win_y1 - 2, win_x1 + 4, win_y1 + 5, (P["st1"], P["st2"], P["st3"], P["st4"], P["st5"]))

    # 5. Warm caged brass wall sconces (left x=24, right x=292, y=82) with dithered light pools
    for sx in (24, 292):
        # Dithered amber glow halo on wall
        for dy in range(-14, 19):
            for dx in range(-16, 17):
                dist = math.hypot(dx, dy * 1.1)
                if dist < 16 and 12 <= sx + dx < 308 and 73 <= 86 + dy < 130:
                    if not in_window(sx + dx, 86 + dy):
                        intensity = 1.0 - dist / 16.0
                        if intensity > (BAYER4[(86 + dy) & 3][(sx + dx) & 3] + 0.5) / 18.0:
                            if intensity > 0.62:
                                put(px, sx + dx, 86 + dy, P["am2"])
                            elif intensity > 0.35:
                                put(px, sx + dx, 86 + dy, P["br4"])
                            else:
                                put(px, sx + dx, 86 + dy, P["br3"])
        # Brass wall bracket & glass bulb cage
        draw_bevel_box(px, sx - 3, 79, sx + 4, 83, (P["au1"], P["au2"], P["au3"], P["au4"]))
        fill_rect(px, sx - 2, 83, sx + 3, 91, P["am3"])
        fill_rect(px, sx - 1, 84, sx + 2, 89, P["am4"])
        put(px, sx, 85, P["am5"])
        # Iron cage bars
        for y in range(83, 92):
            put(px, sx - 3, y, P["ink"])
            put(px, sx + 3, y, P["ink"])
        for x in range(sx - 3, sx + 4):
            put(px, x, 91, P["au2"])
            put(px, x, 87, P["au1"])

    # 6. Left Bay: Vintage 1960s/70s Mainframe & Dual Tape-Drive Cabinet (x=14..86, y=94..164)
    # Grounded shadow
    fill_rect(px, 16, 162, 88, 166, P["void"])
    draw_bevel_box(px, 14, 94, 86, 164, (P["ir0"], P["ir1"], P["ir2"], P["ir3"], P["ir4"]))
    # Top brass trim plate
    draw_bevel_box(px, 17, 97, 83, 105, (P["au0"], P["au1"], P["au2"], P["au3"], P["au4"]))
    # Upper tape-drive window bay (x=18..82, y=107..134)
    draw_bevel_box(px, 18, 107, 82, 134, (P["void"], P["st0"], P["st1"], P["ir2"]))
    # Two tape reels (left cx=34, right cx=66, cy=120, r=10)
    for rcx in (34, 66):
        rcy = 120
        for dy in range(-10, 11):
            for dx in range(-10, 11):
                d = math.hypot(dx, dy)
                if d <= 10.2:
                    if d >= 8.6:
                        put(px, rcx + dx, rcy + dy, P["ir5"] if dx + dy < 0 else P["ir3"])
                    elif d >= 4.2:
                        put(px, rcx + dx, rcy + dy, P["br2"] if (dx ^ dy) & 1 else P["br1"])
                    elif d >= 2.2:
                        put(px, rcx + dx, rcy + dy, P["ir4"])
                    else:
                        put(px, rcx + dx, rcy + dy, P["au4"])
        # 3 silver spokes
        for ang in (0, 120, 240):
            rad = math.radians(ang)
            for rr in range(3, 9):
                put(px, int(round(rcx + math.cos(rad) * rr)), int(round(rcy + math.sin(rad) * rr)), P["ir5"])
    # Tape path across bottom
    for x in range(34, 67):
        put(px, x, 130, P["br3"])
    # Mid LED status panel (x=18..82, y=136..148)
    fill_rect(px, 18, 136, 82, 148, P["void"])
    for x in range(20, 80, 4):
        put(px, x, 139, P["rd1"])
        put(px, x, 143, P["am1"])
    # Lower vented grille (x=18..82, y=150..161)
    for y in range(150, 161, 2):
        for x in range(19, 81):
            put(px, x, y, P["ir0"])
            put(px, x, y + 1, P["ir2"])

    # 7. Right Bay: Modern/Retro Server Rack & Tube Shelf (x=234..306, y=92..164)
    fill_rect(px, 232, 162, 306, 166, P["void"])
    draw_bevel_box(px, 234, 92, 306, 164, (P["ir0"], P["ir1"], P["ir2"], P["ir3"], P["ir4"]))
    # EIA zinc rails
    for rx in (238, 301):
        for y in range(96, 160):
            put(px, rx, y, P["ir4"] if y % 3 else P["ir2"])
    # 6 stacked server blades (y=98..158, 9px pitch)
    for u in range(6):
        uy = 98 + u * 10
        draw_bevel_box(px, 240, uy, 300, uy + 8, (P["st0"], P["st1"], P["ir1"], P["ir2"], P["ir3"]))
        # Ventilation slots
        for vx in range(244, 276, 3):
            put(px, vx, uy + 3, P["void"])
            put(px, vx, uy + 4, P["void"])
        # Dim LED sockets (lit dynamically in leds-strip.png)
        for lx in (280, 285, 290, 295):
            put(px, lx, uy + 3, P["cy0"] if u % 2 else P["cr1"])

    # 8. Stone checkerboard floor (y=166..200)
    for y in range(166, H):
        t = (y - 166) / float(H - 166)
        for x in range(W):
            tx = (x // 16 + (y - 166) // 8) % 2
            if y == 166:
                put(px, x, y, P["void"])
            elif y == 167:
                put(px, x, y, P["st3"] if tx else P["st2"])
            else:
                ramp = (P["st2"], P["st1"], P["st0"]) if tx else (P["st1"], P["st0"], P["void"])
                put(px, x, y, bayer_pick(x, y, t, ramp))

    # 9. Heavy Oak & Brass Foreground Workbench / Lobby Desk (x=36..284, y=152..188)
    # Deep floor contact shadow under desk
    fill_rect(px, 34, 187, 286, 192, P["void"])
    for x in range(38, 282):
        if x % 2 == 0:
            put(px, x, 192, P["void"])
    # Desk legs (left x=40..52, right x=268..280)
    for lx0, lx1 in ((40, 52), (268, 280)):
        draw_bevel_box(px, lx0, 160, lx1, 188, (P["wd0"], P["wd1"], P["wd2"], P["wd3"], P["wd4"]))
    # Desk center modesty panel with brass trim
    draw_bevel_box(px, 52, 160, 268, 184, (P["wd0"], P["wd1"], P["wd2"], P["wd3"]))
    # Brass drawer pulls & inlaid brass trim border
    for bx0, bx1 in ((62, 130), (190, 258)):
        draw_bevel_box(px, bx0, 164, bx1, 179, (P["wd1"], P["wd2"], P["wd3"], P["wd4"]), outline=P["wd0"])
        cx_b = (bx0 + bx1) // 2
        fill_rect(px, cx_b - 6, 170, cx_b + 7, 173, P["au3"])
        fill_rect(px, cx_b - 5, 170, cx_b + 6, 171, P["au5"])
    # Center brass emblem plaque on desk front
    draw_bevel_box(px, 144, 165, 176, 179, (P["au0"], P["au1"], P["au2"], P["au3"], P["au4"]))
    # Desk tabletop slab (x=34..286, y=152..161)
    for y in range(152, 161):
        for x in range(34, 286):
            if y == 152 or y == 160 or x == 34 or x == 285:
                put(px, x, y, P["wd0"])
            elif y == 153:
                put(px, x, y, P["wd5"])
            elif y == 154:
                put(px, x, y, P["wd4"] if (x + (x // 13)) % 5 else P["wd5"])
            elif y <= 157:
                put(px, x, y, P["wd3"] if (x + y * 3) % 7 else P["wd2"])
            else:
                put(px, x, y, P["wd2"] if y == 158 else P["wd1"])
    # Brass corner caps on tabletop
    for cx0 in (35, 280):
        fill_rect(px, cx0, 153, cx0 + 5, 160, P["au3"])
        fill_rect(px, cx0, 153, cx0 + 5, 154, P["au5"])

    # 10. Desk Props (flat straight-on elevations, grounded contact shadows on y=153)
    # 10a. Classic 1980s CRT Workstation (x=76..126, y=116..153)
    # Contact shadow on desk
    fill_rect(px, 75, 153, 127, 155, P["wd0"])
    # Monitor casing
    draw_bevel_box(px, 78, 117, 124, 151, (P["bg0"], P["bg1"], P["bg2"], P["bg3"], P["bg4"], P["bg5"]))
    # Recessed dark CRT bezel (x=82..120, y=121..147)
    draw_bevel_box(px, 82, 121, 120, 147, (P["void"], P["cr0"], P["cr1"], P["bg1"]))
    # Base glass fill (x=83..119, y=122..146) — crt-strip.png animates on top of (83, 122, 36x24)
    dither_rect_v(px, 83, 122, 119, 146, (P["cr1"], P["cr0"], P["cr1"]))
    # Power LED & vent ticks on CRT bezel bottom
    put(px, 117, 148, P["cr4"])
    put(px, 118, 148, P["cr3"])
    # Thin straight-on keyboard strip in front (x=74..128, y=149..154)
    draw_bevel_box(px, 74, 149, 128, 154, (P["bg1"], P["bg2"], P["bg3"], P["bg4"]))
    for kx in range(77, 125, 3):
        put(px, kx, 151, P["bg5"])
        put(px, kx + 1, 151, P["bg2"])

    # 10b. Brass Banker's / Workshop Desk Lamp (x=196..226, y=124..153)
    fill_rect(px, 204, 153, 224, 155, P["wd0"])
    # Warm lamp pool on desk surface
    for x in range(186, 238):
        d = abs(x - 212) / 26.0
        if d < 1.0 and (1.0 - d) > (BAYER4[0][x & 3] + 0.5) / 16.0:
            put(px, x, 153, P["au4"] if d < 0.45 else P["wd5"])
            put(px, x, 154, P["wd5"] if d < 0.4 else P["wd4"])
    # Base & stem
    draw_bevel_box(px, 205, 149, 223, 153, (P["au0"], P["au1"], P["au2"], P["au4"], P["au5"]))
    fill_rect(px, 213, 134, 216, 149, P["au2"])
    fill_rect(px, 213, 134, 214, 149, P["au4"])
    # Emerald glass banker's shade
    draw_bevel_box(px, 201, 127, 227, 135, (P["cr0"], P["cr1"], P["cr2"], P["cr3"], P["cr4"]))
    # Warm bulb glow beneath shade
    fill_rect(px, 204, 135, 224, 137, P["am4"])
    fill_rect(px, 208, 135, 220, 136, P["am5"])

    # 10c. Vacuum Tube & Punch-Card Stack (x=236..268, y=137..153)
    fill_rect(px, 236, 153, 268, 155, P["wd0"])
    # Stack of punch cards
    for i in range(4):
        py = 148 - i * 2
        fill_rect(px, 238, py, 256, py + 2, P["bg4"] if i % 2 == 0 else P["bg3"])
        put(px, 238, py, P["bg5"])
    # Glowing vacuum tube in brass socket
    draw_bevel_box(px, 258, 148, 268, 153, (P["au0"], P["au2"], P["au4"]))
    draw_bevel_box(px, 259, 138, 267, 148, (P["st1"], P["st2"], P["st4"], P["ir5"]))
    fill_rect(px, 262, 141, 264, 146, P["am3"])
    put(px, 262, 142, P["am5"])

    # 10d. Subtle contact shadow under HQ Cat spot (cat sits at x=150..170, feet y=153)
    fill_rect(px, 151, 153, 169, 155, P["wd0"])

    return img


# ---------------------------------------------------------------------------
# 8px-grid Pixel-Art Logo: "TECH EVOLUTION" + "TYCOON" (320x64 transparent)
# ---------------------------------------------------------------------------
# Crisp 5x7 bitmap font scaled strictly 2x (10x14) for "TECH EVOLUTION"
# and 3x (15x21) for "TYCOON" on an exact pixel grid with beveled SotN gold.
FONT5X7 = {
    "A": ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    "C": ("01111", "10000", "10000", "10000", "10000", "10000", "01111"),
    "E": ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    "H": ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    "I": ("11111", "00100", "00100", "00100", "00100", "00100", "11111"),
    "L": ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    "N": ("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
    "O": ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    "T": ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    "U": ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    "V": ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    "Y": ("10001", "10001", "01010", "00100", "00100", "00100", "00100"),
    " ": ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
}


def render_pixel_text(img, text, y0, scale_x, scale_y, gap, ramp, outline_col, shadow_col):
    px = img.load()
    iw, ih = img.size
    # Compute pixel mask first
    char_w = 5 * scale_x
    total_w = len(text) * char_w + (len(text) - 1) * gap
    # Snap start x to 2px grid (aligned to 8px macro rhythm)
    x0 = ((iw - total_w) // 2) & ~1
    mask = set()
    for ci, ch in enumerate(text):
        glyph = FONT5X7[ch]
        cx = x0 + ci * (char_w + gap)
        for gy, row in enumerate(glyph):
            for gx, bit in enumerate(row):
                if bit == "1":
                    for sy in range(scale_y):
                        for sx in range(scale_x):
                            mask.add((cx + gx * scale_x + sx, y0 + gy * scale_y + sy))

    # 1. Drop shadow (+2, +2)
    for (x, y) in mask:
        put(px, x + 2, y + 2, shadow_col, iw, ih)
        put(px, x + 1, y + 2, shadow_col, iw, ih)

    # 2. Crisp 1px dark-indigo selective outline
    for (x, y) in mask:
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                if (x + dx, y + dy) not in mask:
                    put(px, x + dx, y + dy, outline_col, iw, ih)

    # 3. Beveled metallic ramp fill with Bayer dither & top-left specular rim
    h_span = max(1, 7 * scale_y - 1)
    for (x, y) in mask:
        t = (y - y0) / float(h_span)
        top_edge = (x, y - 1) not in mask
        left_edge = (x - 1, y) not in mask
        bot_edge = (x, y + 1) not in mask
        if top_edge:
            col = ramp[0]  # bright specular top rim
        elif bot_edge:
            col = ramp[-1]  # deep bronze bottom bevel
        elif left_edge and t < 0.5:
            col = ramp[1]
        else:
            col = bayer_pick(x, y, t, ramp[1:])
        put(px, x, y, col, iw, ih)


def draw_logo():
    img = Image.new("RGBA", (W, 64), (0, 0, 0, 0))
    px = img.load()

    # Subtle riveted brass filigree bar separating lines & framing bottom
    for x in range(40, W - 40):
        put(px, x, 58, P["void"], W, 64)
        put(px, x, 59, P["au4"] if (x % 4 != 0) else P["au5"], W, 64)
        put(px, x, 60, P["au2"], W, 64)
        put(px, x, 61, P["void"], W, 64)
    # Center diamond jewel on filigree bar
    for dy in range(-2, 3):
        span = 3 - abs(dy)
        for dx in range(-span, span + 1):
            col = P["cy3"] if (dy < 0 and dx <= 0) else (P["cy2"] if abs(dx) < span else P["au4"])
            put(px, W // 2 + dx, 59 + dy, col, W, 64)

    # Line 1: "TECH EVOLUTION" — silver-ivory steel ramp (2x2 pixel blocks, 14px tall)
    steel_ramp = (P["au6"], P["bg5"], P["ir5"], P["ir4"], P["ir3"])
    render_pixel_text(img, "TECH EVOLUTION", 8, 2, 2, 4, steel_ramp, P["void"], P["ink"])

    # Line 2: "TYCOON" — grand SotN beveled brass-gold ramp (3x3 pixel blocks, 21px tall)
    gold_ramp = (P["au6"], P["au5"], P["au4"], P["au3"], P["au2"], P["au1"])
    render_pixel_text(img, "TYCOON", 28, 3, 3, 6, gold_ramp, P["void"], P["ink"])

    return img


# ---------------------------------------------------------------------------
# Animation Strips (LCM(12, 20, 24, 15) = 120 unique ambient frames)
# ---------------------------------------------------------------------------
def draw_crt_strip():
    """12-frame 36x24 CRT terminal strip (scrolling code lines + blinking cursor)."""
    fw, fh, frames = 36, 24, 12
    img = Image.new("RGBA", (fw * frames, fh), (0, 0, 0, 0))
    px = img.load()
    line_lens = (20, 14, 24, 18, 22, 12, 26, 16, 20, 10, 24, 15)
    for f in range(frames):
        ox = f * fw
        # Subtle phosphor scanlines
        for y in range(fh):
            if y % 2 == 0:
                for x in range(fw):
                    put(px, ox + x, y, P["cr1"], fw * frames, fh)
        # 5 scrolling emerald code lines
        for row in range(5):
            ly = 3 + row * 4
            code_idx = (row + (f // 2)) % len(line_lens)
            llen = line_lens[code_idx]
            for lx in range(3, min(fw - 3, 3 + llen)):
                if (lx + code_idx * 3) % 7 != 0:
                    col = P["cr4"] if row == 4 else P["cr3"]
                    put(px, ox + lx, ly, col, fw * frames, fh)
        # Blinking block cursor on bottom line
        if (f % 4) < 2:
            for cy in range(19, 22):
                for cx in range(19, 22):
                    put(px, ox + cx, cy, P["cr5"], fw * frames, fh)
        # Specular glass reflection diagonal in top-left corner
        for i in range(5):
            put(px, ox + 2 + i, 2, P["cr4"], fw * frames, fh)
            if i < 3:
                put(px, ox + 2, 2 + i, P["cr4"], fw * frames, fh)
    return img


def draw_leds_strip():
    """20-frame 320x80 mainframe & server rack LEDs + vacuum tube glow strip (anchored at y=92)."""
    fw, fh, frames = W, 80, 20
    img = Image.new("RGBA", (fw * frames, fh), (0, 0, 0, 0))
    px = img.load()
    total_w = fw * frames
    for f in range(frames):
        ox = f * fw
        # Mainframe left LED panel (y=139 and y=143 in base -> y=47 and y=51 in strip)
        for idx, x in enumerate(range(20, 80, 4)):
            # Deterministic chaser / binary register pattern
            v1 = h_hash(idx, f, 31)
            v2 = h_hash(idx, f, 59)
            if (idx + f) % 5 == 0 or v1 > 175:
                put(px, ox + x, 47, P["rd3"], total_w, fh)
                put(px, ox + x + 1, 47, P["rd2"], total_w, fh)
            if (idx * 2 + f) % 4 == 0 or v2 > 180:
                put(px, ox + x, 51, P["am4"], total_w, fh)
                put(px, ox + x + 1, 51, P["am3"], total_w, fh)
        # Server rack right LEDs (6 blades, y=101,111,121,131,141,151 -> strip y=9..59)
        for u in range(6):
            sy = (98 + u * 10 + 3) - 92
            for li, lx in enumerate((280, 285, 290, 295)):
                h = h_hash(u * 7 + li, f, 83)
                if li == 0:
                    # Power LED steady green/cyan
                    put(px, ox + lx, sy, P["cr4"] if u % 2 == 0 else P["cy2"], total_w, fh)
                elif h > 135:
                    col = P["cy3"] if (u + li) % 2 else P["cr5"]
                    put(px, ox + lx, sy, col, total_w, fh)
                    put(px, ox + lx + 1, sy, P["cy1"] if (u + li) % 2 else P["cr3"], total_w, fh)
        # Vacuum tube filament soft pulse on desk (base x=262..264, y=141..146 -> strip y=49..54)
        pulse = (f % 10) in (2, 3, 4, 5)
        col_t = P["am5"] if pulse else P["am4"]
        put(px, ox + 262, 50, col_t, total_w, fh)
        put(px, ox + 263, 51, P["am4"] if pulse else P["am3"], total_w, fh)
        # Radio mast red beacon pulse (base x=173, y=105 -> strip y=13)
        if (f % 10) < 5:
            put(px, ox + 173, 13, P["rd3"], total_w, fh)
            put(px, ox + 172, 13, P["rd1"], total_w, fh)
            put(px, ox + 174, 13, P["rd1"], total_w, fh)
    return img


def draw_sky_strip():
    """24-frame 128x64 twilight stars & warm drifting sparks strip (anchored at x=96, y=74)."""
    fw, fh, frames = 128, 64, 24
    img = Image.new("RGBA", (fw * frames, fh), (0, 0, 0, 0))
    px = img.load()
    total_w = fw * frames
    # Fixed star coordinates inside the arched window (local to x=96, y=74)
    stars = [
        (24, 14, 0), (42, 8, 4), (56, 18, 9), (74, 10, 14), (88, 22, 19),
        (36, 26, 7), (104, 14, 12), (18, 32, 3), (66, 28, 17), (112, 26, 21),
    ]
    # Rising ember/dust motes gently drifting upward in the window twilight (loop period 24)
    sparks = [(20, 48, 0), (50, 52, 8), (82, 50, 16), (108, 46, 12)]
    for f in range(frames):
        ox = f * fw
        for sx, sy, phase in stars:
            k = (f + phase) % 24
            if k < 6:
                put(px, ox + sx, sy, P["au6"], total_w, fh)
                if k in (2, 3):
                    put(px, ox + sx - 1, sy, P["au4"], total_w, fh)
                    put(px, ox + sx + 1, sy, P["au4"], total_w, fh)
                    put(px, ox + sx, sy - 1, P["au4"], total_w, fh)
                    put(px, ox + sx, sy + 1, P["au4"], total_w, fh)
            elif k < 14:
                put(px, ox + sx, sy, P["au4"], total_w, fh)
            else:
                put(px, ox + sx, sy, P["st4"], total_w, fh)
        for spx, spy, phase in sparks:
            step = (f + phase) % 24
            yy = spy - step
            xx = spx + (1 if (step // 6) % 2 == 0 else -1)
            if 10 <= yy < fh - 2:
                col = P["am4"] if step < 12 else P["am2"]
                put(px, ox + xx, yy, col, total_w, fh)
    return img


def draw_cat_frame(px, ox, oy, blink, ear_twitch, tail_phase, total_w, total_h):
    """Draw the iconic 20x25 HQ orange tabby cat sitting on the desk (local box 24x28)."""
    # Anchor: cat feet at oy+25, head top around oy+3..10, centered in x=2..22
    # Body silhouette (seated tabby facing slightly forward-left, flat SotN pixel craft)
    def p(x, y, c):
        put(px, ox + x, oy + y, c, total_w, total_h)

    # Tail (curled right side, sways across tail_phase 0..2)
    tail_dx = (-1, 0, 1)[tail_phase % 3]
    tail_pts = [(18, 23), (19, 22), (20, 20), (20 + tail_dx, 18), (19 + tail_dx, 16), (18 + tail_dx, 15)]
    for tx, ty in tail_pts:
        p(tx, ty, P["ct2"])
        p(tx + 1, ty, P["ct0"])
        p(tx, ty - 1, P["ct4"])

    # Seated body (rows 12..25, x=6..18)
    for y in range(12, 26):
        half = 5 if y < 16 else (6 if y < 23 else 5)
        cx = 12
        for x in range(cx - half, cx + half + 1):
            if x == cx - half or x == cx + half or y == 25:
                p(x, y, P["ct0"])
            elif y >= 15 and abs(x - 11) <= 2:
                # Cream chest bib
                p(x, y, P["ct_cream"] if y < 22 else P["ct5"])
            else:
                # Tabby stripes + top-left warm lighting
                stripe = ((y - 12) % 3 == 0) and (x > 13 or x < 9)
                if stripe:
                    p(x, y, P["ct1"])
                elif x < cx:
                    p(x, y, P["ct4"] if y < 18 else P["ct3"])
                else:
                    p(x, y, P["ct2"] if y > 19 else P["ct3"])
    # Paws (x=8..10 and x=12..14 at y=24..25)
    for px_p in (8, 9, 13, 14):
        p(px_p, 24, P["ct_cream"])
        p(px_p, 25, P["ct0"])

    # Head (rows 4..12, x=7..16)
    for y in range(4, 13):
        x0 = 8 if y in (4, 12) else 7
        x1 = 15 if y in (4, 12) else 16
        for x in range(x0, x1 + 1):
            if x == x0 or x == x1 or y == 4 or y == 12:
                p(x, y, P["ct0"])
            elif y == 5:
                p(x, y, P["ct4"] if x < 12 else P["ct3"])
            elif x < 12:
                p(x, y, P["ct4"] if (x + y) % 3 else P["ct5"])
            else:
                p(x, y, P["ct3"] if y < 10 else P["ct2"])
    # Forehead tabby M-stripes
    p(10, 5, P["ct1"])
    p(12, 5, P["ct1"])
    p(11, 6, P["ct1"])

    # Ears (left ear x=7..9, right ear x=14..16, y=2..4; twitch lifts right ear 1px)
    for ex, dy_t in ((7, 0), (14, -1 if ear_twitch else 0)):
        p(ex, 3 + dy_t, P["ct0"])
        p(ex + 1, 2 + dy_t, P["ct0"])
        p(ex + 2, 3 + dy_t, P["ct0"])
        p(ex + 1, 3 + dy_t, P["ct_nose"])
        p(ex + 1, 4 + dy_t, P["ct3"])

    # Eyes (y=8, x=9 and x=13) — blink closes them on blink frames
    if blink:
        p(9, 8, P["ct0"])
        p(10, 8, P["ct0"])
        p(13, 8, P["ct0"])
        p(14, 8, P["ct0"])
    else:
        p(9, 8, P["ct_eye"])
        p(10, 8, P["ct0"])
        p(13, 8, P["ct_eye"])
        p(14, 8, P["ct0"])
    # Nose & muzzle
    p(11, 9, P["ct_nose"])
    p(10, 10, P["ct_cream"])
    p(11, 10, P["ct_cream"])
    p(12, 10, P["ct_cream"])


def draw_cat_strip():
    """15-frame 24x28 HQ orange tabby cat idle strip (anchored at x=148, y=128)."""
    fw, fh, frames = 24, 28, 15
    img = Image.new("RGBA", (fw * frames, fh), (0, 0, 0, 0))
    px = img.load()
    for f in range(frames):
        blink = f in (6, 7)
        ear_twitch = f in (11, 12)
        tail_phase = (f // 5) % 3
        draw_cat_frame(px, f * fw, 0, blink, ear_twitch, tail_phase, fw * frames, fh)
    return img


# ---------------------------------------------------------------------------
# All 8 Seasonal Overlays (320x200 transparent, bright 1x-readable contrast)
# ---------------------------------------------------------------------------
def draw_garland_swags(px, y_anchor, sag, x_start, x_end, swags, cord_hi, cord_mid, cord_lo, bulb_colors):
    """Draw a bright, clearly readable pixel garland draped across the iron beam."""
    span = (x_end - x_start) / float(swags)
    for s in range(swags):
        sx0 = int(round(x_start + s * span))
        sx1 = int(round(x_start + (s + 1) * span))
        slen = max(1, sx1 - sx0)
        for x in range(sx0, sx1 + 1):
            u = (x - sx0) / float(slen)
            drop = int(round(4.0 * sag * u * (1.0 - u)))
            y = y_anchor + drop
            # Thick 3px bright garland so it reads crisply at 1x on dark masonry
            put(px, x, y - 1, P["void"])
            put(px, x, y, cord_hi if (x % 2 == 0) else cord_mid)
            put(px, x, y + 1, cord_mid if (x % 3 != 0) else cord_lo)
            put(px, x, y + 2, P["void"])
            # Hanging bulbs / accents every 9 px along each swag
            if (x - sx0) > 4 and (sx1 - x) > 4 and (x - sx0) % 9 == 0:
                bcol = bulb_colors[((x // 9) + s) % len(bulb_colors)]
                put(px, x, y + 2, P["au3"])
                put(px, x - 1, y + 3, P["void"])
                put(px, x, y + 3, bcol)
                put(px, x + 1, y + 3, P["void"])
                put(px, x, y + 4, bcol)
                put(px, x, y + 5, P["void"])
        # Brass tie bow at swag pin
        put(px, sx0, y_anchor, P["au5"])
        put(px, sx0, y_anchor + 1, P["au3"])


def draw_pennant_bunting(px, y_anchor, sag, x_start, x_end, swags, colors, cord_col):
    """Draw bright triangular pennant bunting that pops cleanly at 1x against dark walls."""
    span = (x_end - x_start) / float(swags)
    for s in range(swags):
        sx0 = int(round(x_start + s * span))
        sx1 = int(round(x_start + (s + 1) * span))
        slen = max(1, sx1 - sx0)
        for x in range(sx0, sx1 + 1):
            u = (x - sx0) / float(slen)
            y = y_anchor + int(round(4.0 * sag * u * (1.0 - u)))
            put(px, x, y, cord_col)
            put(px, x, y + 1, P["void"])
        # Pennants every 10px
        pi = 0
        for px_c in range(sx0 + 6, sx1 - 4, 10):
            u = (px_c - sx0) / float(slen)
            y = y_anchor + int(round(4.0 * sag * u * (1.0 - u))) + 1
            col = colors[(pi + s) % len(colors)]
            pi += 1
            for row in range(6):
                half = 3 - (row // 2)
                for dx in range(-half, half + 1):
                    if abs(dx) == half or row == 5:
                        put(px, px_c + dx, y + row, P["void"])
                    else:
                        put(px, px_c + dx, y + row, col)


def draw_cat_hat(px, holiday):
    """Draw matching seasonal hat directly on our desk cat (cat head top-left ~ x=156, y=132)."""
    hx, hy = 155, 126  # sits right on top of cat head (x=155..165, y=126..133)
    if holiday == "christmas":
        # Santa hat (red cone, cream cuff & pom)
        for x in range(hx, hx + 10):
            put(px, x, hy + 5, P["j4_w"])
            put(px, x, hy + 6, P["bg3"])
        for row, (x0, x1) in enumerate(((2, 7), (3, 7), (4, 8), (5, 8))):
            for x in range(hx + x0, hx + x1):
                put(px, x, hy + 4 - row, P["xmas_r"] if x < hx + 6 else P["j4_r0"])
        fill_rect(px, hx + 8, hy + 2, hx + 10, hy + 4, P["j4_w"])
    elif holiday == "newyear":
        # Gold & champagne party cone hat with star
        for row in range(7):
            half = max(0, 3 - row // 2)
            for dx in range(-half, half + 1):
                col = P["ny_gold"] if (row + dx) % 2 == 0 else P["ny_champ"]
                put(px, hx + 5 + dx, hy + 6 - row, col)
        put(px, hx + 5, hy - 1, P["au6"])
    elif holiday == "valentine":
        # Bright crimson heart headband
        for x in range(hx + 1, hx + 9):
            put(px, x, hy + 6, P["val_r1"])
        for dx, dy in ((-2, 4), (-1, 3), (0, 4), (1, 3), (2, 4), (-1, 5), (0, 5), (1, 5)):
            put(px, hx + 5 + dx, hy + dy, P["val_r2"] if dy < 5 else P["val_r1"])
    elif holiday == "stpatrick":
        # Bright emerald leprechaun top hat with gold buckle
        for x in range(hx, hx + 10):
            put(px, x, hy + 6, P["stp_g1"])
        fill_rect(px, hx + 2, hy + 1, hx + 8, hy + 6, P["stp_g2"])
        fill_rect(px, hx + 2, hy + 4, hx + 8, hy + 5, P["ink"])
        fill_rect(px, hx + 4, hy + 4, hx + 6, hy + 5, P["ny_gold"])
    elif holiday == "easter":
        # Pastel bunny-ear headband
        for x in range(hx + 1, hx + 9):
            put(px, x, hy + 6, P["eas_lav"])
        for ex in (hx + 2, hx + 6):
            fill_rect(px, ex, hy, ex + 2, hy + 6, P["j4_w"])
            fill_rect(px, ex + 1, hy + 1, ex + 2, hy + 5, P["eas_pnk"])
    elif holiday == "july4":
        # Uncle Sam striped top hat
        for x in range(hx, hx + 10):
            put(px, x, hy + 6, P["j4_b1"])
        for x in range(hx + 2, hx + 8):
            for y in range(hy + 1, hy + 5):
                put(px, x, y, P["j4_r1"] if (x % 2 == 0) else P["j4_w"])
            put(px, x, hy + 5, P["j4_b1"])
        put(px, hx + 4, hy + 5, P["j4_w"])
        put(px, hx + 6, hy + 5, P["j4_w"])
    elif holiday == "halloween":
        # Tall violet witch hat with orange buckle band
        for x in range(hx - 1, hx + 11):
            put(px, x, hy + 6, P["hal_v1"])
        for row in range(6):
            w_r = max(1, 6 - row)
            sx = hx + 2 + (row // 2)
            for dx in range(w_r):
                put(px, sx + dx, hy + 5 - row, P["hal_v2"] if dx == 0 else P["hal_v1"])
        fill_rect(px, hx + 2, hy + 5, hx + 8, hy + 6, P["hal_o2"])
    elif holiday == "thanksgiving":
        # Pilgrim hat with warm gold buckle
        for x in range(hx, hx + 10):
            put(px, x, hy + 6, P["thx_brn1"])
        fill_rect(px, hx + 2, hy + 1, hx + 8, hy + 6, P["thx_brn1"])
        fill_rect(px, hx + 2, hy + 4, hx + 8, hy + 5, P["thx_gld"])
        put(px, hx + 5, hy + 4, P["thx_brn0"])


def draw_seasonal_overlay(holiday):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    px = img.load()

    if holiday == "newyear":
        draw_garland_swags(
            px, 70, 10, 14, 306, 4,
            P["ny_champ"], P["ny_gold"], P["au2"],
            (P["ny_gold"], P["ny_champ"], P["ny_silv"], P["cy3"]),
        )
        # Sparkling champagne star bursts in upper corners & window sky
        for bx, by, col in ((38, 86, P["ny_gold"]), (282, 86, P["ny_champ"]), (132, 92, P["ny_gold"]), (182, 100, P["cy3"])):
            for d in range(-4, 5):
                put(px, bx + d, by, col if abs(d) <= 2 else P["au3"])
                put(px, bx, by + d, col if abs(d) <= 2 else P["au3"])
            put(px, bx, by, P["au6"])
        # Confetti flecks along desk & sill
        for i in range(28):
            cx = 24 + (h_hash(i, 1, 91) % 272)
            cy = 78 + (h_hash(i, 2, 91) % 72)
            col = (P["ny_gold"], P["ny_champ"], P["ny_silv"], P["cy2"])[i % 4]
            put(px, cx, cy, col)
            put(px, cx + 1, cy, col)

    elif holiday == "valentine":
        draw_pennant_bunting(
            px, 70, 9, 14, 306, 4,
            (P["val_r2"], P["val_pk"], P["val_r1"], P["au5"]),
            P["val_pk"],
        )
        # Pixel hearts flanking the window sill & sconces
        for hx, hy in ((133, 142), (186, 142), (46, 148), (272, 148)):
            heart = ("01010", "11111", "11111", "01110", "00100")
            for ry, row in enumerate(heart):
                for rx, bit in enumerate(row):
                    if bit == "1":
                        put(px, hx + rx, hy + ry, P["val_pk"] if ry == 1 and rx == 1 else P["val_r2"])

    elif holiday == "stpatrick":
        # Bright emerald garland & shamrock bunting (high contrast on dark stone/brick)
        draw_garland_swags(
            px, 70, 10, 14, 306, 4,
            P["stp_g3"], P["stp_g2"], P["stp_g1"],
            (P["ny_gold"], P["stp_g3"], P["au5"], P["stp_g2"]),
        )
        # Crisp shamrocks on window sill & desk corners
        for sx, sy in ((134, 142), (186, 142), (46, 149), (182, 148)):
            for dx, dy in ((0, -2), (-2, 0), (2, 0), (0, 0), (0, 1), (0, 2)):
                put(px, sx + dx, sy + dy, P["stp_g3"] if dy <= 0 else P["stp_g2"])
                put(px, sx + dx + 1, sy + dy, P["stp_g2"])
        # Little pot of gold coins on left desk corner
        fill_rect(px, 56, 147, 66, 153, P["ir1"])
        fill_rect(px, 57, 145, 65, 148, P["ny_gold"])
        put(px, 59, 145, P["au6"])
        put(px, 62, 146, P["au6"])

    elif holiday == "easter":
        draw_pennant_bunting(
            px, 70, 9, 14, 306, 4,
            (P["eas_mint"], P["eas_yel"], P["eas_lav"], P["eas_pnk"], P["eas_sky"]),
            P["eas_yel"],
        )
        # Painted pastel Easter eggs along the window sill and desk
        eggs = ((132, 142, P["eas_pnk"], P["eas_yel"]), (140, 142, P["eas_sky"], P["eas_mint"]),
                (186, 142, P["eas_lav"], P["eas_yel"]), (54, 148, P["eas_mint"], P["eas_pnk"]),
                (180, 148, P["eas_yel"], P["eas_lav"]))
        for ex, ey, c1, c2 in eggs:
            for dy in range(5):
                w_e = 2 if dy in (0, 4) else 4
                sx = ex + (4 - w_e) // 2
                for dx in range(w_e):
                    put(px, sx + dx, ey + dy, c2 if dy == 2 else c1)

    elif holiday == "july4":
        draw_pennant_bunting(
            px, 70, 9, 14, 306, 4,
            (P["j4_r1"], P["j4_w"], P["j4_b1"]),
            P["j4_w"],
        )
        # Twilight sky firework bursts inside the central arched window
        for fx, fy, col in ((120, 92, P["j4_r2"]), (160, 86, P["j4_w"]), (182, 98, P["j4_b2"])):
            for ang in range(0, 360, 45):
                rad = math.radians(ang)
                for rr in (2, 4, 6):
                    put(px, int(round(fx + math.cos(rad) * rr)), int(round(fy + math.sin(rad) * rr)), col)
            put(px, fx, fy, P["au6"])

    elif holiday == "halloween":
        draw_pennant_bunting(
            px, 70, 10, 14, 306, 4,
            (P["hal_o2"], P["hal_v2"], P["hal_o1"], P["hal_v1"]),
            P["hal_o2"],
        )
        # Spiderwebs in upper window arch corners
        for wx0, step in ((98, 1), (221, -1)):
            for i in range(10):
                put(px, wx0 + step * i, 76 + i // 2, P["bg4"])
                put(px, wx0 + step * (i // 2), 76 + i, P["bg4"])
        # Glowing carved jack-o'-lantern on left desk corner (x=50..64, y=141..153)
        draw_bevel_box(px, 50, 142, 64, 153, (P["hal_o0"], P["hal_o1"], P["hal_o2"], P["am4"]))
        fill_rect(px, 56, 139, 58, 142, P["stp_g2"])  # stem
        # Glowing eyes & jagged grin
        fill_rect(px, 53, 145, 55, 147, P["am5"])
        fill_rect(px, 59, 145, 61, 147, P["am5"])
        for gx in range(53, 61):
            put(px, gx, 149 + (gx % 2), P["am5"])

    elif holiday == "thanksgiving":
        # Bright autumn harvest pine & maple garland with approved #882C36 dim red bulbs
        draw_garland_swags(
            px, 70, 10, 14, 306, 4,
            P["thx_pine2"], P["thx_pine1"], P["thx_pine0"],
            (P["thx_red"], P["thx_gld"], P["thx_org"], P["thx_red"]),
        )
        # Autumn maple leaf clusters along the garland pins
        for lx in (87, 160, 233):
            for dx, dy in ((-2, 2), (0, 1), (2, 2), (-1, 3), (1, 3), (0, 4)):
                put(px, lx + dx, 71 + dy, P["thx_org"] if (dx + dy) % 2 else P["thx_gld"])
        # Mini harvest pumpkin & wheat sheaf on left desk corner (x=50..64, y=144..153)
        draw_bevel_box(px, 51, 144, 63, 153, (P["thx_rus"], P["thx_org"], P["thx_gld"]))
        fill_rect(px, 56, 142, 58, 144, P["thx_pine2"])
        for wy in range(143, 153):
            put(px, 65, wy, P["thx_gld"] if wy % 2 else P["au3"])
            put(px, 66, wy, P["au4"] if wy % 2 else P["thx_rus"])

    elif holiday == "christmas":
        # Bright pine garland (#2F6E3C / #5AA262) + multi-color twinkle bulbs
        draw_garland_swags(
            px, 70, 10, 14, 306, 4,
            P["xmas_g2"], P["xmas_g1"], P["xmas_g0"],
            (P["xmas_r"], P["xmas_y"], P["xmas_g"], P["xmas_b"]),
        )
        # Holly berry clusters at swag pins
        for hx in (14, 87, 160, 233, 306):
            put(px, hx, 72, P["xmas_r"])
            put(px, hx - 1, 73, P["xmas_r"])
            put(px, hx + 1, 73, P["xmas_r"])
        # Mini tabletop pine tree on left desk corner (x=51..63, y=137..153)
        for row in range(12):
            half = min(5, 1 + row // 2)
            for dx in range(-half, half + 1):
                put(px, 57 + dx, 139 + row, P["xmas_g2"] if (dx + row) % 3 == 0 else P["xmas_g1"])
        put(px, 57, 138, P["xmas_y"])  # star topper
        put(px, 55, 144, P["xmas_r"])
        put(px, 59, 146, P["xmas_b"])
        put(px, 56, 148, P["xmas_y"])
        fill_rect(px, 55, 151, 60, 153, P["wd2"])

    draw_cat_hat(px, holiday)
    return img


def build_all():
    assets = {
        OUT_DIR / "base.png": draw_base_plate(),
        OUT_DIR / "logo.png": draw_logo(),
        OUT_DIR / "crt-strip.png": draw_crt_strip(),
        OUT_DIR / "leds-strip.png": draw_leds_strip(),
        OUT_DIR / "sky-strip.png": draw_sky_strip(),
        OUT_DIR / "cat-strip.png": draw_cat_strip(),
    }
    for hol in HOLIDAYS:
        assets[SEASONAL_DIR / f"{hol}.png"] = draw_seasonal_overlay(hol)
    return assets


def to_png_bytes(img):
    buf = io.BytesIO()
    img.save(buf, format="PNG", optimize=True)
    return buf.getvalue()


def verify_palette_rules(path, img):
    """Enforce SotN rules: zero #000000, zero #FFFFFF, brightest pixel < #FDFBF7, binary alpha."""
    raw = img.convert("RGBA").tobytes()
    for i in range(0, len(raw), 4):
        r, g, b, a = raw[i], raw[i + 1], raw[i + 2], raw[i + 3]
        if a == 0:
            continue
        if a != 255:
            raise AssertionError(f"{path.name}: non-binary alpha {a}")
        if (r, g, b) == (0, 0, 0):
            raise AssertionError(f"{path.name}: forbidden pure #000000 pixel")
        if (r, g, b) == (255, 255, 255):
            raise AssertionError(f"{path.name}: forbidden pure #FFFFFF pixel")
        if r >= 0xFD and g >= 0xFB and b >= 0xF7:
            raise AssertionError(f"{path.name}: pixel ({r},{g},{b}) >= #FDFBF7")


def compose_scene(assets, holiday=None):
    scene = assets[OUT_DIR / "base.png"].copy()
    # Composite frame 0 of each animated strip at its exact anchor
    scene.alpha_composite(assets[OUT_DIR / "sky-strip.png"].crop((0, 0, 128, 64)), (96, 74))
    scene.alpha_composite(assets[OUT_DIR / "leds-strip.png"].crop((0, 0, W, 80)), (0, 92))
    scene.alpha_composite(assets[OUT_DIR / "crt-strip.png"].crop((0, 0, 36, 24)), (83, 122))
    scene.alpha_composite(assets[OUT_DIR / "cat-strip.png"].crop((0, 0, 24, 28)), (148, 128))
    scene.alpha_composite(assets[OUT_DIR / "logo.png"], (0, 0))
    if holiday:
        scene.alpha_composite(assets[SEASONAL_DIR / f"{holiday}.png"], (0, 0))
    return scene


def write_previews(assets, out_dir):
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    # 1. base-1x-4x.png: 1x on top + 4x zoom below on #0D0E20 background
    base_comp = compose_scene(assets, None)
    bw, bh = W * 4 + 32, H * 4 + H + 56
    sheet = Image.new("RGB", (bw, bh), (13, 14, 32))
    draw = ImageDraw.Draw(sheet)
    draw.text((16, 8), "Start Screen Option A — 1x (320x200) & 4x nearest-neighbor", fill=(234, 224, 204))
    sheet.paste(base_comp.convert("RGB"), (16, 26))
    big = base_comp.convert("RGB").resize((W * 4, H * 4), Image.NEAREST)
    sheet.paste(big, (16, 40 + H))
    sheet.save(out_dir / "base-1x-4x.png", format="PNG", optimize=True)

    # 2. seasonal-8-grid.png: 2x4 grid at 2x scale + 1x strip along the bottom
    cell_w, cell_h = W * 2, H * 2
    pad = 12
    lbl_h = 18
    grid_w = 2 * cell_w + 3 * pad
    grid_h = 4 * (cell_h + lbl_h + pad) + pad + (H + lbl_h + 2 * pad)
    # 1x strip fits 4 per row? Actually 2*cell_w = 1280 + 36 = 1316, fits 4 * 320 = 1280 nicely!
    grid_h = 4 * (cell_h + lbl_h + pad) + 2 * (H + lbl_h + pad) + 28
    gsheet = Image.new("RGB", (grid_w, grid_h), (13, 14, 32))
    gdraw = ImageDraw.Draw(gsheet)
    gdraw.text((pad, 6), "All 8 Seasonal Start Screen Overlays — 2x Grid + 1x Readability Strip", fill=(234, 224, 204))

    for idx, hol in enumerate(HOLIDAYS):
        comp = compose_scene(assets, hol).convert("RGB")
        # 2x grid (2 columns x 4 rows)
        col = idx % 2
        row = idx // 2
        x = pad + col * (cell_w + pad)
        y = 26 + row * (cell_h + lbl_h + pad)
        gdraw.text((x, y), hol.upper() + " (2x)", fill=(248, 220, 136))
        gsheet.paste(comp.resize((cell_w, cell_h), Image.NEAREST), (x, y + lbl_h))

        # 1x strip (4 columns x 2 rows at bottom)
        scol = idx % 4
        srow = idx // 4
        sx = pad + scol * (W + 8)
        sy = 26 + 4 * (cell_h + lbl_h + pad) + 8 + srow * (H + lbl_h + pad)
        gdraw.text((sx, sy), hol.upper() + " (1x)", fill=(168, 240, 180))
        gsheet.paste(comp, (sx, sy + lbl_h))

    gsheet.save(out_dir / "seasonal-8-grid.png", format="PNG", optimize=True)


def main():
    args = sys.argv[1:]
    check = "--check" in args
    preview_dir = None
    if "--previews" in args:
        i = args.index("--previews")
        preview_dir = args[i + 1]

    assets = build_all()
    for path, img in assets.items():
        verify_palette_rules(path, img)

    if check:
        for path, img in assets.items():
            if not path.exists():
                print(f"MISSING: {path}", file=sys.stderr)
                sys.exit(1)
            expected = to_png_bytes(img)
            actual = path.read_bytes()
            if actual != expected:
                print(f"MISMATCH: {path}", file=sys.stderr)
                sys.exit(1)
        print(f"OK: {len(assets)} start-screen assets verified byte-identical & SotN palette clean.")
        return

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    SEASONAL_DIR.mkdir(parents=True, exist_ok=True)
    total_bytes = 0
    for path, img in assets.items():
        raw = to_png_bytes(img)
        path.write_bytes(raw)
        total_bytes += len(raw)
    print(f"Wrote {len(assets)} start-screen assets ({total_bytes} bytes total).")

    if preview_dir:
        write_previews(assets, preview_dir)
        print(f"Wrote previews to {preview_dir}")


if __name__ == "__main__":
    main()
