#!/usr/bin/env python3
"""Turn a raw picture into a game icon in the locked palette (Dec 5, 2026).

Drop a PNG into scripts/art/raw/ (pixel art from Resprite or another editor,
or a downscaled hardware photo) and run this. For each picture it:

  1. finds the object: the opaque pixels, or for a picture with no
     transparency, everything that isn't the flat background colour touching
     its edges
  2. trims to the object and scales it to fit inside the 64x64 grid with a
     1 px border for the outline (NEAREST for pixel art that is already
     small or an exact multiple, BOX averaging for photos and big pictures)
  3. centres it on the 64x64 canvas
  4. maps every colour onto PALETTE (scripts/art/art_core.py)
  5. adds the #141824 outline
  6. saves it at its drawn size on the icon ground, under public/icons/

It never overwrites an icon that is already there unless --force is given.

  python3 scripts/art/import_raw.py                      # every PNG in scripts/art/raw/
  python3 scripts/art/import_raw.py raw/gpu.png --out public/icons/parts --name raster9070
  python3 scripts/art/import_raw.py --dry-run            # report only, write nothing
  python3 scripts/art/import_raw.py --preview /tmp/prev  # also write 8x previews there
  python3 scripts/art/import_raw.py --style pixel        # force the flat, hard-edged shrink

Raw pictures stay out of git (scripts/art/raw/.gitignore): a hardware photo
is a reference, never shipped (docs/game-rules.md).
"""
import argparse
import sys
from collections import Counter, deque
from pathlib import Path

sys.dont_write_bytecode = True
from PIL import Image  # noqa: E402

ART_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(ART_DIR))
from art_core import LOGICAL, ROOT, PixelCanvas, preview, quantize  # noqa: E402

RAW_DIR = ART_DIR / "raw"
OUT_DIR = ROOT / "public" / "icons"
BORDER = 1            # room left on each side for the outline
BACKDROP_SHARE = 0.6  # share of the edge one colour must cover to count as the backdrop


def _close(a, b, tol):
    return all(abs(x - y) <= tol for x, y in zip(a[:3], b[:3]))


def cut_out(im, tol=24):
    """RGBA with the background made transparent.

    A picture with real transparency keeps it. Otherwise the most common
    colour on its border is taken as the backdrop and flood-filled away from
    the edges (within `tol` per channel), so a photo on a plain sheet or a
    sprite on a flat colour comes out on its own.
    """
    rgba = im.convert("RGBA")
    alpha = rgba.getchannel("A")
    if alpha.getextrema()[0] < 255:
        return rgba
    w, h = rgba.size
    px = rgba.load()
    border = [px[x, y] for x in range(w) for y in (0, h - 1)] + [px[x, y] for y in range(h) for x in (0, w - 1)]
    bg = Counter(p[:3] for p in border).most_common(1)[0][0]
    # Only a real backdrop: one colour (within tol) round most of the edge.
    # An object that fills its picture edge to edge keeps every pixel.
    if sum(_close(p, bg, tol) for p in border) < BACKDROP_SHARE * len(border):
        return rgba
    seen = bytearray(w * h)
    todo = deque((x, y) for x in range(w) for y in (0, h - 1))
    todo.extend((x, y) for y in range(h) for x in (0, w - 1))
    while todo:
        x, y = todo.popleft()
        if not (0 <= x < w and 0 <= y < h) or seen[y * w + x]:
            continue
        seen[y * w + x] = 1
        if not _close(px[x, y], bg, tol):
            continue
        px[x, y] = (0, 0, 0, 0)
        todo.extend(((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)))
    return rgba


def fit(im, box=LOGICAL - 2 * BORDER, style="auto"):
    """Trim to the object and scale it to fit a box x box square.

    Small pixel art is enlarged by a whole number with NEAREST (never blurred);
    an exact multiple of the target is reduced with NEAREST; anything else
    (photos, odd sizes) is averaged down with BOX, then quantize() snaps it to
    the palette.
    """
    bbox = im.getchannel("A").point(lambda a: 255 if a >= 128 else 0).getbbox()
    if not bbox:
        raise ValueError("nothing to import: the picture is empty after removing its background")
    obj = im.crop(bbox)
    w, h = obj.size
    if w <= box and h <= box:
        k = max(1, min(box // w, box // h))
        return obj.resize((w * k, h * k), Image.Resampling.NEAREST)
    scale = min(box / w, box / h)
    nw, nh = max(1, round(w * scale)), max(1, round(h * scale))
    exact = w % nw == 0 and h % nh == 0 and w // nw == h // nh
    if exact:
        return obj.resize((nw, nh), Image.Resampling.NEAREST)
    if style == "pixel" or (style == "auto" and is_pixel_art(obj)):
        return mode_downscale(obj, nw, nh)
    return obj.resize((nw, nh), Image.Resampling.BOX)


def is_pixel_art(im, max_colours=256):
    """Few flat colours (drawn pixel art) rather than a photo's smooth shading."""
    return im.convert("RGBA").getcolors(max_colours) is not None


def mode_downscale(im, nw, nh):
    """Shrink pixel art by giving each new pixel the most common palette colour
    of the area it covers. Averaging (BOX) blends neighbouring colours into
    in-between shades that the palette then scatters as noise; this keeps
    flat areas flat and edges hard."""
    src = quantize(im, keep_outline=True)
    sp = src.load()
    out = Image.new("RGBA", (nw, nh), (0, 0, 0, 0))
    op = out.load()
    for y in range(nh):
        y0, y1 = y * src.height // nh, max(y * src.height // nh + 1, (y + 1) * src.height // nh)
        for x in range(nw):
            x0, x1 = x * src.width // nw, max(x * src.width // nw + 1, (x + 1) * src.width // nw)
            votes = Counter(sp[i, j] for j in range(y0, y1) for i in range(x0, x1))
            opaque = sum(n for c, n in votes.items() if c[3])
            if opaque * 2 < (x1 - x0) * (y1 - y0):
                continue                     # mostly see-through: stays empty
            op[x, y] = max((c for c in votes if c[3]), key=lambda c: votes[c])
    return out


def to_canvas(im):
    """Centre a fitted, palette-mapped picture on a PixelCanvas and outline it."""
    cv = PixelCanvas(LOGICAL, LOGICAL)
    q = quantize(im, keep_outline=False)
    ox, oy = (LOGICAL - q.width) // 2, (LOGICAL - q.height) // 2
    qp = q.load()
    for y in range(q.height):
        for x in range(q.width):
            r, g, b, a = qp[x, y]
            if a:
                cv.px(ox + x, oy + y, (r, g, b))
    cv.apply_outline()
    return cv


def import_one(src, out_dir=OUT_DIR, name=None, force=False, dry_run=False, preview_dir=None, style="auto"):
    """Import one raw picture. Returns (output path, canvas)."""
    src = Path(src)
    target = Path(out_dir) / f"{name or src.stem}.png"
    if target.exists() and not force:
        raise FileExistsError(f"{target} already exists (use --force to replace it)")
    cv = to_canvas(fit(cut_out(Image.open(src)), style=style))
    if preview_dir:
        Path(preview_dir).mkdir(parents=True, exist_ok=True)
        preview(cv.to_image(), Path(preview_dir) / f"{target.stem}-preview.png")
    if not dry_run:
        cv.save_icon(target)
    return target, cv


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("files", nargs="*", help="raw PNGs (default: every PNG in scripts/art/raw/)")
    ap.add_argument("--out", default=str(OUT_DIR), help="folder for the icons (default public/icons)")
    ap.add_argument("--name", help="output file name without .png (one input only)")
    ap.add_argument("--force", action="store_true", help="replace an icon that already exists")
    ap.add_argument("--dry-run", action="store_true", help="process and report, write no icon")
    ap.add_argument("--preview", metavar="DIR", help="also write 8x previews into DIR")
    ap.add_argument("--style", choices=("auto", "pixel", "photo"), default="auto",
                    help="how to shrink a big picture: pixel = most common colour per area (flat, hard edges), "
                         "photo = averaged; auto picks pixel for pictures with 256 colours or fewer")
    args = ap.parse_args(argv)
    files = [Path(f) for f in args.files] or sorted(RAW_DIR.glob("*.png"))
    if not files:
        print(f"No PNGs to import. Put them in {RAW_DIR.relative_to(ROOT)}/ or name them.", file=sys.stderr)
        return 1
    if args.name and len(files) > 1:
        ap.error("--name works with one input file only")
    failed = 0
    for f in files:
        try:
            target, cv = import_one(f, args.out, args.name, args.force, args.dry_run, args.preview, args.style)
            verb = "would write" if args.dry_run else "wrote"
            print(f"{f.name}: {verb} {target.relative_to(ROOT) if target.is_relative_to(ROOT) else target} ({LOGICAL}x{LOGICAL}, {len(cv.colours_used())} colours)")
        except (OSError, ValueError) as e:
            failed += 1
            print(f"{f.name}: skipped: {e}", file=sys.stderr)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
