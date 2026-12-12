# QA summary - Sound Batch 6 v5 SotN (33 icons, Jun 1981 - Jun 2019), Dec 12, 2026 CT
icon_qa: 33 PASS / 0 WARN / 0 FAIL (qa/icon_qa.txt, qa/icon_qa.json)
rulebook: 0 failing (qa/rulebook.txt)
aa_probe: 0 icons with hits; 0 AA edge pixels; 0 stray pixels
Palette: 50-55 colours per icon; zero #FFFFFF / #000000; brightest RGB sum 728 (< 751, under #FDFBF7)
64 px read: >=3 macro regions on all 33; silhouette IoU min 0.928; top-left key passes all 33
Safe box: union bbox x18-110 / y29-100
Determinism: 3 clean builds (var/b1..b3) 33/33 SHA-256 identical to icons_v5 (qa/sha256_out.txt)
8x check: sheets/check8x/check8x_sound_01..11 viewed; fixes applied: caps redrawn as squares (were star-like), quadrant relight seam replaced by dithered diagonal falloff, overlapping caps on gus/soundscape moved, stx gold pattern changed from glyph-like specks to a solid spotted oval, zxr hexagons thickened, 1 AA pixel on awe32 removed.
