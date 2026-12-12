# QA summary - Hardware Batch 4: Cooling v5 SotN (39 icons, Feb 1951 - Jun 2024), SCRATCH ONLY (Dec 11, 2026)
Catalog: docs/catalog/hardware-catalog.md "## Cooling (39)" on origin/main e3d699c (refs/catalog_cooling_39.json). Untouched: main, public/, PR #229, release builds. No push, no PR.
- icon_qa (v5-sotn-pipeline-spec/scripts/icon_qa.py): 39 PASS / 0 WARN / 0 FAIL (qa/icon_qa.txt, qa/icon_qa.json)
- rulebook (qa/rulebook_scratch.py, repo thresholds + Andrew 18-110 + no #000000): 39 icons, 0 failing
- aa_probe: 0 icons with hits; AA edge pixels 0; stray pixels 0
- Palette: 50 colours on every icon; zero #FFFFFF / #000000; brightest RGB sum 728 (< #FDFBF7 = 751)
- Macro regions at 64 px: min 3 (all icons >= 3); 64 px silhouette IoU min 0.923; top-left brighter than bottom-right on all 39
- Safe box: union bbox x18-110 / y19-110 (incl. ink/slab/rim/shadow)
- Determinism: dbl.sh = 3 clean builds (var/b1..b3) + icons_v5, 39/39 SHA-256 identical, 3/3 (qa/sha256_out.txt)
- 8x check: sheets/check8x/check8x_cooling_01..13 viewed icon by icon; fixed h-orb/h-cnps7000 (1 region), h-pal8045 + a-lf420 (TL key), liquid (tubes not reaching pump), h-drp4 (diagonal accent read as a stray line)
