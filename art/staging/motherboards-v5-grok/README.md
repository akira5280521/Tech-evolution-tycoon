# Motherboards & Systems v5 SotN - Grok staging (approved by Andrew Dec 11, 2026: Round 3 polish, 139/139)
Staging only: nothing here is wired into public/ or the game.

- icons_v5/<key>_v5sotn.png: 139 approved Round 3 icons (137 reference photos; the shared Deskpro 386 and 790FX photos are split into 2 icons each).
- icon_id_map.json: maps all 139 catalog ids to their icon key.
- proofs/: overview_motherboards_v5_r3_64px.png, proof_motherboards_v5_r3_01..10.png (Round 3), check8x/check8x_r3_01..13.png (8x checks).
- QA_SUMMARY.md, flags.json, LESSONS.md: Round 1-3 QA, photo flags, lessons.
- scripts/: generator (build.py, cpukit.py, mbkit.py, tmpl.py, specs.py, specs2.py, specs3.py), sheet scripts
  (overview.py, sheets.py, sheets_redo.py, sheets_r3.py, check8x*.py), flags.py,
  qa/ (run.sh, icon_qa.py, rulebook_scratch.py + vendored rulebook_check.py from eba9ac2, aa_probe.py, sha256_out.txt),
  data/ (order.txt, photos.json, r3_keys.txt, redo_keys.txt, redo_notes.json, icons_round1/, icons_round2/ for the comparison columns).
  Reference photos are NOT included; the sheet scripts draw a grey placeholder if /workspace/rp/8 is missing.

Verify, from scripts/:
  python3 build.py /tmp/mb_rebuild     # then compare with ../icons_v5
  bash qa/run.sh                       # icon_qa, rulebook, AA probe, double build, sha256 check
