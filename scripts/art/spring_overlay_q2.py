#!/usr/bin/env python3
"""Spring / Easter HQ overlay art (Q2 seasonal overlays, draft for review).

Draws transparent RGBA overlays the same way as the December set
(public/rooms/hq/xmas): one overlay per room at the room's exact size,
binary alpha, hand-placed pixels, deterministic. Cat bunny-ear bands are
separate small sprites placed by src/lib/seasonal.js from the shared
roomCast.js cat spots.

  python3 scripts/art/spring_overlay_q2.py          # write the PNGs
  python3 scripts/art/spring_overlay_q2.py --check  # fail if any PNG differs
"""
import io, math, os, sys
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "public", "rooms", "hq", "spring")

def C(h):
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), 255)

P = {
    "ink": C("1a1424"),
    "vine_dk": C("1f4a2c"), "vine": C("357a42"), "vine_lt": C("5aa85a"),
    "leaf_dk": C("245c34"), "leaf": C("3f8f4a"), "leaf_lt": C("74c26a"),
    # pastel eggs / petals: shadow, mid, light
    "pink_dk": C("a8486e"), "pink": C("d8789c"), "pink_lt": C("f0aac4"),
    "lav_dk": C("5e4a96"), "lav": C("8a74c4"), "lav_lt": C("b8a6e2"),
    "blue_dk": C("3a6a94"), "blue": C("6aa0c8"), "blue_lt": C("a4cce4"),
    "yel_dk": C("a8842a"), "yel": C("dcb850"), "yel_lt": C("f2dc8c"),
    "mint_dk": C("3a8068"), "mint": C("6cb496"), "mint_lt": C("a4dcc0"),
    "petal_dk": C("b86a2a"), "petal": C("e89a44"), "petal_lt": C("f6c878"),
    "eye": C("6a4a1c"),
    # wicker basket
    "wick_dk": C("5a3a1c"), "wick": C("8a5c2c"), "wick_lt": C("b8844a"), "wick_hi": C("d8a868"),
    # blossom
    "blos_dk": C("9c4a6a"), "blos": C("d88aa4"), "blos_lt": C("f0bccb"),
    # bunny ears band
    "ear_dk": C("8a7a86"), "ear": C("c8b8bc"), "ear_lt": C("e8dcda"),
    "in_dk": C("b0607e"), "in": C("e090a8"), "in_lt": C("f2b8c8"),
    "band": C("6cb496"), "band_dk": C("3a8068"),
}
EGG = ["pink", "lav", "blue", "yel", "mint"]

class Cv:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        self.px = self.im.load()
    def put(self, x, y, key):
        x, y = int(x), int(y)
        if 0 <= x < self.w and 0 <= y < self.h:
            self.px[x, y] = P[key] if isinstance(key, str) else key
    def get(self, x, y):
        if 0 <= x < self.w and 0 <= y < self.h:
            return self.px[x, y]
        return (0, 0, 0, 0)

def stamp(cv, x, y, rows, pal):
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != ".":
                cv.put(x + i, y + j, pal[ch])

EGG_ROWS = [
    "..oo..",
    ".olla.",
    ".olma.",
    "olmma.",
    "olmmma",
    "ommmma",
    ".amma.",
    "..aa..",
]
def egg(cv, x, y, col):
    stamp(cv, x, y, EGG_ROWS, {"o": "ink", "l": col + "_lt", "m": col, "a": col + "_dk"})

FLOWER = [
    ".p.p.",
    "plmlp",
    ".pmp.",
]
def flower(cv, x, y, col="pink"):
    stamp(cv, x, y, FLOWER, {"p": col, "l": col + "_lt", "m": "yel_lt"})

def leaf(cv, x, y, flip=False):
    rows = [".ll", "lml", "dm."] if not flip else ["ll.", "lml", ".md"]
    stamp(cv, x, y, rows, {"l": "leaf_lt", "m": "leaf", "d": "leaf_dk"})

def garland(cv, x0, x1, y, sag=4, hang="eggs", phase=0):
    """A leafy vine swag from x0 to x1 with its ends at row y, dipping `sag`
    rows in the middle, with small eggs or blossoms hanging from it."""
    n = x1 - x0
    ys = []
    for i in range(n + 1):
        t = i / n
        yy = y + int(round(sag * 4 * t * (1 - t)))
        ys.append(yy)
        cv.put(x0 + i, yy, "vine")
        cv.put(x0 + i, yy + 1, "vine_dk")
        if i % 4 == 2:
            cv.put(x0 + i, yy - 1, "vine_lt")
    # end ties
    for ex in (x0, x1):
        cv.put(ex, y - 1, "vine_lt")
    # hanging ornaments
    k = 0
    step = 11
    for i in range(6 + phase, n - 6, step):
        x = x0 + i
        yy = ys[i]
        cv.put(x + 2, yy + 2, "vine_dk")  # short string
        if hang == "eggs" or (hang == "mix" and k % 2 == 0):
            egg(cv, x, yy + 3, EGG[(k + phase) % len(EGG)])
        else:
            flower(cv, x, yy + 3, ["pink", "lav", "petal"][k % 3])
            leaf(cv, x + 5, yy + 3)
        k += 1
    # leaves along the vine
    for i in range(3, n - 2, 7):
        leaf(cv, x0 + i, ys[i] + 1, flip=(i // 7) % 2 == 1)

BASKET = [
    "......oooo......",
    ".....ohhwho.....",
    ".....oh..ho.....",
    ".....oh..ho.....",
    "oooooooooooooooo",
    "owhwhwhwhwhwhwdo",
    "owdwdwdwdwdwdwdo",
    ".owhwhwhwhwhwdo.",
    ".odwdwdwdwdwddo.",
    "..owhwhwhwhwdo..",
    "..oooooooooooo..",
]
def basket(cv, x, y, eggs=("lav", "yel", "pink")):
    # eggs peeking out of the basket top (basket top row is y+4)
    for i, col in enumerate(eggs):
        egg(cv, x + 1 + i * 4 + (1 if i == 1 else 0), y + (0 if i == 1 else 1), col)
    stamp(cv, x, y + 4, BASKET[4:], {"o": "ink", "w": "wick", "h": "wick_lt", "d": "wick_dk"})
    # handle
    stamp(cv, x, y, BASKET[:4], {"o": "ink", "w": "wick", "h": "wick_hi", "d": "wick_dk"})
    # bow on the front
    stamp(cv, x + 6, y + 8, [".m.m.", "mlmlm", ".mmm."], {"m": "mint", "l": "mint_lt"})

BLOSSOM_POT = [
    "....b..b....",
    "...blbblb...",
    "..bblmlbb...",
    ".b.blmlb.b..",
    "blbb.d.bblb.",
    ".blb.d.blb..",
    "..b..d..b...",
    ".....d......",
    "...ooddoo...",
    "...owwwdo...",
    "...owwwdo...",
    "....oooo....",
]
def blossom_sprig(cv, x, y):
    stamp(cv, x, y, BLOSSOM_POT, {"b": "blos", "l": "blos_lt", "m": "yel_lt", "d": "wick",
                                  "o": "ink", "w": "wick_lt"})

def tulips(cv, x, y):
    rows = [
        ".p..l..y.",
        "plp.lbl.yly",
        "ppp.lll.yyy",
        ".d..d..d.",
        ".d.gd.gd.",
        "..dgdgd..",
        "..ooddoo.",
        "..owwwdo.",
        "..owwwdo.",
        "...oooo..",
    ]
    pal = {"p": "pink", "l": "lav", "y": "yel", "b": "lav_lt", "d": "leaf", "g": "leaf_lt",
           "o": "ink", "w": "wick_lt"}
    stamp(cv, x, y, rows, pal)

# Bunny-ear band for a sitting cat: 10x9, bottom rows sit where the Santa hat
# brim sits (catHatAt), ears rise 3 rows higher.
EARS_SIT = [
    ".oo....oo.",
    "oelo..oleo",
    "oeio..oieo",
    "oeio..oieo",
    "oeio..oieo",
    ".oeo..oeo.",
    ".oeoooeeo.",
    "obbbbbbbbo",
    ".oooooooo.",
]
def ears_sit():
    cv = Cv(10, 9)
    stamp(cv, 0, 0, EARS_SIT, {"o": "ink", "e": "ear", "l": "ear_lt", "i": "in", "b": "band"})
    cv.put(2, 7, "band_dk"); cv.put(7, 7, "band_dk")
    return cv.im

# Bunny-ear band for the lying 3F starter cat: head on the left, 9x7.
EARS_LIE = [
    ".oo..oo..",
    "oelo.oleo",
    "oeio.oieo",
    "oeio.oieo",
    ".oeoooeo.",
    "obbbbbbbo",
    ".ooooooo.",
]
def ears_lie():
    cv = Cv(9, 7)
    stamp(cv, 0, 0, EARS_LIE, {"o": "ink", "e": "ear", "l": "ear_lt", "i": "in", "b": "band"})
    return cv.im

def lobby():
    cv = Cv(360, 240)
    garland(cv, 5, 124, 43, sag=5, hang="eggs")
    garland(cv, 236, 309, 43, sag=5, hang="mix", phase=1)
    basket(cv, 8, 213)
    tulips(cv, 300, 216)
    return cv.im

def b1():
    cv = Cv(360, 200)
    garland(cv, 12, 88, 8, sag=4, hang="mix")
    tulips(cv, 100, 170)
    return cv.im

def f2():
    cv = Cv(360, 200)
    garland(cv, 62, 150, 22, sag=4, hang="eggs")
    garland(cv, 154, 244, 22, sag=4, hang="mix", phase=1)
    garland(cv, 248, 322, 22, sag=4, hang="eggs", phase=2)
    # on the floor in front of the closed door, clear of the bench instruments
    basket(cv, 26, 172, eggs=("mint", "pink", "lav"))
    return cv.im

def f5():
    cv = Cv(360, 200)
    garland(cv, 14, 60, 8, sag=3, hang="mix")
    garland(cv, 300, 346, 8, sag=3, hang="eggs", phase=1)
    tulips(cv, 6, 176)
    return cv.im

def f3():
    cv = Cv(360, 200)
    garland(cv, 120, 250, 30, sag=5, hang="eggs")
    basket(cv, 52, 150)
    tulips(cv, 318, 150)
    return cv.im

def build():
    return {
        "spring-lobby-a.png": lobby(),
        "spring-b1-a.png": b1(),
        "spring-2f-a.png": f2(),
        "spring-5f-a.png": f5(),
        "spring-3f-a.png": f3(),
        "spring-cat-ears.png": ears_sit(),
        "spring-cat-ears-lie.png": ears_lie(),
    }

def png_bytes(im):
    b = io.BytesIO()
    im.save(b, format="PNG", optimize=False)
    return b.getvalue()

def main():
    check = "--check" in sys.argv
    bad = 0
    if not check:
        os.makedirs(OUT, exist_ok=True)
    for name, im in build().items():
        data = png_bytes(im)
        path = os.path.join(OUT, name)
        if check:
            if not os.path.exists(path) or open(path, "rb").read() != data:
                print("DIFF", name); bad += 1
        else:
            open(path, "wb").write(data)
            print("wrote", name, im.size)
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
