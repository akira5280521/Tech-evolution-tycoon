# Server/Research Machines Part 3 v5 SotN - Grok staging (Batch 11C, approved by Andrew Dec 13, 2026)
Staging only: nothing here is wired into public/ or the game.

- icons_v5/<key>_v5sotn.png: 43 approved Server/Research Machines icons (#64 sa-c870 Jun 2007 -> #106 sa-gb200 Mar 2024, items 64-106 of catalog "## Server/Research Machines (106)" by release date; completes all 106/106), 128x128 on #0D0E20.
  Camera: cabinets, supercomputers, racks, 1U/2U/4U, mining frames, GB200 NVL72 rack = straight front elevation; CPUs, DDR3 RDIMM, SXM/OAM modules and calx (open tray) = straight top-down; accelerator/mining cards = straight shroud face, fingers down, PCIe bracket left (sa-m2050 bracketless as photographed).
  artix5870, alder7970, raster1080, raster4090 are byte-identical to the approved Graphics v5 icons v-5870, v-7970, v-1080, v-4090 (main public/icons/bench/, PR #241).
- icon_id_map.json: maps all 43 catalog ids to icons_v5/<key>_v5sotn.png.
- proofs/: overview_server11c_v5_64px.png, proof_server11c_v5_01..05.png, check8x/check8x_server11c_01..15.png.
- QA_SUMMARY.md, flags.json (photo sources, wrong-subject/rear-view/substitute/inferred details, shared Graphics icons, near-identical pairs, Andrew's 7 decisions in _approvals, per-entry decision, 0 open calls), LESSONS.md, SOURCES.txt.
- scripts/: generator (build.py, specs.py, b11.py (11B helpers), srvkit.py, gpukit.py + gspecs.py (approved Graphics v5 card kit/specs), soundkit.py, monkit.py, casekit.py, powerkit.py, coolkit.py, storagekit.py, cpukit.py), dbl.py (3 clean builds + sha256),
  sheets.py (overview, proof and 8x sheets),
  data/ (order.txt, catalog_server11c_43_raw.json, repo_icon_history.json),
  qa/ (run.sh, icon_qa.py, rulebook_scratch.py + vendored rulebook_check.py, aa_probe.py, saved sha256 and QA outputs).
  Reference photos are not staged. All paths are relative to this folder, so a clean rebuild works anywhere.

Andrew's decisions (Dec 13, 2026):
1. Wrong-subject photos (tensorV100, tensorB200, sa-c870, sa-gb200): keep as drawn with INFERRED / wrong-subject notes in flags.json.
2. Rear-view or partial photos (rack1, rack4, ocp1, tensorP100, tensorH100, calx): keep as drawn with INFERRED / rear-view / partial notes in flags.json.
3. Wrong-revision or substitute photos (sc-e52670, rack-4u8, raster3060, rack-t6, sa-m2050): keep as drawn with INFERRED / revision / substitute notes in flags.json.
4. Mining cards & shared Graphics photos (artix5870, alder7970, raster1080, raster4090 matching approved Graphics v5 icons; raster3090 with gunmetal frame): keep as drawn; log notes in flags.json.
5. Near-identical pairs, taller 1U/2U rack proportions, and omitted wordmarks/kanji emblems: approved as drawn with notes logged in flags.json.
6. Replacing all 43 existing icons (xk7 + 8 Dec 4 mine-rig + 7 cf0630f + 14 6fd29c4 + 4 3809c1f + 9 Nov 20-21 placeholders) when wiring public/ later: approved for all 43.
7. Wiring notes: stop scripts/art/mine_rig.py (those 8 files) and scripts/art/icon_batch3.py (xk7.png) from writing public/ when wiring later; keep public/rooms/mine/ (mineRoom.js) and /rooms/servers/sprites/ (room_leds.py, room_anim2.py, roomLeds.js, serversRoom.js) untouched.

Wiring note: scripts/art/mine_rig.py writes public/icons/parts/{artix5870,artix5970,alder6990,alder7970,rack-4u8,rack-t6,rack-t8,rack-t12}.png and scripts/art/icon_batch3.py writes public/icons/parts/xk7.png; both must stop writing those icons when wiring (decision 7). The mine room sprites in public/rooms/mine/ and the /rooms/servers/sprites/ room sprites are separate files and stay untouched.

Rebuild + verify, from scripts/:
  python3 build.py var/rebuild          # then compare with ../icons_v5
  bash qa/run.sh                        # icon_qa 43 PASS/0 WARN/0 FAIL, rulebook, AA probe, stray, 3x determinism
Sheets (from scripts/): python3 sheets.py

Status: APPROVED by Andrew, Dec 13, 2026. 0 open calls.
