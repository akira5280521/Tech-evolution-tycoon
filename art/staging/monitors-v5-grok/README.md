# Monitors v5 SotN - Grok staging (Batch 8, approved by Andrew Dec 12, 2026)
Staging only: nothing here is wired into public/ or the game.

- icons_v5/<key>_v5sotn.png: 22 approved Monitor icons (Jun 1976 - Mar 2024), 128x128 on #0D0E20, straight front elevation
  (y-supermod, an RF modulator board, is drawn as a straight-on component face: approved exception, decision 3).
- icon_id_map.json: maps all 22 catalog ids to icons_v5/<key>_v5sotn.png.
- proofs/: overview_monitors_v5_64px.png, proof_monitors_v5_01..03.png, check8x/check8x_monitors_01..08.png.
- QA_SUMMARY.md, flags.json (photo sources, mismatches, inferred details, Andrew's 7 decisions in _approvals, per-entry decision, 0 open calls), LESSONS.md, SOURCES.txt.
- scripts/: generator (build.py, specs.py, monkit.py, casekit.py, powerkit.py, coolkit.py, storagekit.py, cpukit.py), dbl.py (3 clean builds + sha256),
  sheets.py (overview, proof and 8x sheets), mkflags.py (provenance only: needs the box reference manifest and would rewrite flags.json),
  data/ (order.txt, catalog_monitors_22.json),
  qa/ (run.sh, icon_qa.py, rulebook_scratch.py + vendored rulebook_check.py, aa_probe.py, saved sha256 and QA outputs).
  Reference photos are not staged. All paths are relative to this folder, so a clean rebuild works anywhere.

Andrew's decisions (Dec 12, 2026):
1. y-8513: keep as drawn (inferred PS/2-style front, rear-only photo, noted in flags.json).
2. y-pg32: keep as drawn (inferred ultra-thin bezel + violet OLED glass, rear-view promo photo, noted in flags.json).
3. y-supermod: approved component-face straight-on exception as drawn.
4. y-multisync: approved as drawn (1985 squarer proportions + MultiSync 3V test chart).
5. y-adm3a: approved whole-terminal front elevation as drawn (inferred hood/screen).
6. y-5151: approved with green phosphor text so it separates cleanly from 5153/5154.
7. Replacing all 22 existing icons (15 from 34ce477 + 7 Nov 29 drafts) when wiring public/ later: approved for all 22.

Room note: no script in scripts/art reads public/icons/bench/y-*.png; the bench monitor room sprites (monitor-5151/vga/ms3d.png, screens/*) are separate files,
so wiring these icons does not change the bench room.

Rebuild + verify, from scripts/:
  python3 build.py var/rebuild          # then compare with ../icons_v5
  bash qa/run.sh                        # icon_qa 22 PASS/0 WARN/0 FAIL, rulebook, AA probe, stray, 3x determinism
Sheets (from scripts/): python3 sheets.py
