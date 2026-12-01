#!/usr/bin/env python3
"""Shrink pixel-art icons back to the size they were drawn at.

The icons are drawn as small pixel art (most at 32x32) and saved enlarged to
1024x1024 with hard pixel edges. A phone unpacks every picture it shows at
full size, so a 1024x1024 icon takes 4 MB of memory however small it's drawn
on screen; the servers page alone needed about 276 MB. The game draws every
/icons/ picture with image-rendering: pixelated, so the small file looks
exactly the same.

For each PNG under the given folders (default: public/icons), this finds the
smallest size it is an exact nearest-neighbour enlargement of (16, 32, 64 or
128 px) and saves it at that size. A picture that isn't an exact enlargement
is left alone, so nothing is ever lost.

    python3 scripts/art/shrink_icons.py            # public/icons
    python3 scripts/art/shrink_icons.py --check    # list what would change
"""
import argparse
import os
import sys

from PIL import Image, ImageChops

SIZES = (16, 32, 64, 128)


def native_size(im):
    w, h = im.size
    for n in SIZES:
        if w % n or h % n or w // n != h // n or w <= n:
            continue
        k = w // n
        small = im.resize((n, h // k), Image.NEAREST)
        if ImageChops.difference(im, small.resize((w, h), Image.NEAREST)).getbbox() is None:
            return small
    return None


def save_small(im, path, **kw):
    """Save pixel art at the smallest size it is an exact enlargement of.

    Art scripts call this instead of saving an enlarged copy: the game draws
    icons and sprites with image-rendering: pixelated, so the small file looks
    the same at a fraction of the memory.
    """
    small = native_size(im.convert("RGBA")) if im.mode != "RGBA" else native_size(im)
    out = small.convert(im.mode) if small is not None else im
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
                small = native_size(im.convert("RGBA"))
                if small is None:
                    kept += 1
                    continue
                changed += 1
                if args.check:
                    print(f"{path}: {im.size[0]} -> {small.size[0]}")
                    continue
                if mode in ("RGB", "P", "L"):
                    small = small.convert(mode if mode != "P" else "RGBA")
                small.save(path, optimize=True)
    print(f"{'would shrink' if args.check else 'shrank'} {changed}, left {kept} as they were", file=sys.stderr)


if __name__ == "__main__":
    main()
