#!/usr/bin/env python3
"""Finds the lights drawn on the room sprites and writes src/lib/rooms/roomLeds.js (Dec 4, 2026).

The lights are drawn live on a small canvas over the still sprite (no new art for the machines): the
lit colour is the pixel the sprite already has, the dark colour is a dimmed copy of it. Blink patterns
come from src/lib/rooms/roomAnim.js. Run from the repo root, only Pillow needed:

  python3 scripts/art/room_leds.py            # write src/lib/rooms/roomLeds.js
  python3 scripts/art/room_leds.py --check    # exit 1 if the file differs

Kinds: S status (steady, rare drop-outs), L link (quick flicker), D drive activity (bursts),
H hard-disk light on a case (bursts with long gaps), P panel light (slow, calm).
"""
import sys
from collections import deque
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
PUB = ROOT / "public"
OUT = ROOT / "src/lib/rooms/roomLeds.js"
BG = (12, 12, 16)


def cls(r, g, b, a):
    if a < 200:
        return None
    if g >= 150 and r <= 130 and g - r >= 60 and b <= 170:
        return "green"
    if r >= 190 and 80 <= g <= 215 and b <= 100 and r - b >= 130:
        return "amber"
    if r >= 185 and g <= 75 and b <= 75:
        return "red"
    return None


def clusters(im):
    W, H = im.size
    px = im.load()
    lab = [[cls(*px[x, y]) for x in range(W)] for y in range(H)]
    seen = set()
    out = []
    for y in range(H):
        for x in range(W):
            c = lab[y][x]
            if not c or (x, y) in seen:
                continue
            q = deque([(x, y)])
            seen.add((x, y))
            pts = []
            while q:
                a, b = q.popleft()
                pts.append((a, b))
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    n = (a + dx, b + dy)
                    if 0 <= n[0] < W and 0 <= n[1] < H and n not in seen and lab[n[1]][n[0]] == c:
                        seen.add(n)
                        q.append(n)
            xs = [p[0] for p in pts]
            ys = [p[1] for p in pts]
            out.append(dict(x=min(xs), y=min(ys), w=max(xs) - min(xs) + 1, h=max(ys) - min(ys) + 1, c=c, n=len(pts), rgb=px[pts[0][0], pts[0][1]][:3]))
    return out


def hexc(c):
    return "#%02x%02x%02x" % tuple(c)


def dim(c, k=0.28):
    return tuple(int(c[i] * k + BG[i] * (1 - k) + 0.5) for i in range(3))


def site(e, kind, off=None):
    return [e["x"], e["y"], e["w"], e["h"], kind, hexc(e["rgb"]), hexc(off or dim(e["rgb"]))]


def detect_rack(path):
    """Single-pixel (or 2 px) lights only: a big bright area is a panel, not a lamp."""
    im = Image.open(path).convert("RGBA")
    cl = [e for e in clusters(im) if e["n"] <= 4 and e["w"] <= 3 and e["h"] <= 2 and e["c"] != "red"]
    rows = {}
    for e in cl:
        rows.setdefault(e["y"], []).append(e)
    sites = []
    for y in sorted(rows):
        row = sorted(rows[y], key=lambda e: e["x"])
        for i, e in enumerate(row):
            if len(row) > 1 and i == 0:
                kind = "S"                 # leftmost in its row = power / status
            elif e["c"] == "amber":
                kind = "D"
            else:
                kind = "L"
            sites.append(site(e, kind))
    return sites


def detect_case(path, which):
    im = Image.open(path).convert("RGBA")
    cl = [e for e in clusters(im) if e["n"] <= 6 and which(e, im.size)]
    return [site(e, "H") for e in sorted(cl, key=lambda e: (e["y"], e["x"]))]


def lower_left_green(e, size):
    return e["c"] == "green" and e["y"] > size[1] * 0.55 and e["x"] < size[0] * 0.5


def cray1_sites(path):
    """The dark plinth under each copper tower has a row of small vent dashes (grey 46,46,56 on 26,26,32).
    The lights (2x2 px) sit where the dashes are."""
    im = Image.open(path).convert("RGBA")
    px = im.load()
    sites = []
    y = 56
    x = 0
    run = None
    cols = [(110, 214, 122), (238, 176, 62), (110, 214, 122), (238, 176, 62), (110, 214, 122), (238, 176, 62)]
    found = []
    for x in range(im.width):
        if px[x, y][:3] == (46, 46, 56):
            if run is None:
                run = [x, x]
            run[1] = x
        else:
            if run:
                found.append(tuple(run))
            run = None
    for i, (x0, x1) in enumerate(found):
        c = cols[i % len(cols)]
        sites.append([x0, y - 1, x1 - x0 + 1, 2, "P", hexc(c), hexc((44, 44, 54))])
    return sites


def xmp_sites(path):
    """One light under every tower panel, on the 2 px dark strip where the tower meets the bench (rows 48-49)."""
    im = Image.open(path).convert("RGBA")
    px = im.load()
    y = 40
    seam = (44, 44, 54)
    runs = []
    start = None
    for x in range(im.width):
        inside = px[x, y][:3] not in (seam, (0, 0, 0), (16, 14, 22)) and px[x, y][3] > 0
        if inside and start is None:
            start = x
        if not inside and start is not None:
            runs.append((start, x - 1, None))
            start = None
    panels = [r for r in runs if r[1] - r[0] + 1 >= 4]
    cols = [(110, 214, 122), (238, 176, 62), (110, 214, 122), (238, 176, 62), (110, 214, 122), (238, 176, 62), (110, 214, 122)]
    sites = []
    for i, (x0, x1, _) in enumerate(panels):
        cx = (x0 + x1) // 2
        sites.append([cx - 1, 48, 2, 2, "P", hexc(cols[i % len(cols)]), hexc((44, 44, 54))])
    return sites


def build():
    S = PUB / "rooms/servers/sprites"
    B = PUB / "rooms/bench/sprites"
    table = {}
    for n in ("rack1", "rack2u", "rack4", "altra", "bladeB2", "calx", "towerT4", "alpha8400", "e10k", "origin2000", "l-synoptix", "l-cat5000", "l-cat6500"):
        table[f"/rooms/servers/sprites/{n}"] = detect_rack(S / f"{n}.png")
    table["/rooms/servers/sprites/cray1"] = cray1_sites(S / "cray1.png")
    table["/rooms/servers/sprites/xmp"] = xmp_sites(S / "xmp.png")
    # Case hard-disk lights: the one small green lamp low on the left of the front.
    for p in sorted((B / "cases").glob("*.png")):
        if p.stem.endswith("-strip"):
            continue
        sites = detect_case(p, lower_left_green)
        if p.stem == "h440":
            sites = [s for s in sites if s[5] == "#" + "%02x%02x%02x" % tuple(Image.open(p).convert("RGBA").getpixel((s[0], s[1]))[:3])][:1]
        if p.stem == "attower":
            im = Image.open(p).convert("RGBA")
            sites = [[7, 57, 2, 1, "H", hexc(im.getpixel((7, 57))[:3]), hexc(dim(im.getpixel((7, 57))[:3]))]]
        if sites:
            table[f"/rooms/bench/sprites/cases/{p.stem}"] = sites[:1]
    for n, pick in (("case-atdesk-open", lambda e, s: e["c"] == "green"), ("case-babyat", lower_left_green_any), ("case-atdesk-closed", lower_left_green_any)):
        sites = detect_case(B / f"{n}.png", pick)
        if sites:
            table[f"/rooms/bench/sprites/{n}"] = sites[:1]
    # case-mid (the open tower): the green power lamp stays lit, the red lamp under it is the hard-disk light.
    im = Image.open(B / "case-mid.png").convert("RGBA")
    table["/rooms/bench/sprites/case-mid"] = [
        [84, 50, 1, 1, "S", hexc(im.getpixel((84, 50))[:3]), hexc(dim(im.getpixel((84, 50))[:3]))],
        [84, 52, 1, 1, "H", hexc(im.getpixel((84, 52))[:3]), hexc(dim(im.getpixel((84, 52))[:3]))],
    ]
    return table


def lower_left_green_any(e, size):
    return e["c"] == "green" and e["y"] > size[1] * 0.4


def render(table):
    lines = [
        "// GENERATED by scripts/art/room_leds.py (Dec 4, 2026). Do not edit by hand; rerun the script.",
        "// The lights drawn on the room sprites: [x, y, w, h, kind, lit colour, dark colour] in sprite pixels.",
        "// S status, L link, D drive activity, H case hard-disk light, P panel light (see lib/rooms/roomAnim.js).",
        "export const LED_SITES = {",
    ]
    for k in sorted(table):
        lines.append(f'  "{k}": [')
        for s in table[k]:
            lines.append("    " + str(s).replace("'", '"') + ",")
        lines.append("  ],")
    lines.append("};")
    return "\n".join(lines) + "\n"


def main():
    text = render(build())
    if "--check" in sys.argv:
        if not OUT.exists() or OUT.read_text() != text:
            print("DIFFERS", OUT.relative_to(ROOT))
            sys.exit(1)
        return
    OUT.write_text(text)
    t = build()
    print(OUT.relative_to(ROOT), {k.split("/")[-1]: len(v) for k, v in t.items()})


if __name__ == "__main__":
    main()
