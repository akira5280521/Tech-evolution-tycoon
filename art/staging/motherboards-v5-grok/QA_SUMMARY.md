# Motherboards and systems: v5 SotN batch (SCRATCH) - Dec 11, 2026, Grok (Game Dev)
Folder: /workspace/scratch/motherboard-batch-v5/  icons: icons_v5/<key>_v5sotn.png (137 icons)
Repo, main, public/, PR #229: untouched. No branch, no PR, no build.

## Coverage
- 139 catalog ids, 137 unique reference photos (/workspace/rp/8) -> 137 icons. icon_id_map.json maps every id.
- Shared photos: compaq-deskpro386 -> b-deskpro + b-deskpro386s; amd-790fx -> b-790fx + b-790fx-am3.

## QA (qa/run.sh)
- icon_qa.py: 137 PASS / 0 WARN / 0 FAIL
- rulebook_scratch (eba9ac2 rulebook_check per-icon rules + 18-110 box + no #000000): 0 failing
- AA: 0 edge pixels (icon_qa) | aa_probe: 0 icons with hits | stray pixels: 0
- Colours: 50 on every icon; no #FFFFFF / #000000; nothing at or above #FDFBF7
- Art bbox across all icons: x20-110, y20-110 | 64 px silhouette IoU >= 0.945
- Macro regions at 64 px: 3-16 per icon
- Double build: 137/137 identical SHA-256 (qa/sha256_out.txt); seeds = zlib.crc32 only
- OCR not run (tesseract not installed). No glyphs are drawn.

## Sheets
- sheets/overview_motherboards_v5_64px.png
- sheets/proof_motherboards_v5_01..13.png (photo | 128 @2x | 64 | ids, QA, flags)
- sheets/check8x/check8x_01..23.png (8x of the 14-114 crop, 6 per sheet)
- refs/refsheet_01..12.png (all 137 photos)

## Photo flags
See flags.json (103 entries) and the proof sheets. Doubtful trio:
- b-430lx: model not verified; photo = Socket 4 board w/ gold-lid Pentium 60/66, consistent but unconfirmed.
- b-850: not verified as D850GB; photo = i850-class board (4 RIMMs, mPGA socket), model unconfirmed.
- b-kt266a: maker not verified; photo = Socket A + 3 DIMM + AGP board, consistent, maker unknown.

## ROUND 2 (2026-12-11) — supersedes the round-1 counts above
- Icons: 139 (was 137). Split shared photos: b-deskpro (1986 full-size) + b-deskpro386s (1988 slimline); b-790fx (AM2+ DDR2) + b-790fx-am3 (AM3 DDR3). icon_id_map.json: 139 unique icons.
- icon_qa: 139 PASS / 0 WARN / 0 FAIL. rulebook_scratch: 139 icons, 0 failing. aa_probe: 0 icons with hits.
- Double build (icons_v5 vs var/b2): 139/139 identical SHA-256 (qa/sha256_out.txt).
- 90 icons differ from round 1 (var/redo_keys.txt; notes var/redo_notes.json). Round-1 copies: var/icons_round1/, var/overview_round1.png.
- PHOTO FLAG b-deskpro86: reference photo is a 1990s Compaq Deskpro, not the 1984 8086 Deskpro. Round 2 draws the authentic 1984 chassis (beige two-tone wide desktop, dual 5.25in half-height bays, dark bezel stripe, badge block, no CRT).
- PHOTO FLAG b-5150: photo is the whole IBM PC system; board drawn from the 5150 layout (5 ISA slots, DINs, 4x9 DRAM, 8088 + empty 8087).
- Side effects: b-p55, b-990fx, b-p67, b-z77, b-z87, b-z97 changed slightly from the armor bevel/band retune (layout the same).
- Sheets: sheets/overview_motherboards_v5_64px.png (139), sheets/proof_motherboards_v5_01..13.png, sheets/proof_motherboards_v5_redo_01..09.png, sheets/check8x/check8x_redo_01..15.png.

## ROUND 3 POLISH (2026-12-11), supersedes the Round 2 counts
- Specs: specs3.py (overrides specs2); build.py now imports specs3. Round-2 icons rebuilt into var/icons_round2/ (139/139 match the Round 2 SHAs).
- 78 icons changed vs Round 2 (var/r3_keys.txt): post-2015 #106-#139 34, keyboard computers 13, beige/open-case systems 13, tan/gold 7, green 10, NeXTcube 1.
- icon_qa 139 PASS / 0 WARN / 0 FAIL; rulebook 0 failing; AA 0; aa_probe 0; stray 0; colours 50-57; brightest RGB sum 714 (< #FDFBF7 = 751); art bbox x20-110 / y18-110; ground #0D0E20.
- Double build: 139/139 identical SHA-256 (qa/sha256_out.txt).
- Sheets: sheets/overview_motherboards_v5_r3_64px.png, sheets/proof_motherboards_v5_r3_01..10.png, sheets/check8x/check8x_r3_01..13.png. Round 2 redo_01..09 untouched; sheets/overview_motherboards_v5_64px.png was overwritten by mistake and then rebuilt from the Round 2 icons.
