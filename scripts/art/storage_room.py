"""Server STORAGE room art: era backdrops and the storage parts as the media or drive itself.

Hand-drawn in Python ($0, no Retro Diffusion). Flat, straight-on front elevations from reference photos
(listed in public/rooms/servers-storage/SOURCES.txt); hard drives landscape, spindle left, connector right.
Approved by Andrew on Dec 4, 2026 from the mockups in /workspace/mockups/rooms/server-storage/.

Writes (run from the repo root):
  public/rooms/servers-storage/base-g1..g4.png   empty era room, 360x200 (shelving unit included)
  public/rooms/servers-storage/g<N>/<part>.png    each part lit for that era, with a 2 px contact shadow
                                                  under its bottom row (sprite height = art height + 2)
  public/rooms/servers-storage/g<N>/tape-strip.png 24-frame reel spin, 70 ms/frame (same feel as the old machine-room tape)
and prints the art sizes that src/lib/rooms/storageRoom.js uses.

  python3 scripts/art/storage_room.py
"""
import json, math
from pathlib import Path
from PIL import Image, ImageDraw

OUT = Path("public/rooms/servers-storage")
W, H = 360, 200
OL = (22, 18, 30, 255)

# ---- tiny pixel helpers (same behaviour as the mockup's make_shop_eras helpers)
class _M:
    @staticmethod
    def fill(im, x, y, w, h, rgb): ImageDraw.Draw(im).rectangle((x, y, x + w - 1, y + h - 1), fill=rgb)
    @staticmethod
    def put(im, x, y, rgb):
        if 0 <= x < im.width and 0 <= y < im.height: im.putpixel((x, y), rgb)
    @staticmethod
    def hline(im, x0, x1, y, rgb):
        for x in range(min(x0, x1), max(x0, x1) + 1): _M.put(im, x, y, rgb)
    @staticmethod
    def vline(im, x, y0, y1, rgb):
        for y in range(min(y0, y1), max(y0, y1) + 1): _M.put(im, x, y, rgb)
    @staticmethod
    def blend(a, b, t): return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))
    @staticmethod
    def light_color(kind):
        return {"incandescent": (255, 200, 110), "fluorescent": (255, 236, 180), "coolfluo": (210, 230, 240), "coolled": (200, 230, 240)}[kind]
    @staticmethod
    def draw_incand_shade(im, cx, hang_y, pal, wide=18):
        _M.vline(im, cx - 4, 2, hang_y, pal["trim"])
        if wide > 14: _M.vline(im, cx + 4, 2, hang_y, pal["trim"])
        _M.vline(im, cx, 2, hang_y, pal["trim"])
        _M.fill(im, cx - wide // 2, hang_y, wide, 4, (90, 80, 60))
        _M.hline(im, cx - wide // 2, cx + wide // 2 - 1, hang_y, (140, 120, 80))
        _M.fill(im, cx - wide // 2 + 2, hang_y + 2, wide - 4, 2, (255, 220, 140))
    @staticmethod
    def draw_fluo(im, cx, hang_y, pal, color, wide=28):
        _M.vline(im, cx - wide // 4, 2, hang_y, pal["trim"]); _M.vline(im, cx + wide // 4, 2, hang_y, pal["trim"])
        _M.fill(im, cx - wide // 2, hang_y, wide, 4, (80, 78, 70))
        _M.fill(im, cx - wide // 2 + 1, hang_y + 1, wide - 2, 2, color)
        _M.hline(im, cx - wide // 2, cx + wide // 2 - 1, hang_y, (160, 150, 120))
    @staticmethod
    def draw_led_panel(im, cx, hang_y, pal, color, wide=30):
        _M.fill(im, cx - wide // 2, 8, wide, 5, (70, 76, 84))
        _M.fill(im, cx - wide // 2 + 1, 9, wide - 2, 3, color)
m = _M

def mk(w, h): im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); return im, ImageDraw.Draw(im)
def R(d, x0, y0, x1, y1, c):
    if x1 < x0 or y1 < y0: return
    d.rectangle([x0, y0, x1, y1], fill=(c + (255,)) if len(c) == 3 else c)
def P(d, x, y, c): d.point((x, y), fill=(c + (255,)) if len(c) == 3 else c)
def sh(c, k): return tuple(max(0, min(255, int(v * k))) for v in c)
def mix(a, b, t): return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))

def outline(im):
    out = Image.new("RGBA", (im.width + 2, im.height + 2), (0, 0, 0, 0)); out.paste(im, (1, 1), im)
    b2 = out.copy().load(); op = out.load()
    for y in range(out.height):
        for x in range(out.width):
            if b2[x, y][3] == 0 and any(0 <= x + dx < out.width and 0 <= y + dy < out.height and b2[x + dx, y + dy][3] for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                op[x, y] = OL
    return out

# ====================================================================== sprites (flat, straight-on)
def disc(d, cx, cy, r, c):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c + (255,))

TAPE_FRAMES = 24
TAPE_FRAME_MS = 70

def draw_reel(d, cx, cy, frame):
    """IBM 729 reel: brown tape pack, 3 silver spokes that turn 15 deg per frame (24 frames = a full turn)."""
    tape, hi, rim = (92, 60, 40), (130, 92, 62), (70, 46, 32)
    spoke, hub, pin = (232, 230, 220), (204, 208, 216), (40, 40, 48)
    disc(d, cx, cy, 5, tape)
    for a in range(0, 360, 10):
        rad = math.radians(a)
        P(d, round(cx + 5 * math.cos(rad)), round(cy + 5 * math.sin(rad)), rim)
    # Frame 0 has a spoke pointing up, like the old machine-room tape-2 strip.
    ang0 = -90 + frame * (360 / TAPE_FRAMES)
    for k in range(3):
        a = math.radians(ang0 + k * 120)
        for t in (2, 3, 4):
            P(d, round(cx + t * math.cos(a)), round(cy + t * math.sin(a)), spoke)
    disc(d, cx, cy, 2, hub)
    P(d, cx, cy, pin)
    P(d, cx - 3, cy - 2, hi); P(d, cx - 2, cy - 3, hi)

def spr_tape(frame=0):   # IBM 729 tape drive: pale grey cabinet, window with two reels, vacuum columns, blue-grey door, dark control strip
    w, h = 28, 56; im, d = mk(w, h)
    R(d, 0, 0, w - 1, h - 1, (206, 208, 204)); R(d, 0, 0, w - 1, 1, (232, 234, 230)); R(d, w - 2, 2, w - 1, h - 5, (166, 168, 166)); R(d, 0, 2, 0, h - 5, (228, 230, 226))
    R(d, 3, 4, 24, 22, (60, 66, 82)); R(d, 4, 5, 23, 21, (20, 20, 28))                    # reel window
    for cx in (9, 19):
        draw_reel(d, cx, 13, frame)
    R(d, 5, 21, 22, 21, (54, 58, 74))
    R(d, 3, 25, 24, 43, (64, 88, 126)); R(d, 3, 25, 24, 25, (92, 118, 160))                # blue-grey door with the vacuum columns
    for x0 in (6, 17):
        R(d, x0, 28, x0 + 4, 41, (22, 24, 34)); R(d, x0 + 1, 37, x0 + 3, 40, (96, 64, 42)); R(d, x0 + 2, 37, x0 + 2, 38, (22, 24, 34))
    R(d, 3, 46, 24, 51, (44, 50, 64))
    for i, c in enumerate(((200, 60, 50), (70, 190, 90), (232, 232, 226))): P(d, 7 + i * 6, 48, c); P(d, 8 + i * 6, 48, c)
    R(d, 0, 52, w - 1, h - 1, (58, 60, 66))
    return outline(im)

def spr_ramac():   # IBM 350 RAMAC: cream cabinet, window onto the stack of 50 platters, access arm, nameplate
    w, h = 46, 54; im, d = mk(w, h)
    R(d, 0, 0, w - 1, h - 1, (212, 204, 176)); R(d, 0, 0, w - 1, 1, (234, 228, 202)); R(d, w - 3, 2, w - 1, h - 5, (170, 162, 138)); R(d, 0, 2, 0, h - 5, (232, 226, 200))
    R(d, 15, 3, 30, 5, (52, 50, 56)); P(d, 18, 4, (230, 200, 100)); P(d, 27, 4, (230, 200, 100))
    R(d, 6, 9, 39, 39, (122, 120, 114)); R(d, 7, 10, 38, 38, (22, 24, 34))
    for y in range(13, 35):
        R(d, 11, y, 29, y, (208, 212, 218) if y % 2 else (112, 118, 130))                   # platter stack
    R(d, 11, 13, 12, 34, (150, 156, 166)); R(d, 29, 13, 29, 34, (84, 90, 104))
    R(d, 19, 11, 20, 37, (60, 62, 74))                                                       # spindle
    R(d, 24, 22, 37, 23, (214, 218, 224)); R(d, 33, 20, 37, 25, (150, 156, 166))             # access arm
    R(d, 4, 42, 21, 49, (196, 188, 160)); R(d, 24, 42, 41, 49, (196, 188, 160)); R(d, 22, 41, 23, 50, (150, 142, 118))
    P(d, 19, 46, (70, 66, 60)); P(d, 26, 46, (70, 66, 60))
    R(d, 0, 50, w - 1, h - 1, (66, 62, 56))
    return outline(im)

def spr_disk3380():   # IBM 3380: off-white cabinet, dark control strip with amber lamps, two doors, blue IBM strip
    w, h = 30, 50; im, d = mk(w, h)
    R(d, 0, 0, w - 1, h - 1, (222, 218, 204)); R(d, 0, 0, w - 1, 1, (240, 238, 226)); R(d, w - 2, 2, w - 1, h - 4, (176, 172, 158))
    R(d, 3, 3, 26, 9, (38, 40, 48)); P(d, 6, 6, (255, 176, 50)); P(d, 9, 6, (255, 176, 50)); P(d, 12, 6, (96, 200, 120)); R(d, 17, 5, 23, 5, (120, 124, 136))
    for x0 in (3, 15):
        R(d, x0, 12, x0 + 11, 43, (234, 230, 216)); R(d, x0, 12, x0 + 11, 12, (248, 246, 236)); R(d, x0 + 11, 12, x0 + 11, 43, (170, 166, 150))
    R(d, 13, 14, 13, 42, (130, 126, 112)); R(d, 14, 14, 14, 42, (130, 126, 112)); R(d, 11, 26, 11, 30, (90, 88, 80)); R(d, 17, 26, 17, 30, (90, 88, 80))
    R(d, 4, 45, 25, 46, (52, 84, 160)); R(d, 0, 47, w - 1, h - 1, (70, 68, 66))
    return outline(im)

def spr_disk3390():   # IBM 3390: slate grey cabinet, light doors, dark control strip with green lamps
    w, h = 30, 46; im, d = mk(w, h)
    R(d, 0, 0, w - 1, h - 1, (118, 124, 134)); R(d, 0, 0, w - 1, 1, (156, 162, 172)); R(d, w - 2, 2, w - 1, h - 4, (84, 90, 100))
    R(d, 3, 3, 26, 8, (30, 34, 42)); P(d, 6, 5, (70, 210, 110)); P(d, 9, 5, (70, 210, 110)); P(d, 12, 5, (70, 210, 110)); R(d, 17, 5, 23, 6, (74, 82, 96))
    for x0 in (3, 15):
        R(d, x0, 11, x0 + 11, 40, (148, 154, 164)); R(d, x0, 11, x0 + 11, 11, (176, 182, 192)); R(d, x0 + 11, 11, x0 + 11, 40, (100, 106, 118))
    R(d, 13, 13, 14, 39, (70, 76, 88)); R(d, 4, 41, 25, 41, (52, 84, 160)); R(d, 0, 42, w - 1, h - 1, (52, 56, 64))
    return outline(im)

def spr_nearline():   # StorageTek silo (4400 ACS): octagonal cream cabinet seen as three facets, door, keypad panel, cap
    w, h = 50, 60; im, d = mk(w, h)
    facets = [(0, 3, (176, 168, 142)), (4, 15, (198, 190, 164)), (16, 33, (226, 218, 192)), (34, 45, (198, 190, 164)), (46, 49, (170, 162, 136))]
    for a, b, c in facets: R(d, a, 4, b, h - 5, c)
    R(d, 0, 0, w - 1, 3, (150, 142, 118)); R(d, 0, 0, w - 1, 0, (214, 206, 180))             # cap lip
    for x in (3, 15, 33, 45): R(d, x, 4, x, h - 5, (140, 132, 108))
    R(d, 19, 7, 30, 9, (46, 46, 54)); P(d, 21, 8, (214, 196, 100)); P(d, 24, 8, (214, 196, 100))  # label strip
    R(d, 20, 13, 29, 19, (36, 40, 48)); 
    for i in range(3): P(d, 22 + i * 2, 16, (90, 220, 120))
    R(d, 20, 24, 29, h - 6, (206, 198, 172)); R(d, 20, 24, 20, h - 6, (140, 132, 108)); R(d, 29, 24, 29, h - 6, (140, 132, 108)); R(d, 20, 24, 29, 24, (140, 132, 108))
    R(d, 27, 38, 27, 42, (80, 76, 68))
    R(d, 0, h - 4, w - 1, h - 1, (64, 60, 52))
    return outline(im)

def spr_symm():   # EMC Symmetrix: black cabinet, vented front, blue status strip
    w, h = 30, 52; im, d = mk(w, h)
    R(d, 0, 0, w - 1, h - 1, (40, 42, 50)); R(d, 0, 0, w - 1, 1, (86, 90, 102)); R(d, w - 2, 2, w - 1, h - 4, (26, 28, 34)); R(d, 0, 2, 0, h - 4, (66, 70, 82))
    R(d, 3, 4, 26, 46, (50, 52, 62)); R(d, 3, 4, 26, 4, (84, 88, 102)); R(d, 26, 4, 26, 46, (30, 32, 40))
    for y in range(10, 36, 3): R(d, 6, y, 23, y, (28, 30, 36))                               # vents
    R(d, 5, 6, 10, 7, (80, 200, 230)); R(d, 5, 40, 24, 41, (60, 140, 240)); R(d, 8, 40, 9, 41, (180, 220, 255))
    R(d, 0, 47, w - 1, h - 1, (24, 24, 30))
    return outline(im)

def spr_faserver():   # NetApp-style filer tower: light grey bezel, blue strip, six drive bays, grille
    w, h = 28, 40; im, d = mk(w, h)
    R(d, 0, 0, w - 1, h - 1, (190, 186, 172)); R(d, 0, 0, w - 1, 1, (216, 212, 198)); R(d, w - 2, 2, w - 1, h - 4, (146, 142, 130))
    R(d, 3, 3, 24, 7, (50, 90, 170)); R(d, 4, 4, 11, 4, (200, 220, 250))
    for r in range(3):
        for c in range(2):
            R(d, 3 + c * 11, 10 + r * 6, 13 + c * 11, 14 + r * 6, (42, 44, 52)); P(d, 12 + c * 11, 13 + r * 6, (90, 220, 110))
    for y in range(30, 36, 2): R(d, 4, y, 23, y, (112, 110, 102))
    R(d, 0, 36, w - 1, h - 1, (62, 60, 60))
    return outline(im)

def spr_pack(w, h, cover, plat, rim=(66, 68, 76), lines=6):   # removable disk pack in its clear cover, with the handle
    im, d = mk(w, h)
    R(d, 0, h - 3, w - 1, h - 1, rim); R(d, 0, h - 3, w - 1, h - 3, sh(rim, 1.5))
    R(d, 1, 5, w - 2, h - 4, cover); R(d, 1, 5, 2, h - 4, sh(cover, 1.25)); R(d, w - 3, 5, w - 2, h - 4, sh(cover, 0.72)); R(d, 1, 5, w - 2, 5, sh(cover, 1.3))
    n = lines; top, bot = 7, h - 6
    for i in range(n):
        y = top + round(i * (bot - top) / max(1, n - 1)); R(d, 4, y, w - 5, y, plat if i % 2 == 0 else sh(plat, 0.62))
    R(d, w // 2 - 1, 5, w // 2, h - 4, sh(cover, 0.7))                                         # spindle hub
    hx0, hx1 = w // 2 - 5, w // 2 + 4
    R(d, hx0, 0, hx1, 0, (40, 40, 48)); R(d, hx0, 0, hx0, 4, (40, 40, 48)); R(d, hx1, 0, hx1, 4, (40, 40, 48)); R(d, hx0 + 1, 1, hx1 - 1, 1, (92, 92, 104))
    return outline(im)

def spr_cart3480():   # 3480 cartridge: charcoal case, hub window, white label, notch
    w, h = 20, 20; im, d = mk(w, h)
    R(d, 0, 0, w - 1, h - 1, (66, 68, 76)); R(d, 0, 0, w - 1, 1, (112, 114, 124)); R(d, w - 2, 2, w - 1, h - 1, (44, 46, 52)); R(d, 0, 2, 0, h - 1, (92, 94, 104))
    disc(d, 8, 8, 5, (36, 38, 44)); disc(d, 8, 8, 3, (190, 194, 202)); P(d, 8, 8, (50, 50, 58))
    R(d, 11, 14, 17, 17, (222, 220, 208)); R(d, 12, 15, 16, 15, (150, 148, 136))
    R(d, w - 4, 0, w - 1, 3, (30, 30, 36))
    return outline(im)

def spr_lto():   # LTO-1 cartridge: black case, white label strip with blue band, red write-protect tab, door notch
    w, h = 22, 22; im, d = mk(w, h)
    R(d, 0, 0, w - 1, h - 1, (34, 36, 42)); R(d, 0, 0, w - 1, 1, (84, 86, 98)); R(d, w - 2, 2, w - 1, h - 1, (20, 22, 26)); R(d, 0, 2, 0, h - 1, (64, 66, 76))
    R(d, 3, 3, 18, 9, (224, 224, 214)); R(d, 3, 3, 18, 4, (56, 100, 176)); R(d, 4, 6, 12, 6, (100, 100, 96)); R(d, 4, 8, 9, 8, (100, 100, 96))
    disc(d, 8, 14, 3, (14, 14, 18)); P(d, 8, 14, (120, 124, 132))
    R(d, 2, h - 3, 5, h - 2, (232, 96, 40)); R(d, w - 6, h - 3, w - 2, h - 1, (14, 14, 18))
    return outline(im)

def spr_hdd(w, h, top, label, conn="wide", spin=(60, 64, 72), labc=None, stripe=None, lights=False):
    """Landscape 3.5/2.5-inch drive seen from the top: spindle circle left, label centre, connector on the right."""
    cw = 4 if conn else 0
    im, d = mk(w + cw, h)
    R(d, 0, 0, w - 1, h - 1, top); R(d, 0, 0, w - 1, 0, sh(top, 1.25)); R(d, 0, 0, 0, h - 1, sh(top, 1.18)); R(d, w - 1, 0, w - 1, h - 1, sh(top, 0.7)); R(d, 0, h - 1, w - 1, h - 1, sh(top, 0.7))
    cy = h // 2; sr = max(3, h // 5 + 1)
    disc(d, sr + 2, cy, sr, spin); disc(d, sr + 2, cy, max(1, sr - 2), mix(spin, (220, 224, 230), .8)); P(d, sr + 2, cy, sh(spin, 0.5))
    lx0, lx1 = sr * 2 + 5, w - 4
    R(d, lx0, 3, lx1, h - 4, label); R(d, lx0, 3, lx1, 3, sh(label, 1.1))
    for i, y in enumerate(range(5, h - 5, 2)): R(d, lx0 + 2, y, lx1 - 2 - (i % 3) * 2, y, sh(label, 0.62))
    if stripe: R(d, lx0, h - 6, lx1, h - 5, stripe)
    for (x, y) in ((1, 1), (w - 3, 1), (1, h - 3), (w - 3, h - 3)): P(d, x, y, sh(top, 0.45))
    if conn == "wide":
        R(d, w, 2, w + 3, h - 3, (38, 38, 44))
        for y in range(3, h - 3, 2): P(d, w + 1, y, (222, 180, 62)); P(d, w + 3, y, (222, 180, 62))
    elif conn == "sata":
        R(d, w, h - 9, w + 3, h - 3, (34, 34, 40))
        for y in range(h - 8, h - 3, 2): P(d, w + 1, y, (222, 180, 62))
    return outline(im)

def spr_pcie():   # Fusion-io ioDrive: black card, finned heat shroud, gold fingers, bracket on the left (landscape)
    w, h = 34, 15; im, d = mk(w, h)
    R(d, 0, 0, w - 1, 11, (22, 26, 30)); R(d, 0, 0, 2, 12, (190, 194, 202)); R(d, 0, 0, 0, 12, (232, 234, 240))
    R(d, 5, 1, 28, 9, (92, 100, 112)); R(d, 5, 1, 28, 1, (146, 154, 166))
    for x in range(8, 28, 2): R(d, x, 3, x, 8, (60, 66, 78))
    R(d, 29, 3, 32, 8, (34, 40, 46)); P(d, 30, 5, (70, 200, 120))
    R(d, 6, 12, 26, 14, (222, 182, 60))
    for x in range(7, 26, 3): R(d, x, 12, x, 14, (150, 116, 30))
    return outline(im)

def spr_rack(kind):  # 4U / 3U rack box, seen from the front: ears, bezel, drive bays
    w = 34
    if kind == "thumper":   # Sun Fire X4500: silver ears, dark bezel, 48 bays
        h = 13; im, d = mk(w, h); R(d, 0, 0, w - 1, h - 1, (176, 180, 188)); R(d, 2, 1, w - 3, h - 2, (46, 50, 58)); R(d, 2, 1, w - 3, 1, (120, 126, 138))
        for r in range(4):
            for c in range(12): P(d, 3 + c * 2 + (c // 4), 3 + r * 2 if r < 3 else 9, (18, 20, 26)); 
        for c in range(12): P(d, 3 + c * 2 + (c // 4), 3, (70, 150, 250))
        P(d, 1, 2, (110, 114, 122)); P(d, w - 2, 2, (110, 114, 122)); P(d, 1, h - 3, (110, 114, 122)); P(d, w - 2, h - 3, (110, 114, 122))
    elif kind == "pod":     # Backblaze pod: red steel bezel, perforated grille, black handles
        h = 13; im, d = mk(w, h); R(d, 0, 0, w - 1, h - 1, (196, 40, 36)); R(d, 0, 0, w - 1, 0, (236, 96, 80)); R(d, 0, h - 1, w - 1, h - 1, (130, 22, 24))
        R(d, 0, 0, 2, h - 1, (40, 40, 46)); R(d, w - 3, 0, w - 1, h - 1, (40, 40, 46))
        for y in range(3, h - 2, 2):
            for x in range(6, w - 6, 2): P(d, x, y, (96, 16, 18))
        R(d, 14, 5, 19, 6, (240, 230, 220))
    else:                   # Pure FlashArray//m: black 3U, orange drive strip
        h = 12; im, d = mk(w, h); R(d, 0, 0, w - 1, h - 1, (22, 24, 28)); R(d, 0, 0, w - 1, 0, (70, 74, 84)); R(d, 0, 0, 1, h - 1, (150, 154, 162)); R(d, w - 2, 0, w - 1, h - 1, (150, 154, 162))
        for i in range(9): R(d, 4 + i * 3, 4, 5 + i * 3, 9, (244, 128, 36)); P(d, 4 + i * 3, 4, (255, 190, 100))
        R(d, 4, 2, 9, 2, (244, 128, 36))
    return outline(im)

SPRITES = {
    "tape": spr_tape, "ramac": spr_ramac, "disk3380": spr_disk3380, "disk3390": spr_disk3390, "nearline": spr_nearline, "symm": spr_symm, "faserver": spr_faserver,
    "pack2311": lambda: spr_pack(24, 17, (150, 164, 178), (214, 220, 228), lines=5),
    "pack3330": lambda: spr_pack(26, 21, (126, 116, 104), (206, 200, 190), lines=9),
    "tape3480": spr_cart3480, "lto1": spr_lto,
    "barracuda2": lambda: spr_hdd(30, 21, (170, 174, 182), (216, 218, 212), "wide", stripe=(60, 90, 160)),
    "disk10k": lambda: spr_hdd(28, 20, (150, 154, 164), (222, 224, 218), "wide", stripe=(196, 60, 52)),
    "cheetah15": lambda: spr_hdd(28, 20, (206, 208, 214), (240, 240, 234), "wide", stripe=(210, 50, 48)),
    "hdd1t": lambda: spr_hdd(27, 19, (190, 194, 200), (238, 238, 232), "sata", stripe=(50, 110, 70)),
    "he6": lambda: spr_hdd(27, 19, (70, 74, 82), (196, 204, 214), "sata", spin=(180, 186, 196), stripe=(60, 130, 200)),
    "ssd2t": lambda: spr_hdd(24, 16, (46, 48, 54), (176, 182, 194), "sata", spin=(60, 62, 70)),
    "iodrive": spr_pcie, "thumper": lambda: spr_rack("thumper"), "pod": lambda: spr_rack("pod"), "flasharray": lambda: spr_rack("flash"),
}
# class: floor-standing unit vs shelf item
FLOOR = ["tape", "ramac", "disk3380", "nearline", "disk3390", "symm", "faserver"]
YEAR = {"tape": 1951, "ramac": 1956, "pack2311": 1964, "pack3330": 1970, "disk3380": 1980, "tape3480": 1984, "nearline": 1987, "disk3390": 1989, "symm": 1990,
        "barracuda2": 1992, "faserver": 1993, "disk10k": 1996, "lto1": 2000, "cheetah15": 2000, "thumper": 2006, "hdd1t": 2007, "iodrive": 2007, "pod": 2009, "he6": 2013, "flasharray": 2015, "ssd2t": 2015}
SHELF = [k for k in YEAR if k not in FLOOR]

GROUPS = [
    dict(key="1", name="REEL & PACK AGE", years="1951-1975", tint=((255, 196, 120), .12)),
    dict(key="2", name="MAINFRAME DISK AGE", years="1976-1989", tint=((255, 236, 190), .06)),
    dict(key="3", name="OPEN SYSTEMS AGE", years="1990-2005", tint=((226, 238, 252), .06)),
    dict(key="4", name="NETWORK & FLASH AGE", years="2006-2015+", tint=((186, 224, 255), .12)),
]
def group_of(year):
    return GROUPS[0] if year < 1976 else GROUPS[1] if year < 1990 else GROUPS[2] if year < 2006 else GROUPS[3]
LIGHT = (255, 250, 232)
def light_sprite(sp, tint):
    tc, k = tint; out = sp.copy(); o = out.load(); w, h = sp.size
    body = [(x, y) for y in range(h) for x in range(w) if o[x, y][3] and o[x, y][:3] != OL[:3]]
    if not body: return out
    ys = [p[1] for p in body]; y0, y1 = min(ys), max(ys); top = {}
    for x, y in body: top[x] = min(top.get(x, 99), y)
    for x, y in body:
        c = mix(o[x, y][:3], tc, k); t = (y - y0) / max(1, y1 - y0)
        if t > 0.6: c = tuple(int(v * (1 - 0.2 * (t - 0.6) / 0.4)) for v in c)
        if y == top[x] and h >= 10: c = mix(c, LIGHT, 0.28)
        elif y == top[x] + 1 and h >= 14: c = mix(c, LIGHT, 0.08)
        o[x, y] = c + (255,)
    return out


# ====================================================================== backdrops (flat front elevation, same bones: door left, window, shelving right)
SKIN = {
    "1": dict(wall=(66, 68, 90), wall2=(58, 60, 80), dado=(104, 70, 44), rail=(150, 106, 66), floor=(112, 78, 50), floor2=(90, 62, 40), floor_kind="planks",
              shelf=(96, 66, 42), shelf_hi=(140, 100, 62), back=(54, 40, 32), door=(112, 74, 44), lamp="incandescent", sky=((150, 130, 120), (230, 170, 100))),
    "2": dict(wall=(70, 76, 98), wall2=(62, 68, 90), dado=(96, 108, 128), rail=(150, 160, 176), floor=(180, 172, 156), floor2=(150, 142, 128), floor_kind="raised",
              shelf=(128, 134, 146), shelf_hi=(176, 182, 194), back=(60, 64, 78), door=(120, 82, 50), lamp="fluorescent", sky=((130, 150, 190), (200, 190, 170))),
    "3": dict(wall=(92, 102, 120), wall2=(84, 94, 112), dado=(120, 126, 134), rail=(176, 180, 186), floor=(176, 178, 182), floor2=(146, 148, 154), floor_kind="raised",
              shelf=(176, 172, 156), shelf_hi=(214, 210, 192), back=(76, 82, 96), door=(136, 96, 60), lamp="coolfluo", sky=((120, 170, 230), (214, 230, 245))),
    "4": dict(wall=(74, 90, 108), wall2=(66, 80, 98), dado=(52, 62, 76), rail=(110, 124, 140), floor=(58, 64, 74), floor2=(44, 50, 60), floor_kind="tiles",
              shelf=(36, 40, 48), shelf_hi=(90, 100, 112), back=(30, 36, 44), door=(150, 110, 70), lamp="coolled", sky=((100, 160, 240), (200, 230, 252))),
}
WALL_Y0, WALL_Y1 = 18, 132
FEET = 160                  # floor units stand here
SHELF_X0, SHELF_X1 = 204, 346
SHELF_TOP = 94
SURF = [126, 154]           # shelf surface lines (top shelf, bottom shelf)
FLOOR_ZONE = (54, 200)
SHELF_INNER = (211, 340)
DOOR = (16, 47, 46, 132)  # 85 px (~80 in); knob is 38 px (~36 in) above the sill

def draw_door(im, sk):
    x0, y0, x1, y1 = DOOR
    m.fill(im, x0 - 2, y0 - 2, x1 - x0 + 4, y1 - y0 + 2, sh(sk["door"], 0.5))
    m.fill(im, x0, y0, x1 - x0, y1 - y0, sk["door"])
    # four panels on an 85 px door (top pair 36, bottom pair 31)
    for (a, b, c, d_) in ((x0 + 3, y0 + 4, 10, 36), (x0 + 15, y0 + 4, 10, 36), (x0 + 3, y0 + 45, 10, 31), (x0 + 15, y0 + 45, 10, 31)):
        m.fill(im, a, b, c, d_, sh(sk["door"], 0.8)); m.hline(im, a, a + c - 1, b, sh(sk["door"], 1.25)); m.vline(im, a, b, b + d_ - 1, sh(sk["door"], 1.2))
    m.fill(im, x1 - 5, y1 - 38, 3, 3, (226, 190, 90))  # 36 in above the sill

def draw_window(im, sk):
    x0, y0, x1, y1 = 112, 34, 178, 80
    m.fill(im, x0 - 2, y0 - 2, x1 - x0 + 4, y1 - y0 + 4, sh(sk["rail"], 0.7))
    top, bot = sk["sky"]
    for y in range(y0, y1):
        for x in range(x0, x1): m.put(im, x, y, m.blend(top, bot, (y - y0) / (y1 - y0)))
    m.vline(im, (x0 + x1) // 2, y0, y1 - 1, sh(sk["rail"], 0.7)); m.hline(im, x0, x1 - 1, (y0 + y1) // 2, sh(sk["rail"], 0.7))
    # distant silhouettes
    import random; rng = random.Random(3); x = x0 + 2
    while x < x1 - 4:
        bw = rng.randint(4, 9); bh = rng.randint(5, 16)
        m.fill(im, x, y1 - bh, bw, bh, m.blend(bot, (40, 46, 70), .55)); x += bw + rng.randint(0, 2)

def draw_lights(im, sk):
    pal = dict(trim=sk["rail"])
    k = sk["lamp"]
    for cx in (96, 180, 264):
        if k == "incandescent": m.draw_incand_shade(im, cx, 9, pal, 18)
        elif k in ("fluorescent", "coolfluo"): m.draw_fluo(im, cx, 9, pal, m.light_color(k), 30)
        else: m.draw_led_panel(im, cx, 10, pal, m.light_color("coolled"), 30)

def draw_floor(im, sk):
    y0 = WALL_Y1
    m.fill(im, 0, y0, W, H - y0, sk["floor"])
    f2 = sk["floor2"]; kind = sk["floor_kind"]
    if kind == "planks":
        for i, y in enumerate(range(y0 + 2, H, 7)):
            m.hline(im, 0, W - 1, y, f2)
            for x in range((i * 37) % 60, W, 62): m.vline(im, x, y, min(H - 1, y + 6), f2)
    else:
        step = 20 if kind == "raised" else 24
        for i, y in enumerate(range(y0 + 1, H, 10)):
            m.hline(im, 0, W - 1, y, f2)
        for x in range(4, W, step): m.vline(im, x, y0, H - 1, f2)
        if kind == "raised":
            for y in range(y0 + 5, H, 10):
                for x in range(8, W, step): m.put(im, x, y, sh(f2, 0.8)); m.put(im, x + 10, y, sh(f2, 0.8))
        else:
            m.hline(im, 0, W - 1, y0 + 2, (70, 200, 230)); m.hline(im, 0, W - 1, y0 + 3, (30, 100, 130))   # cold-aisle LED line at the wall base

def draw_shelf(im, sk):
    x0, x1 = SHELF_X0, SHELF_X1
    m.fill(im, x0, SHELF_TOP, x1 - x0, FEET + 2 - SHELF_TOP, sk["back"])                  # back panel
    m.fill(im, x0, SHELF_TOP, 5, FEET + 2 - SHELF_TOP, sk["shelf"]); m.fill(im, x1 - 5, SHELF_TOP, 5, FEET + 2 - SHELF_TOP, sk["shelf"])   # uprights
    m.vline(im, x0, SHELF_TOP, FEET + 1, sk["shelf_hi"]); m.vline(im, x1 - 5, SHELF_TOP, FEET + 1, sk["shelf_hi"])
    m.fill(im, x0 - 1, SHELF_TOP - 3, x1 - x0 + 2, 4, sk["shelf"]); m.hline(im, x0 - 1, x1, SHELF_TOP - 3, sk["shelf_hi"])    # top cap
    for s in SURF:
        m.fill(im, x0 + 5, s - 4, x1 - x0 - 10, 7, sh(sk["shelf_hi"], 0.9))              # top face (depth)
        m.hline(im, x0 + 5, x1 - 6, s - 4, sk["shelf_hi"])
        m.fill(im, x0 + 5, s + 3, x1 - x0 - 10, 3, sk["shelf"])                          # front face
        m.hline(im, x0 + 5, x1 - 6, s + 5, sh(sk["shelf"], 0.6))
    m.fill(im, x0 - 1, FEET - 2, x1 - x0 + 2, 5, sh(sk["shelf"], 0.55))                  # plinth
    if sk["floor_kind"] == "tiles": m.hline(im, x0 + 6, x1 - 7, SHELF_TOP + 2, (70, 200, 230))

def build_backdrop(g):
    sk = SKIN[g["key"]]
    im = Image.new("RGB", (W, H), sk["wall"])
    m.fill(im, 0, 0, W, WALL_Y0, sh(sk["wall"], 0.7)); m.hline(im, 0, W - 1, WALL_Y0 - 1, sk["rail"])
    for x in range(30, W, 60): m.vline(im, x, WALL_Y0, 98, sk["wall2"])                       # faint panel seams
    m.fill(im, 0, 100, W, WALL_Y1 - 100, sk["dado"]); m.hline(im, 0, W - 1, 100, sk["rail"]); m.hline(im, 0, W - 1, 101, sh(sk["rail"], 0.7))
    for x in range(40, W, 48): m.vline(im, x, 103, WALL_Y1 - 1, sh(sk["dado"], 0.82))
    draw_floor(im, sk)
    m.hline(im, 0, W - 1, WALL_Y1 - 1, sh(sk["dado"], 0.55))
    draw_window(im, sk); draw_door(im, sk); draw_lights(im, sk); draw_shelf(im, sk)
    return im


def contact_shadow(sp):
    """Return the sprite with 2 rows below it: a 1 px dark contact line and a fainter inset row."""
    out = Image.new("RGBA", (sp.width, sp.height + 2), (0, 0, 0, 0)); out.paste(sp, (0, 0), sp)
    a = sp.load(); xs = [i for i in range(sp.width) if a[i, sp.height - 1][3] or a[i, sp.height - 2][3]]
    if xs:
        d = ImageDraw.Draw(out)
        d.line([(min(xs) + 1, sp.height), (max(xs) - 1, sp.height)], fill=(0, 0, 0, 105))
        d.line([(min(xs) + 3, sp.height + 1), (max(xs) - 3, sp.height + 1)], fill=(0, 0, 0, 48))
    return out

GROUP_END = {"1": 1975, "2": 1989, "3": 2005, "4": 9999}

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    sizes = {}
    for g in GROUPS:
        k = g["key"]
        build_backdrop(g).save(OUT / f"base-g{k}.png", optimize=True)
        (OUT / f"g{k}").mkdir(exist_ok=True)
        for pid, fn in SPRITES.items():
            if YEAR[pid] > GROUP_END[k]: continue
            sp = light_sprite(fn(), g["tint"])
            sizes[pid] = [sp.width, sp.height]
            contact_shadow(sp).save(OUT / f"g{k}" / f"{pid}.png", optimize=True)
            if pid == "tape":
                frames = [contact_shadow(light_sprite(spr_tape(i), g["tint"])) for i in range(TAPE_FRAMES)]
                strip = Image.new("RGBA", (frames[0].width * TAPE_FRAMES, frames[0].height), (0, 0, 0, 0))
                for i, fr in enumerate(frames):
                    strip.paste(fr, (i * fr.width, 0))  # no mask: keep contact-shadow alpha
                strip.save(OUT / f"g{k}" / "tape-strip.png", optimize=True)
    print(json.dumps({p: sizes[p] for p in YEAR}, separators=(",", ":")))

if __name__ == "__main__":
    main()
