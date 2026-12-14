# Cases v5 SotN - Grok staging (Batch 7, approved by Andrew Dec 12, 2026)
Staging only: nothing here is wired into public/ or the game.

- icons_v5/<key>_v5sotn.png: 36 approved Case icons (Mar 1983 - Jun 2024), 128x128 on #0D0E20, straight front elevation.
- icon_id_map.json: maps all 36 catalog ids to icons_v5/<key>_v5sotn.png.
- proofs/: overview_cases_v5_64px.png, proof_cases_v5_01..04.png, check8x/check8x_cases_01..12.png.
- QA_SUMMARY.md, flags.json (photo sources, mismatches, inferred details, Andrew's 8 decisions in _approvals, per-entry decision, 0 open calls), LESSONS.md, SOURCES.txt.
- scripts/: generator (build.py, specs.py, casekit.py, powerkit.py, coolkit.py, storagekit.py, cpukit.py), dbl.py (3 clean builds + sha256),
  sheets.py (overview, proof and 8x sheets), data/ (order.txt, catalog_cases_36.json),
  qa/ (run.sh, icon_qa.py, rulebook_scratch.py + vendored rulebook_check.py, aa_probe.py, saved sha256 and QA outputs).
  Reference photos are not staged. All paths are relative to this folder, so a clean rebuild works anywhere.

Andrew's decisions (Dec 12, 2026):
1. k-atdesk, k-attower, k-matx, k-atxfull, k-stacker: era-correct / inferred redraws kept as drawn (INFERRED / photo-mismatch notes in flags.json).
2. k-pc60: keep as drawn, 2000 brushed silver per catalog spec (reissue photo note in flags.json).
3. Replacing the 3 Nov 23 icons (k-atdesk, k-attower, k-babyat from 34ce477) when wiring public/ later: approved (plus k-xt and the 32 placeholders).
4. bench_case_fronts.py side effect (bench room case sprites are cut from k-* icons): approved to proceed when wiring public/ later.
5. Camera: straight front elevation for all 36 (no side-view exception).
6. k-north (Chalk White + oak) vs k-northxl (charcoal + walnut): approved as drawn.
7. k-r4 redrawn in the real Titanium Grey colourway to separate it from black monoliths (only k-r4 changed after the audit; 35/35 others byte-identical).
8. k-airflow: approved as drawn (2012-style 2 x 5.25 bays + mesh front + 2 blue-LED fans).

Rebuild + verify, from scripts/:
  python3 build.py var/rebuild          # then compare with ../icons_v5
  bash qa/run.sh                        # icon_qa 36 PASS/0 WARN/0 FAIL, rulebook, AA probe, stray, 3x determinism
Sheets (from scripts/): python3 sheets.py
