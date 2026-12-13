# Server/Research Machines Part 1 v5 SotN - Grok staging (Batch 11A, approved by Andrew Dec 12, 2026)
Staging only: nothing here is wired into public/ or the game.

- icons_v5/<key>_v5sotn.png: 36 approved Server/Research Machines icons (#1 tab601 1931 -> #36 beowulf Jun 1994, first 36 of catalog "## Server/Research Machines (106)" by release date), 128x128 on #0D0E20.
  Camera: cabinets, mainframes, consoles, towers, racks = straight front elevation; sm-core (core plane) and ibm3081 (TCM) = straight top-down; sm-2361 = module component face.
  systempro and beowulf drawn without monitor/keyboard (Dec 11 CRT rule).
- icon_id_map.json: maps all 36 catalog ids to icons_v5/<key>_v5sotn.png.
- proofs/: overview_server11a_v5_64px.png, proof_server11a_v5_01..04.png, check8x/check8x_server11a_01..12.png.
- QA_SUMMARY.md, flags.json (photo sources, mismatches, inferred details, Andrew's 9 decisions in _approvals, per-entry decision, 0 open calls), LESSONS.md, SOURCES.txt.
- scripts/: generator (build.py, specs.py, soundkit.py, monkit.py, casekit.py, powerkit.py, coolkit.py, storagekit.py, cpukit.py), dbl.py (3 clean builds + sha256),
  sheets.py (overview, proof and 8x sheets),
  data/ (order.txt, catalog_server11a_36_raw.json, repo_icon_history.json),
  qa/ (run.sh, icon_qa.py, rulebook_scratch.py + vendored rulebook_check.py, aa_probe.py, saved sha256 and QA outputs).
  Reference photos are not staged. All paths are relative to this folder, so a clean rebuild works anywhere.

Andrew's decisions (Dec 12, 2026):
1. Partial-machine views (pdp1, cdc6600, ibm3081, sm-2361, sm-mos145): keep as drawn with INFERRED / partial-subject notes in flags.json.
2. Inferred cabinets (sa-ap120b, tandem): keep as drawn with INFERRED / photo notes in flags.json.
3. sa-fps164 (MISSING_PHOTO + INFERRED): keep as drawn with MISSING_PHOTO and INFERRED notes in flags.json.
4. B&W color inferences & ibm3090 small-photo detail (mark1, ibm704, ibm650, ymp, ibm3090): keep as drawn with INFERRED notes in flags.json.
5. pdp10: keep as drawn (log KI10-vs-KA10 revision note in flags.json).
6. cm5: keep as drawn with red LED columns (log catalog spec note in flags.json).
7. systempro & beowulf: keep as drawn without monitor/keyboard (log omission notes in flags.json).
8. Replacing all 36 existing icons (cray1, xmp, 11 from cf0630f, tab601, 22 Nov 29 drafts) when wiring public/ later: approved for all 36.
9. Wiring notes: stop scripts/art/tab601.py from writing public/icons/parts/tab601.png when wiring public/ later; keep /rooms/servers/sprites/ scripts (cray_front.py, room_leds.py, roomLeds.js, serversRoom.js) untouched.

Previously approved icons: cray1 and xmp (Andrew approved the straight-on icons Dec 4, PR #181, 54a45b9). Decision 8 approves replacing them when wiring.

Room note: serversRoom.js, cray_front.py, room_leds.py and roomLeds.js use /rooms/servers/sprites/ for these machines, not the part icons; no script slices public/icons/parts for these 36 ids. scripts/art/tab601.py also writes public/icons/parts/tab601.png, so it must stop doing so when wiring (decision 9).

Rebuild + verify, from scripts/:
  python3 build.py var/rebuild          # then compare with ../icons_v5
  bash qa/run.sh                        # icon_qa 36 PASS/0 WARN/0 FAIL, rulebook, AA probe, stray, 3x determinism
Sheets (from scripts/): python3 sheets.py

Status: APPROVED by Andrew, Dec 12, 2026. 0 open calls.
