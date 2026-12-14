# Storage Drives v5 SotN - Grok staging (approved by Andrew Dec 11, 2026)
Staging only: nothing here is wired into public/ or the game.

- icons_v5/<key>_v5sotn.png: 56 approved icons = 30 Batch 3A (Mar 1951 - Jul 2006, locked) + 26 Batch 3B (2007-2023).
- icon_id_map.json: maps all 56 catalog ids to icons_v5/<key>_v5sotn.png.
- proofs/: overview_storage_3a_v5_64px.png, overview_storage_3b_v5_64px.png, overview_storage_all56_v5_64px.png,
  proof_storage_3a_v5_01..03.png, proof_storage_3b_v5_01..03.png, check8x/ (8x checks, check8x_3a_01..10 and check8x_3b_01..09).
- QA_SUMMARY.md, flags.json (photo sources, substitutes, 3A + 3B approvals), LESSONS.md, SOURCES.txt.
- scripts/: generator (build.py, cpukit.py, storagekit.py, specs_3a.py = 3A, specs_3b.py = 3B),
  dbl.py (3 clean builds + sha256), sheet scripts (sheets.py = 3A, sheets_3b.py = 3B + combined overview, ov.py, ov2.py),
  data/ (order.txt, catalog_3a.json, catalog_drives_56.json, manifest_3a.json, manifest_3b.json),
  qa/ (run.sh, icon_qa.py, rulebook_scratch.py + vendored rulebook_check.py, aa_probe.py, sha256_out.txt, locked_3a_sha256.txt,
  saved icon_qa / rulebook outputs). Reference photos are not staged.
  All paths are relative to this folder, so a clean rebuild works anywhere.

Rebuild + verify, from scripts/:
  python3 build.py /tmp/storage_rebuild   # then compare with ../icons_v5
  bash qa/run.sh                          # icon_qa 56 PASS/0/0 (3B 26/0/0), rulebook, AA probe, 3x determinism, locked 3A 30/30
Sheets (from scripts/, after run.sh wrote qa/icon_qa_ORDER.json): python3 sheets.py && python3 sheets_3b.py
