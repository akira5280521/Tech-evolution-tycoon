# Network v5 SotN - Grok staging (Batch 9, approved by Andrew Dec 12, 2026)
Staging only: nothing here is wired into public/ or the game.

- icons_v5/<key>_v5sotn.png: 39 approved Network icons (Mar 1972 - Jan 2024), 128x128 on #0D0E20.
  Camera by class: expansion cards = straight component face, fingers down (ISA bracket RIGHT, PCI/PCIe bracket LEFT);
  S-100, Apple II, Mini PCIe and M.2 2230 cards have no bracket (approved bus exceptions, decision 6);
  external modems, hubs, switches, routers, MAU and transceiver = straight front elevation (rack ears on rack gear);
  flat desktop objects (o-cat, o-vicmodem, n-localtalk, l-nvlink, l-nvswitch) = straight top-down.
- icon_id_map.json: maps all 39 catalog ids to icons_v5/<key>_v5sotn.png.
- proofs/: overview_network_v5_64px.png, proof_network_v5_01..04.png, check8x/check8x_network_01..13.png.
- QA_SUMMARY.md, flags.json (photo sources, mismatches, inferred details, Andrew's 7 decisions in _approvals, per-entry decision, 0 open calls), LESSONS.md, SOURCES.txt.
- scripts/: generator (build.py, specs.py, soundkit.py, monkit.py, casekit.py, powerkit.py, coolkit.py, storagekit.py, cpukit.py), dbl.py (3 clean builds + sha256),
  sheets.py (overview, proof and 8x sheets), mkflags.py (provenance only: needs the box reference manifest and would rewrite flags.json),
  data/ (order.txt, catalog_network_39.json, repo_icon_history.json),
  qa/ (run.sh, icon_qa.py, rulebook_scratch.py + vendored rulebook_check.py, aa_probe.py, saved sha256 and QA outputs).
  Reference photos are not staged. All paths are relative to this folder, so a clean rebuild works anywhere.

Andrew's decisions (Dec 12, 2026):
1. Inferred front/hardware redraws (l-3705, o-cat, n-localtalk, l-synoptix, o-14k, n-80103a): keep as drawn with INFERRED / photo notes in flags.json.
2. Era-correct revision redraws (n-tokenring, n-pro1000, n-killer, n-aqc107, l-cat5000, l-nexus5000): keep as drawn with INFERRED / mismatch notes in flags.json.
3. n-orinoco: approved as drawn (PCI carrier with PC card seated).
4. l-nvswitch: approved as drawn (2018 NVSwitch chip package top-down).
5. Near-identical pairs (o-300 vs o-1200, n-ax200 vs n-be200): approved as drawn (notes logged in flags.json).
6. Bracketless bus exceptions (S-100, Apple II, Mini PCIe, M.2 2230): approved as drawn.
7. Replacing all 39 existing icons (7 from cf0630f + 12 Dec 8-9 drafts + 20 placeholders) when wiring public/ later: approved for all 39.

Room note: the 7 servers-room network sprites (l-synoptix, l-cat5000, l-cat6500, l-nexus5000, l-is4, l-edr, l-quantum) are separate files under
public/rooms/servers/sprites/; no script slices public/icons/*/l-*, n-* or o-*, so wiring these icons does not change the servers room.

Rebuild + verify, from scripts/:
  python3 build.py var/rebuild          # then compare with ../icons_v5
  bash qa/run.sh                        # icon_qa 39 PASS/0 WARN/0 FAIL, rulebook, AA probe, stray, 3x determinism
Sheets (from scripts/): python3 sheets.py
