# Batch 12A non-hardware v5 SotN icons (Grok Game Dev, Dec 13 2026 CT)

STATUS: LEAN STAGING after Andrew's Dec 13 review. Staged only; public/ untouched, no PR. Base: main e3d699c2fec5.

39 staged files in icons_v5/ (<id>_v5sotn.png): 15 materials (14 GAME rows + placeholder-era), 5 facilities at 128 (servers, bench, mine, cluster, rigs)
+ museum-32 (native 32x32 badge, 11 colours, kept), 18 eras. Mapping/targets: icon_id_map.json. Calls and photo-check status per icon: flags.json. Sources: SOURCES.txt.

## Andrew's Dec 13 calls
- museum-32 stays native 32x32.
- NOT staged: facilities/museum.png (no 128 replacement). PENDING WIRING ACTION: delete public/icons/facilities/museum.png (16x16, unused in src) and its 2 test lines
  (tests/unit/content.test.js, tests/unit/shrinkIcons.test.js) when public/ is wired later.
- placeholder-era: v5 anti-static bag staged. PENDING WIRING ACTION: use it as public/icons/placeholder-era.png in place of placeholder-era.svg at
  src/lib/iconFallback.js:5, src/components/ui/image.jsx:12, tests/e2e/museum.spec.js:142, tests/unit/content.test.js:70.
- Kept v5: minis (PDP-8), workstations, laptops, loom. Redone: consoles (console + TV, straight-on), mine (face-out fanned GPUs on an open frame).
- Polish: silicon re-centred, bounce rim removed in leg gaps (silicon, germanium), radios horn is a flared bell with a throat; supercomputers (blue/silver, Cray photo) and laptops (beige, Compaq photo) recoloured after the photo check.
- Original kept by Andrew, Dec 13 (no v5 staged, existing public/icons files stay): timber, paper, filament, tubes, cpu.

## Rebuild / QA
python3 scripts/build.py icons_v5 | QA + 3-build SHA-256: python3 scripts/qa/run12a.py | proof sheets: python3 scripts/sheets.py (proofs not committed).
Engine: 11C kit chain (cpukit/storagekit/coolkit/powerkit/casekit/monkit/srvkit from grok/server-machines-11c-icons-v5 @ a240498) with cpukit balance patched to 48..50 colours;
specs in scripts/specs12a.py, badge in scripts/badge32.py. Procedural pixels, crc32 seeds, no AI output. Rules: 128x128, ground #0D0E20, <=50 colours, no #FFFFFF/#000000,
brightest RGB sum <751, 0 AA/stray, warm top-left key, >=3 macro regions at 64 px, no text.

## Manifest (main e3d699c)
- GAME rows: src/lib/gameConfig.js BUSINESSES[].icon (public/icons/*.png and public/icons/eras/*.png).
- Facilities: src/lib/facilities.js (servers/bench/mine/cluster), src/lib/rigs.js (rigs), src/lib/hub.js (museum-32).
- placeholder-era.svg: src/lib/iconFallback.js:5, src/components/ui/image.jsx:12, tests/e2e/museum.spec.js:142, tests/unit/content.test.js:70.
