#!/usr/bin/env python3
"""Shrink pixel-art icons back to the size they were drawn at.

The icons are drawn as small pixel art (most at 128x128, some at 16/32/64)
and were often saved enlarged to 1024x1024 with hard pixel edges. A phone
unpacks every picture it shows at full size, so a 1024x1024 icon takes 4 MB
of memory however small it's drawn on screen. The game draws every /icons/
picture with image-rendering: pixelated, so the small file looks the same.

For each PNG under the given folders (default: public/icons), this finds the
smallest size it is an exact nearest-neighbour enlargement of (16, 32, 64 or
128 px) and saves it at that size. A picture that isn't an exact enlargement
is left alone, so nothing is ever lost.

    python3 scripts/art/shrink_icons.py            # public/icons
    python3 scripts/art/shrink_icons.py --check    # list what would change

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
import argparse
import os
import sys

from PIL import Image

SIZES = (16, 32, 64, 128)


def _same_rgba(a, b):
    """True if a and b have the same RGB and alpha bytes.

    Do not use Image.getbbox() on an RGBA ImageChops.difference: that
    bounding box looks at the alpha channel only, so two fully opaque
    pictures with different colors look identical (PR #160 shrank 128-native
    icons to 16px).
    """
    a = a.convert("RGBA")
    b = b.convert("RGBA")
    return a.size == b.size and a.tobytes() == b.tobytes()


def native_size(im):
    w, h = im.size
    rgba = im.convert("RGBA")
    for n in SIZES:
        if w % n or h % n or w // n != h // n or w <= n:
            continue
        k = w // n
        small = rgba.resize((n, h // k), Image.NEAREST)
        if _same_rgba(rgba, small.resize((w, h), Image.NEAREST)):
            return small
    return None


def save_small(im, path, **kw):
    """Save pixel art at the smallest size it is an exact enlargement of.

    Art scripts call this instead of saving an enlarged copy: the game draws
    icons and sprites with image-rendering: pixelated, so the small file looks
    the same at a fraction of the memory. Uses native_size(), so the
    exactness check includes RGB and alpha (not alpha-only).
    """
    small = native_size(im)
    out = small.convert(im.mode) if small is not None else im
    from v5_lock import is_locked  # v5 SotN icons are locked (scripts/art/v5_locked_icons.txt)
    if is_locked(path):
        print("SKIP (v5 locked): %s" % path)
        return out
    out.save(path, "PNG", **kw)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folders", nargs="*", default=["public/icons"])
    ap.add_argument("--check", action="store_true", help="only list what would change")
    args = ap.parse_args()
    changed = kept = 0
    for folder in args.folders:
        for d, _, files in os.walk(folder):
            for f in sorted(files):
                if not f.endswith(".png"):
                    continue
                path = os.path.join(d, f)
                im = Image.open(path)
                mode = im.mode
                small = native_size(im)
                if small is None:
                    kept += 1
                    continue
                changed += 1
                if args.check:
                    print(f"{path}: {im.size[0]} -> {small.size[0]}")
                    continue
                if mode in ("RGB", "P", "L"):
                    small = small.convert(mode if mode != "P" else "RGBA")
                from v5_lock import is_locked  # v5 SotN icons are locked (scripts/art/v5_locked_icons.txt)
                if is_locked(path):
                    print("SKIP (v5 locked): %s" % path)
                    continue
                small.save(path, optimize=True)
    print(f"{'would shrink' if args.check else 'shrank'} {changed}, left {kept} as they were", file=sys.stderr)


if __name__ == "__main__":
    main()
