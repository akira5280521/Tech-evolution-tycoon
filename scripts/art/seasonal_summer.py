#!/usr/bin/env python3
"""July 4th / Summer HQ overlays (Q3 seasonal prep, draft).

Writes transparent RGBA overlay PNGs at the exact room sizes, matching the
December Christmas overlay layout (public/rooms/hq/xmas):
  summer-lobby-{a,b,c,d}.png  360x240   red/white/blue pennant bunting + sparkle
  summer-2f-{a,b,c,d}.png    360x200   bunting + flags + the 2F cat's Uncle Sam hat
  summer-b1-{a,b,c,d}.png    360x200   bunting + flags + the B1 cat's Uncle Sam hat
  summer-5f-{a,b,c,d}.png    360x200   bunting + the 5F cat's top hat + pinwheels
  summer-3f-{a,b,c,d}.png    360x200   bunting + pinwheels (bench cats are layers)
  summer-cat-hat.png         10x7      Uncle Sam top hat (sitting cats, layer)
  summer-cat-lie-hat.png     11x4      straw boater (3F lying starter cat, layer)
Frames a-d: a few fixed sparkle pixels twinkle in place (no panning). Frame a is
the still frame held for reduced motion / Room animations off.
Cat hats are anchored to src/lib/roomCast.js (0.5x, 25 px cat): hat top-left =
cat left + 2, cat top - 4 for the 10x7 top hat (brim on the same rows as the
6-row Santa hat's brim). Deterministic; --check compares committed PNGs.
"""
import io, os, sys, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(ROOT, "public", "rooms", "hq", "summer")

def C(h):
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), 255)

P = {
    "ink": C("1a1226"),       # tinted outline
    "cord": C("6e5236"),        # warm rope, matches the brightened St. Patrick's garland cord
    "cord_hi": C("8c6d4d"),
    "r_dk": C("6e1f28"), "r_md": C("a8323a"), "r_lt": C("c9484a"), "r_hi": C("d9605a"),
    "w_dk": C("9a8662"), "w_md": C("c9b58c"), "w_lt": C("e6d6ae"), "w_hi": C("f4e8c8"),
    "b_dk": C("2c3f80"), "b_md": C("4258a0"), "b_lt": C("5a72b8"), "b_hi": C("5a72b8"),
    "star": C("f4e8c8"),
    "gold": C("e8b84a"), "gold_hi": C("fbe6a0"), "gold_dk": C("9a6e22"),
    "wood": C("6a4424"), "wood_dk": C("3a2414"), "wood_lt": C("94642f"),
    "sp0": C("fff1c2"), "sp1": C("d9b46a"),
    "s_dk": C("8a6a2a"), "s_md": C("b8944a"), "s_lt": C("d8b86a"), "s_hi": C("ecd08a"),
    "band": C("2a3a78"),
}

class Cv:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.p = {}
    def put(self, x, y, key):
        x, y = int(x), int(y)
        if 0 <= x < self.w and 0 <= y < self.h:
            self.p[(x, y)] = P[key] if isinstance(key, str) else key
    def image(self):
        from PIL import Image
        im = Image.new("RGBA", (self.w, self.h), (0, 0, 0, 0))
        px = im.load()
        for (x, y), c in self.p.items():
            px[x, y] = c
        return im

def sag_y(x, x0, x1, y_end, sag):
    t = (x - x0) / max(1, (x1 - x0))
    return y_end + sag * 4 * t * (1 - t)

# Pennant: 7 wide x 9 tall triangle, lit top-left, shaded right, tinted outline.
PENNANT = [
    "ooooooo",
    "olmmmdo",
    ".olmmdo",
    ".olmmdo",
    "..olmdo",
    "..olmdo",
    "...odo.",
    "...odo.",
    "....o..",
]
# Small pennant for swags along bench / table lips: 5 wide x 6 tall.
SMALL = [
    "ooooo",
    "olmdo",
    ".omdo",
    ".omdo",
    "..od.",
    "..o..",
]
TONE = {
    "r": {"o": "ink", "l": "r_lt", "m": "r_md", "d": "r_dk"},
    "w": {"o": "w_dk", "l": "w_hi", "m": "w_lt", "d": "w_md"},
    "b": {"o": "ink", "l": "b_lt", "m": "b_md", "d": "b_dk"},
}
ORDER = ["r", "w", "b"]

def stamp(cv, x, y, art, tone):
    for r, row in enumerate(art):
        for c, ch in enumerate(row):
            if ch != ".":
                cv.put(x + c, y + r, tone[ch] if tone and ch in tone else ch)

def bunting(cv, spans, frame, phase=0, small=False):
    """spans: (x0, x1, y_end, sag). Pennants hang every 8 px (6 px small) along the cord."""
    sparkles = []
    k = phase
    art, pw, pitch = (SMALL, 5, 6) if small else (PENNANT, 7, 8)
    for (x0, x1, ye, sag) in spans:
        for x in range(x0, x1 + 1):
            y = int(round(sag_y(x, x0, x1, ye, sag)))
            cv.put(x, y, "cord")
            if (x - x0) % 6 == 0:
                cv.put(x, y - 1, "cord_hi")
        x = x0 + 2
        while x + pw <= x1 - 1:
            top = int(round(sag_y(x + pw // 2, x0, x1, ye, sag))) + 1
            tone = ORDER[k % 3]
            stamp(cv, x, top, art, TONE[tone])
            if tone == "b" and not small:
                cv.put(x + 3, top + 2, "star")
            if tone == "b" and small:
                cv.put(x + 2, top + 2, "star")
            sparkles.append((x + 1, top + 1, k))
            k += 1
            x += pitch
    # twinkle: each sparkle peaks on one frame of four, in place
    for (sx, sy, i) in sparkles:
        d = (frame - i) % 4
        if d == 0:
            cv.put(sx, sy, "sp0")
        elif d == 1 and i % 2 == 0:
            cv.put(sx, sy, "sp1")

# Small US flag on a pole, 13x9 incl. pole. Drawn as 7 stripes would be too
# fine; 5 stripes (red/white) with a blue canton reads at 1x.
def flag(cv, x, y, flip=False):
    rows = [
        "pBBBrrrrrrrr",
        "pBBwwwwwwwww",
        "pBBBrrrrrrrr",
        "pwwwwwwwwwww",
        "prrrrrrrrrrr",
        "p...........",
        "p...........",
        "p...........",
        "p...........",
    ]
    keys = {"p": "wood_lt", "B": "b_md", "r": "r_md", "w": "w_lt"}
    w = len(rows[0])
    for r, row in enumerate(rows):
        for c, ch in enumerate(row):
            if ch == ".":
                continue
            cc = (w - 1 - c) if flip else c
            key = keys[ch]
            if ch == "r" and r == 0:
                key = "r_lt"
            if ch == "B" and c == 0:
                key = "b_lt"
            cv.put(x + cc, y + r, key)
    # canton stars: two cream pixels
    for (sx, sy) in ((1, 0), (2, 2)):
        cc = (w - 1 - sx) if flip else sx
        cv.put(x + cc, y + sy, "star")
    # pole shade
    pc = (w - 1) if flip else 0
    for r in range(5, 9):
        cv.put(x + pc, y + r, "wood")
    # finial
    cv.put(x + pc, y - 1, "gold")

# Pinwheel on a stick: 7x7 wheel, 4 blades, turns by one step per frame (fixed centre).
WHEEL = [
    [
        "rr.....",
        "rrr.bb.",
        ".rr.bb.",
        "...o...",
        ".ww.yy.",
        ".ww.yyy",
        ".....yy",
    ],
    [
        ".....bb",
        ".rr.bbb",
        ".rr.bb.",
        "...o...",
        ".ww.yy.",
        "www.yy.",
        "ww.....",
    ],
    [
        "yy.....",
        "yyy.ww.",
        ".yy.ww.",
        "...o...",
        ".bb.rr.",
        ".bb.rrr",
        ".....rr",
    ],
    [
        ".....ww",
        ".yy.www",
        ".yy.ww.",
        "...o...",
        ".bb.rr.",
        "bbb.rr.",
        "bb.....",
    ],
]
WK = {"r": "r_lt", "b": "b_hi", "w": "w_lt", "y": "gold", "o": "gold_dk"}

def pinwheel(cv, x, y, frame, stick=6):
    stamp(cv, x, y, WHEEL[frame % 4], WK)
    for i in range(stick):
        cv.put(x + 3, y + 7 + i, "wood" if i % 2 else "wood_lt")

# Uncle Sam top hat, 10x7: blue crown with cream stars, red/cream band, cream brim.
TOP_HAT = [
    "..BBBBBB..",
    "..BBsBBB..",
    "..BBBBBB..",
    "..BsBBsB..",
    "..rwrwrw..",
    "wwwwwwwwww",
    ".wwwwwwcc.",
]
TK = {"B": "b_md", "s": "star", "r": "r_md", "w": "w_lt", "c": "w_dk"}
TOP_HAT_SIZE = (10, 7)

def top_hat(cv, x, y):
    # lit left column, shaded right column
    for r, row in enumerate(TOP_HAT):
        for c, ch in enumerate(row):
            if ch == ".":
                continue
            key = TK[ch]
            if ch == "B" and c == 2:
                key = "b_lt"
            if ch == "B" and c == 7:
                key = "b_dk"
            if ch == "w" and r == 6 and c >= 7:
                key = "w_md"
            cv.put(x + c, y + r, key)
    cv.put(x + 3, y, "b_hi")

# Straw boater for the lying starter cat, 11x4.
BOATER = [
    "...sssss...",
    "...sSsss...",
    "...bbbbb...",
    "sssssssssss",
]
BK = {"s": "s_md", "S": "s_hi", "b": "band"}

def boater(cv, x, y):
    for r, row in enumerate(BOATER):
        for c, ch in enumerate(row):
            if ch == ".":
                continue
            key = BK[ch]
            if ch == "s" and r == 3 and c >= 8:
                key = "s_dk"
            if ch == "s" and r == 0:
                key = "s_lt"
            cv.put(x + c, y + r, key)

# Hat anchors from src/lib/roomCast.js (catHatAt = cat left + 2, cat top - 3 for
# the 6-row Santa hat). The 7-row top hat starts one row higher so its brim
# lands on the same rows.
def top_hat_at(cat_x, cat_top):
    return cat_x + 2, cat_top - 4

ROOM_CAT_TOP = {"b1": (124, 156), "5f": (167, 136), "2f": (297, 143)}

LAYOUT = {
    # lobby: same upper wall bands as the Christmas strings (left of the sign,
    # right of the sign), visible in the resting 200-row lobby window (rows 40+).
    "lobby": {"size": (360, 240), "spans": [(4, 124, 43, 6), (236, 309, 43, 6)], "flags": [], "pins": []},
    # 2F: upper wall band under the fluorescents (as the Christmas strings) plus
    # the Option B mini-light line along the front lip of the bench (rows ~131),
    # which stays inside the phone-crop rows 76-167.
    "2f": {"size": (360, 200), "spans": [(62, 150, 24, 4), (154, 244, 24, 4), (248, 322, 24, 4),
                                         ], "flags": [], "pins": [],
                "swags": [(76, 140, 134, 1), (150, 214, 134, 1), (222, 290, 134, 1)]},
    # B1: wall under the top beam, left of the bookcase, plus bunting along the
    # front edge of the display-case table (rows ~124), inside the phone crop.
    "b1": {"size": (360, 200), "spans": [(12, 86, 10, 3), (137, 197, 124, 1)], "flags": [], "pins": []},
    # 5F: bunting swagged across the three windows, below the HQ banner crop top (~row 70).
    "5f": {"size": (360, 200), "spans": [(70, 136, 75, 3), (140, 206, 75, 3), (214, 280, 75, 3)], "flags": [], "pins": [],
           },
    # 3F bench: bunting on the open brick wall between the pegboard and window.
    "3f": {"size": (360, 200), "spans": [(108, 180, 76, 4), (186, 262, 76, 4)], "flags": [], "pins": []},
}

def build(room, frame):
    L = LAYOUT[room]
    cv = Cv(*L["size"])
    bunting(cv, L["spans"], frame)
    bunting(cv, L.get("swags", []), frame, phase=1, small=True)
    for (x, y, flip) in L["flags"]:
        flag(cv, x, y, flip)
    for (x, y, stick) in L["pins"]:
        pinwheel(cv, x, y, frame, stick)
    if room in ROOM_CAT_TOP:
        cx, ct = ROOM_CAT_TOP[room]
        top_hat(cv, *top_hat_at(cx, ct))
    return cv.image()

def png_bytes(im):
    b = io.BytesIO()
    im.save(b, format="PNG", optimize=False)
    return b.getvalue()

def outputs():
    out = {}
    for room in ("lobby", "2f", "b1", "5f", "3f"):
        for i, f in enumerate("abcd"):
            out[f"summer-{room}-{f}.png"] = png_bytes(build(room, i))
    cv = Cv(*TOP_HAT_SIZE)
    top_hat(cv, 0, 0)
    out["summer-cat-hat.png"] = png_bytes(cv.image())
    cv = Cv(11, 4)
    boater(cv, 0, 0)
    out["summer-cat-lie-hat.png"] = png_bytes(cv.image())
    return out

def main():
    check = "--check" in sys.argv
    bad = 0
    os.makedirs(OUT, exist_ok=True)
    for name, data in outputs().items():
        path = os.path.join(OUT, name)
        if check:
            if not os.path.exists(path) or open(path, "rb").read() != data:
                print("DIFF", name)
                bad += 1
        else:
            open(path, "wb").write(data)
        print(hashlib.sha256(data).hexdigest()[:16], name)
    if check and bad:
        sys.exit(1)

if __name__ == "__main__":
    main()
