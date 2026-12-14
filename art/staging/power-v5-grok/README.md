# Power v5 SotN - Grok staging (Batch 5, approved by Andrew Dec 12, 2026)
Staging only: nothing here is wired into public/ or the game.

- icons_v5/<key>_v5sotn.png: 24 approved Power icons (Feb 1951 - Jun 2024), 128x128 on #0D0E20.
- icon_id_map.json: maps all 24 catalog ids to icons_v5/<key>_v5sotn.png.
- proofs/: overview_power_v5_64px.png, proof_power_v5_01..03.png, check8x/check8x_power_01..08.png.
- QA_SUMMARY.md, flags.json (photo sources, shared photos, inferred details, Andrew's 4 decisions in _approvals), LESSONS.md, SOURCES.txt.
- scripts/: generator (build.py, specs.py, powerkit.py, coolkit.py, storagekit.py, cpukit.py), dbl.py (3 clean builds + sha256),
  sheets.py (overview, proof and 8x sheets), data/ (order.txt, catalog_power_24.json),
  qa/ (run.sh, icon_qa.py, rulebook_scratch.py + vendored rulebook_check.py, aa_probe.py, saved sha256 and QA outputs).
  Reference photos are not staged. All paths are relative to this folder, so a clean rebuild works anywhere.

Andrew's decisions (Dec 12, 2026):
1. PC PSU camera split (1983-2002 rear fan face; 2004+ bottom fan face with cable end on right): Approved as drawn.
2. Replacing the 5 pre-v5 Nov 23 icons (mgset, psuAT, psu400, p-at150, p-at230) when wiring public/ later: Approved for all 5 (plus ups and the 18 placeholders).
3. smartups: Keep as drawn (tower per photo; rack-shelf spec discrepancy noted in flags.json).
4. ups (1967): Keep as drawn (stand-in/inferred note in flags.json).

Rebuild + verify, from scripts/:
  python3 build.py /tmp/power_rebuild   # then compare with ../icons_v5
  bash qa/run.sh                        # icon_qa 24 PASS/0 WARN/0 FAIL, rulebook, AA probe, stray, 3x determinism
Sheets (from scripts/): python3 sheets.py
