# Batch 12B: research tech-tree icons, v5 SotN (SCRATCH review build)

Grok Game Dev, Sun Dec 13 2026 (CT). Nothing pushed; no branch, commit or PR. Clone at ./repo = main e3d699c (untouched).

## Scope
public/icons/tech/ holds 30 tech-tree nodes in two formats: 30 PNGs (NN-name.png, 128x128) + 30 SVG drafts
(placeholder/NN-name.svg). That is the "60 entries"; it is 30 ids, not 60. Batch 12B = all 30 nodes in node order 01-30
(order from docs/art/tech-tree/icons.mjs ICONS[], which docs/art/tech-tree/README.md says matches the node list).
Nothing in src/ or tests/ references /icons/tech (grep: 0 hits); README calls them "layer 2, still in review; not used in
the game yet". See MANIFEST.md for the full manifest and the in-game RESEARCH list findings.

## Files
- icons_v5/NN-name_v5sotn.png  30 icons, 128x128, ground #0D0E20, 48-50 colours
- icon_id_map.json  id -> file -> target public/icons/tech/NN-name.png
- flags.json  PHOTO-CHECKED / INFERRED / SYMBOLIC per icon with notes
- SOURCES.txt  Commons search URLs per icon; proofs/refphotos_12b_thumbs.png is the thumbnail check sheet
- QA_SUMMARY.md, qa/ (qa_12b.json/.txt, sha256_b1..b3, sha256_out)
- proofs/  overview_12b_64px.png, tech_12b_128px.png, tech_12b_64px.png, before_after_12b.png (PNG | SVG | v5),
  check8x_12b_01..10.png, refphotos_12b_thumbs.png
- scripts/  specs12b.py (the 30 icons), build.py, qa/run12b.py, sheets12b.py, mkdocs12b.py + the 12A/11C kit chain

## Rebuild
python3 scripts/build.py && python3 scripts/qa/run12b.py && python3 scripts/mkdocs12b.py && python3 scripts/sheets12b.py
(before/after SVG renders come from var/svggrid.py, headless Chrome.)

## Update Dec 13 2026
Andrew's calls applied: 09, 15, 19, 30 scaled up; 05 = Jevons logic piano (photo-checked from Wikimedia); 26 = big shaded sphere; 28 = 2001 IBM NMR sample tube
(INFERRED dewar layout, generic NMR tube photo); look-alikes 16/22/25 kept with notes; key-light WARNs 08/10/14/17/27 accepted as advisory.
All 30 v5 icons will replace the current public/icons/tech PNGs at wiring time (public/ untouched here; tech/placeholder/*.svg get deleted then).
Staging branch: lean (no proofs/, no __pycache__, no var/). QA 25 PASS / 5 WARN / 0 FAIL, 3 builds byte-identical.
