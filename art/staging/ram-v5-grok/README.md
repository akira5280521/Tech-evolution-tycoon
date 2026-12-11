# Memory / RAM & Cache v5 SotN - Grok staging (approved by Andrew Dec 11, 2026)
Staging only: nothing here is wired into public/ or the game.

- icons_v5/<key>_v5sotn.png: 62 approved icons = 34 Batch 2A (1972-2002, locked Round 2) + 28 Batch 2B (2003+).
- icon_id_map.json: maps all 62 catalog ids to icons_v5/<key>_v5sotn.png.
- proofs/: overview_ram_2a_v5_r2_64px.png, overview_ram_2b_v5_64px.png, overview_ram_all62_v5_64px.png,
  proof_ram_2a_v5_r2_01..03.png, proof_ram_2b_v5_01..03.png, check8x/ (8x checks, 2A Round 1/2 and 2B).
- QA_SUMMARY.md, flags.json (photo sources, substitutes, approvals), LESSONS.md, SOURCES.txt.
- scripts/: generator (build.py, cpukit.py, mbkit.py, ramkit.py, specs.py, specs_b.py, specs_r2.py = 2A Round 2, specs_2b.py = 2B),
  dbl.py (3 clean builds + sha256), sheet scripts (sheets.py, sheets_r2.py, sheets_2b.py), summ.py, diag.py,
  data/ (order.txt, names.json, catalog_memory_62.json, r1/ = Round 1 icons used in the 2A r2 proof comparison column),
  qa/ (run.sh, icon_qa.py, rulebook_scratch.py + vendored rulebook_check.py, aa_probe.py, sha256_out.txt, locked_2a_sha256.txt).
  All paths are relative to this folder, so a clean rebuild works anywhere.

Rebuild + verify, from scripts/:
  python3 build.py /tmp/ram_rebuild      # then compare with ../icons_v5
  bash qa/run.sh                         # icon_qa 62 PASS/0/0, rulebook, AA probe, 3x determinism, locked 2A 34/34
Sheets (from scripts/, after run.sh wrote qa/icon_qa.json): python3 sheets_r2.py && python3 sheets_2b.py
