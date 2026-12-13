# Memory / RAM & Cache v5 SotN - Batch 2A (1972-2002) - SCRATCH, Dec 11 2026 (Grok Game Dev)
Catalog (docs/catalog/hardware-catalog.md @ eba9ac2): Memory section = 62 items. Batch 2A (1972-2002) = 34; Batch 2B (2003+, DDR-400/DDR2/DDR3/DDR4/DDR5) = 28.
No magnetic core memory item exists in the catalog. Cache items are q-ext80 (64 KB aux card), q-coast256, q-coast512 (all in Memory).
Icons: icons_v5/<key>_v5sotn.png (34), icon_id_map.json (34 ids -> 34 icons), flags.json.
## QA
- icon_qa.py: 28 PASS / 6 WARN / 0 FAIL (WARN = recommendations: m-cpq1, m-cpq2, m-simm72-4, m-pc100, m-ddr266 <3 macro regions at 64 px; m-cpq2, m-simm72-4, m-pc66, m-pc100, m-ddr266 key-light quadrant check)
- rulebook_scratch: 34 icons, 0 failing
- aa_probe: 0 icons with hits; icon_qa aa_edge_pixels 0 on all; stray pixels 0 (icon_qa)
- palette: 50 colours on every icon; no #FFFFFF/#000000; brightest RGB sum 696 (limit 751)
- safe box: union bbox x18-110 / y25-107 on #0D0E20
- determinism: zlib.crc32 seeds only; 3 builds (var/b1, var/b2, icons_v5) 34/34 identical SHA-256 (qa/sha256_out.txt)
- 8x inspection: all 34 viewed (sheets/check8x/check8x_01..06.png). Fixed: ddr266 label over chip row; q-coast512 tag chip overlapping 4th SRAM; pc100 label over 4th chip. Rebuilt; 34/34 identical SHA-256 still.
## Sheets
- sheets/overview_ram_2a_v5_64px.png (+ _x2 enlarged copy)
- sheets/proof_ram_2a_v5_01.png .. 03.png (12 per sheet: 128@2x | 64 px | #, id, year, QA, name)

# ROUND 2 (Dec 11 2026, afternoon) - Andrew's polish checklist
Changed (15): m-2102, m-2107, m-4096, m-4027, m-4116, m-41256, m-cpq1, m-cpq2, m-simm4, m-simm72-4, m-a1200-chip,
m-pc66, m-pc100, m-ddr266, m-ddr333 (overrides in specs_r2.py). The other 19 icons are byte-identical to Round 1 (var/r1/).
- icon_qa.py: 34 PASS / 0 WARN / 0 FAIL (min 3 macro regions at 64 px; TL lum > BR lum on all)
- rulebook_scratch: 34 icons, 0 failing
- aa_probe: 0 hits; aa_edge_pixels 0; stray pixels 0
- palette: 50 colours on every icon, no #FFFFFF/#000000, brightest RGB sum 696 (< 751)
- safe box: union bbox x18-110 / y23-107 on #0D0E20
- determinism: 3 clean builds (var/b1, var/b2, icons_v5) 34/34 identical SHA-256 (qa/sha256_out.txt)
- 8x: sheets/check8x/check8x_r2_01..05.png (all 15 changed icons) viewed; overview viewed (labels in their own 34 px band)
Sheets: sheets/overview_ram_2a_v5_r2_64px.png (64 px shown at 2x, labelled), sheets/overview_ram_2a_v5_r2_64px_1x.png (true 64 px),
sheets/proof_ram_2a_v5_r2_01..03.png (new 128@2x | new 64 | R1 64).
Andrew approved replacing the 9 Dec 4 memory icons (cpq1/2/4/8, a310-1, a310-4, a1200-chip, fast4, fast8) now that R2 passes.

## Batch 2B (2003+, 28 icons) - Dec 11, 2026
- icon_qa Batch 2B: 28 PASS / 0 WARN / 0 FAIL; combined 62 PASS / 0 WARN / 0 FAIL (qa/run_out.txt, qa/icon_qa.json)
- rulebook (scratch): 62 icons, 0 failing; aa_probe 0; stray 0; AA edges 0
- palette: 50 colours every icon; brightest RGB sum 728 (< 751); no #FFFFFF; #000000 none; (7,8,20) only as finish() drop shadow outside the object
- safe box: union bbox x18-110 / y23-107
- determinism: 3 clean builds, 62/62 SHA-256 identical (qa/sha256_out.txt)
- locked 2A: sha256sum -c qa/locked_2a_sha256.txt -> 34/34 OK (byte-identical)
- 8x review: all 28 inspected (sheets/check8x/check8x_2b_01..10); fixed PCB showing between tall fins/teeth (p2b2) and dotted rim on right-side chamfers (p2b3: square right step)
