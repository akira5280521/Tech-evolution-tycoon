# Batch 11B Server/Research Machines part 2 v5 SotN - QA summary (Dec 12, 2026, CT; scratch only)
- icon_qa: 27 PASS / 0 WARN / 0 FAIL (qa/icon_qa.txt, qa/icon_qa.json)
- rulebook (scratch, repo thresholds + 18-110 box + no #000000): 0 failing (qa/rulebook.txt)
- aa_probe: 0 icons with hits; 0 AA edge pixels; 0 stray pixels
- Palette: 50 colours per icon; zero #FFFFFF / #000000; all brightest RGB sums < 751
- 64 px: >=3 macro regions on all 27; silhouette IoU min 0.926; top-left key passes all 27
- Safe box: union bbox x19-110 / y19-110
- Determinism: dbl.sh -> 3 clean builds, 27/27 SHA-256 identical (qa/sha256_out.txt, qa/sha256_b1..b3.txt)
- 8x: all 27 inspected on sheets/check8x_server11b_01..09.png, overview + proofs 01-03. Fixes: 4 key-light WARNs (t90, t3e, origin2000, corkboard) fixed by mirroring the lit/bright mass to the left; t2000 2x2 drive bays read as letters at 64 px -> 4 full-width slots; sc-5160/sc-optimon inner squares looked like stacked chips -> removed; bgl plenum rebuilt as one wedge; corkboard cables made continuous; 2U faces raised to 26 px.
- Rebuild: python3 build.py icons_v5; bash qa/run.sh; bash dbl.sh; python3 sheets.py
