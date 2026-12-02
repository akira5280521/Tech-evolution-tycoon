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
                small.save(path, optimize=True)
    print(f"{'would shrink' if args.check else 'shrank'} {changed}, left {kept} as they were", file=sys.stderr)


if __name__ == "__main__":
    main()
