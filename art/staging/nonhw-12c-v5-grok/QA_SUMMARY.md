# Batch 12C QA (Dec 13 2026)
- 24 PASS / 2 WARN / 0 FAIL (qa/qa_12c.txt, qa/qa_12c.json)
- WARN net-wifi: top-left key advisory (symmetric two-antenna AP, LED row on the right)
- WARN net-n: top-left key advisory (dark router body, bright blue LED bar low-centre)
- All 26: 128x128, ground #0D0E20, 48-50 colours, no #FFFFFF/#000000, brightest RGB sum < 751, 0 AA, 0 stray, 0 text rows, >=3 macro regions at 64 px, bbox inside x18-110/y18-110
- Determinism: 3 clean builds + icons_v5 byte-identical SHA-256, 26/26 (qa/sha256_b1..b3.txt, sha256_out.txt)
- 8x check (proofs/check8x_12c_01..09) fixed before reporting: radius-2 discs reading as star glyphs (mercury cups, CAMM2 screws, terminal screws, IMP eye bolts -> 3x3 blocks), DDR3 toy-teal PCB -> blue-teal, a stray trace stub on DDR3, SCSI and router centring.

## QA log: advisory WARNs (Andrew accepted, Dec 13, 2026)
- WARN net-wifi: key-light advisory only (symmetric two-antenna AP). ACCEPTED by Andrew as advisory, Dec 13, 2026.
- WARN net-n: key-light advisory only (dark router body, blue LED bar low-centre). ACCEPTED by Andrew as advisory, Dec 13, 2026.
- Rerun after approval edits (docs only): 24 PASS / 2 WARN / 0 FAIL; 3 clean builds + icons_v5 byte-identical, 26/26; icon bytes unchanged.
