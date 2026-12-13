# Batch 11A Server/Research Machines part 1 v5 SotN - QA summary (Dec 12, 2026, CT; scratch only)
- icon_qa: 36 PASS / 0 WARN / 0 FAIL (qa/icon_qa.txt, qa/icon_qa.json)
- rulebook (scratch, repo thresholds + Andrew 18-110 box + no #000000): 0 failing (qa/rulebook.txt)
- aa_probe: 0 icons with hits; 0 AA edge pixels; 0 stray pixels
- Palette: 50 colours per icon; zero #FFFFFF / #000000; brightest RGB sum 728 (< 751, under #FDFBF7)
- 64 px: >=3 macro regions on all 36; silhouette IoU min 0.935; top-left key passes all 36
- Safe box: union bbox x19-110 / y19-110
- Determinism: dbl.sh -> 3 clean builds, 36/36 SHA-256 identical (qa/sha256_out.txt, qa/sha256_b1..b3.txt)
- 8x: all 36 inspected on sheets/check8x_server11a_01..12.png. Fixes: 9 key-light/region WARNs (tab601, ibm701, ibm704, ibm7090, pdp8, vax780, cray2, cm2, towerT4); 7 radius-2 knob discs that read as plus glyphs (pdp1, ibm650, s360, mark1, towerT4, systempro) replaced by 3x3 blocks; Cray-1/X-MP stripes made 2 px so they survive 64 px.
- Rebuild: python3 build.py icons_v5; bash qa/run.sh; bash dbl.sh; python3 sheets.py
