# QA summary - Hardware Batch 5: Power v5 SotN (24 icons, Feb 1951 - Jun 2024), built in scratch, approved by Andrew Dec 12, 2026
Catalog: docs/catalog/hardware-catalog.md "## Power (24)" on origin/main e3d699c (copy in scripts/data/catalog_power_24.json). Untouched: main, public/, PR #229, release builds. No push, no PR.
- icon_qa (v5-sotn-pipeline-spec/scripts/icon_qa.py): 24 PASS / 0 WARN / 0 FAIL (qa/icon_qa.txt, qa/icon_qa.json)
- rulebook (qa/rulebook_scratch.py, repo thresholds + Andrew 18-110 + no #000000): 24 icons, 0 failing
- aa_probe: 0 icons with hits; AA edge pixels 0; stray pixels 0
- Palette: 50 colours on every icon; zero #FFFFFF / #000000; brightest RGB sum 728 (< #FDFBF7 = 751)
- Macro regions at 64 px: min 3 on all 24; 64 px silhouette IoU min 0.942; top-left brighter than bottom-right on all 24
- Safe box: union bbox x19-110 / y19-108 (incl. ink/slab/rim/shadow)
- Determinism: dbl.sh (staged: scripts/dbl.py, run by scripts/qa/run.sh) = 3 clean builds (var/b1..b3) + icons_v5, 24/24 SHA-256 identical, 3/3 (qa/sha256_out.txt)
- 8x check: proofs/check8x/check8x_power_01..08 viewed icon by icon; fixed: stamped-grille hub read as a "c" glyph (xt130/AT/atx250), p-at150 label floating above the body, p-500 sticker cutting the fan guard, SFX top stripes clipping the fan, 10 icons with <3 macro regions (thicker tier stripes/stickers), p-500/p-sf750 TL key.
- Approval: Andrew approved all 24 on Dec 12, 2026 (4 decisions logged in flags.json _approvals). Staged on grok/power-icons-v5; main, public/, PR #229 and release builds untouched; no PR.
