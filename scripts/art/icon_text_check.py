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
