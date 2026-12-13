# Cooling v5 SotN - Grok staging (Batch 4, approved by Andrew Dec 11, 2026)
Staging only: nothing here is wired into public/ or the game.

- icons_v5/<key>_v5sotn.png: 39 approved Cooling icons (Feb 1951 - Jun 2024), 128x128 on #0D0E20.
- icon_id_map.json: maps all 39 catalog ids to icons_v5/<key>_v5sotn.png.
- proofs/: overview_cooling_v5_64px.png, proof_cooling_v5_01..04.png, check8x/check8x_cooling_01..13.png.
- QA_SUMMARY.md, flags.json (photo sources, substitutes, inferred details, Andrew's 6 decisions in _approvals), LESSONS.md, SOURCES.txt.
- scripts/: generator (build.py, specs.py, coolkit.py, storagekit.py, cpukit.py), dbl.py (3 clean builds + sha256),
  sheets.py (overview, proof and 8x sheets), data/ (order.txt, catalog_cooling_39.json),
  qa/ (run.sh, icon_qa.py, rulebook_scratch.py + vendored rulebook_check.py, aa_probe.py, saved sha256 and QA outputs).
  Reference photos are not staged. All paths are relative to this folder, so a clean rebuild works anywhere.

Andrew's decisions (Dec 11, 2026): cdu replaces the Dec 4 icon (f0774ec) when wiring public/ later;
h-clip kept with the 40 mm fan per photo (flag for spec/catalog text alignment); h-586fan kept as the era-accurate
1993-95 square cooler; h-212 kept as drawn (photo note logged); labfan kept with 6 grilles per photo; freon kept as drawn.

Rebuild + verify, from scripts/:
  python3 build.py /tmp/cooling_rebuild   # then compare with ../icons_v5
  bash qa/run.sh                          # icon_qa 39 PASS/0 WARN/0 FAIL, rulebook, AA probe, stray, 3x determinism
Sheets (from scripts/): python3 sheets.py
