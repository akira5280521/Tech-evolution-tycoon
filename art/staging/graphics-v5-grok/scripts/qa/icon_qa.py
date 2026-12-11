#!/usr/bin/env python3
"""Automatable QA for 128x128 hardware icons and 360x200 room sprites (Tech Evolution Tycoon).

Written Dec 10, 2026 by Grok (Game Dev) as a pre-flight check for the D-10 museum icon pass.
It READS images only. It writes nothing. Needs Pillow and numpy.

Rules taken from the repo (docs/art-rulebook.md, scripts/art/rulebook_check.py) and Andrew's locked rules:
  hard  128x128 RGB/RGBA, 48-64 colours, no #FFFFFF, nothing brighter than #FDFBF7, no (0,0,0),
        everything that is not ground/shadow inside 14-114, binary alpha on RGBA sprites,
        no caption-like text rows outside the main object.
  warn  object outside Andrew's 18-110 landmark box, bbox centre >10 px off 64,
        64px read (silhouette IoU after a nearest 2x down/up), stray pixels, AA-looking edge pixels,
        key light not top-left. Warn thresholds marked (rec) are RECOMMENDED values, not recorded repo numbers.

Usage:
  python3 icon_qa.py icon.png [more.png ...] [--ground 13,14,32] [--json]
  python3 icon_qa.py --sprite 360x200 file.png --anchor X,Y     (room sprite: alpha + rows 76-167)
Exit code 1 when any FAIL.
"""
import argparse, json, sys
import numpy as np
from PIL import Image

GROUND_DEFAULT = (13, 14, 32)      # repo bench icons (docs/art-rulebook.md); Andrew's Drive doc says #0d0b1e = (13,11,30)
SHADOW_DEFAULT = (7, 8, 20)        # repo floor-shadow colour (scripts/art/icon_batch0.py SHADOW)
MAXC = (0xFD, 0xFB, 0xF7)


def components(mask):
    """4-connected components of a boolean mask -> list of (area, x0, y0, x1, y1)."""
    H, W = mask.shape
    seen = np.zeros_like(mask, bool)
    out = []
    for y in range(H):
        for x in range(W):
            if mask[y, x] and not seen[y, x]:
                st = [(x, y)]; seen[y, x] = True
                n = 0; x0 = x1 = x; y0 = y1 = y
                while st:
                    cx, cy = st.pop(); n += 1
                    x0, x1, y0, y1 = min(x0, cx), max(x1, cx), min(y0, cy), max(y1, cy)
                    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        nx, ny = cx + dx, cy + dy
                        if 0 <= nx < W and 0 <= ny < H and mask[ny, nx] and not seen[ny, nx]:
                            seen[ny, nx] = True; st.append((nx, ny))
                out.append((n, x0, y0, x1, y1))
    return out


def caption_rows(obj):
    """Caption-like text: a text row is either >=3 separate glyph blobs (<=9x9) on one baseline, or one
    word-blob (<=9 px tall, >=5 px wide, >=12 px area) -- all wholly above or below the largest component's
    box, so pins/ports beside the body never count. Returns [(y0, y1, n_blobs)]."""
    comps = components(obj)
    if not comps:
        return []
    main = max(comps, key=lambda c: c[0])
    my0, my1 = main[2], main[4]
    cand = [c for c in comps if c is not main and (c[4] < my0 - 1 or c[2] > my1 + 1)
            and (c[4] - c[2] + 1) <= 9 and c[0] >= 3]
    rows = {}
    for c in cand:
        rows.setdefault(round((c[2] + c[4]) / 2 / 3), []).append(c)
    res = []
    for cs in rows.values():
        glyphs = [c for c in cs if (c[3] - c[1] + 1) <= 9]
        words = [c for c in cs if (c[3] - c[1] + 1) >= 5 and c[0] >= 12]
        if len(glyphs) >= 3 or words:
            res.append((min(c[2] for c in cs), max(c[4] for c in cs), len(cs)))
    return res


def check_icon(path, ground, shadow):
    im = Image.open(path)
    res = dict(file=path, fails=[], warns=[], info={})
    F, W_, I = res['fails'], res['warns'], res['info']
    if im.size != (128, 128):
        F.append(f"size {im.size}, not 128x128"); return res
    I['mode'] = im.mode
    a = np.array(im.convert('RGBA'))
    rgb = a[..., :3]
    if im.mode == 'RGBA':
        al = a[..., 3]
        semi = int(((al > 0) & (al < 255)).sum())
        if semi: F.append(f"{semi} semi-transparent pixels (alpha must be 0 or 255)")
        live = al > 0
    else:
        live = np.ones((128, 128), bool)
    flat = [tuple(p) for p in rgb[live].reshape(-1, 3)]
    cols = {}
    for p in flat: cols[p] = cols.get(p, 0) + 1
    I['colours_all'] = len(cols)
    I['colours_excl_ground'] = len([c for c in cols if c != ground])
    if not 48 <= len(cols) <= 64: F.append(f"{len(cols)} colours (rulebook 48-64, counted over the whole image incl. ground)")
    if (255, 255, 255) in cols: F.append("pure #FFFFFF present")
    over = [c for c in cols if c[0] > MAXC[0] and c[1] > MAXC[1] and c[2] > MAXC[2]]
    if over: F.append(f"brighter than #FDFBF7: {over[:3]}")
    if (0, 0, 0) in cols: F.append("pure black (0,0,0) present (use tinted ink #0b0d14-#1a2030)")
    if im.mode == 'RGB' and tuple(rgb[0, 0]) != ground:
        W_.append(f"corner pixel {tuple(rgb[0,0])} is not ground {ground}")
    gmask = np.zeros((128, 128), bool)
    for g in (ground, shadow): gmask |= (rgb == np.array(g)).all(2)
    obj = live & ~gmask
    ys, xs = np.nonzero(obj)
    if not len(ys): F.append("empty icon"); return res
    bb = (int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())); I['bbox'] = bb
    if min(bb[0], bb[1]) < 14 or max(bb[2], bb[3]) > 114: F.append(f"object bbox {bb} outside 14-114")
    elif min(bb[0], bb[1]) < 18 or max(bb[2], bb[3]) > 110:
        W_.append(f"object bbox {bb} outside Andrew's 18-110 box (ok only for pins, tags, bracket tabs, shadows)")
    cx, cy = (bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2; I['bbox_centre'] = (cx, cy)
    if abs(cx - 64) > 10 or abs(cy - 64) > 10: W_.append(f"bbox centre ({cx:.0f},{cy:.0f}) is >10 px off 64,64 (rec)")
    # text-like caption rows
    cr = caption_rows(obj)
    I['caption_rows'] = cr
    if cr: F.append(f"caption-like text rows at y {[(r[0], r[1]) for r in cr]} (>=3 glyph-sized blobs on one baseline outside the main object)")
    # 64 px read: nearest 2x down then up; silhouette IoU
    d = np.array(Image.fromarray(a[..., :3]).resize((64, 64), Image.NEAREST).resize((128, 128), Image.NEAREST))
    obj2 = ~((d == np.array(ground)).all(2) | (d == np.array(shadow)).all(2))
    iou = float((obj & obj2).sum() / max(1, (obj | obj2).sum())); I['iou_64'] = round(iou, 3)
    if iou < 0.85: W_.append(f"64px silhouette IoU {iou:.2f} < 0.85 (rec): thin parts will vanish at 64 px")
    # macro landmark regions at 64 px: connected same-colour-family regions >= 40 px (at 64) -> 160 px at 128
    small = np.array(Image.fromarray(a[..., :3]).resize((64, 64), Image.NEAREST)).astype(int)
    fam = (small // 48)
    key = fam[..., 0] * 100 + fam[..., 1] * 10 + fam[..., 2]
    sg = ~((small == np.array(ground)).all(2) | (small == np.array(shadow)).all(2))
    n_reg = 0
    for k in np.unique(key[sg]):
        for c in components((key == k) & sg):
            if c[0] >= 40: n_reg += 1
    I['macro_regions_64px'] = n_reg
    if n_reg < 3: W_.append(f"only {n_reg} macro regions (>=40 px at 64 px); Andrew wants about 5 bold landmarks (rec: >=3)")
    # stray specks: object pixel whose 8 neighbours are all ground/shadow (floating pixels). Dither is NOT counted.
    iso = 0
    for y in range(1, 127):
        for x in range(1, 127):
            if obj[y, x] and not obj[y - 1:y + 2, x - 1:x + 2].sum() > 1: iso += 1
    I['stray_pixels'] = iso
    if iso > 0: W_.append(f"{iso} stray pixel(s) floating in the ground (check at 8x)")
    # AA-looking edge pixels: object pixel touching ground whose colour sits on the ground->neighbour blend line
    g = np.array(ground, float); aa = 0
    for y in range(1, 127):
        for x in range(1, 127):
            if not obj[y, x] or cols[tuple(rgb[y, x])] > 12: continue      # frequent colours are real palette entries
            if not any(gmask[y + dy, x + dx] for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))): continue
            p = rgb[y, x].astype(float)
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                q = rgb[y + dy, x + dx].astype(float)
                if gmask[y + dy, x + dx]: continue
                v = q - g
                if np.dot(v, v) < 1: continue
                t = np.dot(p - g, v) / np.dot(v, v)
                if 0.1 < t < 0.9 and np.abs(p - (g + t * v)).sum() <= 6: aa += 1; break
    I['aa_edge_pixels'] = aa
    if aa > 4: W_.append(f"{aa} edge pixels look like ground blends (anti-aliasing?) (rec: <=4)")
    # key light top-left
    lum = (0.3 * rgb[..., 0] + 0.59 * rgb[..., 1] + 0.11 * rgb[..., 2])
    midx, midy = (bb[0] + bb[2]) // 2, (bb[1] + bb[3]) // 2
    q = lambda xs, ys: float(lum[ys[0]:ys[1] + 1, xs[0]:xs[1] + 1][obj[ys[0]:ys[1] + 1, xs[0]:xs[1] + 1]].mean()) if obj[ys[0]:ys[1] + 1, xs[0]:xs[1] + 1].any() else 0
    tl = q((bb[0], midx), (bb[1], midy)); br = q((midx, bb[2]), (midy, bb[3]))
    I['lum_topleft_vs_bottomright'] = (round(tl, 1), round(br, 1))
    if tl <= br: W_.append("top-left quadrant is not brighter than bottom-right: key light should be warm top-left (rec; not valid for emissive-heavy icons)")
    return res


def check_sprite(path, anchor):
    im = Image.open(path).convert('RGBA'); a = np.array(im)
    res = dict(file=path, fails=[], warns=[], info={})
    al = a[..., 3]
    semi = int(((al > 0) & (al < 255)).sum())
    if semi: res['fails'].append(f"{semi} semi-transparent pixels")
    ys, xs = np.nonzero(al > 0)
    if not len(ys): res['fails'].append("empty"); return res
    y0, y1 = int(ys.min()) + anchor[1], int(ys.max()) + anchor[1]
    res['info'].update(rows=(y0, y1), cols=(int(xs.min()) + anchor[0], int(xs.max()) + anchor[0]),
                       colours=len({tuple(p) for p in a[al > 0][:, :3]}))
    if y0 < 76 or y1 > 167: res['warns'].append(f"rows {y0}-{y1} outside the phone safe zone 76-167 (ok only for set dressing, not focal props)")
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('files', nargs='+')
    ap.add_argument('--ground', default=','.join(map(str, GROUND_DEFAULT)))
    ap.add_argument('--shadow', default=','.join(map(str, SHADOW_DEFAULT)))
    ap.add_argument('--sprite', help='room sprite mode, e.g. 360x200 (alpha + safe rows)')
    ap.add_argument('--anchor', default='0,0')
    ap.add_argument('--json', action='store_true')
    a = ap.parse_args()
    ground = tuple(int(v) for v in a.ground.split(',')); shadow = tuple(int(v) for v in a.shadow.split(','))
    anchor = tuple(int(v) for v in a.anchor.split(','))
    out = [check_sprite(f, anchor) if a.sprite else check_icon(f, ground, shadow) for f in a.files]
    if a.json: print(json.dumps(out, indent=1, default=str))
    else:
        for r in out:
            print(('FAIL ' if r['fails'] else ('WARN ' if r['warns'] else 'PASS ')) + r['file'].split('/')[-1],
                  {k: v for k, v in r['info'].items() if k in ('colours_all', 'bbox', 'iou_64', 'macro_regions_64px', 'stray_pixels', 'aa_edge_pixels', 'rows', 'colours')})
            for m in r['fails']: print('   FAIL:', m)
            for m in r['warns']: print('   warn:', m)
    sys.exit(1 if any(r['fails'] for r in out) else 0)


if __name__ == '__main__':
    main()
