# CPUs v5 SotN - Grok staging (approved by Andrew Dec 11, 2026: round 1 56/75, round 2 redos approved, Option A)
Staging only: nothing here is wired into public/ or the game.

- icons_v5/<key>_v5sotn.png: 75 approved 128x128 icons (one per reference photo).
- icon_id_map.json: maps all 92 catalog CPU ids to their icon key (17 ids share family photos).
- proofs/: overview_cpus_v5_64px.png, proof_cpus_v5_01..07.png, proof_cpus_v5_redo_01..02.png, check8x/ (check8x_01..13, check8x_redo_01..05).
- scripts/: generator (build.py, cpukit.py, pkgs.py, pkgs2.py, specs.py, specs2.py), sheet scripts, flags.py,
  qa/ (run.sh, icon_qa.py, rulebook_scratch.py, aa_probe.py, sha256_out.txt, sha256_round1.txt), data/ (refs.json, order.txt).
  Reference photos are NOT included; the sheet scripts draw a placeholder if the photo path is missing.

Verify, from scripts/:
  python3 build.py /tmp/cpu_rebuild     # then compare with ../icons_v5
  bash qa/run.sh                        # icon_qa, rulebook, AA probe, double build, sha256 check
