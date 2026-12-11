"""SCRATCH test icon, 128x128, v5 pure 32-bit SotN: v-zaffre6900xt "Zaffre 6900 XT Noxic"
(parody of the Sapphire TOXIC Radeon RX 6900 XT LE/EE, Feb 2021). Pillow only, pixels placed in code, no AI model.
Reference: Sapphire's official straight-on render ref/rx6900xt-toxic/main/front_le_rgb.jpg (2800x1668), measured on a
1024x610 copy and placed at 0.1232 icon px per copy px:
   x_icon = 18 + (tx-125)*0.1232      y_icon = 44 + (ty-113)*0.1232
Ground #0D0E20. Warm key top-left, cool bounce lower-right, 4x4 Bayer only at ramp-step boundaries.
Template: draw_zaffre280x.py (scratch) (same helpers, same light model)."""
import math, sys
from PIL import Image

import os
_HERE=os.path.dirname(os.path.abspath(__file__))
OUT = _HERE + os.sep
ICONS = os.path.join(os.path.dirname(os.path.dirname(_HERE)), "icons")
W = H = 128
BG = (13, 14, 32)
INK = (11, 13, 22)
INK2 = (24, 22, 38)
SV = [(58, 62, 80), (90, 94, 110), (128, 130, 142), (166, 166, 172), (200, 198, 194), (232, 226, 214)]   # brushed silver
SPEC = (244, 236, 216)
GL = [(14, 15, 24), (22, 23, 36), (34, 36, 50)]                       # black glass
SMK = [(50, 52, 66), (70, 72, 86), (92, 94, 106)]                      # smoked glass over silver
GM = [(20, 22, 32), (32, 34, 46), (48, 50, 64), (70, 72, 86), (100, 100, 112), (136, 134, 140)]   # gunmetal
BLD = [(84, 86, 100), (106, 108, 120), (132, 134, 144)]                   # translucent grey blades
FIN = [(40, 42, 58), (150, 152, 160)]                                  # fin stack dark gap / lit fin edge
BOUNCE = [(46, 60, 96), (74, 98, 140), (116, 146, 188)]
NEON = {"b": [(26, 52, 140), (54, 112, 240)], "c": [(18, 104, 132), (52, 206, 236)],
        "g": [(52, 120, 40), (128, 236, 76)], "y": [(132, 122, 26), (236, 228, 70)]}
AMB = [(120, 58, 18), (196, 112, 34), (246, 176, 74)]                  # invented amber gem on the hub
ST = [(62, 66, 88), (100, 104, 122), (144, 148, 160), (188, 190, 196), (228, 228, 230)]
GD = [(112, 74, 26), (168, 120, 40), (218, 176, 70), (244, 218, 128)]
CUB = [(92, 52, 30), (146, 92, 50)]                                    # copper/brown block right of the fingers
TB = [(16, 16, 24), (30, 30, 42), (50, 50, 64), (78, 78, 92)]          # braided tube
SH = (7, 8, 20)
BAYER = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]

px = [[BG] * W for _ in range(H)]
mat = [[None] * W for _ in range(H)]


def put(x, y, c, m="x"):
    if 0 <= x < W and 0 <= y < H:
        px[y][x] = c; mat[y][x] = m


def q(ramp, v, x, y, band=0.55):
    n = len(ramp); t = v * (n - 1)
    b = (BAYER[y % 4][x % 4] + 0.5) / 16 - 0.5
    i = int(math.floor(t + 0.5 + b * band))
    return ramp[max(0, min(n - 1, i))]


SX0, SX1, SY0, SY1 = 23, 109, 44, 81


def key(x, y):
    u = (x - SX0) / (SX1 - SX0); v = (y - SY0) / (SY1 - SY0)
    return 0.5 - 0.45 * u - 0.55 * v


def xe(y):            # slanted left edge of the gunmetal housing: (78.4, 44) -> (58.0, 81.8)
    return 78.4 - 0.5 * (y - 44)


def xg(y):            # black-glass / smoked-glass split: (43.3, 52) -> (50.6, 73)
    return 43.3 + 0.35 * (y - 52)


FC = (87.6, 62.7); FR = 18.5; HUB = 4.6; RING = 6.2


def in_shroud(x, y):
    if not (SX0 <= x <= SX1 and SY0 <= y <= SY1): return False
    if (x - SX0) + (y - SY0) < 1: return False
    if (SX1 - x) + (y - SY0) < 2: return False
    if (SX1 - x) + (SY1 - y) < 2: return False
    if (x - SX0) + (SY1 - y) < 1: return False
    return True


# ---------- 1. left block: brushed silver bands + glass ----------
for y in range(SY0, SY1 + 1):
    for x in range(SX0, SX1 + 1):
        if not in_shroud(x, y) or x + 0.5 >= xe(y + 0.5): continue
        k = key(x, y)
        if y <= 51 or y >= 74:                       # brushed silver
            v = 0.62 + k * 0.55
            if y >= 74: v -= 0.04
            put(x, y, q(SV, v, x, y, 0.3), "silver")
        else:                                         # glass panel
            if x + 0.5 < xg(y + 0.5):
                put(x, y, q(GL, 0.35 + k * 0.5, x, y, 0.35), "glass")
            else:
                put(x, y, q(SMK, 0.45 + k * 0.6, x, y, 0.4), "smoke")
# glass frame: dark ink top & left, lit lower lip
for x in range(SX0 + 1, 80):
    if mat[52][x] in ("glass", "smoke"): px[52][x] = INK
    if mat[73][x] in ("glass", "smoke"): px[73][x] = SV[1]
for y in range(52, 74):
    if mat[y][SX0 + 1] in ("glass",): px[y][SX0 + 1] = INK2
# glass split edge highlight (smoked panel edge catches the key)
for y in range(53, 73):
    x = int(math.floor(xg(y + 0.5)))
    if mat[y][x] == "smoke": px[y][x] = SMK[2]


# ---------- 2. neon LED strips + blank wordmark plates (no letters) ----------
def neon(x, y, hue, bright=True):
    if mat[y][x] in ("glass", "smoke"):
        put(x, y, NEON[hue][1 if bright else 0], "neon")


def hue_at(x):
    return "b" if x < 38 else ("c" if x < 49 else ("g" if x < 60 else "y"))


# upper strip (row 55) with capsule ends (row 54) - segments as on the render
for (a, b) in [(28, 35), (38, 47), (49, 57), (59, 70)]:
    for x in range(a, b + 1): neon(x, 55, hue_at(x))
    neon(a, 54, hue_at(a)); neon(b, 54, hue_at(b))
    for x in range(a + 1, b): neon(x, 54, hue_at(x), False) if (x - a) % 3 == 0 else None
# lower strip (row 70) with capsule ends (row 71)
for (a, b) in [(28, 37), (40, 48), (51, 61)]:
    for x in range(a, b + 1): neon(x, 70, hue_at(x))
    neon(a, 71, hue_at(a)); neon(b, 71, hue_at(b))
# left plate: blank dark panel with blue/cyan outline (rows 60-66, x 27-44)
for x in range(27, 45):
    neon(x, 60, "b" if x < 36 else "c"); neon(x, 66, "b" if x < 36 else "c", x % 2 == 0)
for y in range(60, 67):
    neon(27, y, "b")
for y in range(61, 66):
    for x in range(28, 44): put(x, y, GL[1] if (x + y) % 7 else GL[2], "plate")
# right plate: parallelogram, yellow-green outline, blank smoked interior (rows 60-66, x 45-67)
for y in range(60, 67):
    sl = (66 - y) * 0.5
    a, b = int(45 + sl), int(64 + sl)
    for x in range(a, b + 1):
        edge = y in (60, 66) or x in (a, b)
        if edge: put(x, y, NEON["y"][1] if (y == 60 or x == b) else NEON["g"][1] if x < 52 else NEON["y"][0], "neon")
        else: put(x, y, SMK[0] if (x + y) % 5 else SMK[1], "plate")

# ---------- 3. gunmetal housing: frame, fan, fins, slats ----------
for y in range(SY0, SY1 + 1):
    for x in range(SX0, SX1 + 1):
        if not in_shroud(x, y) or x + 0.5 < xe(y + 0.5): continue
        k = key(x, y)
        dx, dy = x + 0.5 - FC[0], y + 0.5 - FC[1]; d = math.hypot(dx, dy)
        border = y <= SY0 + 1 or y >= SY1 - 1 or x >= SX1 - 2 or x + 0.5 < xe(y + 0.5) + 2
        if border:
            put(x, y, q(GM, 0.55 + k * 0.6, x, y, 0.4), "frame"); continue
        if d <= RING or FR - 2.2 < d <= FR:
            put(x, y, None, "hubzone" if d <= RING else "fring"); continue
        if d < FR - 2.2:
            th = math.atan2(dy, dx); ph = th * 7 / (2 * math.pi) + 1.0 * (d / FR)
            fr = ph - math.floor(ph)
            if fr < 0.64:                              # translucent grey blades: lit leading edge, flat body
                c = BLD[2] if (fr < 0.12 and dx + dy < 4) else (BLD[1] if k > -0.25 else BLD[0])
                put(x, y, c, "blade"); continue
            put(x, y, BLD[0] if k > -0.2 else GM[3], "fin"); continue
        # outside the fan: dark gunmetal with faint fin rows
        put(x, y, q(GM, 0.16 + k * 0.3, x, y, 0.35), "fin")

# amber gem emblem on the hub (invented, no letters)
GEMPIX = {(-1, -2): 2, (0, -2): 2, (1, -2): 1, (-2, -1): 1, (-1, -1): 2, (0, -1): 1, (1, -1): 1, (2, -1): 0,
          (-1, 0): 1, (0, 0): 0, (1, 0): 0, (0, 1): 0}
cx, cy = int(FC[0]), int(FC[1])

# diagonal louvre slats over the housing interior: pitch 3.8, 1 px lit rod face + 1 px shadow side
P = 6.0   # v5 batch: wider pitch, fewer slats (louvres were busy)
for y in range(SY0 + 2, SY1 - 1):
    for x in range(SX0, SX1 - 2):
        if mat[y][x] in (None, "frame", "silver", "glass", "smoke", "neon", "plate", "edge"): continue
        s = (x - xe(y)) / P
        f = s - math.floor(s)
        if f < 1 / P:
            put(x, y, GM[5] if key(x, y) > 0.0 else GM[4], "slat")
        elif f < 2 / P and y % 2 == 0:
            put(x, y, GM[1], "slat")

for y in range(SY0, SY1 + 1):
    for x in range(SX0, SX1 + 1):
        dx, dy = x + 0.5 - FC[0], y + 0.5 - FC[1]; d = math.hypot(dx, dy)
        if not in_shroud(x, y) or x + 0.5 < xe(y + 0.5) + 2 or x >= SX1 - 2 or y <= SY0 + 1 or y >= SY1 - 1: continue
        if d <= HUB:
            put(x, y, q(GM, 0.32 - (dx + dy) / (HUB * 3.0), x, y, 0.4), "hub")
        elif d <= RING:
            a = math.degrees(math.atan2(dy, dx)) % 360
            hue = "g" if a < 40 or a >= 330 else ("c" if a < 130 else ("b" if a < 250 else "y"))
            put(x, y, NEON[hue][1 if d < RING - 0.8 else 0], "ring")
        elif FR - 2.2 < d <= FR:
            put(x, y, q(SV, 0.62 - (dx + dy) / (FR * 2.0), x, y, 0.3), "fring")   # v5 batch: brighter, slats cleared off it
        elif FR < d <= FR + 1.0:
            put(x, y, INK, "fring")
for (gx, gy), i in GEMPIX.items(): put(cx + gx, cy + gy + 1, AMB[i], "gem")
# housing edge bevel: lit slanted edge, ink to its left
for y in range(SY0, SY1 + 1):
    x = int(math.floor(xe(y + 0.5) + 0.5))
    if in_shroud(x, y): put(x, y, GM[5] if y < 70 else GM[4], "frame")
    if in_shroud(x - 1, y) and mat[y][x - 1] in ("silver", "glass", "smoke", "neon", "plate"): put(x - 1, y, INK, "edge")

# ---------- 4. shroud outer rims: spec top, lit left, ink + cool bounce lower-right ----------
edits = []
for y in range(H):
    for x in range(W):
        if not in_shroud(x, y): continue
        up, lf, dn, rt = in_shroud(x, y - 1), in_shroud(x - 1, y), in_shroud(x, y + 1), in_shroud(x + 1, y)
        if not dn or not rt:
            edits.append((x, y, INK))
        elif not in_shroud(x, y + 2) and x > 60:
            edits.append((x, y, BOUNCE[1] if 92 <= x <= 105 else BOUNCE[0]))
        elif not in_shroud(x + 2, y) and y > 50:
            edits.append((x, y, BOUNCE[2] if 64 <= y <= 66 else BOUNCE[1]))
        elif not up:
            edits.append((x, y, SPEC if x < 60 else (SV[4] if mat[y][x] == "silver" else GM[5])))
        elif not lf:
            edits.append((x, y, SV[5] if y < 52 else SV[3]))
for x, y, c in edits: px[y][x] = c

# ---------- 5. coolant tube stubs above the top edge (radiator left out) ----------
for (a, b) in [(50, 54), (58, 62)]:
    for y in range(37, 44):
        for x in range(a, b + 1):
            if y == 37 and x in (a, b): continue          # rounded cut end
            if x == a: c = TB[3] if y > 37 else TB[2]
            elif x == b: c = TB[0]
            elif x == a + 1: c = TB[2]
            else: c = TB[1] if x < b - 1 else TB[0]
            put(x, y, c, "tube")
    for x in range(a, b + 1): put(x, 43, TB[0], "tube")   # shadow where the tube meets the shroud

# ---------- 6. bracket ----------
for x in range(18, 23): put(x, 52, ST[4] if x < 21 else ST[3], "bracket")
put(18, 53, ST[1], "bracket")
for y in range(53, 86):
    put(21, y, q(ST, 0.85 - (y - 53) / 33 * 0.35, 21, y, 0.4), "bracket")
    put(22, y, q(ST, 0.45 - (y - 53) / 33 * 0.30, 22, y, 0.4), "bracket")
for y in range(86, 92):
    put(22, y, ST[2] if y < 91 else ST[1], "bracket"); put(23, y, ST[1] if y < 91 else ST[0], "bracket")
put(21, 86, ST[2], "bracket")

# ---------- 7. underside: connectors, PCIe 4.0 x16 fingers, brown block ----------
for x in range(24, 29): put(x, 82, INK2, "pcb"); put(x, 83, INK if x != 26 else ST[2], "pcb")
for x in range(34, 37): put(x, 82, INK2, "pcb")
for x in range(37, 65): put(x, 82, (24, 34, 30), "pcb")
for x in range(38, 65):
    if x == 42: continue                                  # x16 key notch (short section 38-41, long 43-64)
    put(x, 83, GD[2] if x % 2 == 0 else GD[1], "gold")
    put(x, 84, GD[1] if x % 2 == 0 else GD[0], "gold")
put(38, 83, GD[3], "gold"); put(43, 83, GD[3], "gold")
for x in range(65, 70):
    put(x, 82, CUB[1] if x < 68 else CUB[0], "pcb"); put(x, 83, CUB[0], "pcb")

# floor shadow (repo style), kept inside x<=110
occ = [(x, y) for y in range(H) for x in range(W) if px[y][x] != BG]
for x, y in occ:
    sx, sy = x + 1, y + 3
    if sx <= 110 and px[sy][sx] == BG: px[sy][sx] = SH

TAG = sys.argv[1] if len(sys.argv) > 1 else "v1"
img = Image.new("RGB", (W, H)); img.putdata([px[y][x] for y in range(H) for x in range(W)])
img.save(os.path.join(ICONS, "v-zaffre6900xt_v5sotn.png"))
img.resize((512, 512), Image.NEAREST).save(OUT + f"v-zaffre6900xt_v5sotn_test_{TAG}_4x.png")
img.resize((1024, 1024), Image.NEAREST).save(OUT + f"v-zaffre6900xt_v5sotn_test_{TAG}_8x.png")
img.crop((16, 34, 112, 96)).resize((960, 620), Image.NEAREST).save(OUT + f"v_crop_{TAG}.png")
print("colours", len(set(img.get_flattened_data())))
