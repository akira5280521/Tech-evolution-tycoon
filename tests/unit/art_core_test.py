#!/usr/bin/env python3
"""Checks for the shared icon art pipeline (scripts/art/art_core.py and
scripts/art/import_raw.py): the locked palette, the canvas helpers, saving at
the drawn size, and the raw-picture importer. Everything is written to a temp
folder; nothing under public/ is touched."""
import itertools
import math
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
from PIL import Image, ImageDraw  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "art"))
import art_core  # noqa: E402
import import_raw  # noqa: E402
import shrink_icons  # noqa: E402
from art_core import GROUND, OUTLINE, PALETTE, RAMPS, PixelCanvas  # noqa: E402


class PaletteTests(unittest.TestCase):
    def test_32_distinct_colours_with_the_outline_and_ground(self):
        self.assertEqual(len(PALETTE), 32)
        self.assertEqual(len(set(PALETTE)), 32)
        self.assertEqual(OUTLINE, (0x14, 0x18, 0x24))
        self.assertIn(OUTLINE, PALETTE)
        self.assertIn(GROUND, PALETTE)

    def test_three_shades_per_material_dark_to_light(self):
        for name in ("pcb_green", "pcb_blue", "casing", "aluminum", "copper", "gold", "silicon"):
            self.assertIn(name, RAMPS)
        self.assertTrue(any(k.startswith("led_") for k in RAMPS))
        for name, ramp in RAMPS.items():
            self.assertEqual(len(ramp), 3, name)
            lum = [0.3 * r + 0.59 * g + 0.11 * b for r, g, b in ramp]
            self.assertEqual(lum, sorted(lum), f"{name} runs dark to light")

    def test_material_colours_are_told_apart(self):
        # Quantizing needs every material shade clearly distinct. The outline
        # and the ground are fixed and meant to sit close to each other.
        fixed = {OUTLINE, GROUND}
        worst = min(math.dist(art_core._LAB[a], art_core._LAB[b]) for a, b in itertools.combinations(PALETTE, 2) if not {a, b} <= fixed)
        self.assertGreaterEqual(worst, 9.0)

    def test_the_palette_is_locked(self):
        self.assertEqual(art_core.color("gold.light"), RAMPS["gold"][2])
        self.assertEqual(art_core.color("outline"), OUTLINE)
        with self.assertRaises(ValueError):
            art_core.color((255, 0, 255))
        with self.assertRaises(ValueError):
            art_core.color("chrome.mid")
        cv = PixelCanvas()
        with self.assertRaises(ValueError):
            cv.px(1, 1, (1, 2, 3))

    def test_quantize_maps_onto_the_palette(self):
        im = Image.new("RGBA", (8, 8), (250, 0, 250, 255))
        im.putpixel((0, 0), (0, 0, 0, 40))          # see-through stays empty
        q = art_core.quantize(im)
        self.assertEqual(q.getpixel((0, 0))[3], 0)
        colours = {c[:3] for _, c in q.getcolors() if c[3]}
        self.assertTrue(colours <= set(PALETTE) - {GROUND})


class CanvasTests(unittest.TestCase):
    def sample(self):
        cv = PixelCanvas()
        cv.draw_pcb(6, 14, 52, 34, "pcb_blue", seed=3)
        cv.draw_gold_pins(9, 48, 23, pitch=2, length=4)
        cv.draw_chip_die(12, 20, 14, 14)
        cv.draw_heatsink_fins(32, 18, 20, 12)
        cv.draw_fan(42, 38, 7, phase=0.25)
        cv.apply_outline()
        return cv

    def test_helpers_draw_only_palette_colours(self):
        cv = self.sample()
        self.assertTrue(cv.colours_used() <= set(PALETTE))
        self.assertIn(RAMPS["gold"][2], cv.colours_used())
        self.assertIn(RAMPS["silicon"][1], cv.colours_used())

    def test_the_drawing_is_repeatable(self):
        self.assertEqual(self.sample().im.tobytes(), self.sample().im.tobytes())

    def test_outline_wraps_the_drawing_and_nothing_else(self):
        cv = PixelCanvas(16, 16)
        cv.rect(5, 5, 4, 3, "copper.mid")
        cv.apply_outline()
        self.assertEqual(cv.get(4, 6), OUTLINE)       # left of it
        self.assertEqual(cv.get(9, 6), OUTLINE)       # right of it
        self.assertEqual(cv.get(6, 4), OUTLINE)       # above
        self.assertEqual(cv.get(6, 8), OUTLINE)       # below
        self.assertIsNone(cv.get(4, 4))               # corner left clean (4-neighbour)
        self.assertIsNone(cv.get(0, 0))
        self.assertEqual(cv.get(6, 6), RAMPS["copper"][1])

    def test_saved_at_the_drawn_size_not_enlarged(self):
        cv = self.sample()
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "icon.png"
            cv.save_icon(path)
            with Image.open(path) as saved:
                self.assertEqual(saved.size, (64, 64))
                self.assertIsNone(shrink_icons.native_size(saved), "not an exact enlargement")
                self.assertEqual(saved.getpixel((0, 0))[:3], GROUND)
        self.assertEqual(cv.to_display().size, (128, 128))
        self.assertEqual(cv.to_display().resize((64, 64), Image.Resampling.NEAREST).tobytes(), cv.to_image().tobytes())


class ImportTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def photo(self):
        """A photo-like card on a plain light sheet (no transparency)."""
        im = Image.new("RGB", (600, 400), (226, 226, 222))
        d = ImageDraw.Draw(im)
        for y in range(80, 330):
            d.line([(60, y), (540, y)], fill=(30, 100 + (y - 80) // 6, 60))
        d.rectangle([80, 330, 480, 350], fill=(214, 168, 60))
        path = self.dir / "card.png"
        im.save(path)
        return path

    def test_a_photo_becomes_a_64_icon_in_the_palette_with_an_outline(self):
        out = self.dir / "out"
        target, cv = import_raw.import_one(self.photo(), out)
        with Image.open(target) as f:
            im = f.convert("RGB")
        self.assertEqual(im.size, (64, 64))
        colours = {c for _, c in im.getcolors(4096)}
        self.assertTrue(colours <= set(PALETTE), colours - set(PALETTE))
        self.assertEqual(im.getpixel((0, 0)), GROUND, "the sheet behind the card is gone")
        self.assertIn(OUTLINE, colours)
        # The card is centred and fills the width, inside the 1 px border.
        cols = [x for x in range(64) if any(cv.get(x, y) for y in range(64))]
        self.assertEqual((cols[0], cols[-1]), (0, 63))
        inner = [x for x in range(64) if any(cv.get(x, y) not in (None, OUTLINE) for y in range(64))]
        self.assertEqual((inner[0], 63 - inner[-1]), (1, 1))

    def test_small_pixel_art_is_enlarged_by_whole_steps_and_stays_crisp(self):
        src = Image.new("RGBA", (10, 10), (0, 0, 0, 0))
        for x in range(10):
            for y in range(10):
                src.putpixel((x, y), (40, 112, 70, 255) if (x + y) % 2 else (206, 150, 52, 255))
        path = self.dir / "chip.png"
        src.save(path)
        _, cv = import_raw.import_one(path, self.dir / "out")
        # 10 px enlarged 6x = 60 px, centred, checkerboard kept exactly.
        self.assertEqual(cv.get(2, 2), cv.get(7, 7))
        self.assertNotEqual(cv.get(2, 2), cv.get(8, 2))

    def test_big_pixel_art_shrinks_to_flat_majority_colours(self):
        src = Image.new("RGBA", (200, 100), (0, 0, 0, 0))
        d = ImageDraw.Draw(src)
        d.rectangle([0, 0, 199, 99], fill=(34, 80, 142, 255))
        d.rectangle([100, 0, 199, 99], fill=(178, 96, 52, 255))
        path = self.dir / "two.png"
        src.save(path)
        _, cv = import_raw.import_one(path, self.dir / "out")
        inner = {cv.get(x, y) for y in range(20, 44) for x in range(2, 62)} - {None, OUTLINE}
        self.assertEqual(inner, {RAMPS["pcb_blue"][1], RAMPS["copper"][1]}, "no in-between shades")

    def test_never_replaces_an_icon_without_force(self):
        out = self.dir / "out"
        out.mkdir()
        (out / "card.png").write_bytes(b"keep me")
        with self.assertRaises(FileExistsError):
            import_raw.import_one(self.photo(), out)
        self.assertEqual((out / "card.png").read_bytes(), b"keep me")
        import_raw.import_one(self.photo(), out, force=True)
        with Image.open(out / "card.png") as im:
            self.assertEqual(im.size, (64, 64))

    def test_dry_run_and_name(self):
        out = self.dir / "out"
        target, _ = import_raw.import_one(self.photo(), out, name="gpu-x", dry_run=True)
        self.assertEqual(target.name, "gpu-x.png")
        self.assertFalse(target.exists())

    def test_an_empty_picture_is_refused(self):
        path = self.dir / "empty.png"
        Image.new("RGBA", (20, 20), (0, 0, 0, 0)).save(path)
        with self.assertRaises(ValueError):
            import_raw.import_one(path, self.dir / "out")

    def test_the_raw_folder_is_kept_out_of_git(self):
        rules = (ROOT / "scripts" / "art" / "raw" / ".gitignore").read_text()
        self.assertIn("*", rules.split())
        self.assertIn("!README.md", rules.split())


if __name__ == "__main__":
    os.chdir(ROOT)
    unittest.main(verbosity=1)
