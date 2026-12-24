#!/usr/bin/env python3
"""Q1 seasonal HQ overlays (Grok, draft for review): New Year's, Valentine's
Day and St. Patrick's Day. Transparent RGBA overlays at the room's own size,
same architecture as the December Christmas overlays (public/rooms/hq/xmas):
4 frames a-d of a slow staggered twinkle, frame a held for reduced motion.
Cat props are separate small sprites placed by src/lib/seasonal.js from the
shared roomCast.js 0.5x cat spots. Deterministic; --check compares bytes.
"""
import io, os, sys, hashlib

OUT = sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else "public/rooms/hq/seasonal"
CHECK = "--check" in sys.argv

def C(h):
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), 255)

# Palette: weathered SotN ramps, tinted outlines (#0B0D14..#1A2030 family),
# no #FFFFFF / #000000, nothing brighter than #FDFBF7.
P = {k: C(v) for k, v in {
    "ink": "14101f", "ink2": "1c1830",
    # cord / twine
    "cord": "3a2a22", "cord_hi": "5a4434",
    # gold (New Year)
    "g_dk": "6e4a1a", "g_md": "a87a2a", "g_lt": "d8aa48", "g_hi": "f2d888",
    "g_off": "4a3214", "g_dim": "8a6222",
    # silver
    "s_dk": "4a4e66", "s_md": "7a8098", "s_lt": "aab0c4", "s_hi": "d6d8e2",
    "s_off": "34384c", "s_dim": "626880",
    # midnight blue
    "b_dk": "1a2448", "b_md": "2c3e78", "b_lt": "4660a4", "b_hi": "7a90cc",
    "b_off": "141a34", "b_dim": "243464",
    # red / rose (Valentine)
    "r_dk": "5e1a2c", "r_md": "9a2a44", "r_lt": "c8445e", "r_hi": "e67a84",
    "r_off": "421222", "r_dim": "7c2238",
    # pink
    "p_dk": "7a3458", "p_md": "b4547e", "p_lt": "dc82a4", "p_hi": "f0b0c4",
    "p_off": "54243e", "p_dim": "96466a",
    # cream
    "c_dk": "8a7658", "c_md": "b8a480", "c_lt": "dccaa4", "c_hi": "f0e2c2",
    # green (St Patrick)
    "e_dk": "143a22", "e_md": "24622f", "e_lt": "3a8a42", "e_hi": "6cb85a",
    "e_off": "0f2a1a", "e_dim": "1d4e28",
    # shamrock light green
    "l_dk": "2a5a24", "l_md": "468a34", "l_lt": "6cb04a", "l_hi": "9ad06a",
    "l_off": "1e401a", "l_dim": "38702c",
    # orange (Irish tricolour bunting)
    "o_dk": "7a3c12", "o_md": "b8601e", "o_lt": "e0883a", "o_hi": "f2b466",
    "buckle": "d8aa48",
    "shadow": "1a1220",
    "pot": "2a2230", "pot_hi": "4a3e52", "pot_rim": "5e5068",
    "coin": "c89a3a", "coin_hi": "f0d27a", "coin_dk": "7a5a1e",
    "gl_dk": "2f6a2a",
    "gl_md": "4e9a3a",
    "gl_lt": "7cc856",
    "gl_hi": "b0e47e",
    "gl_off": "24501f",
    "gl_dim": "3c7e30",
    "cord_gar": "6e5236",
}.items()}

class Canvas:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.d = [[None] * w for _ in range(h)]
    def put(self, x, y, key):
        x, y = int(x), int(y)
        if 0 <= x < self.w and 0 <= y < self.h and key is not None:
            self.d[y][x] = key
    def get(self, x, y):
        if 0 <= x < self.w and 0 <= y < self.h:
            return self.d[y][x]
        return None
    def stamp(self, art, x0, y0, legend, flip=False):
        for j, row in enumerate(art):
            r = row[::-1] if flip else row
            for i, ch in enumerate(r):
                if ch != ".":
                    self.put(x0 + i, y0 + j, legend[ch])
    def image(self):
        from PIL import Image
        im = Image.new("RGBA", (self.w, self.h), (0, 0, 0, 0))
        px = im.load()
        for y in range(self.h):
            for x in range(self.w):
                k = self.d[y][x]
                if k is not None:
                    px[x, y] = P[k]
        return im

def curve_y(x, x0, x1, y_end, sag):
    t = (x - x0) / max(1, (x1 - x0))
    return y_end + sag * 4 * t * (1 - t)

FRAMES = ["a", "b", "c", "d"]

def ramp(kind, state):
    pre = {"gold": "g", "silver": "s", "blue": "b", "red": "r", "pink": "p", "green": "e", "lime": "l", "glime": "gl", "orange": "o", "cream": "c"}[kind]
    if state == "peak":
        return pre + "_hi", pre + "_lt", pre + "_md"
    if state == "fade":
        return pre + "_lt", pre + "_md", pre + "_dk"
    return pre + "_dim", pre + "_dk", pre + "_off"

def state_for(idx, frame, period=4):
    d = (frame - idx) % period
    return "peak" if d == 0 else ("fade" if d == 1 else "rest")

# ----------------------------------------------------------------- bunting
def bunting(cv, spans, colors, frame, pitch=9):
    """Triangular pennants hanging from a sagging cord, staggered twinkle."""
    n = 0
    for (x0, x1, ye, sag) in spans:
        for x in range(x0, x1 + 1):
            y = round(curve_y(x, x0, x1, ye, sag))
            cv.put(x, y, "cord")
        cv.put(x0, ye - 1, "cord_hi"); cv.put(x1, ye - 1, "cord_hi")
        x = x0 + 3
        while x + 6 <= x1 - 1:
            top = round(curve_y(x + 3, x0, x1, ye, sag)) + 1
            kind = colors[n % len(colors)]
            hi, lt, md = ramp(kind, state_for(n, frame))
            # 7-wide pennant, 6 rows: outline ink, lit left, shaded right
            rows = [7, 7, 5, 5, 3, 1]
            for j, wdt in enumerate(rows):
                sx = x + 3 - wdt // 2
                for i in range(wdt):
                    k = lt
                    if i == 0: k = hi
                    if i == wdt - 1: k = md
                    cv.put(sx + i, top + j, k)
            # tinted outline on both slopes + bottom tip
            for j, wdt in enumerate(rows):
                sx = x + 3 - wdt // 2
                if cv.get(sx - 1, top + j) is None: cv.put(sx - 1, top + j, "ink")
                if cv.get(sx + wdt, top + j) is None: cv.put(sx + wdt, top + j, "ink")
            cv.put(x + 3, top + len(rows), "ink")
            n += 1
            x += pitch

# ------------------------------------------------------------- garland
def heart_garland(cv, spans, frame):
    n = 0
    for (x0, x1, ye, sag) in spans:
        for x in range(x0, x1 + 1):
            cv.put(x, round(curve_y(x, x0, x1, ye, sag)), "cord")
        x = x0 + 3
        while x + 5 <= x1 - 1:
            top = round(curve_y(x + 2, x0, x1, ye, sag)) + 1
            kind = ["red", "pink", "red", "cream"][n % 4]
            if kind == "cream":
                hi, lt, md = "c_hi", "c_lt", "c_md"
            else:
                hi, lt, md = ramp(kind, state_for(n, frame))
            art = [".oo.oo.", "ohlorlo", "olllllr", ".olllr.", "..olr..", "...o..."]
            cv.stamp(art, x, top, {"o": "ink", "h": hi, "l": lt, "r": md})
            n += 1
            x += 8

def shamrock(cv, x, y, state="fade", small=False, kind="lime"):
    hi, lt, md = ramp(kind, state)
    if small:
        art = [".o.o.", "ohlho", ".olo.", "ololo", "..s.."]
    else:
        art = ["..oo.oo..", ".ohloOlo.", "ollllllro", ".ollllro.", "oollllloo", "ohlllllro", ".oololoo.", "...oso...", "....s...."]
    cv.stamp(art, x, y, {"o": "ink", "h": hi, "l": lt, "r": md, "O": lt, "s": "e_md"})

def shamrock_garland(cv, spans, frame):
    n = 0
    for (x0, x1, ye, sag) in spans:
        for x in range(x0, x1 + 1):
            cv.put(x, round(curve_y(x, x0, x1, ye, sag)), "cord_gar")
        x = x0 + 3
        while x + 6 <= x1 - 1:
            top = round(curve_y(x + 3, x0, x1, ye, sag)) + 1
            if n % 3 == 2:
                # small gold horseshoe between shamrocks
                art = [".ooo.", "ohglo", "ol.lo", "ol.lo", "og.ho", ".o.o."]
                cv.stamp(art, x + 1, top, {"o": "ink", "h": "g_hi", "g": "g_lt", "l": "g_md"})
            else:
                shamrock(cv, x, top, state_for(n, frame), small=True, kind="glime")
            n += 1
            x += 9

# ------------------------------------------------------------ props
def balloon(cv, x, y, kind, frame, idx, length=9):
    hi, lt, md = ramp(kind, state_for(idx, frame))
    art = ["..ooo..", ".ohhlo.", "ohlhllo", "ohlllrr", "ollllrr", ".olrrr.", ".olrrr.", "..olr..", "...o...", "...c...", "..c....", "...c...", "..c...."]
    cv.stamp(art, x, y, {"o": "ink", "h": hi, "l": lt, "r": md, "c": "cord_hi"})

def sparkle(cv, x, y, on, kind="gold"):
    cv.put(x, y, ("g_hi" if on else "g_dk") if kind == "gold" else ("s_hi" if on else "s_dk"))
    arm = ("g_lt" if on else "g_off") if kind == "gold" else ("s_lt" if on else "s_off")
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        cv.put(x + dx, y + dy, arm)

def gift(cv, x, y, body, ribbon):
    hi, lt, md = ramp(body, "fade")
    rh, rl, rm = ramp(ribbon, "fade")
    art = ["ooooooooo", "ohlllllro", "olllrllro", "orrrrrrro", "olllrllro", "olllrllro", "ommmrmmmo", "ooooooooo"]
    cv.stamp(art, x, y, {"o": "ink", "h": hi, "l": lt, "r": rl, "m": md})
    cv.stamp([".rr.rr.", "..r.r.."], x + 1, y - 2, {"r": rl})

def roses(cv, x, y):
    art = ["..oo.oo..", ".ohroppo.", ".olrorrh.", "..oppo...", "...ss....", ".ooooooo.", ".cchlllco", "..chllco.", "..clllro.", "...oooo.."]
    cv.stamp(art, x, y, {"o": "ink", "h": "r_hi", "r": "r_lt", "p": "p_lt", "s": "l_md", "c": "s_md", "l": "s_lt"})

def pot_of_gold(cv, x, y):
    art = ["...ccc.cc..", "..chchcchc.", ".oooooooooo", "oohllllllro", ".ohlllllr.", ".ollllllr.", ".ollllllr.", "..ollll r.", "..ooooooo."]
    art = [a.replace(" ", ".") for a in art]
    cv.stamp(art, x, y, {"o": "ink", "c": "coin", "h": "coin_hi", "l": "pot_hi", "r": "pot"})

# ------------------------------------------------------------ cat props
# Sitting cat props share the Santa hat anchor: top-left = Santa hat top-left
# + this offset (src/lib/seasonal.js SEASON_CAT_PROP).
SIT_PROPS = {
    "newyear": ([
        "....h....",
        "....o....",
        "...oho...",
        "...olo...",
        "..ohlro..",
        "..ollro..",
        ".ohlllro.",
        ".ollllro.",
        "ohlllllro",
        "ossssssso",
        ".ooooooo.",
    ], {"o": "ink", "h": "g_hi", "l": "b_lt", "r": "b_md", "s": "g_lt"}),
    "valentine": ([
        ".oo.oo.",
        "ohloopo",
        ".olplo.",
        "..opo..",
    ], {"o": "ink", "h": "r_hi", "l": "r_lt", "p": "p_lt"}),
    "patrick": ([
        "..ooooo..",
        "..ohleo..",
        "..ollro..",
        "..ooreo..",
        "..ollro..",
        "ooolllroo",
        "ohlllllro",
        ".ooooooo.",
    ], {"o": "ink", "h": "e_hi", "l": "e_lt", "r": "e_md", "e": "g_lt"}),
}
# Lying 3F start cat (head on the left, ears up): smaller props.
LIE_PROPS = {
    "newyear": ([
        "...h...",
        "...o...",
        "..oho..",
        "..olo..",
        ".ohlro.",
        ".olrro.",
        "ohlllro",
        "ossssso",
        ".ooooo.",
    ], {"o": "ink", "h": "g_hi", "l": "b_lt", "r": "b_md", "s": "g_lt"}),
    "valentine": ([
        ".oo.oo.",
        "ohloopo",
        ".olplo.",
        "..opo..",
    ], {"o": "ink", "h": "r_hi", "l": "r_lt", "p": "p_lt"}),
    "patrick": ([
        "..ooo..",
        "..ohlo.",
        "..olro.",
        "..ooro.",
        "ooolroo",
        "ohlllro",
        ".ooooo.",
    ], {"o": "ink", "h": "e_hi", "l": "e_lt", "r": "e_md", "o2": "ink"}),
}

def prop_canvas(spec):
    art, legend = spec
    cv = Canvas(max(len(r) for r in art), len(art))
    cv.stamp(art, 0, 0, legend)
    return cv

# ------------------------------------------------------------ rooms
# Garland spans: (x0, x1, y_end, sag) -- the same wall bands the December
# string lights use on the Lobby, 2F and B1, plus new bands on 5F and 3F.
SPANS = {
    "lobby": [(4, 124, 43, 6), (236, 309, 43, 6)],
    "2f": [(62, 150, 24, 5), (154, 244, 24, 5), (248, 322, 24, 5)],
    "b1": [(12, 86, 10, 4)],
    "5f": [(84, 148, 6, 3), (218, 286, 6, 3)],
    "3f": [(70, 160, 14, 5), (168, 258, 14, 5)],
}
SIZE = {"lobby": (360, 240), "2f": (360, 200), "b1": (360, 200), "5f": (360, 200), "3f": (360, 200)}

def room_overlay(season, room, frame):
    w, h = SIZE[room]
    cv = Canvas(w, h)
    spans = SPANS[room]
    if season == "newyear":
        bunting(cv, spans, ["gold", "silver", "blue", "gold", "blue", "silver"], frame)
    elif season == "valentine":
        heart_garland(cv, spans, frame)
    else:
        shamrock_garland(cv, spans, frame)
    props(cv, season, room, frame)
    return cv

def props(cv, season, room, frame):
    # Static holiday props standing on real surfaces (floors, bench top, desk);
    # only 1 px sparkles and balloon highlights twinkle with the frame.
    tw = lambda i: (frame - i) % 4 == 0
    if room == "lobby":
        if season == "newyear":
            # tied balloons standing on the lobby steps, left side
            balloon(cv, 8, 203, "gold", frame, 0)
            balloon(cv, 17, 194, "blue", frame, 1)
            balloon(cv, 26, 205, "silver", frame, 2)
            for i, (x, y) in enumerate([(44, 206), (60, 214), (330, 206), (344, 214)]):
                sparkle(cv, x, y, tw(i), "silver" if i % 2 else "gold")
        elif season == "valentine":
            roses(cv, 142, 115)          # on the reception desk, left of its monitor
            gift(cv, 14, 212, "red", "pink")
            balloon(cv, 332, 200, "red", frame, 0)
            balloon(cv, 342, 205, "pink", frame, 2)
        else:
            pot_of_gold(cv, 12, 216)
            shamrock(cv, 334, 208, state_for(1, frame))
    elif room == "2f":
        if season == "newyear":
            balloon(cv, 40, 171, "gold", frame, 0)
            balloon(cv, 49, 168, "silver", frame, 2)
            for i, (x, y) in enumerate([(330, 176), (344, 170)]):
                sparkle(cv, x, y, tw(i), "silver" if i % 2 else "gold")
        elif season == "valentine":
            gift(cv, 40, 176, "pink", "red")
            balloon(cv, 340, 171, "red", frame, 1)
        else:
            shamrock(cv, 40, 174, state_for(0, frame))
            pot_of_gold(cv, 336, 175)
    elif room == "b1":
        if season == "newyear":
            balloon(cv, 330, 171, "blue", frame, 1)
            balloon(cv, 340, 168, "gold", frame, 3)
            for i, (x, y) in enumerate([(318, 184), (24, 186)]):
                sparkle(cv, x, y, tw(i))
        elif season == "valentine":
            roses(cv, 334, 174)
        else:
            pot_of_gold(cv, 334, 175)
    elif room == "5f":
        if season == "newyear":
            balloon(cv, 14, 172, "gold", frame, 0)
            balloon(cv, 23, 169, "silver", frame, 2)
            for i, (x, y) in enumerate([(44, 184), (330, 184)]):
                sparkle(cv, x, y, tw(i))
        elif season == "valentine":
            gift(cv, 16, 176, "red", "pink")
        else:
            pot_of_gold(cv, 14, 176)
    elif room == "3f":
        if season == "newyear":
            balloon(cv, 226, 88, "gold", frame, 1)
            balloon(cv, 236, 86, "blue", frame, 3)
            for i, (x, y) in enumerate([(120, 96), (140, 100)]):
                sparkle(cv, x, y, tw(i))
        elif season == "valentine":
            roses(cv, 228, 91)
        else:
            pot_of_gold(cv, 228, 92)

SEASONS = ["newyear", "valentine", "patrick"]
ROOMS = ["lobby", "2f", "b1", "5f", "3f"]

def build():
    files = {}
    for s in SEASONS:
        for r in ROOMS:
            for fi, f in enumerate(FRAMES):
                files[f"{s}-{r}-{f}.png"] = room_overlay(s, r, fi).image()
        files[f"{s}-cat-sit.png"] = prop_canvas(SIT_PROPS[s]).image()
        files[f"{s}-cat-lie.png"] = prop_canvas(LIE_PROPS[s]).image()
    return files

def main():
    files = build()
    bad = 0
    os.makedirs(OUT, exist_ok=True)
    for name, im in sorted(files.items()):
        buf = io.BytesIO()
        im.save(buf, format="PNG", optimize=False)
        data = buf.getvalue()
        path = os.path.join(OUT, name)
        if CHECK:
            old = open(path, "rb").read() if os.path.exists(path) else b""
            if old != data:
                print("DIFF", name); bad += 1
        else:
            open(path, "wb").write(data)
    print(len(files), "files", "check", "FAIL" if bad else "OK" if CHECK else "written")
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
