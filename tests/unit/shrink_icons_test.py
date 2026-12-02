#!/usr/bin/env python3
"""Exactness checks for scripts/art/shrink_icons.py.

An opaque 128-native picture must not come out at 16. A picture that is not
an exact nearest-neighbour enlargement must stay as it is. save_small() uses
the same native_size() check.
"""
import os
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "art"))
import shrink_icons  # noqa: E402


def _enlarge(im, size=1024):
    return im.resize((size, size), Image.NEAREST)


class NativeSizeTests(unittest.TestCase):
    def test_opaque_128_native_is_not_shrunk_to_16(self):
        src = Image.new("RGB", (128, 128), (20, 10, 40))
        # Detail that sits off the 16- and 32-pixel grids, so a 16px
        # nearest-neighbour shrink would drop it.
        src.putpixel((17, 19), (255, 180, 0))
        src.putpixel((50, 51), (0, 220, 80))
        big = _enlarge(src)
        small = shrink_icons.native_size(big)
        self.assertIsNotNone(small)
        self.assertEqual(small.size, (128, 128))
        self.assertEqual(small.convert("RGB").getpixel((17, 19)), (255, 180, 0))

        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "filament.png")
            out = shrink_icons.save_small(big, path)
            self.assertEqual(out.size, (128, 128), "save_small must use the fixed native_size()")
            with Image.open(path) as saved:
                self.assertEqual(saved.size, (128, 128))

    def test_non_exact_image_stays_untouched(self):
        im = Image.new("RGB", (1024, 1024), (10, 10, 10))
        # One off-grid pixel so 16, 32, 64 and 128 are all inexact.
        im.putpixel((3, 5), (255, 0, 0))
        self.assertIsNone(shrink_icons.native_size(im))

        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "odd.png")
            im.save(path, "PNG")
            out = shrink_icons.save_small(im, path)
            self.assertEqual(out.size, (1024, 1024))
            saved = Image.open(path)
            self.assertEqual(saved.size, (1024, 1024))
            self.assertEqual(saved.getpixel((3, 5)), (255, 0, 0))

    def test_true_16_native_still_shrinks_to_16(self):
        src = Image.new("RGB", (16, 16), (0, 0, 0))
        src.putpixel((4, 4), (255, 255, 0))
        small = shrink_icons.native_size(_enlarge(src))
        self.assertIsNotNone(small)
        self.assertEqual(small.size, (16, 16))

    def test_alpha_difference_is_included(self):
        # Same RGB in every 2x2, but alpha differs, so 16 would be wrong.
        src = Image.new("RGBA", (32, 32), (200, 40, 40, 255))
        src.putpixel((1, 1), (200, 40, 40, 80))
        small = shrink_icons.native_size(_enlarge(src))
        self.assertIsNotNone(small)
        self.assertEqual(small.size, (32, 32))
        self.assertEqual(small.getpixel((1, 1))[3], 80)


if __name__ == "__main__":
    unittest.main()
