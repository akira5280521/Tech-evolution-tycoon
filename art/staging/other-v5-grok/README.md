# Other (Removable & Expansion) v5 SotN - Grok staging (Batch 10, approved by Andrew Dec 12, 2026)
Staging only: nothing here is wired into public/ or the game.

- icons_v5/<key>_v5sotn.png: 39 approved Other icons (23 r-* drives/recorders/USB key + 16 x-* expansion cards/boxes, Jun 1971 - Jun 2018), 128x128 on #0D0E20.
  Camera by class: expansion cards = straight component face, fingers down (ISA bracket RIGHT, PCI/PCIe bracket LEFT);
  S-100 (x-88sio) and Apple II (x-langcard, x-softcard) cards have no bracket (bus exceptions);
  internal bay drives (8-inch, 5.25-inch, 3.5-inch, optical) = faceplate front elevation;
  external floppy/optical boxes (r-disk2, r-810, r-1541, r-hddvd) and interface boxes (x-trsei, x-mpu401) = front elevation;
  cassette recorders (r-ctr41, r-datasette, r-atari410), flat cartridge drives (r-zip, r-ez135) and the USB key (r-usbkey) = straight top-down.
- icon_id_map.json: maps all 39 catalog ids to icons_v5/<key>_v5sotn.png.
- proofs/: overview_other_v5_64px.png, proof_other_v5_01..04.png, check8x/check8x_other_01..13.png.
- QA_SUMMARY.md, flags.json (photo sources, mismatches, inferred details, Andrew's 7 decisions in _approvals, per-entry decision, 0 open calls), LESSONS.md, SOURCES.txt.
- scripts/: generator (build.py, specs.py, soundkit.py, monkit.py, casekit.py, powerkit.py, coolkit.py, storagekit.py, cpukit.py), dbl.py (3 clean builds + sha256),
  sheets.py (overview, proof and 8x sheets), mkflags.py (provenance only: needs the box reference manifest and would rewrite flags.json),
  data/ (order.txt, catalog_other_39_raw.json, repo_icon_history.json),
  qa/ (run.sh, icon_qa.py, rulebook_scratch.py + vendored rulebook_check.py, aa_probe.py, saved sha256 and QA outputs).
  Reference photos are not staged. All paths are relative to this folder, so a clean rebuild works anywhere.

Andrew's decisions (Dec 12, 2026):
1. Inferred/mismatched photos (r-sa400, r-ctr41, r-12mb, x-langcard, x-aha1540, r-dvdrw, r-360k): keep as drawn with INFERRED / photo notes in flags.json.
2. Box/media-only photos (x-sixpak, x-wintvhd, x-4k60, r-ls120, r-ez135): keep as drawn with INFERRED notes in flags.json.
3. x-mpu401: keep as drawn (front box elevation with DINs/jacks; note logged in flags.json).
4. r-zip: keep as drawn (top-down external drive; note logged in flags.json).
5. x-hd60 / x-4k60: keep as two distinct icons (#38 and #39; note logged in flags.json).
6. Replacing all 39 existing icons (4 Dec 9 signed-off + 11 Dec 9 drafts + 24 Nov 21-29 placeholders) when wiring public/ later: approved for all 39.
7. Wiring notes: keep benchSlots.js /rooms/bench/sprites/ intact for r-360k and r-144, and stop icon_mixed_topdown.py and icon_batch0.py from regenerating r-* IDs when wiring public/.

Previously signed-off icons (Claude mixed batch 1 / 5-category batch A, "signed off as-is Dec 9" in scripts/art/icon_mixed_topdown.py): r-8inch, r-sa400, r-datasette, r-ctr41. Decision 6 approves replacing them when wiring.

Room note: benchSlots.js shows r-360k and r-144 with separate room sprites under public/rooms/bench/sprites/; no script slices public/icons/bench/r-* or x-*.
When wiring, keep those room sprites intact and stop icon_mixed_topdown.py / icon_batch0.py from regenerating r-* ids (decision 7).

Rebuild + verify, from scripts/:
  python3 build.py var/rebuild          # then compare with ../icons_v5
  bash qa/run.sh                        # icon_qa 39 PASS/0 WARN/0 FAIL, rulebook, AA probe, stray, 3x determinism
Sheets (from scripts/): python3 sheets.py
