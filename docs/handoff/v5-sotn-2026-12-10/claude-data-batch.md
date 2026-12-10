# Claude data batch: counterparts, text and year flags (Tech Evolution Tycoon)

Prepared by Grok, Thu Dec 10, 2026, about 1:30 PM CT. Baseline: main ae9748d (v0.0.37).
Research and handoff only. Nothing was edited, committed or pushed. PR #235 is untouched.
Companion files: reference-lock.md and reference-lock.csv (the 26 items with sources, photos, landmarks).

Legend for "OK": NO = safe for Claude to apply as written (docs or generator only, nothing the player sees).
YES = needs Andrew OK (changes a game year, player-facing text, or a rule wording).

## 0. Summary counts
- Confirmed, no change needed: 3 items (the 7 display names, EPYC/"Alder Epic", WiseMouse Optical 2000).
- Batch edits proposed: 12 (D-1 to D-12).
  - NO (docs/generator only): 4 (D-1, D-2, D-8, D-11).
  - YES (needs Andrew OK): 8 (D-3, D-4, D-5, D-6, D-7, D-9, D-10, D-12).
- The 7 duplicate display names need NO further change (section 1).

## 1. Confirmed, no change needed
- The 7 display names from #222 are all in place and unique on ae9748d: facilities.js:110 artix5870 "Artix 5870 mining card"; :113 alder7970 "Alder 7970 mining card"; :120 raster1080 "Raster 1080 compute card"; :125 raster4090 "Raster 4090 compute card"; :129 ddr3_2 "2 GB DDR3-1333 mining stick"; :191 psuAT "192 W AT plant supply"; :203 l-nvlink "Raster Link cluster bridge". The bench twins keep v-5870 "Artix 5870", v-7970 "Alder 7970", v-1080 "Raster 1080", v-4090 "Raster 4090", m-ddr3a "2 GB DDR3-1333", p-at150 "192 W AT supply", br-nvlink "Raster Link bridge". 0 duplicates across 768 names. Covered by tests/unit/displayNames.test.js:15-41.
- EPYC: the real chip line is spelled EPYC everywhere in the repo. The in-game parody "Alder Epic 7601/7742" stays (Andrew approved).
- WiseMouse Optical (ms-optical) is 2000: museum.js:27.
- RAM price multiplier and speed rule: unchanged and tested (benchParts.js:76-91; facilities.js:1680-1683).
- Chipset/tier: unchanged except the b-nf3gb wording (D-12). 17 of 139 boards have a chipset field; the GD-84 backfill has no PR (see section 4).

## 2. Real-counterpart metadata for the 26
The repo has no data field for a real-world counterpart, and the game must not show real company names (docs/hardware/real-counterparts-2026-12-09.md lines 9-11). So the place for it is that docs file, which already lists all 26 (added in #230). Compared row by row with the reference lock, the counterparts agree on all 26 ids. Differences are only in detail (dates, sources, photo links), which the lock file keeps.
The Drive catalog on the box still says "unknown" for the 26 because its generator (/workspace/audits/catalog/gen.mjs:13-14, 34) reads /workspace/audits/real-specs-2026-12-03.csv, which has no rows for them, and does not read the Dec 9 doc.

## 3. Ordered batch list

D-1. Catalog generator: read the Dec 9 counterparts doc.
- File: /workspace/audits/catalog/gen.mjs (outside the repo), lines 20-33 (the extraReal map).
- Field: extraReal.
- Current: no entry for the 26.
- Proposed: add one extraReal entry per id from docs/hardware/real-counterparts-2026-12-09.md (26 entries), for example "artix5870": "ATI Radeon HD 5870 (Cypress XT), 1 GB GDDR5, 188 W", or parse the doc's tables automatically. Then regenerate the catalog at main ae9748d.
- Reason: the catalog still lists 26 "unknown" although the doc has them.
- OK: NO (audit tooling outside the repo; no game change).

D-2. Catalog regeneration note.
- File: /workspace/audits/catalog/Grok - Current In-Game Hardware & Parts Catalog (main).md, line 3 (source line).
- Current: "Source: main @ 7f544a2..., generated Dec 8, 2026".
- Proposed: regenerate from main ae9748d and update the source line and the footer "unknown" count (should drop from 26 to 0 if D-1 is done). The catalog also still uses names from before the #219/#222 renames for 5 of the 26.
- OK: NO. Uploading the regenerated catalog to Drive is a separate step that needs Andrew's OK.

D-3. ddr3_2 year.
- File: src/lib/facilities.js:129 (id ddr3_2).
- Field: year.
- Current: 2008.
- Proposed: 2007 (releaseMonths "mem-ddr3-1333" is June, which matches the May 2007 kit announcements).
- Also affected if changed: bench stick m-ddr3a "2 GB DDR3-1333" (benchParts.js:383) is also 2008 and shares the same research id, so it should move with it or the twins disagree.
- Reason: first 2 GB DDR3-1333 kits announced May 2007 (OCZ May 23, Corsair May 26, 2007; TechPowerUp 31637 and 31805). The game's 2008 follows the X58/Core i7 era.
- OK: YES (game year; the year gates when the part opens, facilities.js:1128-1132).

D-4. rack-t6 text.
- File: src/lib/facilities.js:117 (id rack-t6).
- Field: spec.
- Current: "An open frame of aluminium extrusion for six cards on risers. Miners bolted these together before shops sold them."
- Proposed: "An open frame of aluminium extrusion for six cards on risers. Miners bolted these together themselves; sold T-slot trays for six GPUs were advertised from January 2014."
- Reason: the Spotswood Open-frame Mining Tray (anodized aluminium T-slot, six GPUs, two PSUs) was posted on the Linus Tech Tips forum on 16 Jan 2014. The doc docs/hardware/real-counterparts-2026-12-09.md:21 repeats "before ready-made frames were sold" and would need the same wording.
- OK: YES (player-facing text).

D-5. ms-wooden text.
- File: src/lib/museum.js:21 (id ms-wooden).
- Field: spec.
- Current: "1964: a wooden box on two metal wheels, built for the first demo of a mouse."
- Proposed: "1964: a wooden box on two metal wheels, built by Engelbart's team; shown to the public on 9 December 1968."
- Reason: the prototype was built in 1964 and first shown publicly at "The Mother of All Demos", 9 Dec 1968 (Wikipedia, Computer mouse). The museum's own LAUNCH_DAYS entry (museum.js:242) already says 1968-12-09. Year 1964 stays.
- OK: YES (player-facing text).

D-6. kb-modelm text.
- File: src/lib/museum.js:13 (id kb-modelm).
- Field: spec.
- Current: "1985: the 101-key layout most keyboards still follow, built like a tank."
- Proposed: "1985: IBM's Model M family began; from 1986 the PC AT and XT shipped with the 101-key layout most keyboards still follow, built like a tank."
- Reason: Model M family started 1985; the 101-key board shipped with the PC AT/XT from 1986 (Wikipedia, Model M keyboard). Year 1985 stays.
- OK: YES (player-facing text).

D-7. The "a AM3+" article bug.
- File: src/lib/itemInfo.js:463.
- Field: the CPU effect sentence.
- Current: `It needs a ${SOCKET_NAMES[part.socket]} board whose chipset supports it, ...`
- Proposed: pick the article from the socket name: "an" before a vowel sound, so "an AM3+ board", "an AM4 board", "an AM5 board", "an LGA775 board" (L is "el"), and keep "a" for Socket 370, Slot 1, Z80 and the like. Socket names are in facilities.js:1256-1266.
- Reason: reads "It needs a AM3+ board" (known bug, still unfixed).
- OK: YES (player-facing text; still awaiting Andrew).

D-8. ms-optical year note.
- File: docs/hardware/real-counterparts-2026-12-09.md:49 (docs only).
- Current: "Microsoft IntelliMouse Optical".
- Proposed: add "(introduced January 2000, on sale April 2000; the IntelliEye optical sensor first shipped in 1999 on the Explorer)".
- Reason: the game year 2000 is right for the IntelliMouse Optical; 1999 was the first optical. No game change.
- OK: NO for the docs line. (Do not change the game year.)

D-9. Camera wording for keyboards and mice.
- File: docs/game-rules.md:311-315 (and docs/art-rulebook.md:13).
- Current: game-rules lists "peripherals" under "straight front elevation".
- Proposed: say that keyboard and mouse icons show the top face flat to the camera (keyboard stood up facing the viewer, mouse seen from above), still straight-on, never 3/4 or isometric.
- Reason: Andrew's decision, Dec 8, 2026.
- OK: YES (rule wording in the repo; ask Andrew before editing rules).

D-10. Art follow-up, not a data edit (listed so it is not lost).
- Files: public/icons/museum/*.png (20 peripherals).
- Current: 13 of the 20 carry a baked text caption (kb-asr33, ms-wooden, ms-alto, kb-modelf, ms-green, ms-lisa, kb-modelm, kb-extended, kb-natural, kb-g15, ms-mx518, kb-k70, kb-60he); several mice and keyboards are drawn in 3/4 on a pad.
- Proposed: art pass, not data: remove all baked text and redraw the top face flat to the camera. The four GPUs and rack-t6 have no text.
- OK: YES (art; not for this batch).

D-11. Optional docs detail for rack-t6 and ddr3_2 in the counterparts doc.
- File: docs/hardware/real-counterparts-2026-12-09.md:21-22.
- Current: rack-t6 "No single product: ..."; ddr3_2 "A generic JEDEC 2 GB DDR3-1333 unbuffered desktop DIMM, PC3-10600 (240-pin)".
- Proposed: add the closest dated real product for rack-t6 (Spotswood Open-frame Mining Tray, Jan 2014) and the first-kit date for ddr3_2 (May 2007), so the doc matches the lock file.
- OK: NO (docs only), unless the wording touches the "before ready-made frames were sold" claim, which ties to D-4.

D-12. b-nf3gb chipset field uses the parody.
- File: src/lib/benchParts.js:229 (id b-nf3gb).
- Field: chipset (in the extra object).
- Current: "nFuse3 250Gb".
- Proposed: depends on Andrew. If the field is the real chipset code, as its comment at benchParts.js:48 says ("the real chipset code"), it should be "nForce3 250Gb". If the field is player-facing and must use parody names, "nFuse3 250Gb" stays.
- Reason: renamed in #225 together with the board's display name. Players see "nFuse3 250Gb chipset, ..." in the board's ? box (itemInfo.js:462). docs/hardware/ram-chipset-2026-12-08.md:43 also says nFuse3.
- OK: YES.

## 4. GD-84 chipset-backfill draft PR
No PR exists on GitHub (open PRs: #235 draft, #229 draft). No remote branch named chipset-backfill. Only a local worktree /workspace/tet-chipset on branch feat/chipset-backfill, created from f76916f, with no commits and a clean tree. Nothing to check for CI or merge; nothing merged. Nothing was changed.

## 5. Items that need Andrew's OK (8)
D-3 ddr3_2 year 2008 to 2007 (and m-ddr3a); D-4 rack-t6 text; D-5 ms-wooden text; D-6 kb-modelm text; D-7 "a AM3+" article; D-9 camera wording in the rules; D-10 art pass for the museum icons; D-12 b-nf3gb chipset code. Separately, uploading a regenerated catalog to Drive would also need his OK.

## Andrew's decisions (Dec 10, 2026, 1:35 PM CT)
- D-3 APPROVED: move ddr3_2 AND its bench twin m-ddr3a (shared research id) from 2008 to 2007 (first 2 GB DDR3-1333 kits May 2007). Keep part year == research year.
- D-4 APPROVED: fix the rack-t6 text (T-slot trays were sold from January 2014).
- D-5 APPROVED: ms-wooden text says built 1964, shown publicly 9 Dec 1968; year stays 1964.
- D-6 APPROVED: kb-modelm text notes the 101-key board shipped from 1986; year stays 1985.
- D-7 APPROVED: fix the article at itemInfo.js:463 (an AM3+/an AM4/an AM5/an LGA...).
- D-12 DECIDED: the chipset field uses REAL chipset codes. Handled in Grok's chipset-backfill PR (b-nf3gb goes back to "nForce3 250Gb"), so it's removed from Claude's batch.
- D-1, D-2, D-8, D-11 need no OK. D-9 and D-10 are Claude's lane under the locked rules.
- Uploading the regenerated catalog to Drive still needs Andrew's OK.
