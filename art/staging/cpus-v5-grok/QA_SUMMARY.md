# CPUs v5 SotN batch - QA summary (SCRATCH, Dec 11, 2026)
Scope: 75 icons = 75 reference photos (manifest_v2 CPUs, /workspace/rp/0), covering all 92 catalog CPU ids
(icon_id_map.json). Output: icons_v5/<key>_v5sotn.png. Nothing in the repo, main, public/ or PR #229 touched; no builds.

icon_qa.py (audits/v5-sotn-pipeline-spec):  75 PASS / 0 WARN / 0 FAIL   (qa/icon_qa.txt, qa/icon_qa.json)
rulebook_check (repo eba9ac2 per-icon rules via qa/rulebook_scratch.py): 75 icons, 0 failing
AA: icon_qa aa_edge_pixels 0 total; qa/aa_probe.py 0 icons with hits
Stray pixels: 0 total.  64 px silhouette IoU min 0.927.  Macro regions at 64 px: 4-17 (gate >=3)
Colours: 50 on every icon (48-64). No #FFFFFF, no #000000, nothing >= #FDFBF7
Safe box: union bbox x18-110, y19-110 (all inside 18-110)
Determinism: build.py run twice (icons_v5/ and var/rebuild/) -> 75/75 SHA-256 identical (qa/sha256_out.txt); seeds = zlib.crc32
OCR text check: not run (tesseract not installed); no glyph/letter drawing code exists in the generator.
Rebuild: python3 build.py icons_v5 && bash qa/run.sh && python3 sheets.py && python3 check8x.py
Sheets: sheets/overview_cpus_v5_64px.png, sheets/proof_cpus_v5_01..07.png, sheets/check8x/check8x_01..13.png
Photo flags: see flags.py (also printed on the proof sheets).

## Round 2 (Dec 11, after Andrew's audit) - 26 icons redone, 49 approved icons untouched
icon_qa.py: 75 PASS / 0 WARN / 0 FAIL | rulebook_scratch: 0 failing | AA 0 (icon_qa) / aa_probe 0 icons
Stray 0 | IoU min 0.927 | regions@64 4-17 | colours 50 on all | bbox x18-110 y19-110
Double build: 75/75 SHA-256 identical (qa/sha256_out.txt). Untouched 49 identical to round 1 (qa/sha256_round1.txt).
Redone: c-386 c-486 c-68040 c-am386 c-486sx c-p54c c-am5x86 c-k5 c-586mmx c-c6 c-a64 c-p4 c-p4560 c-dual lga775-core2
c-phenom c-i7920 am3-phenom2 c-i7860 lga1155-core-i7 lga1150-core-i7 lga1151-core am4-ryzen lga1200-core-i9
lga1700-core-i9 c-285k
Sheets: sheets/proof_cpus_v5_redo_01.png, _02.png; sheets/overview_cpus_v5_64px.png; sheets/proof_cpus_v5_01..07.png;
sheets/check8x/check8x_01..13.png + check8x_redo_01..05.png. Round-1 icons kept in var/icons_round1/.
