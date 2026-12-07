"""Repaint the directory board in the ten HQ lobby pictures (Dec 6, 2026).

The board lists the target HQ floors (src/lib/hqFloors.js, LOBBY_DIRECTORY
in src/lib/hqLobby.js):

    5F EXEC / 4F MACHINES / 3F WORKBENCH / 2F R&D LAB /
    1F MATERIALS / B1 ARCHIVES / B2 WAREHOUSE

Only the board changes. Everything else in each picture stays as drawn.
For each decade the script finds the board's own header and lines (template
matching with the board's 3x5 pixel font), rebuilds the line area from that
board's own backgrounds (the line band and the gap row, taken pixel by pixel
as the majority over its five old lines, so dithers and row stripes stay)
and its own text colours, and grows the board a few rows downward to fit
seven lines at a 6 px pitch (5 px glyphs, 1 px leading). Strict 1:1 grid:
every pixel written is a colour already in that picture.

Usage: python3 scripts/art/lobby_directory.py [in_dir] [out_dir]
"""
import sys
from collections import Counter
from PIL import Image

IN = sys.argv[1] if len(sys.argv) > 1 else "public/rooms/hq/lobby"
OUT = sys.argv[2] if len(sys.argv) > 2 else IN
DECADES = range(1930, 2030, 10)
NEW = [("5F", "EXEC"), ("4F", "MACHINES"), ("3F", "WORKBENCH"), ("2F", "R&D LAB"), ("1F", "MATERIALS"), ("B1", "ARCHIVES"), ("B2", "WAREHOUSE")]
OLD = [("4F", "BOARDROOM"), ("3F", "RD LAB"), ("2F", "HARDWARE"), ("G", "SHOP FLOOR"), ("B1", "ARCHIVES")]
PITCH = 6

# The boards' 3x5 font (read from the approved 1970s board), plus the six
# letters the new list needs: X N K U 5 &.
GLYPHS = {
    "1": [".#.", "##.", ".#.", ".#.", "###"], "2": ["##.", "..#", ".#.", "#..", "###"],
    "3": ["##.", "..#", ".#.", "..#", "##."], "4": ["#.#", "#.#", "###", "..#", "..#"],
    "5": ["###", "#..", "##.", "..#", "##."],
    "A": [".#.", "#.#", "###", "#.#", "#.#"], "B": ["##.", "#.#", "##.", "#.#", "##."],
    "C": [".##", "#..", "#..", "#..", ".##"], "D": ["##.", "#.#", "#.#", "#.#", "##."],
    "E": ["###", "#..", "##.", "#..", "###"], "F": ["###", "#..", "##.", "#..", "#.."],
    "G": [".##", "#..", "#.#", "#.#", ".##"], "H": ["#.#", "#.#", "###", "#.#", "#.#"],
    "I": ["###", ".#.", ".#.", ".#.", "###"], "K": ["#.#", "#.#", "##.", "#.#", "#.#"],
    "L": ["#..", "#..", "#..", "#..", "###"], "M": ["#.#", "###", "###", "#.#", "#.#"],
    "N": ["##.", "#.#", "#.#", "#.#", "#.#"], "O": [".#.", "#.#", "#.#", "#.#", ".#."],
    "P": ["##.", "#.#", "##.", "#..", "#.."], "R": ["##.", "#.#", "##.", "#.#", "#.#"],
    "S": [".##", "#..", ".#.", "..#", "##."], "T": ["###", ".#.", ".#.", ".#.", ".#."],
    "U": ["#.#", "#.#", "#.#", "#.#", "###"], "V": ["#.#", "#.#", "#.#", "#.#", ".#."],
    "W": ["#.#", "#.#", "###", "###", "#.#"], "X": ["#.#", "#.#", ".#.", "#.#", "#.#"],
    "Y": ["#.#", "#.#", ".#.", ".#.", ".#."], "&": [".#.", "#.#", ".#.", "#.#", ".##"],
}


def mask(text):
    on, off = [], []
    x = 0
    for ch in text:
        if ch != " ":
            for dy, row in enumerate(GLYPHS[ch]):
                for dx, bit in enumerate(row):
                    (on if bit == "#" else off).append((x + dx, dy))
        x += 4
    return on, off


def find(px, text, xs, ys):
    on, off = mask(text)
    best = None
    for y in ys:
        for x in xs:
            mode, n = Counter(px[x + a, y + b] for a, b in on).most_common(1)[0]
            bad = sum(1 for a, b in off if px[x + a, y + b] == mode)
            score = (n - bad) / len(on)
            if best is None or score > best[0]:
                best = (score, x, y, mode)
    return best


def repaint(path, out):
    im = Image.open(path).convert("RGB")
    px = im.load()
    W, H = im.size
    head = find(px, "DIRECTORY", range(55, 85), range(94, 115))
    c1 = find(px, "4F", range(55, 75), range(head[2] + 5, head[2] + 20))
    code_x, y1, code_col = c1[1], c1[2], c1[3]
    n1 = find(px, "BOARDROOM", range(code_x + 8, code_x + 16), range(y1 - 1, y1 + 2))
    name_x, name_col = n1[1], n1[3]
    tops = [find(px, code, range(code_x - 1, code_x + 2), range(y1 + i * 6, y1 + i * 9 + 1))[2] for i, (code, _) in enumerate(OLD)]
    tops[0] = y1
    old_pitch = tops[1] - tops[0]
    gap_rows = [t + 5 for t in tops[:-1]]

    # Inner panel columns: the gap row's own colours, from the code column out.
    gy = gap_rows[0]
    bgset = {px[x, y] for y in gap_rows for x in range(code_x, code_x + 40)}
    xi0 = code_x
    while px[xi0 - 1, gy] in bgset:
        xi0 -= 1
    xi1 = code_x + 40
    while px[xi1 + 1, gy] in bgset:
        xi1 += 1
    # Inner bottom: last row under the old last line that is still panel.
    yb = tops[-1] + 5
    while px[(xi0 + xi1) // 2, yb + 1] in bgset or px[xi0, yb + 1] in bgset:
        yb += 1

    # Every old letter pixel, and the ring around it (a drop shadow or
    # anti-glare edge some boards draw), so backgrounds are sampled only where
    # no letter ever was.
    letters = set()
    for (code, name), t in zip(OLD, tops):
        for text, x0 in ((code, code_x), (name, name_x)):
            on, _ = mask(text)
            letters.update((x0 + a, t + b) for a, b in on)

    # Drop shadow: the colour most often found one pixel down and right of a
    # letter where no letter is, if it is clearly one colour.
    shade = Counter(px[x + 1, y + 1] for x, y in letters if (x + 1, y + 1) not in letters)
    gap_colours = Counter(px[x, g] for g in gap_rows for x in range(xi0, xi1 + 1))
    shadow = None
    if shade:
        col, n = shade.most_common(1)[0]
        if n / sum(shade.values()) > 0.6 and gap_colours[col] / max(1, sum(gap_colours.values())) < 0.2:
            shadow = col
    # Without a shadow, every pixel that is not a letter is background (the
    # holes inside letters included, which keeps a colour block behind the
    # codes, as on the 1990s board).
    near = {(x + dx, y + dy) for x, y in letters for dx in (0, 1) for dy in (0, 1)} if shadow else letters

    def sample(rows, x):
        cs = [px[x, y] for y in rows if (x, y) not in near]
        return Counter(cs).most_common(1)[0][0] if cs else None

    def template(rows_for):
        out = []
        for dy, rows in enumerate(rows_for):
            line = [sample(rows, x) for x in range(xi0, xi1 + 1)]
            for j, c in enumerate(line):
                if c is None:
                    for k in range(2, 40, 2):  # same dither phase
                        for jj in (j - k, j + k):
                            if 0 <= jj < len(line) and line[jj] is not None and sample(rows, xi0 + jj) is not None:
                                line[j] = line[jj]
                                break
                        if line[j] is not None:
                            break
            out.append(line)
        return out

    # The old "G SHOP FLOOR" row is left out: one board (2020s) highlights it
    # as the floor you are on, which is not a background for the new lines.
    plain = [t for i, t in enumerate(tops) if OLD[i][0] != "G"]
    band = template([[t + dy for t in plain] for dy in range(5)])
    gap = template([[t + dy for t in tops[:-1] for dy in range(5, old_pitch)]])[0]

    start = tops[0] - (3 if old_pitch == 7 else 1)
    end = start + 7 * 5 + 6 * 1 - 1  # last glyph row
    grow = max(0, end + 1 - yb)
    # Move the board's bottom frame down by `grow` rows (the panel side
    # frames and the bottom rows, between the outer frame columns).
    xo0, xo1 = xi0 - 7, xi1 + 7
    frame_rows = 4
    block = [[px[x, y] for x in range(xo0, xo1 + 1)] for y in range(yb + 1, yb + 1 + frame_rows)]
    side = [[px[x, gy] for x in range(xo0, xi0)], [px[x, gy] for x in range(xi1 + 1, xo1 + 1)]]
    for i, row in enumerate(block):
        for j, c in enumerate(row):
            px[xo0 + j, yb + 1 + grow + i] = c
    for y in range(yb + 1, yb + 1 + grow):
        for j, c in enumerate(side[0]):
            px[xo0 + j, y] = c
        for j, c in enumerate(side[1]):
            px[xi1 + 1 + j, y] = c

    # Rebuild the line area: bands and gap rows, then the text.
    y = start
    for i in range(7):
        for dy in range(5):
            for j, c in enumerate(band[dy]):
                px[xi0 + j, y + dy] = c
        if i < 6:
            for j, c in enumerate(gap):
                px[xi0 + j, y + 5] = c
        y += PITCH
    for y in range(end + 1, yb + grow + 1):
        for j, c in enumerate(gap):
            px[xi0 + j, y] = c
    for i, (code, name) in enumerate(NEW):
        ty = start + i * PITCH
        for text, x0, col in ((code, code_x, code_col), (name, name_x, name_col)):
            on, _ = mask(text)
            pts = {(x0 + a, ty + b) for a, b in on}
            if shadow:
                for x, y in pts:
                    if (x + 1, y + 1) not in pts and xi0 <= x + 1 <= xi1:
                        px[x + 1, y + 1] = shadow
            for x, y in pts:
                px[x, y] = col
    im.save(out)
    return {"code": (code_x, code_col), "name": (name_x, name_col), "shadow": shadow, "inner": (xi0, xi1, yb), "start": start, "grow": grow}


if __name__ == "__main__":
    for d in DECADES:
        info = repaint(f"{IN}/lobby-{d}s.png", f"{OUT}/lobby-{d}s.png")
        print(d, info)
