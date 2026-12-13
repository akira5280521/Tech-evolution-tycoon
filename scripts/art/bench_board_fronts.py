#!/usr/bin/env python3
"""Cut each bench board out of its part icon for the PC Build Bench room.

A bench PC built on a whole-computer or bare board (the Altair, the Orchard I,
the PET...) has no case part, so the room drew an empty desk even with the PC
built and online (tester, Dec 9, 2026, Dec 1977 save). This keys the icon's
flat backdrop out, keeps the board and its own cast shadow, and halves it to
room size (the room is 360x200 units; a board comes out about 46 units
across, the size of the desk's tower cases). Each 2x2 block takes its most
common opaque colour (ties go to the darker), so no new colours are mixed and
the pixel art stays crisp.

The boards with a drawn front of their own (b-pm6100, b-imac in
CASE_FRONTS) are skipped. generic.png, cut from the Inland PC/AT board, is
the stand-in for a board whose icon isn't drawn yet.

Run from the repo root: python3 scripts/art/bench_board_fronts.py
Writes public/rooms/bench/sprites/boards/*.png and src/lib/rooms/benchBoards.js.

--- Master Art Rulebook v1 (owner, Dec 9, 2026): docs/art-rulebook.md
Every part icon drawn for the bench (CPUs, cards, storage, memory, sound,
networking, cooling, power, cases, boards) follows these rules, whoever
draws it: Claude, Cursor, Grok or a person. `scripts/art/rulebook_check.py`
checks the measurable ones on every top-down icon and that each art
script's header carries this rulebook word for word.

## 1. Canvas, framing and palette
- 128x128 PNG at native size (`save_small`; `shrink_icons.py --check` reports would shrink 0).
- Ground: part icons are drawn on the game's dark ground #0D0E20, as every shipped bench icon is; room layers and sprites are transparent PNG. (Dec 9: the owner's rulebook asked for transparent part icons; held until the owner confirms, because all 238 drawn icons and the game's tiles use the dark ground.)
- Landmarks inside the 17-110 safe zone; only pins, tags, bracket tabs and shadows may bleed to 14-114.
- Planar 90-degree top-down projection; a straight front or rear elevation only for case and PSU front-face icons.
- 48-64 colours per icon, never under 48.
- Highlights #FDFBF7 at most; no pure #FFFFFF anywhere.
- No baked-in text, model numbers, logos or faux lettering: `icon_text_check.py` reports 0 block, 0 warn.
- Every part reads cleanly at 64 px and in the 1.4x bench crop.
- Light: warm key light from the top left, cool rim and bounce on the lower right (SotN style, `retro-pixel-sprites`).

## 2. Scale and aspect ratio
- Expansion cards (graphics, network, sound, capture): about 2.0-2.3 to 1. Full-length cards about 88-93 px wide at y 40-86 (about 46 px tall); two-slot coolers y 38-88 (about 50 px); short or half-length cards about 64-72 px wide by 40-44 px tall.
- Memory sticks (SIMMs and DIMMs): slim horizontal sticks, scaled consistently across generations.
- Storage: 8-inch > 5.25-inch > 3.5-inch > compact. A 3.5-inch drive (d-ro352) stands about 14 px shorter than the 5.25-inch drives (d-st412, d-st225).
- External dongles and adapters: drawn to fill the safe zone so they read at 64 px (n-localtalk at about 84x62 px; owner, Dec 9), never larger than a full-length card.
- Capacity tiers of one family: the short low-capacity board is visibly shorter (m-cpq1 and m-cpq2 about 66 px wide; m-cpq4 and m-cpq8 about 88 px).
- CPUs and sockets: sizes follow the real packages (c-i7920's LGA1366 at about 88x86 is larger than LGA775 and LGA1156); look-alike parts get distinct silhouettes or palettes (c-1800x apart from c-a64, c-3950x apart from c-1100t, c-k6 apart from c-c6).

## 3. Gold edge connectors and pin placement
- Expansion cards: the steel rear I/O bracket on the left with the era's ports; gold bus fingers along the bottom edge laid out for the bus in benchParts.js: 8-bit ISA one coarse strip; 16-bit ISA two segments; VLB the 16-bit strip plus a fine extension; PCI set in from the bracket with its key near the back; AGP set further back with its key near the front; PCI Express x16 a short key tab and a long fine strip; PCI Express x1 the tab and a short strip. Auxiliary power plugs (white 4-pin, black 6- or 8-pin) on the top-right or end edge. S-100 and Apple II cards have no bracket and keep their own finger rows.
- Memory sticks: gold contacts along the bottom edge with the generation's keys: 30-pin SIMM no centre notch; 72-pin SIMM one off-centre notch; 168-pin SDRAM two notches; DDR, DDR2, DDR3 and DDR4 one notch each, placed per generation.
- CPUs: the gold pin-1 triangle in the top-left corner of every new lidded package (batch B on; the approved batch 1-5 and batch A CPUs stay as they are); legs even all round on DIP, PLCC and QFP; the true bare centre or capacitor island on packages shown pin or land side up.

## 4. Rollout and safeguards
- 5-category mixed batches, oldest release year first within each kind, nine of each kind, one 9-row proof sheet per kind, uploaded to Drive and sent for sign-off. Part C boards go in at their release years once CPUs and cards reach them.
- Approved icons are never changed without the owner's word. Re-running an art script must leave every approved icon byte-identical.
- Never re-run `icon_batch3b_cpus.py` over the top-down CPU icons.
- Art work never touches saves, save ids, save migrations, progression, economy, sell-back or offline math, or existing tests.
- No APK, AAB or release builds unless the owner asks.
- Phase 3 stays parked until the owner says "go ahead".

## 5. Reference verification (owner, Dec 9)
- Before drawing any new icon, check its real look against an actual hardware photo (TechPowerUp GPU Database, CPU-World, Wikimedia Commons, archival hardware photos): board and shroud colours, heatsink and spreader shape, bus connector keys and notches, power plug placement.
- Log the checked details (source and what it showed) in the icon's docstring and in the PR notes, and flag every part where retail variants differ or a layout choice had to be made.
- Icons stay pure pixel art drawn by hand in code: 48-64 colours, #FDFBF7 at most, no text, never traced from or downsampled from a photo.

## Known exceptions (approved before this rulebook)
- c-k5 (CPU batch 4, signed off Dec 9) has 44 colours. Left as approved; `rulebook_check.py` lists it.
--- end of rulebook
"""
import collections
import json
import os
import subprocess
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(__file__))
from shrink_icons import save_small  # noqa: E402

GROUND = {(13, 14, 32), (7, 8, 20)}
OUT = "public/rooms/bench/sprites/boards"
JS = "src/lib/rooms/benchBoards.js"
HAS_FRONT = {"b-pm6100", "b-imac"}
GENERIC = "b-at"


def boards():
    js = ('import("./src/lib/facilities.js").then(({ PARTS }) => console.log(JSON.stringify('
          'PARTS.filter((p) => p.kind === "board" && p.fits.includes("bench")).map((p) => [p.id, p.icon, !!p.iconSoon]))))')
    return json.loads(subprocess.run(["node", "-e", js], capture_output=True, text=True, check=True).stdout)


def cut(path):
    im = Image.open(path).convert("RGBA")
    w, h = im.size
    px = im.load()
    for y in range(h):
        for x in range(w):
            if px[x, y][:3] in GROUND:
                px[x, y] = (0, 0, 0, 0)
    # Keep only the largest connected piece (the board with its shadow):
    # older icons carry a name label under the board, and the room shows no
    # text (docs/game-rules.md).
    seen = set()
    best = []
    for sy in range(h):
        for sx in range(w):
            if (sx, sy) in seen or px[sx, sy][3] == 0:
                continue
            comp, stack = [], [(sx, sy)]
            seen.add((sx, sy))
            while stack:
                x, y = stack.pop()
                comp.append((x, y))
                for dx in (-1, 0, 1):
                    for dy in (-1, 0, 1):
                        nx, ny = x + dx, y + dy
                        if 0 <= nx < w and 0 <= ny < h and (nx, ny) not in seen and px[nx, ny][3] > 0:
                            seen.add((nx, ny))
                            stack.append((nx, ny))
            if len(comp) > len(best):
                best = comp
    keep = set(best)
    for y in range(h):
        for x in range(w):
            if (x, y) not in keep:
                px[x, y] = (0, 0, 0, 0)
    box = im.getchannel("A").getbbox()
    im = im.crop(box)
    w, h = im.size
    out = Image.new("RGBA", ((w + 1) // 2, (h + 1) // 2), (0, 0, 0, 0))
    src = im.load()
    dst = out.load()
    for y in range(0, h, 2):
        for x in range(0, w, 2):
            cols = [src[x + i, y + j] for j in (0, 1) for i in (0, 1) if x + i < w and y + j < h]
            solid = [c for c in cols if c[3] > 0]
            if len(solid) < 2:
                continue
            count = collections.Counter(solid)
            best = max(count.items(), key=lambda kv: (kv[1], -sum(kv[0][:3])))[0]
            dst[x // 2, y // 2] = best
    return out


def main():
    os.makedirs(OUT, exist_ok=True)
    sizes = {}
    for pid, icon, soon in boards():
        path = "public" + icon
        if pid in HAS_FRONT or soon or not os.path.exists(path):
            continue
        im = cut(path)
        save_small(im, f"{OUT}/{pid[2:]}.png")
        sizes[pid] = list(im.size)
    gen = cut(f"public/icons/bench/{GENERIC}.png")
    save_small(gen, f"{OUT}/generic.png")
    lines = [
        "// Generated by scripts/art/bench_board_fronts.py: [width, height] in room",
        "// units of each board cut from its icon, for the bench room's built-PC",
        "// slot (benchCases.js). Do not edit by hand.",
        f"export const BOARD_GENERIC = {json.dumps(list(gen.size))};",
        "export const BOARD_FRONTS = {",
    ]
    lines += [f'  "{k}": [{v[0]}, {v[1]}],' for k, v in sorted(sizes.items())]
    lines += ["};", ""]
    with open(JS, "w") as f:
        f.write("\n".join(lines))
    print(len(sizes), "boards; generic", gen.size)


if __name__ == "__main__":
    # The bench room sprites are cut from the part icons. Since the v5 hardware wiring (PR #244, Dec 13, 2026) the
    # icons are v5 SotN art, so a re-run would rewrite every sprite in public/rooms/bench/sprites/boards/ and src/lib/rooms/benchBoards.js.
    # Room art changes need Andrew's OK first: set ALLOW_ROOM_REGEN=1 to run on purpose.
    if os.environ.get("ALLOW_ROOM_REGEN") != "1":
        raise SystemExit("bench_board_fronts.py: refusing to rewrite the bench room sprites; set ALLOW_ROOM_REGEN=1 to run on purpose.")
    main()
