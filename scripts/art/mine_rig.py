"""Bitbark mine rig room art, hand-drawn in Python ($0, no Retro Diffusion).

Run from the repo root:  python3 scripts/art/mine_rig.py
Writes:
  public/rooms/mine/frame-<id>.png      the five frames (crates + four researched frames), room scale
  public/rooms/mine/tail-<card>.png     each mine card standing on edge, TAIL END toward the viewer
  public/rooms/mine/face-<card>-f0|f1.png  face-out tiles for the rack sheet (2 fan phases, riser + LED)
  public/icons/parts/<card>.png         128 px icons for the 2009-2012 cards (flat front view, PCIe x16
                                        edge with its key notch, the real power plugs)
  public/icons/parts/rack-*.png         128 px icons for the four frames
The room backdrops (public/rooms/mine/base-2011|2017|2021.png) came from the Dec 3 mockup script and are
copied as they are.

References (looked at, not traced or shipped): ATI HD 5870 / 5970 reference photos (Wikimedia Commons),
AMD HD 6990 reference (Legit Reviews, Mar 2011), AMD HD 7970 reference (Overclockers, Dec 2011), the
Rosewill R2030002-0118 product photos, the Alphacool Mining Rig 12 launch photos, the Supermicro
SYS-4027GR-TR product image and a 2011 milk-crate rig. Geometry here must match src/lib/rooms/mineRoom.js.
"""
import math
from pathlib import Path
from PIL import Image, ImageDraw
from v5_lock import guarded_save  # the 8 part icons are locked v5 icons

ROOT = Path(__file__).resolve().parents[2]
ROOM = ROOT / "public/rooms/mine"
ICONS = ROOT / "public/icons/parts"
OUTLINE = (14, 11, 22)


def P(c, a=255):
    return tuple(c) + (a,)


def outline(im, color=OUTLINE):
    w, h = im.size
    src = im.copy().load()
    o = im.load()
    for y in range(h):
        for x in range(w):
            if src[x, y][3]:
                continue
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nx, ny = x + dx, y + dy
                if 0 <= nx < w and 0 <= ny < h and src[nx, ny][3]:
                    o[x, y] = P(color)
                    break
    return im


def finish(im, w, h, colors=16, pad=1):
    """Area-average a hi-res drawing down to w x h, quantise, binary alpha, 1 px outline."""
    small = im.resize((w, h), Image.BOX)
    a = small.getchannel("A").point(lambda v: 255 if v >= 128 else 0)
    q = small.convert("RGB").quantize(colors, method=Image.MEDIANCUT, dither=Image.NONE).convert("RGB")
    out = Image.new("RGBA", (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0))
    out.paste(Image.merge("RGBA", (*q.split(), a)), (pad, pad))
    return outline(out)


def fan(d, cx, cy, r, ph, blades=9, body=(30, 32, 40), blade=(52, 56, 68), ring=(18, 18, 24), hub=(120, 126, 138), hubr=0.30, sweep=0.55):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=P(ring))
    r2 = r * 0.90
    d.ellipse((cx - r2, cy - r2, cx + r2, cy + r2), fill=P(body))
    for k in range(blades):
        a0 = ph + k * 2 * math.pi / blades
        pts = []
        for t in (0.0, 0.25, 0.5, 0.75, 1.0):
            rr = r * (hubr + (0.86 - hubr) * t)
            pts.append((cx + rr * math.cos(a0 + sweep * t), cy + rr * math.sin(a0 + sweep * t)))
        for t in (1.0, 0.75, 0.5, 0.25, 0.0):
            rr = r * (hubr + (0.86 - hubr) * t)
            aa = a0 + sweep * t + (2 * math.pi / blades) * (0.62 - 0.30 * (1 - t))
            pts.append((cx + rr * math.cos(aa), cy + rr * math.sin(aa)))
        d.polygon(pts, fill=P(blade))
    hh = r * hubr
    d.ellipse((cx - hh, cy - hh, cx + hh, cy + hh), fill=P(hub))
    d.ellipse((cx - hh * 0.45, cy - hh * 0.45, cx + hh * 0.45, cy + hh * 0.45), fill=P(tuple(int(v * 0.6) for v in hub)))


def grad(d, x0, y0, x1, y1, c0, c1):
    n = max(1, int(y1 - y0))
    for i in range(n):
        t = i / max(1, n - 1)
        d.rectangle((x0, y0 + i, x1, y0 + i), fill=P(tuple(int(c0[j] + (c1[j] - c0[j]) * t) for j in range(3))))


# ---------------------------------------------------------------------------
# Face-out card drawings, shared by the rack-sheet tiles (small) and the icons
# (large). Each draws a card body in a unit box: length L units, height H
# units, at scale s (px per unit), bracket on the left, no fingers.
# Each returns the x range (in units, from the bracket) where the PCIe fingers go.

RED = (206, 30, 36)
DRED = (150, 18, 24)
BLK = (24, 24, 30)
BLK2 = (40, 40, 50)


def bracket(d, s, H, ports, x0=0):
    d.rectangle((x0, 0, x0 + 1.3 * s, H * s - 1), fill=P((180, 184, 194)))
    d.rectangle((x0 + 1.0 * s, 0, x0 + 1.3 * s, H * s - 1), fill=P((112, 116, 128)))
    y = 1.2 * s
    for kind in ports:
        hgt = {"dvi": 2.6, "hdmi": 1.2, "dp": 1.2, "mdp": 0.9}[kind]
        d.rectangle((x0 + 0.25 * s, y, x0 + 0.85 * s, y + hgt * s), fill=P((40, 42, 52)))
        y += (hgt + 0.6) * s


def plug(d, s, x, y, pins, top=True):
    """A PCIe power plug seen from the side, on the top edge: 6 or 8 pin."""
    w = (2.4 if pins == 6 else 3.2) * s
    d.rectangle((x, y - 1.3 * s, x + w, y), fill=P((30, 30, 34)))
    d.rectangle((x + 0.2 * s, y - 1.1 * s, x + w - 0.2 * s, y - 0.7 * s), fill=P((70, 70, 78)))
    return w


def card5870(d, s, ph):
    L, H = 37, 14
    d.rounded_rectangle((1.2 * s, 0, L * s - 1, H * s - 1), radius=1.0 * s, fill=P((26, 26, 32)))
    grad(d, 1.5 * s, 0.3 * s, L * s - 2, 3.2 * s, (58, 58, 68), (30, 30, 38))
    for i in range(5):
        d.rectangle(((4 + i * 1.6) * s, 5 * s, (4.7 + i * 1.6) * s, 12 * s), fill=P((16, 16, 22)))
    d.rectangle((3.0 * s, 6.2 * s, 22.5 * s, 7.1 * s), fill=P((200, 26, 30)))
    d.polygon([((L - 5.2) * s, 0.3 * s), ((L - 3.6) * s, 0.3 * s), ((L - 3.6) * s, H * s - 2), ((L - 5.2) * s, H * s - 2)], fill=P((176, 20, 26)))
    cx, cy, r = 27.2 * s, 7.0 * s, 5.6 * s
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=P((210, 32, 36)))
    d.ellipse((cx - r * 0.82, cy - r * 0.82, cx + r * 0.82, cy + r * 0.82), fill=P((14, 14, 18)))
    fan(d, cx, cy, r * 0.78, ph, blades=10, body=(16, 16, 22), blade=(84, 84, 100), ring=(10, 10, 14), hub=(206, 40, 44), hubr=0.34, sweep=0.5)
    bracket(d, s, H, ["dvi", "dvi", "hdmi", "dp"])
    return (L, H, (4.0, 15.5), [(31.0, 6), (33.6, 6)])


def card5970(d, s, ph):
    # HD 5970: 12" long, black shroud, a red stripe the whole length, the red
    # blower ring near the tail and the red tail cap.
    L, H = 38, 14
    d.rounded_rectangle((1.2 * s, 0, (L - 1.6) * s, H * s - 1), radius=0.8 * s, fill=P((22, 22, 28)))
    grad(d, 1.5 * s, 0.3 * s, (L - 1.8) * s, 3.0 * s, (56, 56, 66), (28, 28, 36))
    d.rectangle((1.5 * s, 6.3 * s, (L - 1.8) * s, 7.0 * s), fill=P((196, 24, 30)))
    for i in range(6):
        d.rectangle(((4 + i * 1.5) * s, 9.0 * s, (4.6 + i * 1.5) * s, 12.4 * s), fill=P((14, 14, 20)))
    d.rectangle(((L - 1.8) * s, 0.2 * s, L * s - 1, H * s - 2), fill=P((200, 28, 34)))   # red tail cap
    d.rectangle(((L - 1.1) * s, 0.2 * s, (L - 0.8) * s, H * s - 2), fill=P((120, 14, 20)))
    cx, cy, r = 29.0 * s, 6.6 * s, 5.2 * s
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=P((210, 32, 36)))
    d.ellipse((cx - r * 0.80, cy - r * 0.80, cx + r * 0.80, cy + r * 0.80), fill=P((14, 14, 18)))
    fan(d, cx, cy, r * 0.76, ph, blades=10, body=(16, 16, 22), blade=(84, 84, 100), ring=(10, 10, 14), hub=(30, 30, 36), hubr=0.36, sweep=0.5)
    d.ellipse((cx - r * 0.22, cy - r * 0.22, cx + r * 0.22, cy + r * 0.22), fill=P((206, 36, 40)))
    bracket(d, s, H, ["dvi", "dvi", "mdp"])
    return (L, H, (4.0, 15.5), [(31.5, 6), (34.2, 8)])


def card6990(d, s, ph):
    # HD 6990: 12" black shroud with the red wave, the blower in the middle
    # between the two GPUs, vents at both ends.
    L, H = 38, 14
    d.rounded_rectangle((1.2 * s, 0, L * s - 1, H * s - 1), radius=0.8 * s, fill=P((34, 34, 40)))
    grad(d, 1.5 * s, 0.3 * s, L * s - 2, 3.0 * s, (62, 62, 72), (36, 36, 44))
    # red wave sweeping from the left into the fan
    d.polygon([(2.0 * s, 10.5 * s), (12 * s, 9.0 * s), (17 * s, 7.6 * s), (17 * s, 8.6 * s), (12 * s, 10.2 * s), (2.0 * s, 11.6 * s)], fill=P((182, 26, 32)))
    for i in range(4):
        d.polygon([((24 + i * 3.2) * s, (4 + i * 0.6) * s), ((25.6 + i * 3.2) * s, (3.6 + i * 0.6) * s), ((25.0 + i * 3.2) * s, (4.6 + i * 0.6) * s)], fill=P((170, 30, 34)))
    for i in range(5):
        d.rectangle(((L - 4.8 + i * 0.8) * s, 3.0 * s, (L - 4.4 + i * 0.8) * s, 11.0 * s), fill=P((16, 16, 20)))
    cx, cy, r = 19.5 * s, 7.0 * s, 5.0 * s
    d.ellipse((cx - r * 1.12, cy - r * 1.12, cx + r * 1.12, cy + r * 1.12), fill=P((22, 22, 28)))
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=P((200, 30, 36)))
    d.ellipse((cx - r * 0.80, cy - r * 0.80, cx + r * 0.80, cy + r * 0.80), fill=P((14, 14, 18)))
    fan(d, cx, cy, r * 0.76, ph, blades=10, body=(16, 16, 22), blade=(84, 84, 100), ring=(10, 10, 14), hub=(200, 34, 38), hubr=0.36, sweep=0.5)
    bracket(d, s, H, ["dvi", "mdp", "mdp", "mdp", "mdp"])
    return (L, H, (4.0, 15.5), [(30.0, 8), (33.4, 8)])


def card7970(d, s, ph):
    # HD 7970: glossy black, a long red band on the left half, the red blower
    # ring near the tail, red trim along the bottom and a sloped tail.
    L, H = 36, 14
    d.polygon([(1.2 * s, 0), ((L - 2.2) * s, 0), (L * s - 1, 3.0 * s), (L * s - 1, H * s - 1), (1.2 * s, H * s - 1)], fill=P((18, 18, 22)))
    grad(d, 1.5 * s, 0.3 * s, (L - 2.4) * s, 2.6 * s, (70, 70, 80), (24, 24, 30))
    d.rectangle((1.5 * s, (H - 1.4) * s, L * s - 2, (H - 0.6) * s), fill=P((190, 24, 30)))
    d.rounded_rectangle((5.0 * s, 4.6 * s, 22.0 * s, 8.4 * s), radius=0.6 * s, fill=P((200, 28, 34)))
    for i in range(6):
        d.rectangle(((7.0 + i * 1.8) * s, 6.0 * s, (7.9 + i * 1.8) * s, 7.0 * s), fill=P((150, 20, 26)))
    cx, cy, r = 28.0 * s, 6.8 * s, 5.4 * s
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=P((210, 32, 36)))
    for k in range(24):
        a = k * 2 * math.pi / 24
        d.line([(cx + r * 0.86 * math.cos(a), cy + r * 0.86 * math.sin(a)), (cx + r * math.cos(a), cy + r * math.sin(a))], fill=P((140, 16, 22)), width=max(1, int(0.25 * s)))
    d.ellipse((cx - r * 0.78, cy - r * 0.78, cx + r * 0.78, cy + r * 0.78), fill=P((14, 14, 18)))
    fan(d, cx, cy, r * 0.74, ph, blades=11, body=(16, 16, 22), blade=(84, 84, 100), ring=(10, 10, 14), hub=(196, 36, 40), hubr=0.40, sweep=0.5)
    bracket(d, s, H, ["dvi", "hdmi", "mdp", "mdp"])
    return (L, H, (4.0, 15.5), [(30.0, 6), (32.6, 8)])


def card1080(d, s, ph):
    L, H = 35, 14
    d.polygon([(1.2 * s, 0), (L * s - 1, 0), (L * s - 1, H * s - 1), (1.2 * s, H * s - 1)], fill=P((156, 162, 172)))
    grad(d, 1.4 * s, 0, L * s - 2, 5 * s, (214, 218, 226), (170, 176, 186))
    d.polygon([(1.4 * s, 5 * s), (13 * s, 3.5 * s), (13 * s, H * s - 2), (1.4 * s, H * s - 2)], fill=P((124, 130, 142)))
    d.polygon([(10.5 * s, 0.9 * s), ((L - 1.2) * s, 0.9 * s), ((L - 1.2) * s, (H - 1.0) * s), (14.5 * s, (H - 1.0) * s)], fill=P((22, 22, 28)))
    cx, cy, r = 24.6 * s, 7.0 * s, 5.2 * s
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=P((200, 204, 212)))
    d.ellipse((cx - r * 0.88, cy - r * 0.88, cx + r * 0.88, cy + r * 0.88), fill=P((12, 12, 16)))
    fan(d, cx, cy, r * 0.82, ph, blades=11, body=(14, 14, 20), blade=(92, 98, 114), ring=(10, 10, 14), hub=(214, 218, 226), hubr=0.34, sweep=0.45)
    bracket(d, s, H, ["dvi", "hdmi", "dp", "dp"])
    return (L, H, (4.0, 15.5), [(26.0, 8)])


def card3060(d, s, ph):
    L, H = 31, 13
    d.rounded_rectangle((1.2 * s, 0, L * s - 1, H * s - 1), radius=0.8 * s, fill=P((46, 48, 56)))
    grad(d, 1.4 * s, 0.2 * s, L * s - 2, 4 * s, (72, 74, 84), (50, 52, 60))
    d.polygon([(17 * s, H * s - 2), ((L - 1) * s, 2.0 * s), ((L - 1) * s, H * s - 2)], fill=P((150, 152, 162)))
    d.rectangle((3.0 * s, 3.2 * s, 12.5 * s, 5.4 * s), fill=P((222, 224, 230)))
    cx, cy, r = 23.4 * s, 6.5 * s, 5.0 * s
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=P((20, 20, 26)))
    fan(d, cx, cy, r * 0.92, ph, blades=14, body=(16, 16, 22), blade=(86, 90, 104), ring=(10, 10, 14), hub=(96, 100, 114), hubr=0.40, sweep=0.35)
    bracket(d, s, H, ["hdmi", "dp", "dp", "dp"])
    return (L, H, (4.0, 15.5), [(22.0, 8)])


def card3090(d, s, ph):
    L, H = 37, 15
    d.rounded_rectangle((1.2 * s, 0, L * s - 1, H * s - 1), radius=1.0 * s, fill=P((132, 136, 146)))
    grad(d, 1.4 * s, 0.2 * s, L * s - 2, 3.5 * s, (190, 194, 202), (146, 150, 160))
    d.rectangle((1.4 * s, (H - 2.2) * s, L * s - 2, (H - 0.3) * s), fill=P((62, 66, 76)))
    for i in range(3):
        cx = (7.2 + i * 10.4) * s
        cy, r = 7.3 * s, 5.2 * s
        d.ellipse((cx - r * 1.05, cy - r * 1.05, cx + r * 1.05, cy + r * 1.05), fill=P((40, 42, 50)))
        fan(d, cx, cy, r, ph + i * 0.35, blades=9, body=(20, 22, 30), blade=(84, 90, 108), ring=(14, 14, 20), hub=(176, 182, 194), hubr=0.30, sweep=0.55)
    bracket(d, s, H, ["hdmi", "hdmi", "dp", "dp", "dp"])
    return (L, H, (4.0, 15.5), [(28.0, 8), (31.0, 8)])


def card4090(d, s, ph):
    L, H = 36, 15
    d.rounded_rectangle((1.2 * s, 0, L * s - 1, H * s - 1), radius=1.0 * s, fill=P((176, 170, 156)))
    d.rounded_rectangle((2.0 * s, 0.8 * s, (L - 0.8) * s, (H - 0.8) * s), radius=0.8 * s, fill=P((26, 26, 38)))
    d.rectangle((17.5 * s, 1.2 * s, (L - 1.4) * s, (H - 1.2) * s), fill=P((34, 34, 48)))
    for i in range(6):
        d.rectangle(((19 + i * 2.6) * s, 1.6 * s, (19.8 + i * 2.6) * s, (H - 1.6) * s), fill=P((18, 18, 28)))
    for (x0, y0, x1, y1) in ((13.5, 1.0, 28.0, 14.0), (13.5, 14.0, 28.0, 1.0)):
        d.line([(x0 * s, y0 * s), (x1 * s, y1 * s)], fill=P((190, 184, 168)), width=int(1.7 * s))
    cx, cy, r = 9.2 * s, 7.5 * s, 6.0 * s
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=P((28, 28, 40)))
    fan(d, cx, cy, r * 0.94, ph, blades=11, body=(26, 26, 38), blade=(112, 112, 138), ring=(18, 18, 28), hub=(150, 148, 170), hubr=0.30, sweep=0.55)
    bracket(d, s, H, ["hdmi", "dp", "dp", "dp"])
    return (L, H, (4.0, 15.5), [(20.0, 12)])


FACE = {
    "artix5870": card5870, "artix5970": card5970, "alder6990": card6990, "alder7970": card7970,
    "raster1080": card1080, "raster3060": card3060, "raster3090": card3090, "raster4090": card4090,
}
CARD_IDS = list(FACE)


def face_sprite(cid, ph, s=8):
    probe = Image.new("RGBA", (40 * s, 16 * s), (0, 0, 0, 0))
    L, H, fingers, plugs = FACE[cid](ImageDraw.Draw(probe), s, ph)
    im = probe.crop((0, 0, int(L * s), int(H * s)))
    return finish(im, L, H, colors=14), fingers


def face_tile(cid, frame):
    """40 px wide tile: the card face-out, gold fingers, a riser and its LED (on in frame 0)."""
    sp, (f0, f1) = face_sprite(cid, frame * math.pi / 9)
    t = Image.new("RGBA", (40, sp.height + 6), (0, 0, 0, 0))
    t.paste(sp, (0, 0), sp)
    px = t.load()
    y = sp.height - 1
    a, b = int(f0) + 1, int(f1) + 1
    for x in range(a, b):
        if x == a + 3:
            continue  # the x16 key notch
        px[x, y] = (212, 170, 62, 255)
        px[x, y + 1] = (150, 118, 40, 255) if x % 2 == 0 else (212, 170, 62, 255)
    for x in range(a + 5, a + 18):
        for yy in range(y + 2, y + 5):
            px[x, yy] = (34, 52, 84, 255)
        px[x, y + 2] = (74, 104, 150, 255)
    led = (96, 255, 140, 255) if frame == 0 else (40, 120, 70, 255)
    px[a + 15, y + 3] = led
    px[a + 16, y + 3] = led
    return t


# ---------------------------------------------------------------------------
# 128 px icons: the card face-out, flat, with the PCIe x16 edge (short end,
# key notch, long end) under it and its real power plugs on the top edge.

ICON_LEN = {"artix5870": 104, "artix5970": 118, "alder6990": 118, "alder7970": 108}


def card_icon(cid):
    """The shroud is drawn large and area-averaged down; the PCB edge, the gold
    fingers (x1 section, key notch, x16 rest) and the plugs are then placed
    pixel by pixel so they stay crisp."""
    s = 16
    body = Image.new("RGBA", (44 * s, 18 * s), (0, 0, 0, 0))
    L, H, (f0, f1), plugs = FACE[cid](ImageDraw.Draw(body), s, 0.25)
    body = body.crop((0, 0, int(L * s), int(H * s)))
    w = ICON_LEN[cid]
    h = max(1, round(H * w / L))
    sp = finish(body, w, h, colors=24)          # (w + 2) x (h + 2), 1 px outline
    u = w / L                                   # icon px per unit
    top = 6                                     # room for the plugs above the card
    canvas = Image.new("RGBA", (w + 2, h + 2 + top + 6), (0, 0, 0, 0))
    canvas.alpha_composite(sp, (0, top))
    d = ImageDraw.Draw(canvas)
    pcb_y = top + h + 1
    d.rectangle((int(1.4 * u) + 1, pcb_y - 1, int((L - 1.2) * u), pcb_y + 1), fill=P((34, 70, 48)))
    d.rectangle((int(1.4 * u) + 1, pcb_y - 1, int((L - 1.2) * u), pcb_y - 1), fill=P((56, 104, 72)))
    gx0, gx1 = int(f0 * u) + 1, int(f1 * u) + 1
    key = gx0 + max(3, round((gx1 - gx0) * 0.13))
    gy0, gy1 = pcb_y + 2, pcb_y + 4
    for x in range(gx0, gx1 + 1):
        if key <= x <= key + 1:
            continue                            # the key notch
        d.rectangle((x, gy0, x, gy1), fill=P((236, 188, 60) if x % 2 else (196, 146, 38)))
    for (px_, pins) in plugs:                   # 6-pin = 2 x 3 pins, 8-pin = 2 x 4 pins, on the top edge
        x = int(px_ * u) + 1
        wd = 6 if pins == 6 else 8
        d.rectangle((x, top - 4, x + wd - 1, top), fill=P((26, 26, 30)))
        d.rectangle((x + 1, top - 3, x + wd - 2, top - 3), fill=P((70, 70, 80)))
        for k in range(pins // 2):
            d.point((x + 1 + k * 2, top - 1), fill=P((214, 172, 64)))
    canvas = outline(canvas)
    icon = Image.new("RGBA", (128, 128), (0, 0, 0, 0))
    icon.alpha_composite(canvas, ((128 - canvas.width) // 2, (128 - canvas.height) // 2))
    return icon


# ---------------------------------------------------------------------------
# Tail-out sprites (room scale): each card stands on its edge, tail end to the
# viewer, power cables looping over the top. 12 x 28, card bottom = row 27.

TAIL_W, TAIL_H = 12, 28


def tail_sprite(cid):
    im = Image.new("RGBA", (TAIL_W, TAIL_H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    thick = {"raster3090": 10, "raster4090": 11}.get(cid, 8)
    x0 = (TAIL_W - thick) // 2
    x1 = x0 + thick - 1
    top, bot = 5, 25  # card body rows
    # PCB edge (left), the card body, fingers into the riser (bottom rows)
    pcb = {"artix5870": (120, 30, 34), "artix5970": (120, 30, 34), "alder6990": (40, 40, 44), "alder7970": (30, 30, 34)}.get(cid, (28, 40, 34))
    d.rectangle((x0, top + 1, x0, bot), fill=P(pcb))
    d.rectangle((x0 + 2, bot + 1, x1 - 1, bot + 1), fill=P((212, 170, 62)))
    d.rectangle((x0 + 1, bot + 2, x1, bot + 2), fill=P((30, 30, 36)))
    b = (x0 + 1, top, x1, bot)
    if cid == "artix5870":
        d.rectangle(b, fill=P((26, 26, 32)))
        d.rectangle((b[0], top, b[2], top), fill=P((70, 70, 80)))
        d.rectangle((b[0] + 1, top + 3, b[2] - 1, bot - 3), fill=P((14, 14, 18)))   # the closed shroud end
        d.rectangle((b[0], top + 9, b[2], top + 10), fill=P((200, 26, 30)))         # red stripe wrapping round
        plugs = [(6, (206, 176, 46)), (6, (206, 176, 46))]
    elif cid == "artix5970":
        d.rectangle(b, fill=P((200, 28, 34)))                                       # the red tail cap
        d.rectangle((b[0] + 3, top + 2, b[0] + 3, bot - 2), fill=P((120, 14, 20)))
        d.rectangle((b[0], top, b[2], top), fill=P((236, 80, 80)))
        plugs = [(6, (206, 176, 46)), (8, (206, 176, 46))]
    elif cid == "alder6990":
        d.rectangle(b, fill=P((34, 34, 40)))
        for yy in range(top + 2, bot - 1, 2):                                        # exhaust grille
            d.rectangle((b[0] + 1, yy, b[2] - 1, yy), fill=P((12, 12, 16)))
        d.rectangle((b[0], top, b[2], top), fill=P((182, 26, 32)))
        plugs = [(8, (206, 176, 46)), (8, (206, 176, 46))]
    elif cid == "alder7970":
        d.rectangle(b, fill=P((18, 18, 22)))
        d.rectangle((b[0], top + 7, b[2], top + 9), fill=P((200, 28, 34)))
        d.rectangle((b[0] + 1, top + 1, b[2] - 1, top + 2), fill=P((60, 60, 70)))  # 8-pin socket face
        d.rectangle((b[0] + 1, top + 4, b[2] - 2, top + 5), fill=P((60, 60, 70)))  # 6-pin socket face
        d.rectangle((b[0], bot, b[2], bot), fill=P((190, 24, 30)))
        plugs = [(8, (40, 40, 44)), (6, (206, 176, 46))]
    elif cid == "raster1080":
        d.rectangle(b, fill=P((176, 182, 192)))
        d.polygon([(b[0] + 1, top + 4), (b[2] - 1, top + 2), (b[2] - 1, bot - 3), (b[0] + 1, bot - 1)], fill=P((22, 22, 28)))
        plugs = [(8, (30, 30, 34))]
    elif cid == "raster3060":
        d.rectangle(b, fill=P((46, 48, 56)))
        for xx in range(b[0] + 1, b[2], 2):                                          # fin stack edge
            d.rectangle((xx, top + 3, xx, bot - 2), fill=P((112, 116, 128)))
        plugs = [(8, (30, 30, 34))]
    elif cid == "raster3090":
        d.rectangle(b, fill=P((132, 136, 146)))
        for xx in range(b[0] + 1, b[2], 2):
            d.rectangle((xx, top + 2, xx, bot - 3), fill=P((30, 32, 40)))
        d.rectangle((b[0], bot - 1, b[2], bot), fill=P((62, 66, 76)))
        plugs = [(8, (30, 30, 34)), (8, (30, 30, 34))]
    else:  # raster4090
        d.rectangle(b, fill=P((176, 170, 156)))
        d.rectangle((b[0] + 1, top + 1, b[2] - 1, bot - 1), fill=P((26, 26, 38)))
        for xx in range(b[0] + 2, b[2] - 1, 2):
            d.rectangle((xx, top + 2, xx, bot - 2), fill=P((70, 70, 90)))
        plugs = [(12, (30, 30, 34))]
    # power plugs on the top edge, cables looping up and back over the rail
    px = b[0] + 1
    for pins, cable in plugs:
        w = 2 if pins == 6 else 3
        if pins == 12:
            w = 3
        d.rectangle((px, top - 1, px + w - 1, top - 1), fill=P((40, 40, 46)))
        # the cable bundle: one coloured wire and one black, bending back over the rail
        d.rectangle((px, top - 3, px, top - 2), fill=P(cable))
        d.rectangle((px + 1, top - 3, px + 1, top - 2), fill=P((20, 20, 24)))
        d.rectangle((px, top - 4, px + 2, top - 4), fill=P(tuple(int(v * 0.8) for v in cable)))
        px += w + 1
        if px > b[2] - 1:
            break
    return outline(im)


# ---------------------------------------------------------------------------
# Frames (room scale). Slot rails must match mineRoom.js MINE_FRAMES.

def frame_crates():
    w, h = 96, 52
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for cx in (4, 44):  # two milk crates, upside down
        d.rectangle((cx, 28, cx + 37, 51), fill=P((44, 96, 182)))
        d.rectangle((cx, 28, cx + 37, 29), fill=P((92, 146, 226)))
        for gx in range(cx + 3, cx + 35, 5):
            for gy in range(32, 49, 5):
                d.rectangle((gx, gy, gx + 2, gy + 2), fill=P((22, 52, 108)))
        d.rectangle((cx + 12, 31, cx + 25, 33), fill=P((22, 52, 108)))  # handle slot
    # the PSU and the bare mining board on the floor beside the crates
    d.rectangle((84, 38, 95, 51), fill=P((44, 44, 50)))
    d.rectangle((85, 39, 94, 41), fill=P((80, 80, 88)))
    d.ellipse((86, 43, 93, 50), fill=P((24, 24, 28)))
    d.rectangle((84, 26, 95, 36), fill=P((30, 80, 52)))
    d.rectangle((86, 28, 89, 31), fill=P((150, 150, 160)))
    d.rectangle((91, 28, 93, 34), fill=P((200, 190, 110)))
    return outline(im)


def frame_t6():
    w, h = 128, 72
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    al, al2, al3 = (196, 200, 208), (150, 156, 166), (110, 114, 124)
    for x in (2, 122):
        d.rectangle((x, 2, x + 3, 71), fill=P(al))
        d.rectangle((x + 1, 2, x + 1, 71), fill=P(al3))  # T-slot groove
    d.rectangle((2, 2, 125, 5), fill=P(al2))
    d.rectangle((2, 3, 125, 3), fill=P(al3))
    d.rectangle((6, 34, 121, 36), fill=P(al))            # card rail
    d.rectangle((6, 35, 121, 35), fill=P(al3))
    d.rectangle((6, 66, 121, 69), fill=P(al2))           # lower shelf
    d.rectangle((14, 54, 33, 65), fill=P((44, 44, 50)))  # PSU
    d.rectangle((15, 55, 32, 57), fill=P((80, 80, 88)))
    d.rectangle((44, 58, 92, 65), fill=P((30, 80, 52)))  # mining board
    for i in range(6):
        d.rectangle((48 + i * 7, 59, 51 + i * 7, 60), fill=P((20, 20, 24)))
    for i in range(6):                                   # riser boards under the rail
        x = 13 + i * 19
        d.rectangle((x, 38, x + 6, 42), fill=P((34, 52, 84)))
        d.line([(x + 3, 43), (x + 3, 56)], fill=P((60, 60, 70)))
    return outline(im)


def frame_t8():
    w, h = 156, 76
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    st, st2 = (52, 54, 62), (84, 88, 98)
    for x in (2, 150):
        d.rectangle((x, 0, x + 3, 75), fill=P(st))
        d.rectangle((x, 0, x, 75), fill=P(st2))
    d.rectangle((2, 0, 153, 3), fill=P(st))
    d.rectangle((6, 4, 149, 14), fill=P((30, 30, 36)))   # fan wall behind the cards (5 x 120 mm)
    for i in range(5):
        cx = 20 + i * 28
        d.ellipse((cx - 5, 5, cx + 5, 13), fill=P((18, 18, 22)))
        d.ellipse((cx - 2, 7, cx + 2, 11), fill=P((70, 72, 80)))
    d.rectangle((6, 40, 149, 43), fill=P(st2))           # card rail
    d.rectangle((6, 70, 149, 73), fill=P(st))            # lower shelf: two ATX supplies + the board
    for px in (10, 32):
        d.rectangle((px, 58, px + 19, 69), fill=P((44, 44, 50)))
        d.rectangle((px + 1, 59, px + 18, 61), fill=P((80, 80, 88)))
    d.rectangle((62, 62, 120, 69), fill=P((30, 80, 52)))
    for i in range(8):
        x = 11 + i * 17
        d.rectangle((x, 45, x + 6, 48), fill=P((34, 52, 84)))
    return outline(im)


def frame_t12():
    w, h = 156, 112
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    st, st2 = (36, 36, 42), (70, 72, 82)
    for x in (2, 150):
        d.rectangle((x, 0, x + 3, 111), fill=P(st))
        d.rectangle((x, 0, x, 111), fill=P(st2))
    d.rectangle((2, 0, 153, 3), fill=P(st))
    for y in (44, 86):                                   # two trays of six
        d.rectangle((6, y, 149, y + 3), fill=P(st2))
        d.rectangle((6, y + 1, 149, y + 1), fill=P(st))
        for i in range(6):
            x = 14 + i * 22
            d.rectangle((x, y + 5, x + 6, y + 8), fill=P((34, 52, 84)))
    # a 360 mm radiator on each side post (the frame takes six)
    for x in (6, 140):
        d.rectangle((x, 6, x + 9, 40), fill=P((28, 28, 32)))
        for yy in range(8, 39, 2):
            d.rectangle((x + 1, yy, x + 8, yy), fill=P((58, 58, 66)))
    d.rectangle((6, 106, 149, 109), fill=P(st))
    for px in (10, 34, 58, 82):                          # four supplies on the bottom shelf
        d.rectangle((px, 96, px + 19, 105), fill=P((44, 44, 50)))
        d.rectangle((px + 1, 97, px + 18, 98), fill=P((80, 80, 88)))
    d.rectangle((108, 98, 146, 105), fill=P((30, 80, 52)))
    return outline(im)


def frame_4u8():
    w, h = 156, 64
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 8, 155, 53), fill=P((40, 42, 48)))       # the 4U box
    d.rectangle((0, 8, 155, 9), fill=P((96, 100, 110)))
    d.rectangle((6, 11, 149, 40), fill=P((14, 14, 18)))      # open bay for the eight cards
    for x in range(8, 148, 6):
        d.rectangle((x, 11, x, 12), fill=P((70, 72, 80)))
    d.rectangle((6, 42, 149, 51), fill=P((150, 154, 162)))   # 24 hot-swap bays
    for i in range(24):
        x = 8 + i * 6
        d.rectangle((x, 43, x + 4, 50), fill=P((54, 56, 62)))
        d.rectangle((x + 3, 49, x + 3, 49), fill=P((220, 60, 60)))
    for x in (0, 151):                                       # rack handles
        d.rectangle((x, 12, x + 4, 50), fill=P((176, 180, 190)))
        d.rectangle((x + 1, 16, x + 3, 46), fill=P((120, 124, 134)))
    d.rectangle((8, 54, 13, 63), fill=P((60, 62, 70)))       # a low stand
    d.rectangle((142, 54, 147, 63), fill=P((60, 62, 70)))
    d.rectangle((8, 54, 147, 56), fill=P((60, 62, 70)))
    return outline(im)


FRAMES = {"crates": frame_crates, "rack-t6": frame_t6, "rack-t8": frame_t8, "rack-t12": frame_t12, "rack-4u8": frame_4u8}


def frame_icon(fid):
    sp = FRAMES[fid]()
    # cards on the frame so the icon reads as a mining rig
    slots = SLOT_PREVIEW[fid]
    for (x, y) in slots:
        t = tail_sprite("raster1080" if fid != "rack-4u8" else "alder7970")
        sp.alpha_composite(t, (x, y - TAIL_H))
    scale = min(120 / sp.width, 120 / sp.height)
    big = sp.resize((max(1, int(sp.width * scale)), max(1, int(sp.height * scale))), Image.NEAREST)
    icon = Image.new("RGBA", (128, 128), (0, 0, 0, 0))
    icon.alpha_composite(big, ((128 - big.width) // 2, (128 - big.height) // 2))
    return icon


# Slot positions (left x of a 12 px card sprite, card bottom y), fill order.
SLOT_PREVIEW = {
    "crates": [(8, 28), (26, 28), (48, 28), (66, 28)],
    "rack-t6": [(10 + i * 19, 37) for i in range(6)],
    "rack-t8": [(8 + i * 17, 43) for i in range(8)],
    "rack-t12": [(11 + i * 22, 89) for i in range(6)] + [(11 + i * 22, 47) for i in range(6)],
    "rack-4u8": [(10 + i * 17, 40) for i in range(8)],
}


def main():
    ROOM.mkdir(parents=True, exist_ok=True)
    for fid, fn in FRAMES.items():
        fn().save(ROOM / f"frame-{fid}.png")
    for cid in CARD_IDS:
        tail_sprite(cid).save(ROOM / f"tail-{cid}.png")
        for f in (0, 1):
            face_tile(cid, f).save(ROOM / f"face-{cid}-f{f}.png")
    for cid in ICON_LEN:
        guarded_save(card_icon(cid), ICONS / f"{cid}.png")
    for fid in ("rack-t6", "rack-t8", "rack-t12", "rack-4u8"):
        guarded_save(frame_icon(fid), ICONS / f"{fid}.png")
    print("mine rig art written")


if __name__ == "__main__":
    main()
