# QA summary - Hardware Batch 8: Monitors v5 SotN (22 icons, Jun 1976 - Mar 2024), approved by Andrew Dec 12, 2026 (decisions 1-7); staged on grok/monitors-icons-v5 (Dec 12, 2026)
- icon_qa: 22 PASS / 0 WARN / 0 FAIL (qa/icon_qa.txt, qa/icon_qa.json)
- rulebook (repo thresholds + Andrew 18-110 + no #000000): 0 failing (qa/rulebook.txt)
- aa_probe: 0 icons with hits; AA edge pixels 0; stray pixels 0
- Palette: 50-57 colours per icon; zero #FFFFFF / #000000; brightest RGB sum 723 (< #FDFBF7 = 751); (7,8,20) only as drop shadow outside the object
- 64 px: >=3 macro regions on all 22; silhouette IoU min 0.951; top-left brighter than bottom-right on all 22
- Safe box: union bbox x19-109 / y18-108
- Determinism: dbl.sh, 3 clean builds, 22/22 SHA-256 identical (qa/sha256_out.txt, qa/sha256_b1..b3.txt); seeds zlib.crc32 only
- 8x review: every icon inspected on sheets/check8x/check8x_monitors_01..08.png; fixed glyph-like L-bevel buttons (mon3, multisync, 8513, ms3d, 17sf -> tiny() lit-top buttons), star-shaped 1701 knobs (-> square knobs), jagged 3007 V-foot, cluttered pg27uq tripod hub, invisible vg236h swooshes, 64 px text-noise on 5151/trsvd (pitch 3), 5154 knobs reading as S shapes
- Untouched: main, public/, PR #229, prior grok/* staging branches, release builds; staging only, no PR
