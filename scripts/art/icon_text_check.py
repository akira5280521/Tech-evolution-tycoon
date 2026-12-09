"""Manual check for text baked into icons (owner, Dec 8, 2026).

Reads the words in every icon with OCR (tesseract) and reports:
- BLOCK: a real company name, or a near-copy of one (one or two letters off),
  that isn't a name the game itself shows. Fix before merging an icon PR.
- WARN: a real product line ("Radeon", "NVLink", "Blaster"). Those are queued
  for parody names (icon batch 3); new icons shouldn't add more.
- Everything else read (specs such as "DDR4", "8 GB") is listed with -v.

OCR is slow and noisy, so this is not part of CI: run it by hand before any PR
that adds or changes icons. A word the game already shows in a part or maker
name (src/lib/*.js) is treated as approved, so parody makers such as
"Atomari" or "Sunclare" pass, while "ATARI" baked into a picture does not.

Usage:
  python3 scripts/art/icon_text_check.py [paths or folders ...] [-v]
  (default: public/icons). Exit code 1 when anything is BLOCK.
Needs the tesseract binary on PATH.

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
import difflib
import glob
import os
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))

# Real computer and electronics companies (lower case). Add to this list
# rather than loosening the match.
COMPANIES = """
acer acorn amd amiga amstrad apple asus atari ati broadcom canon casio commodore compaq corsair creative
cyrix dell epson fujitsu gigabyte google hercules hitachi honeywell ibm intel iomega kaypro kingston lenovo
logitech matrox maxtor microsoft motorola msi nec nintendo nvidia olivetti osborne packard panasonic
philips qualcomm razer samsung seagate sega sinclair sony tandy toshiba wang xerox zilog cray burroughs
univac hewlett
""".split()
# Real product lines: allowed in names for now, queued for parody (batch 3).
PRODUCT_LINES = """
radeon geforce nvlink blaster pentium athlon ryzen xeon celeron thinkpad iphone ipad macintosh playstation
xbox voodoo epyc threadripper quadro titan intellimouse blackwidow deathadder mouseman
superlight crossfire crosshair nforce lanparty classified
""".split()


def game_words():
    """Words in the game's own strings: names it already shows were vetted by
    the parody-name rules and tests."""
    words = set()
    for p in glob.glob(os.path.join(ROOT, "src", "lib", "*.js")):
        with open(p, encoding="utf-8") as f:
            for s in re.findall(r'"([^"\n]{2,120})"', f.read()):
                if s == s.lower():
                    continue        # ids and keys ("atari", "tape-atari"), not names players see
                words.update(w.lower() for w in re.findall(r"[A-Za-z]{3,}", s))
    return words


def near(word, target):
    # four letters or fewer: OCR noise matches too much ("acon" from an
    # abstract pattern reads as "acorn"), so only an exact hit counts
    if len(word) < 5 or len(target) < 4:
        return word == target
    return word == target or difflib.SequenceMatcher(None, word, target).ratio() >= 0.8


def read_words(path, tmp):
    im = Image.open(path).convert("RGBA")
    bg = Image.new("RGBA", im.size, (13, 14, 32, 255))
    bg.alpha_composite(im)
    g = bg.convert("L").resize((im.width * 6, im.height * 6), Image.NEAREST).point(lambda v: 0 if v > 150 else 255)
    out = os.path.join(tmp, os.path.basename(path))
    g.save(out)
    text = subprocess.run(["tesseract", out, "-", "--psm", "11"], capture_output=True, text=True).stdout
    return [w for w in re.findall(r"[A-Za-z0-9]+", text) if sum(c.isalpha() for c in w) >= 3]


def main(argv):
    verbose = "-v" in argv
    args = [a for a in argv if a != "-v"] or [os.path.join(ROOT, "public", "icons")]
    if not shutil.which("tesseract"):
        print("icon_text_check: tesseract is not installed; nothing checked.")
        return 2
    files = []
    for a in args:
        files += sorted(glob.glob(os.path.join(a, "**", "*.png"), recursive=True)) if os.path.isdir(a) else [a]
    known = game_words()
    blocks, warns = [], []
    with tempfile.TemporaryDirectory() as tmp, ThreadPoolExecutor(8) as ex:
        results = list(ex.map(lambda p: (p, read_words(p, tmp)), files))
    for path, words in results:
        rel = os.path.relpath(path, ROOT)
        for w in words:
            lw = re.sub(r"[^a-z]", "", w.lower())
            hit = next((c for c in COMPANIES if near(lw, c)), None)
            # OCR often splits a word ("Inte" from "IntelliMouse"): a piece of
            # a name the game shows counts as that name
            shown = lw in known or any(k.startswith(lw) for k in known if len(lw) >= 3)
            if hit and not shown:
                blocks.append((rel, w, hit))
            elif any(near(lw, p) for p in PRODUCT_LINES):
                warns.append((rel, w))
        if verbose and words:
            print(f"  {rel}: {' '.join(words)}")
    for rel, w, hit in blocks:
        print(f"BLOCK {rel}: '{w}' reads as the company '{hit}'")
    for rel, w in warns:
        print(f"WARN  {rel}: '{w}' is a real product line (queued for parody)")
    print(f"{len(files)} icons read: {len(blocks)} block, {len(warns)} warn")
    return 1 if blocks else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
