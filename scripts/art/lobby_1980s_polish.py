#!/usr/bin/env python3
"""1980s HQ lobby visual polish (Grok, Dec 23, 2026; Andrew's notes 8:52 PM MT).

Repaints three things in public/rooms/hq/lobby/lobby-1980s.png only:

  1. DIRECTORY board: the 7 floor labels (5F EXEC ... B2 WAREHOUSE) are
     repainted in brighter inks (codes #FF4FA8 -> #FF7CC6, names #E4ECFF ->
     #F5F9FF), the same 3x5 glyphs, with the names moved 1 px right so the
     floor codes and names separate more clearly. Letter pixels are cleared
     back to the board's own dark panel first (the panel dither hidden under
     the old strokes is restored from the same column's visible panel pixels).
  2. Reception desk computer: the compact 1980s all-in-one faced the player.
     It is redrawn as a rear / rear-side view (back panel with three vent
     rows, a port recess, shaded right side face) so its screen faces the
     receptionist behind the desk. Same footprint (x128-145, y98-114).
  3. Right-side potted palms: each frond pixel gains one pixel on its lower
     (shadow) side and the upper blade edges get the light green, so the
     crowns carry the lobby's pixel weight.

The desk cat box (x 165-184, rows 93-117) is never touched. The source is the
picture as committed at SOURCE, so the script can run again and is
deterministic.

  python3 scripts/art/lobby_1980s_polish.py          # write the PNG
  python3 scripts/art/lobby_1980s_polish.py --check  # fail if the PNG differs
"""
import io
import subprocess
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
TARGET = ROOT / "public/rooms/hq/lobby/lobby-1980s.png"
REL = "public/rooms/hq/lobby/lobby-1980s.png"
SOURCE = "5d6b26997f1d803f55b864ce206ed4b35a6eb5ea"


def hx(h):
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def source_image():
    data = subprocess.run(["git", "show", f"{SOURCE}:{REL}"], check=True, capture_output=True, cwd=ROOT).stdout
    return Image.open(io.BytesIO(data)).convert("RGB")


# ---------------------------------------------------------------- directory
BG, BG2 = hx("0d0b1e"), hx("1b1a36")
CODE_OLD, NAME_OLD = hx("ff4fa8"), hx("e4ecff")
CODE_NEW, NAME_NEW = hx("ff7cc6"), hx("f5f9ff")
LINES = [("5F", "EXEC"), ("4F", "MACHINES"), ("3F", "WORKBENCH"), ("2F", "R&D LAB"),
         ("1F", "MATERIALS"), ("B1", "ARCHIVES"), ("B2", "WAREHOUSE")]
# The board's own 3x5 font (scripts/art/lobby_directory.py), unchanged.
GLYPHS = {
    "1": [".#.", "##.", ".#.", ".#.", "###"], "2": ["##.", "..#", ".#.", "#..", "###"],
    "3": ["##.", "..#", ".#.", "..#", "##."], "4": ["#.#", "#.#", "###", "..#", "..#"],
    "5": ["###", "#..", "##.", "..#", "##."],
    "A": [".#.", "#.#", "###", "#.#", "#.#"], "B": ["##.", "#.#", "##.", "#.#", "##."],
    "C": [".##", "#..", "#..", "#..", ".##"], "D": ["##.", "#.#", "#.#", "#.#", "##."],
    "E": ["###", "#..", "##.", "#..", "###"], "F": ["###", "#..", "##.", "#..", "#.."],
    "H": ["#.#", "#.#", "###", "#.#", "#.#"], "I": ["###", ".#.", ".#.", ".#.", "###"],
    "K": ["#.#", "#.#", "##.", "#.#", "#.#"], "L": ["#..", "#..", "#..", "#..", "###"],
    "M": ["#.#", "###", "###", "#.#", "#.#"], "N": ["##.", "#.#", "#.#", "#.#", "#.#"],
    "O": [".#.", "#.#", "#.#", "#.#", ".#."], "R": ["##.", "#.#", "##.", "#.#", "#.#"],
    "S": [".##", "#..", ".#.", "..#", "##."], "T": ["###", ".#.", ".#.", ".#.", ".#."],
    "U": ["#.#", "#.#", "#.#", "#.#", "###"], "V": ["#.#", "#.#", "#.#", "#.#", ".#."],
    "W": ["#.#", "#.#", "###", "###", "#.#"],
    "X": ["#.#", "#.#", ".#.", "#.#", "#.#"], "&": [".#.", "#.#", ".#.", "#.#", ".##"],
}
CODE_X, NAME_X_OLD, NAME_X_NEW = 63, 73, 74
FIRST_Y, PITCH = 114, 6


def glyph_pixels(text, x0, y0):
    pts = set()
    x = x0
    for ch in text:
        if ch != " ":
            for dy, row in enumerate(GLYPHS[ch]):
                for dx, bit in enumerate(row):
                    if bit == "#":
                        pts.add((x + dx, y0 + dy))
        x += 4
    return pts


def repaint_directory(im):
    px = im.load()
    old = set()
    for i, (code, name) in enumerate(LINES):
        y = FIRST_Y + i * PITCH
        old |= glyph_pixels(code, CODE_X, y)
        old |= glyph_pixels(name, NAME_X_OLD, y)
    for p in old:
        assert px[p] in (CODE_OLD, NAME_OLD), f"unexpected pixel at {p}: {px[p]}"
    # clear old strokes to the panel, then restore dither specks hidden under them
    for p in old:
        px[p] = BG
    for (x, y) in sorted(old):
        cand = [px[x, yy] for yy in range(113, 156)
                if (yy - y) % 2 == 0 and (x, yy) not in old and px[x, yy] in (BG, BG2)]
        if cand and cand.count(BG2) * 2 > len(cand):
            px[x, y] = BG2
    for i, (code, name) in enumerate(LINES):
        y = FIRST_Y + i * PITCH
        for p in glyph_pixels(code, CODE_X, y):
            px[p] = CODE_NEW
        for p in glyph_pixels(name, NAME_X_NEW, y):
            px[p] = NAME_NEW


# ---------------------------------------------------------------- reception CRT
CRT_PAL = {
    "K": hx("2b2018"), "W": hx("f3e3cf"), "L": hx("e7ce9f"), "M": hx("cdb488"),
    "S": hx("a9999e"), "V": hx("6a5a3b"), "R": hx("4a424b"),
}
# x128..145, y98..113. '.' keeps the existing pixel.
CRT_REAR = [
    "...KKKKKKKKKKKKKKK",
    "..KWWWWWWWWWWWLSSK",
    ".KWLLLLLLLLLLLLSSK",
    "KWLLLLLLLLLLLLLSSK",
    "KWLLLLLLLLLLLLLSSK",
    "KLLVVVVVVVVVVLLSSK",
    "KLLLLLLLLLLLLLLSSK",
    "KLLVVVVVVVVVVLLSSK",
    "KLLLLLLLLLLLLLLSSK",
    "KLLVVVVVVVVVVLLSSK",
    "KLLLLLLLLLLLLLLSSK",
    "KLLLLLLLLLRRRLLSSK",
    "KLMMMMMMMMMMMMMSSK",
    "KKKKKKKKKKKKKKKKKK",
    ".KKLLLLLLLLLLLLKK.",
    "..KKKKKKKKKKKKKK..",
]


def repaint_crt(im):
    px = im.load()
    for dy, row in enumerate(CRT_REAR):
        assert len(row) == 18
        for dx, ch in enumerate(row):
            if ch != ".":
                px[128 + dx, 98 + dy] = CRT_PAL[ch]


# ---------------------------------------------------------------- palms
G_DK, G_MD, G_LT, G_TEAL = hx("275a38"), hx("54aa54"), hx("9dd6ae"), hx("2a6d68")
GREENS = {G_DK, G_MD, G_LT, G_TEAL}
TRUNK = {hx("6a5a3b"), hx("3b2a2c"), hx("9a8a5a"), hx("9f8f60")}
PX0, PX1, PY0, PY1 = 314, 360, 60, 104


def thicken_palms(im):
    px = im.load()
    src = im.copy().load()

    def g(x, y):
        return 0 <= x < 360 and 0 <= y < 240 and src[x, y] in GREENS

    add = {}
    for y in range(PY0, PY1):
        for x in range(PX0, PX1):
            if not g(x, y):
                continue
            horiz = g(x - 1, y) or g(x + 1, y)
            vert = g(x, y - 1) or g(x, y + 1)
            cand = (x, y + 1) if (horiz or not vert) else (x + 1, y)
            cx, cy = cand
            if PY0 <= cy < PY1 and PX0 <= cx < PX1 and not g(cx, cy) and src[cx, cy] not in TRUNK:
                add.setdefault(cand, G_DK if src[x, y] in (G_DK, G_TEAL) else G_MD)
    for p, c in add.items():
        px[p] = c
    mid = im.copy().load()
    for y in range(PY0, PY1):
        for x in range(PX0, PX1):
            if mid[x, y] == G_MD and mid[x, y - 1] not in GREENS:
                px[x, y] = G_LT


def build():
    im = source_image()
    repaint_directory(im)
    repaint_crt(im)
    thicken_palms(im)
    return im


def main():
    im = build()
    if "--check" in sys.argv:
        cur = Image.open(TARGET).convert("RGB")
        ok = cur.size == im.size and cur.tobytes() == im.tobytes()
        print("lobby_1980s_polish:", "match" if ok else "DIFFERS")
        sys.exit(0 if ok else 1)
    im.save(TARGET)
    print("lobby_1980s_polish: wrote", TARGET)


if __name__ == "__main__":
    main()
