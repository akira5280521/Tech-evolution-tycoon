"""SCRATCH test icon, 128x128, v5 pure 32-bit SotN: v-zaffre280x "Zaffre 280X Noxic"
(parody of the Sapphire R9 280X Toxic, 11221-01). Hand-placed procedural pixels, Pillow only, no AI model.
Reference: Andrew's TechPowerUp front photo (ref_tpu_280x_toxic.jpg, 1000x407), placed at 0.0929 icon px
per photo px:  x_icon = 18 + (px-5)*0.0929 ; y_icon = 64 + (py-208)*0.0929.
Ground #0D0E20. Warm key top-left, cool bounce lower-right, 4x4 Bayer only at ramp-step boundaries."""
import math
from PIL import Image

import os
_HERE=os.path.dirname(os.path.abspath(__file__))
OUT = _HERE + os.sep
ICONS = os.path.join(os.path.dirname(os.path.dirname(_HERE)), "icons")
W = H = 128
BG = (13, 14, 32)
INK = (11, 13, 22)          # tinted outline (navy), never #000
INK2 = (24, 20, 38)         # softer violet ink for interior seams
BRZ = (58, 28, 24)          # dark bronze outline for the orange frame (shadow side)
# black plastic shroud/blades: cool violet shadows -> warm highlights
K = [(15, 14, 26), (24, 22, 36), (35, 32, 47), (49, 45, 61), (68, 62, 76), (98, 88, 94)]
SPEC_K = (156, 138, 120)    # warm 1px specular rim on the shroud
BOUNCE = [(46, 60, 96), (74, 98, 140), (116, 146, 188)]   # cool lower-right bounce
OR = [(104, 42, 26), (156, 70, 24), (204, 106, 28), (232, 140, 36), (248, 182, 70), (252, 218, 140)]
AL = [(40, 44, 62), (70, 74, 92), (108, 112, 126), (152, 154, 162), (196, 194, 190)]
CU = [(84, 38, 30), (140, 70, 42), (194, 112, 66), (236, 166, 112)]
YR = [(150, 104, 26), (214, 166, 44), (246, 214, 96)]     # hub ring yellow
GEM = [(28, 46, 112), (52, 92, 178), (118, 160, 232), (204, 222, 246)]
ST = [(62, 66, 88), (100, 104, 122), (144, 148, 160), (188, 190, 196), (228, 228, 230)]
GD = [(112, 74, 26), (168, 120, 40), (218, 176, 70), (244, 218, 128)]
PCB = [(22, 32, 30), (36, 52, 44)]
DP = [(150, 120, 20), (222, 192, 52)]

BAYER = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]

px = [[BG] * W for _ in range(H)]
mat = [[None] * W for _ in range(H)]


def put(x, y, c, m="x"):
    if 0 <= x < W and 0 <= y < H:
        px[y][x] = c; mat[y][x] = m


def q(ramp, v, x, y, band=0.55):
    """ramp index from a continuous value v in [0,1]; ordered 4x4 Bayer only within +-band/2 of a step."""
    n = len(ramp)
    t = v * (n - 1)
    b = (BAYER[y % 4][x % 4] + 0.5) / 16 - 0.5
    i = int(math.floor(t + 0.5 + b * band))
    return ramp[max(0, min(n - 1, i))]


def key(x, y, x0=25, y0=45, x1=109, y1=72):
    """global warm key from top-left: +0.5 at top-left corner, -0.5 at bottom-right."""
    u = (x - x0) / (x1 - x0); v = (y - y0) / (y1 - y0)
    return 0.5 - 0.42 * u - 0.58 * v


# ---------------- geometry ----------------
SX0, SX1, SY0, SY1 = 25, 109, 45, 72          # shroud box


def in_shroud(x, y):
    if not (SX0 <= x <= SX1 and SY0 <= y <= SY1): return False
    # corner shapes measured from the photo: small top-left chamfer, big rounded bottom-left, small right rounds
    if x - SX0 + y - SY0 < 2: return False
    if (SX1 - x) + (y - SY0) < 2: return False
    if (SX1 - x) + (SY1 - y) < 2: return False
    dx, dy = SX0 + 3.5 - x, SY1 - 3.5 - y
    if x < SX0 + 3.5 and y > SY1 - 3.5 and dx * dx + dy * dy > 3.6 ** 2: return False
    return True


FANS = [  # (cx, cy, r, blades, kind)
    (41.5, 59.5, 12.6, 9, "side"),
    (67.5, 59.5, 9.8, 9, "centre"),   # v5 batch: 0.8 px smaller so the frame bars stay joined at 64 px
    (93.5, 59.5, 12.6, 9, "side"),
]
HUB_R = 3.4     # dark dome radius; yellow ring to HUB_R+1.2


def fan_at(x, y):
    for f in FANS:
        dx, dy = x + 0.5 - f[0], y + 0.5 - f[1]
        if dx * dx + dy * dy <= f[2] ** 2: return f, dx, dy, math.hypot(dx, dy)
    return None


def pip(poly, x, y):
    inside = False; n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]; x2, y2 = poly[(i + 1) % n]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: inside = not inside
    return inside


def P(px_, py_):
    return (18 + (px_ - 5) * 0.0929, 64 + (py_ - 208) * 0.0929)


def PF(px_, py_):   # v5 batch: frame widened 14% about the centre fan (x=541 photo px)
    return P(541 + (px_ - 541) * 1.22, py_)


# orange hexagonal frame around the centre fan (photo coords), top tab and bottom V
FRAME = [PF(*p) for p in [(440, 30), (515, 30), (522, 10), (548, 10), (555, 30), (632, 30), (722, 62), (722, 274),
                         (640, 296), (556, 296), (536, 318), (516, 296), (440, 296), (360, 274), (360, 62)]]


def in_frame(x, y):
    return pip(FRAME, x + 0.5, y + 0.5)


# ---------------- 1. shroud body ----------------
for y in range(H):
    for x in range(W):
        if not in_shroud(x, y): continue
        v = 0.36 + key(x, y) * 0.55
        # faceted end panels like the photo: the outer ends step a little lighter/darker
        if x < 30: v += 0.08
        if x > 104: v -= 0.08
        put(x, y, q(K, v, x, y), "shroud")

# ---------------- 2. orange frame (raised plate) ----------------
for y in range(H):
    for x in range(W):
        if in_frame(x, y) and in_shroud(x, y):
            put(x, y, None, "frame")
for f in FANS:   # side fans cut the frame (their lip is 1px proud of the opening)
    pass

# ---------------- 3. fans (cut through shroud and frame) ----------------
for y in range(H):
    for x in range(W):
        r = fan_at(x, y)
        if not r: continue
        f, dx, dy, d = r
        cx, cy, R, N, kind = f
        if d > R - 1.0:                       # opening lip: upper-left inner wall in shadow, lower-right wall lit
            if dx + dy > 2.5: c = BOUNCE[1] if dx + dy > R * 1.25 else (BOUNCE[0] if dx + dy > R * 0.8 else K[3])
            elif dx + dy > -2.5: c = K[1]
            else: c = INK
            put(x, y, c, "lip"); continue
        if d <= HUB_R:                        # hub dome
            v = 0.42 - (dx + dy) / (HUB_R * 2.8)
            put(x, y, q(K, v, x, y, 0.4), "hub"); continue
        if d <= HUB_R + 1.25:                 # yellow badge ring
            a = -(dx + dy) / d
            c = YR[2] if a > 0.55 else (YR[1] if a > -0.45 else YR[0])
            put(x, y, c, "ring"); continue
        th = math.atan2(dy, dx)
        ph = th * N / (2 * math.pi) - 1.25 * (d / R)
        fr = ph - math.floor(ph)
        if fr < 0.56:                         # blade
            g = fr / 0.56
            v = 0.06 + 0.12 * (1 - g) + key(x, y) * 0.22 - 0.06 * (d / R)   # v5 batch: darker blades
            if g < 0.14 and (dx + dy) < 3: v += 0.30          # lit leading edge catches the key
            if g > 0.80: v -= 0.30                            # trailing edge falls into shadow
            put(x, y, q(K, v, x, y, 0.5), "blade"); continue
        # ---- what shows between the blades ----
        sh = key(x, y) * 0.7 - 0.05
        if kind == "side":
            yy = y
            if yy in (56, 66) and d > 6.5:   # orange internal bars seen through the side fans
                put(x, y, OR[2] if yy == 56 and dy < 0 else OR[1], "obar"); continue
            v = (0.78 if y % 2 == 0 else 0.30) + sh
            put(x, y, q(AL, v, x, y, 0.3), "fin")
        else:
            # copper heatpipes: four vertical pipes, 2px wide, light left column, dark right column
            pipes = [-7, -3, 1, 5]
            hit = None
            for p in pipes:
                if int(math.floor(dx)) in (p, p + 1): hit = p
            if hit is not None and abs(dy) < 9.5:
                left = int(math.floor(dx)) == hit
                v = (0.88 if left else 0.40) + sh
                put(x, y, q(CU, v, x, y, 0.3), "pipe")
            else:
                v = (0.74 if y % 2 == 0 else 0.26) + sh
                put(x, y, q(AL, v, x, y, 0.3), "fin")

# shade the frame now that the fans have cut it
def m_at(x, y):
    return mat[y][x] if 0 <= x < W and 0 <= y < H else None

for y in range(H):
    for x in range(W):
        if mat[y][x] != "frame": continue
        v = 0.52 + key(x, y) * 0.30   # v5 batch: flatter frame mid so it reads as one landmark at 64 px
        up, lf, dn, rt = m_at(x, y - 1), m_at(x - 1, y), m_at(x, y + 1), m_at(x + 1, y)
        c = q(OR, v, x, y)
        if up != "frame" or lf != "frame":
            c = OR[5] if (up != "frame" and (x + y) % 1 == 0 and v > 0.45) else OR[4]
        if dn != "frame" or rt != "frame":
            c = OR[1] if (dn != "frame" and rt != "frame") else OR[2]
            if dn not in ("frame",) and dn in ("shroud", None) and v < 0.5: c = OR[1]
            if dn != "frame" and rt != "frame" and dn in ("shroud", None) and x > 60: c = OR[0]
        px[y][x] = c
# bronze shadow ink just outside the frame's lower-right edges (on the shroud)
for y in range(H):
    for x in range(W):
        if mat[y][x] == "shroud" and (m_at(x - 1, y) == "frame" or m_at(x, y - 1) == "frame"):
            px[y][x] = BRZ if m_at(x, y - 1) == "frame" or x > 67 else INK2

# ---------------- 4. hub emblems: invented zaffre gem, no letters ----------------
GEMPIX = {(-1, -2): 2, (0, -2): 3, (1, -2): 2,
          (-2, -1): 1, (-1, -1): 2, (0, -1): 2, (1, -1): 1, (2, -1): 0,
          (-1, 0): 1, (0, 0): 1, (1, 0): 0,
          (0, 1): 0}
for (cx, cy, R, N, kind) in FANS:
    ix, iy = int(math.floor(cx)), int(math.floor(cy))
    for (gx, gy), i in GEMPIX.items():
        put(ix + gx, iy + gy + 1, GEM[i], "gem")

HUBSPEC = (128, 116, 118)
for (cx, cy, R, N, kind) in FANS:
    ix, iy = int(math.floor(cx)), int(math.floor(cy))
    put(ix - 2, iy - 1, HUBSPEC, "hub"); put(ix - 1, iy - 2, K[4], "hub")
# ---------------- 5. shroud edge lighting: spec rim top/left, ink + cool bounce bottom/right ----------------
def solid(x, y):
    return m_at(x, y) is not None and m_at(x, y) not in ("bracket", "port", "pcb", "gold")

edits = []
for y in range(H):
    for x in range(W):
        m = mat[y][x]
        if m is None or m in ("bracket", "port", "pcb", "gold"): continue
        if not in_shroud(x, y): continue
        up, lf = in_shroud(x, y - 1), in_shroud(x - 1, y)
        dn, rt = in_shroud(x, y + 1), in_shroud(x + 1, y)
        if not dn or not rt:
            edits.append((x, y, INK if (not dn and x > 40) or (not rt) else K[0]))
        elif (not in_shroud(x, y + 2) or not in_shroud(x + 2, y)) and m == "shroud":
            edits.append((x, y, BOUNCE[0] if (x > 70 and not in_shroud(x, y + 2)) or (not in_shroud(x + 2, y) and y > 52) else K[1]))
        elif not up and m == "shroud":
            edits.append((x, y, SPEC_K if (x < 62 or (x < 78 and BAYER[0][x % 4] / 16 < (78 - x) / 16)) else K[5]))
        elif not up and m == "frame":
            edits.append((x, y, OR[5]))
        elif not lf and m == "shroud":
            edits.append((x, y, K[5] if y < 62 else K[4]))
for x, y, c in edits: px[y][x] = c
for x in range(100, 108): px[SY1 - 1][x] = BOUNCE[2] if x in (103, 104) else BOUNCE[1]   # cool bounce hot-spot, lower-right
for y in range(64, 70): px[y][SX1 - 1] = BOUNCE[2] if y in (66, 67) else BOUNCE[1]

# ---------------- 6. bracket and I/O (left end) ----------------
for x in range(18, 24): put(x, 47, ST[4] if x < 21 else ST[3], "bracket")          # top flange
put(18, 48, ST[1], "bracket")                                                      # flange lip
for y in range(48, 82):                                                            # plate, edge-on 2px
    put(21, y, q(ST, 0.85 - (y - 48) / 34 * 0.35, 21, y, 0.4), "bracket")
    put(22, y, q(ST, 0.45 - (y - 48) / 34 * 0.30, 22, y, 0.4), "bracket")
for y in range(78, 83):                                                            # bottom tab with fork
    put(23, y, ST[1] if y < 82 else ST[0], "bracket")
put(22, 82, ST[1], "bracket"); put(21, 82, INK2, "bracket") if False else None
put(21, 81, ST[2], "bracket")
# orange trim block, yellow DP plastic, HDMI, DVI with screw nubs
for y in range(49, 52):
    for x in range(23, 25): put(x, y, OR[4] if y == 49 else (OR[3] if x == 23 else OR[2]), "port")
for y in range(52, 55):
    for x in range(23, 25): put(x, y, DP[1] if y == 52 or x == 23 else DP[0], "port")
for y in range(56, 61):
    for x in range(23, 25): put(x, y, ST[3] if (y == 56 or x == 23) else INK, "port")
put(24, 58, ST[1], "port")
for y in range(63, 73):
    for x in range(19, 25):
        c = ST[2]
        if y == 63 or x == 19: c = ST[3]
        if y == 72 or x == 24: c = ST[1]
        if 65 <= y <= 70 and 20 <= x <= 22: c = INK if (x + y) % 2 else K[1]     # pin field
        put(x, y, c, "port")
put(20, 62, ST[3], "port"); put(20, 73, ST[1], "port")
put(19, 62, ST[2], "port"); put(19, 73, ST[0], "port")

# ---------------- 7. PCB lip and PCIe x16 edge connector ----------------
# v2: PCB lip runs the full card length (real 280X PCB shows under the whole shroud), one green family so it
# survives the 64 px read as a third macro landmark; left 12 px stay lit (warm key side)
xs72 = [x for x in range(W) if px[72][x] != BG]
for x in range(25, max(xs72) + 1):
  for yy in (73, 74, 75): put(x, yy, (44, 70, 54) if x < 40 else ((30, 52, 42) if x % 2 else (36, 60, 46)), "pcb")
GOFF = 2   # v2: fingers sit under the 3-row lip
for x in range(36, 54):
    if x == 39: continue                                   # PCIe key notch (short section 36-38, long 40-53)
    put(x, 74 + GOFF, GD[2] if x % 2 == 0 else GD[1], "gold")
    put(x, 75 + GOFF, GD[1] if x % 2 == 0 else GD[0], "gold")
put(36, 74 + GOFF, GD[3], "gold"); put(40, 74 + GOFF, GD[3], "gold")
for x in (55, 56):                                         # small separate gold tab right of the fingers
    put(x, 74 + GOFF, GD[3] if x == 55 else GD[2], "gold"); put(x, 75 + GOFF, GD[1], "gold")

# offset floor shadow like the c-6510 / c-68030 / b-orchard1 references (repo SHADOW colour), kept inside x<=110
SH = (7, 8, 20)
occ = [(x, y) for y in range(H) for x in range(W) if px[y][x] != BG]
for x, y in occ:
    sx, sy = x + 1, y + 3
    if sx <= 110 and px[sy][sx] == BG: px[sy][sx] = SH
img = Image.new("RGB", (W, H))
img.putdata([px[y][x] for y in range(H) for x in range(W)])
import sys
TAG = sys.argv[1] if len(sys.argv) > 1 else 'v1'
img.save(os.path.join(ICONS, "v-zaffre280x_v5sotn.png"))
img.resize((512, 512), Image.NEAREST).save(OUT + f"v-zaffre280x_v5sotn_test_{TAG}_4x.png")
img.resize((1024, 1024), Image.NEAREST).save(OUT + f"v-zaffre280x_v5sotn_test_{TAG}_8x.png")
print("colours", len(set(img.get_flattened_data())))
