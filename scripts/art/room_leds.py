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
# Explicit lamp sites (GD-54 rack art): scripts/art/leds/<id>.json = {"sprite": "/rooms/servers/sprites/<id>",
# "sites": [[x, y, w, h, kind, litHex, darkHex], ...]}. A file here replaces whatever the detectors below find
# (or register) for that sprite, so a new body sprite swaps its lamps by dropping its json in the folder.
EXPLICIT = ROOT / "scripts/art/leds"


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


def px_site(im, x, y, kind, w=1, h=1):
    c = im.getpixel((x, y))[:3]
    return [x, y, w, h, kind, hexc(c), hexc(dim(c))]


def net_sites(path, kinds):
    """Switch ports (GD-55): the lit port lights sit on one row right of the module block. Ethernet
    ports blink with traffic (L); InfiniBand ports are steady with a few busy ones (S, L)."""
    im = Image.open(path).convert("RGBA")
    px = im.load()
    pts = [(x, y) for y in range(im.height) for x in range(13, im.width)
           if px[x, y][3] > 200 and max(px[x, y][:3]) - min(px[x, y][:3]) > 90 and max(px[x, y][:3]) > 150]
    return [px_site(im, x, y, kinds[i % len(kinds)]) for i, (x, y) in enumerate(pts)]


# Storage room lights (GD-55): [x, y, kind] on the sprite, same place in every era group that has the part.
STORAGE_LEDS = {
    "ramac": [(19, 5, "S"), (28, 5, "D")],
    "disk3380": [(7, 7, "S"), (10, 7, "D")],
    "disk3390": [(7, 6, "S"), (10, 6, "D"), (13, 6, "L")],
    "nearline": [(23, 17, "S"), (25, 17, "D"), (27, 17, "L")],
    "faserver": [(13, 14, "S"), (24, 14, "D"), (13, 20, "S"), (24, 20, "D"), (13, 26, "S"), (24, 26, "D")],
    "thumper": [(x, 4, "D") for x in (4, 6, 8, 10, 13, 15, 17, 19, 22, 24, 26, 28)],
    "iodrive": [(31, 6, "D")],
}


def storage_sites():
    out = {}
    base = PUB / "rooms/servers-storage"
    for g in ("g1", "g2", "g3", "g4"):
        for part, pts in STORAGE_LEDS.items():
            f = base / g / f"{part}.png"
            if f.exists():
                im = Image.open(f).convert("RGBA")
                out[f"/rooms/servers-storage/{g}/{part}"] = [px_site(im, x, y, k) for x, y, k in pts]
    # nearline in the 1976-89 group also has two amber lamps up top
    f = base / "g2/nearline.png"
    im = Image.open(f).convert("RGBA")
    out["/rooms/servers-storage/g2/nearline"] = [px_site(im, 22, 9, "S"), px_site(im, 25, 9, "D")] + out["/rooms/servers-storage/g2/nearline"]
    return out


def explicit_sites():
    import json
    out = {}
    for f in sorted(EXPLICIT.glob("*.json")):
        d = json.loads(f.read_text())
        key = str(d["sprite"]).replace(".png", "")
        sites = [[int(a[0]), int(a[1]), int(a[2]), int(a[3]), str(a[4]), str(a[5]), str(a[6])] for a in d["sites"]]
        out[key] = sites
    return out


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
    table["/rooms/servers/sprites/l-nexus5000"] = net_sites(S / "l-nexus5000.png", ["L"])
    for n in ("l-is4", "l-edr", "l-quantum"):
        table[f"/rooms/servers/sprites/{n}"] = net_sites(S / f"{n}.png", ["S", "S", "L"])
    # Fluorinert coolant unit: its green "running" lamp stays on.
    fl = Image.open(S / "fluorinert.png").convert("RGBA")
    g = [(x, y) for y in range(fl.height) for x in range(fl.width) if fl.getpixel((x, y))[1] > 180 and fl.getpixel((x, y))[0] < 100]
    table["/rooms/servers/sprites/fluorinert"] = [px_site(fl, g[0][0], g[0][1], "S")]
    table.update(storage_sites())
    table.update(explicit_sites())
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
