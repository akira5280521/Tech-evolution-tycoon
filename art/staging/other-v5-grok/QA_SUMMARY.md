# Batch 10 Other v5 SotN - QA summary (Dec 12, 2026, CT; scratch only)
- icon_qa: 39 PASS / 0 WARN / 0 FAIL (qa/icon_qa.txt, qa/icon_qa.json)
- rulebook (scratch, repo thresholds + Andrew 18-110 box + no #000000): 0 failing (qa/rulebook.txt)
- aa_probe: 0 icons with hits; 0 AA edge pixels; 0 stray pixels
- Palette: 50-51 colours per icon; zero #FFFFFF / #000000; brightest RGB sum 728 (< 751, under #FDFBF7)
- 64 px: >=3 macro regions on all 39; silhouette IoU min 0.935; top-left key passes all 39
- Safe box: union bbox x18-110 / y20-110
- Determinism: dbl.sh -> 3 clean builds, 39/39 SHA-256 identical (qa/sha256_out.txt, qa/sha256_b1..b3.txt)
- 8x: all 39 inspected on sheets/check8x/check8x_other_01..13.png; fixes: r-144 / r-jaz / x-aha1540 single-region WARNs, r-ez135 + r-usbkey key-light WARNs (usb plug moved left), optical-drive separation (caddy/tray/format blocks, LED sets), 360k vs 12mb lever/bezel split, PCB hue spread across 15 cards, 4K60 diagonal fin cut that read as letters, HD DVD button glint that read as a plus glyph, stray Jaz tint block.
- Rebuild: python3 build.py icons_v5; bash qa/run.sh; bash dbl.sh; python3 sheets.py; python3 mkflags.py
