#!/usr/bin/env python3
"""Q4 seasonal HQ overlays (Grok, Dec 23, 2026): Halloween and Thanksgiving /
Autumn decorations for the HQ Lobby, B1 Archives, 5F Executive Suite, 2F R&D
Lab and 3F Workbench, plus the December hats / decor for 5F and 3F that the
December overlay never had.

Every overlay is a transparent PNG at the room's exact size (Lobby 360x240,
the other rooms 360x200), 4 frames a-d of a slow, fixed-pixel twinkle or
flicker (nothing pans), binary alpha, colours borrowed from the approved
December overlay palette. Cat hats are separate sprites placed by
src/lib/seasonal.js from the shared roomCast.js 0.5x cat spots.

  python3 scripts/art/seasonal_q4.py          # write the PNGs
  python3 scripts/art/seasonal_q4.py --check  # fail if any PNG differs
"""
import io
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "public/rooms/hq/seasonal"
FRAMES = "abcd"

def rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))

# Palette (from public/rooms/hq/xmas, plus the violet witch-hat ramp).
C = {k: rgb(v) for k, v in {
    "ink": "1A1220", "garland": "1F3A24", "tie": "4A3A2A", "hook": "8A7040",
    # orange
    "o0": "5A3410", "o1": "8A4E14", "o2": "A8661E", "o3": "D98C2B", "o4": "F6C45A",
    # gold / candle
    "y0": "9A6E22", "y1": "E8B84A", "y2": "FBE6A0",
    # red
    "r0": "43141A", "r1": "5E1A22", "r2": "7E262C", "r3": "8E2430", "r4": "B83A3E", "r5": "D9605A",
    # green
    "g0": "10281C", "g1": "173F2A", "g2": "1D4A2C", "g3": "215E35", "g4": "2F6E3C", "g5": "3A7E4A", "g6": "5AA262",
    # purple
    "v0": "2A1A3E", "v1": "4A2E6E", "v2": "6A46A0", "v3": "8E6AC4",
    # cream / grey (trim, bones)
    "w0": "9A8662", "w1": "C9B58C", "w2": "E6D6AE", "w3": "F4E8C8", "s1": "CCC6D6",
    # brown (pilgrim hats, wheat, pie crust)
    "b0": "2C1A12", "b1": "3A2414", "b2": "5A3A22", "b3": "6A4424", "b4": "94642F",
    "k0": "2C0F1A", "k1": "0E1E1A",
    # 3F contrast pass (Dec 23, 2026): the #1F3A24 cord vanished on the dark
    # 3F wall (about 1.2:1), so the garlands read as loose floating bulbs.
    # Brighter pine cord for Thanksgiving / December extra, a matching pine
    # green cord for Halloween; brighter dim purple / dim red bulbs.
    "cord_pine": "3A7E4A", "cord_spooky": "3A7E4A",
    "v_dim": "624096", "r_dim": "882C36",
}.items()}


class Canvas:
    def __init__(self, w, h):
        self.im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        self.px = self.im.load()

    def put(self, x, y, key):
        if 0 <= x < self.im.width and 0 <= y < self.im.height:
            self.px[x, y] = (0, 0, 0, 0) if key is None else C[key] + (255,)

    def stamp(self, rows, x0, y0, remap=None):
        for y, r in enumerate(rows):
            for x, ch in enumerate(r):
                if ch == ".":
                    continue
                if remap and ch in remap:
                    ch = remap[ch]
                self.put(x0 + x, y0 + y, KEYS[ch])

    def blit(self, sprite, x0, y0):
        self.im.alpha_composite(sprite, (x0, y0))


# sprite chars -> palette keys
KEYS = {
    "K": "ink", "g": "garland", "t": "tie",
    "1": "o1", "2": "o2", "3": "o3", "4": "o4", "0": "o0",
    "Y": "y1", "y": "y2", "u": "y0",
    "R": "r3", "r": "r1", "q": "r4", "Q": "r5", "e": "r0",
    "G": "g4", "h": "g2", "H": "g5", "j": "g6", "i": "g0",
    "P": "v1", "p": "v2", "l": "v3", "v": "v0",
    "W": "w2", "w": "w1", "V": "w3", "x": "w0", "S": "s1",
    "B": "b1", "b": "b2", "n": "b3", "m": "b4", "D": "b0",
    "c": "k0", "d": "k1",
}

# ---------------------------------------------------------------- sprites
PUMPKIN = [  # 15x12 jack-o'-lantern, carved face lit
    "......hhh......",
    "......hGh......",
    ".....KhGhK.....",
    "..KKKKKGKKKKK..",
    ".K11333433322K.",
    "K1133433333322K",
    "K113K33333K322K",
    "K1133433333322K",
    "K1133333333322K",
    "K11K33KKK33222K",
    ".K11133333222K.",
    "..KKKKKKKKKKK..",
]
PUMPKIN_SHUT = {"K": "1"}  # face dim (the carved holes go dark orange)

PUMPKIN_SMALL = [  # 11x9
    ".....hh....",
    "....KhGK...",
    "..KKKhKKK..",
    ".K1133322K.",
    "K113K3K322K",
    "K113333322K",
    "K11K333K22K",
    ".K1133322K.",
    "..KKKKKKK..",
]

GOURD = [  # 11x11 striped autumn gourd
    ".....hh....",
    ".....hG....",
    "....K33K...",
    "...K3Y32K..",
    "...K3Y32K..",
    "..K33Y332K.",
    ".K133Y3332K",
    ".K133Y3332K",
    ".K113Y3322K",
    "..K113322K.",
    "...KKKKKK..",
]

CANDLE = [  # 5x9 candle, flame rows 0-2 change per frame
    "..y..",
    ".yYy.",
    ".yYu.",
    ".KVVK",
    ".KVWK",
    ".KVWK",
    ".KVWK",
    ".KxWK",
    "KnnnnK",
]
CANDLE_FLAME = [
    None,
    {"shift": 1},
    {"short": True},
    {"shift": -1},
]

LEAF_A = [  # 7x6 maple leaf, orange
    "...K...",
    "K.K3K.K",
    "K34343K",
    ".K3332K",
    "..K32K.",
    "...KK..",
]
LEAF_B = [  # red
    "..K.K..",
    ".KRqRK.",
    "KRqqqrK",
    ".KRqrK.",
    "..KrK..",
    "...K...",
]
LEAF_C = [  # gold
    "...K...",
    ".KKYKK.",
    "KYYyYYK",
    ".KYYuK.",
    "K.KuK.K",
    "...K...",
]
LEAF_D = [  # russet
    "...K...",
    "..KmK..",
    ".KmnmK.",
    "KmnnnbK",
    ".KbnbK.",
    "..KK...",
]
LEAVES = [LEAF_A, LEAF_B, LEAF_C, LEAF_D]

PIE = [  # 13x7 pumpkin pie on a plate
    "...KKKKKKK...",
    "..KbmmmmnK...",
    ".KbmyYYmmnK..",
    "KbbbbbbbbbbK.",
    ".KnnnnnnnnK..",
    "KVVVVVVVVVVVK",
    ".KKKKKKKKKKK.",
]

WHEAT = [  # 7x13 wheat bundle
    ".K.K.K.",
    "KYKYKYK",
    "KuKuKuK",
    ".KYYY K".replace(" ", "Y"),
    ".KuYuK.",
    "..KYK..",
    "..KuK..",
    "..KnK..",
    ".KnnnK.",
    "..KnK..",
    "..KnK..",
    "..KbK..",
    "..KKK..",
]

SKULL = [  # 7x7
    ".KKKKK.",
    "KVVVVVK",
    "KVKVKVK",
    "KVVVVVK",
    ".KVVVK.",
    ".KVKVK.",
    "..KKK..",
]

GHOST = [  # 11x13, eyes look left / right per frame
    "....KKK....",
    "...KVWWK...",
    "..KVWWWWK..",
    ".KVVWWWWWK.",
    ".KVWWWWWWK.",
    ".KVWWWWWWK.",
    ".KVWWWWWWK.",
    ".KVWWWWWWK.",
    ".KVWWWWWWK.",
    ".KVWWWWWWK.",
    ".KWWWWWWWK.",
    ".KWWKWWKWK.",
    "..K..K..K..",
]

BAT = [  # 13x6
    "K...........K",
    "KK...KKK...KK",
    "KvK.KvpvK.KvK",
    ".KvKKvKvKKvK.",
    "..KvvKKKvvK..",
    "....K...K....",
]

WITCH_HAT = [  # 10x9
    "..KK......",
    "..KPK.....",
    ".KPpK.....",
    ".KPpPK....",
    ".KPppPK.K.",
    "KPP3PPPKK.",
    ".KKKKKKK..",
    "KPPPPPPPK.",
    ".KKKKKKKK.",
]
PILGRIM_HAT = [  # 10x7
    "..KKKKK...",
    ".KBBbBBK..",
    ".KBBbBBK..",
    ".KBBbBBK..",
    "KDDuYuDDK.",
    "KBBBBBBBK.",
    ".KKKKKKKK.",
]
SANTA_HAT = None  # read from public/rooms/hq/xmas/xmas-lobby-cat-hat.png

GARLAND_LEAF = [  # 5x4 leaf for garlands
    ".KK..",
    "K33K.",
    ".K3qK",
    "..KK.",
]

# ---------------------------------------------------------------- garlands
def garland(cv, x0, x1, y, sag, bulbs, frame, leaf=None, leaf_every=9, cord="cord_pine"):
    """A sagging cord from x0 to x1 with hanging ornaments every few px.
    bulbs: list of (lit key, dim key) cycled along the cord; frame shifts
    which ones are lit, so the twinkle never moves a pixel."""
    n = x1 - x0
    pts = []
    for i in range(n + 1):
        t = i / n
        yy = y + int(round(sag * 4 * t * (1 - t)))
        pts.append((x0 + i, yy))
    for i, (x, yy) in enumerate(pts):
        cv.put(x, yy, cord)
        if 0 < i < n and pts[i - 1][1] != yy:
            cv.put(x, min(yy, pts[i - 1][1]), cord)
    k = 0
    for i in range(4, n - 2, 6):
        x, yy = pts[i]
        lit, dim = bulbs[k % len(bulbs)]
        on = ((k + frame) % 4) != 1  # period 4: frames a-d each differ
        cv.put(x, yy + 1, "tie")
        col = lit if on else dim
        cv.put(x, yy + 2, col)
        cv.put(x - 1, yy + 3, col)
        cv.put(x, yy + 3, lit if on else dim)
        cv.put(x + 1, yy + 3, col)
        cv.put(x, yy + 4, dim if on else "ink")
        k += 1
    if leaf:
        for i in range(7, n - 4, leaf_every):
            x, yy = pts[i]
            cv.stamp(leaf, x - 2, yy - 3)


HALLOWEEN_BULBS = [("o3", "o1"), ("v2", "v_dim"), ("o4", "o2"), ("v3", "v1")]
AUTUMN_BULBS = [("o3", "o1"), ("r4", "r_dim"), ("y1", "y0"), ("o4", "o2")]  # Thanksgiving dim red lifted #5E1A22 -> #882C36 (Andrew, Dec 23)
XMAS_BULBS = [("o3", "o1"), ("r3", "r_dim"), ("g5", "g2"), ("y1", "y0")]

# ---------------------------------------------------------------- candles
def candle(cv, x, y, frame):
    rows = [list(r) for r in CANDLE]
    f = CANDLE_FLAME[frame % 4]
    if f and f.get("short"):
        rows[0] = list(".....")
    if f and f.get("shift"):
        s = f["shift"]
        top = rows[0]
        rows[0] = list(".....")
        nx = 2 + s
        top = list(".....")
        top[nx] = "y"
        rows[0] = top
    cv.stamp(["".join(r) for r in rows], x, y)


def pumpkin(cv, x, y, frame, small=False):
    lit = frame % 4 != 2
    if small:
        cv.stamp(PUMPKIN_SMALL, x, y, None if lit else {"K": "K"})
        if not lit:
            # dim the carved eyes and mouth
            for (dx, dy) in ((4, 4), (6, 4), (3, 6), (7, 6)):
                cv.put(x + dx, y + dy, "o1")
        return
    cv.stamp(PUMPKIN, x, y)
    if not lit:
        for (dx, dy) in ((4, 6), (10, 6), (3, 9), (5, 9), (6, 9), (7, 9), (8, 9), (9, 9)):
            cv.put(x + dx, y + dy, "o1")


def ghost(cv, x, y, frame):
    cv.stamp(GHOST, x, y)
    look = [0, 1, 1, 0][frame % 4]
    for dx in (4, 7):
        cv.put(x + dx + look, y + 5, "ink")
        cv.put(x + dx + look, y + 6, "ink")


def leaf_pile(cv, x, y, flip=False):
    """A small pile of fallen autumn leaves on the floor (static)."""
    spots = [(0, 4, 0), (5, 2, 1), (10, 4, 2), (3, 5, 3), (8, 5, 0), (13, 3, 1), (15, 5, 2)]
    for dx, dy, li in spots:
        cv.stamp(LEAVES[li], x + (16 - dx if flip else dx), y + dy)

# ---------------------------------------------------------------- rooms
# Each room: size, garland spans (x0, x1, y, sag), and floor / furniture props.
# Props are placed inside the phone-crop rows (76-167) where the room allows.
ROOMS = {
    "lobby": {"size": (360, 240)},
    "b1": {"size": (360, 200)},
    "5f": {"size": (360, 200)},
    "2f": {"size": (360, 200)},
    "3f": {"size": (360, 200)},
}

def halloween(room, frame):
    w, h = ROOMS[room]["size"]
    cv = Canvas(w, h)
    B = HALLOWEEN_BULBS
    if room == "lobby":
        garland(cv, 4, 124, 42, 6, B, frame, cord="cord_spooky")
        garland(cv, 236, 309, 42, 6, B, frame, cord="cord_spooky")
        # jack-o'-lanterns where the December stockings hang (desk front)
        pumpkin(cv, 125, 130, frame)
        pumpkin(cv, 143, 130, frame, small=True)
        pumpkin(cv, 160, 130, frame)
        # a pumpkin pair and a candle where the December tree stands
        pumpkin(cv, 6, 214, frame)
        pumpkin(cv, 21, 218, frame, small=True)
        candle(cv, 33, 216, frame)
        cv.stamp(BAT, 128, 60)
        cv.stamp(BAT, 300, 61)
    elif room == "2f":
        garland(cv, 62, 150, 23, 4, B, frame, cord="cord_spooky")
        garland(cv, 154, 244, 23, 4, B, frame, cord="cord_spooky")
        garland(cv, 248, 322, 23, 4, B, frame, cord="cord_spooky")
        # mini pumpkin-light strand along the bench front (crop rows)
        garland(cv, 74, 142, 132, 2, B, frame, cord="cord_spooky")
        garland(cv, 176, 218, 132, 2, B, frame, cord="cord_spooky")
        pumpkin(cv, 144, 132, frame)
        pumpkin(cv, 161, 132, frame, small=True)
        pumpkin(cv, 259, 132, frame)
        cv.stamp(BAT, 110, 40)
        cv.stamp(BAT, 262, 40)
    elif room == "b1":
        garland(cv, 12, 86, 9, 4, B, frame, cord="cord_spooky")
        garland(cv, 138, 192, 122, 2, B, frame, cord="cord_spooky")
        pumpkin(cv, 164, 132, frame)
        pumpkin(cv, 184, 132, frame, small=True)
        ghost(cv, 100, 150, frame)
        candle(cv, 150, 158, frame)
        cv.stamp(BAT, 200, 30)
    elif room == "5f":
        garland(cv, 66, 140, 6, 5, B, frame, cord="cord_spooky")
        garland(cv, 214, 290, 6, 5, B, frame, cord="cord_spooky")
        # pumpkins, a candle and a skull on the open floor at the left
        # (the right cabinet carries the 5F ticker layer, so it stays clear)
        pumpkin(cv, 8, 168, frame)
        pumpkin(cv, 25, 171, frame, small=True)
        candle(cv, 38, 169, frame)
        cv.stamp(SKULL, 46, 172)
        cv.stamp(BAT, 150, 50)
        cv.stamp(BAT, 236, 52)
    elif room == "3f":
        garland(cv, 40, 150, 30, 5, B, frame, cord="cord_spooky")
        garland(cv, 160, 262, 30, 5, B, frame, cord="cord_spooky")
        # desk top: pumpkins left of the lamp side, candle at the right end
        pumpkin(cv, 214, 91, frame)
        pumpkin(cv, 231, 93, frame, small=True)
        candle(cv, 318, 92, frame)
        pumpkin(cv, 330, 94, frame, small=True)
        cv.stamp(BAT, 120, 48)
        cv.stamp(BAT, 230, 46)
    return cv.im


def thanksgiving(room, frame):
    w, h = ROOMS[room]["size"]
    cv = Canvas(w, h)
    B = AUTUMN_BULBS
    if room == "lobby":
        garland(cv, 4, 124, 42, 6, B, frame, leaf=GARLAND_LEAF)
        garland(cv, 236, 309, 42, 6, B, frame, leaf=GARLAND_LEAF)
        cv.stamp(GOURD, 126, 136)
        cv.stamp(PUMPKIN_SMALL, 137, 138)
        cv.stamp(GOURD, 148, 136)
        cv.stamp(PUMPKIN_SMALL, 159, 138)
        # harvest basket spot where the December tree stands
        cv.stamp(GOURD, 8, 216)
        pumpkin(cv, 19, 214, frame)
        cv.stamp(WHEAT, 34, 212)
        leaf_pile(cv, 50, 222)
    elif room == "2f":
        for (a, b) in ((62, 150), (154, 244), (248, 322)):
            garland(cv, a, b, 23, 4, B, frame, leaf=GARLAND_LEAF)
        garland(cv, 74, 142, 132, 2, B, frame)
        garland(cv, 176, 218, 132, 2, B, frame)
        cv.stamp(GOURD, 145, 133)
        cv.stamp(PUMPKIN_SMALL, 157, 135)
        cv.stamp(GOURD, 260, 133)
        leaf_pile(cv, 20, 176)
    elif room == "b1":
        garland(cv, 12, 86, 9, 4, B, frame, leaf=GARLAND_LEAF)
        garland(cv, 138, 192, 122, 2, B, frame)
        cv.stamp(GOURD, 165, 133)
        cv.stamp(PUMPKIN_SMALL, 177, 135)
        cv.stamp(WHEAT, 150, 154)
        leaf_pile(cv, 96, 176)
    elif room == "5f":
        garland(cv, 66, 140, 6, 5, B, frame, leaf=GARLAND_LEAF)
        garland(cv, 214, 290, 6, 5, B, frame, leaf=GARLAND_LEAF)
        # harvest props on the open floor at the left (right cabinet = ticker)
        cv.stamp(PIE, 6, 172)
        cv.stamp(GOURD, 21, 168)
        cv.stamp(PUMPKIN_SMALL, 33, 170)
        cv.stamp(WHEAT, 46, 166)
        leaf_pile(cv, 56, 180)
    elif room == "3f":
        garland(cv, 40, 150, 30, 5, B, frame, leaf=GARLAND_LEAF)
        garland(cv, 160, 262, 30, 5, B, frame, leaf=GARLAND_LEAF)
        cv.stamp(PIE, 208, 94)
        cv.stamp(GOURD, 224, 91)
        cv.stamp(WHEAT, 326, 88)
        cv.stamp(PUMPKIN_SMALL, 336, 94)
        leaf_pile(cv, 60, 180)
    return cv.im


def christmas_extra(room, frame):
    """December decor for 5F and 3F (never decorated before), same language
    as the approved December overlays: string lights and stockings."""
    w, h = ROOMS[room]["size"]
    cv = Canvas(w, h)
    B = XMAS_BULBS
    if room == "5f":
        garland(cv, 66, 140, 6, 5, B, frame)
        garland(cv, 214, 290, 6, 5, B, frame)
    elif room == "3f":
        garland(cv, 40, 150, 30, 5, B, frame)
        garland(cv, 160, 262, 30, 5, B, frame)
    return cv.im


def hat_sprite(rows):
    cv = Canvas(len(rows[0]), len(rows))
    cv.stamp(rows, 0, 0)
    return cv.im


def build():
    files = {}
    for room in ROOMS:
        for i, f in enumerate(FRAMES):
            files[f"halloween-{room}-{f}.png"] = halloween(room, i)
            files[f"thanksgiving-{room}-{f}.png"] = thanksgiving(room, i)
    for room in ("5f", "3f"):
        for i, f in enumerate(FRAMES):
            files[f"xmas-{room}-{f}.png"] = christmas_extra(room, i)
    files["witch-hat.png"] = hat_sprite(WITCH_HAT)
    files["pilgrim-hat.png"] = hat_sprite(PILGRIM_HAT)
    return files


def png_bytes(im):
    b = io.BytesIO()
    im.save(b, format="PNG", optimize=False)
    return b.getvalue()


def main():
    check = "--check" in sys.argv
    bad = 0
    OUT.mkdir(parents=True, exist_ok=True)
    for name, im in build().items():
        path = OUT / name
        data = png_bytes(im)
        if check:
            if not path.exists() or Image.open(path).convert("RGBA").tobytes() != im.tobytes() or Image.open(path).size != im.size:
                print("differs:", path)
                bad += 1
        else:
            path.write_bytes(data)
    if check:
        print("seasonal_q4: %d differ" % bad)
        sys.exit(1 if bad else 0)
    print("seasonal_q4: wrote", len(build()), "PNGs to", OUT)


if __name__ == "__main__":
    main()
