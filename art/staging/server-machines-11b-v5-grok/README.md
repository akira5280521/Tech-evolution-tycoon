# Server/Research Machines Part 2 v5 SotN - Grok staging (Batch 11B, approved by Andrew Dec 13, 2026)
Staging only: nothing here is wired into public/ or the game.

- icons_v5/<key>_v5sotn.png: 27 approved Server/Research Machines icons (#37 alpha8400 Apr 1995 -> #63 bladeB2 Jun 2006, items 37-63 of catalog "## Server/Research Machines (106)" by release date), 128x128 on #0D0E20.
  Camera: cabinets, supercomputers, racks, blade chassis = straight front elevation; sc-ppro, sc-power4, sc-optimon, sc-5160, sm-rdimm, sm-fbdimm, sa-csx600 and bladeB2 = straight top-down / component face; sc-zeon400 = straight cartridge face.
- icon_id_map.json: maps all 27 catalog ids to icons_v5/<key>_v5sotn.png.
- proofs/: overview_server11b_v5_64px.png, proof_server11b_v5_01..03.png, check8x/check8x_server11b_01..09.png.
- QA_SUMMARY.md, flags.json (photo sources, mismatches, inferred details, mirror and proportion notes, Andrew's 7 decisions in _approvals, per-entry decision, 0 open calls), LESSONS.md, SOURCES.txt.
- scripts/: generator (build.py, specs.py, srvkit.py, soundkit.py, monkit.py, casekit.py, powerkit.py, coolkit.py, storagekit.py, cpukit.py), dbl.py (3 clean builds + sha256),
  sheets.py (overview, proof and 8x sheets),
  data/ (order.txt, catalog_server11b_27_raw.json, repo_icon_history.json),
  qa/ (run.sh, icon_qa.py, rulebook_scratch.py + vendored rulebook_check.py, aa_probe.py, saved sha256 and QA outputs).
  Reference photos are not staged. All paths are relative to this folder, so a clean rebuild works anywhere.

Andrew's decisions (Dec 13, 2026):
1. Wrong-era/substitute photos (rack2u, dl380, z900, xt3): keep as drawn with INFERRED / photo / substitute notes in flags.json.
2. Partial/non-front views (alpha8400, earthsim, sc-power4, sc-optimon, sa-csx600): keep as drawn with INFERRED / partial / abstract-emblem notes in flags.json.
3. Left-right mirrored icons (t90, t3e, origin2000, corkboard): keep as drawn for top-left key-light consistency; log mirror notes in flags.json.
4. Taller 2U (~3.4:1) and 3U rlx (~2.9:1) proportions: approved for 64 px readability; log notes in flags.json.
5. Generic/representative parts (sm-rdimm, sm-fbdimm, bladeB2, rack2u without wordmarks/labels): keep as drawn; log notes in flags.json.
6. Replacing all 27 existing icons (8 from cf0630f + 12 6fd29c4 + 7 3809c1f) when wiring public/ later: approved for all 27.
7. Wiring notes: keep /rooms/servers/sprites/ and room_leds.py / roomLeds.js / serversRoom.js untouched.

Room note: rack2u, bladeB2, alpha8400, e10k and origin2000 have separate /rooms/servers/sprites/<id>.png room sprites used by scripts/art/room_leds.py -> src/lib/rooms/roomLeds.js and serversRoom.js; they do not read the part icons and stay untouched (decision 7). No script on main writes or slices public/icons/parts/<id>.png for these 27 ids.

Rebuild + verify, from scripts/:
  python3 build.py var/rebuild          # then compare with ../icons_v5
  bash qa/run.sh                        # icon_qa 27 PASS/0 WARN/0 FAIL, rulebook, AA probe, stray, 3x determinism
Sheets (from scripts/): python3 sheets.py

Status: APPROVED by Andrew, Dec 13, 2026. 0 open calls.
