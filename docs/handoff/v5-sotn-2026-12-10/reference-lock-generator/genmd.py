import json
items=json.load(open("work/items.json"))
cam,light=open("work/cam_light.txt").read().split("\n",1)
cnt={}
for i in items: cnt[i['conf']]=cnt.get(i['conf'],0)+1
o=[]
o.append("# Art reference lock: 26 unknown-counterpart items (Tech Evolution Tycoon, main f76916f)\n")
o.append("Date: Tue Dec 8, 2026 (America/Chicago). Research only: no code change, no PR, no art, no Drive upload, no APK.\n")
o.append(f"Counts: CONFIRMED {cnt.get('CONFIRMED',0)}, PARTIAL {cnt.get('PARTIAL',0)}, UNCONFIRMED {cnt.get('UNCONFIRMED',0)} (total 26).\n")
o.append("## Rule update applied (Andrew, Dec 8 evening)\nIcons carry zero text and zero parody markings, including ROC (docs/game-rules.md:261 'No text, labels, logos or brands', :293). Each item still records the real badge as reference only, marked 'NOT DRAWN on icon'. Camera, landmarks and lighting are below.\n")
o.append("## Lighting (all items)\n"+light+"\n")
o.append("## Camera flag\n"+cam+"\n")
o.append("## How the 26 were identified\nThe Drive-catalog footer line \"Real-world counterpart 'unknown' (26)\" in /workspace/audits/catalog/Grok - Current In-Game Hardware & Parts Catalog (main).md (line 895, same as catalog/regen-pr222/notes.txt:8), cross-checked against src/lib/facilities.js lines 110-113, 117, 129 and src/lib/museum.js lines 10-31 at f76916f. The 4 mining GPUs are artix5870, artix5970, alder6990 and alder7970 (not raster1080/raster4090). Catalog names for 5 of them differ from main because of renames in #219/#222 (e.g. 'Artix 5870' vs 'Artix 5870 mining card').\n")
o.append("## Items\n")
for n,i in enumerate(items,1):
    o.append(f"### {n}. {i['id']} - {i['name']} ({i['year']}) - {i['conf']}")
    o.append(f"- Real model: {i['real']}")
    o.append("- Spec/date sources: "+"; ".join(i['src']))
    o.append("- Reference photo(s): "+"; ".join(i['photo']))
    o.append(f"- Era/colour cues: {i['cues']}")
    o.append(f"- Camera: {i['camera']}")
    o.append("- Bold macro landmarks (centred in x18-110 / y18-110, readable at 64 px): "+" | ".join(f"({k+1}) {l}" for k,l in enumerate(i['lm'])))
    o.append(f"- Real badge/label (reference only): {i['badge']}")
    o.append(f"- Missing/unconfirmed: {i['missing'] or 'nothing outstanding'}")
    if i['flags']: o.append(f"- Flag: {i['flags']}")
    o.append("")
o.append("## Current in-game icons vs the new rules (rendered from public/icons at f76916f)\n- Museum peripherals: 13 of the 20 icons carry a baked-in text caption (kb-asr33, ms-wooden, ms-alto, kb-modelf, ms-green, ms-lisa, kb-modelm, kb-extended, kb-natural, kb-g15, ms-mx518, kb-k70, kb-60he), which the zero-text rule now forbids. Most of the keyboards and the sculpted mice (ms-mouseman, ms-intellimouse, ms-optical, ms-deathadder, ms-superlight) show a top/side face on a pad, i.e. 3/4, which the camera rule forbids. Whole pass needed.\n- The four GPUs and rack-t6 carry no text; they are already side-on and close to the references (no change needed for text; redraw only if the landmarks above are missed).\n- scripts/art/icon_text_check.py lists epyc/blackwidow/deathadder/intellimouse as banned words (line 46): useful for the check.\n")
o.append("## Five verification checks on main f76916f\n")
o.append("""1. Seven duplicate display names: PASS.
   - src/lib/facilities.js:110 artix5870 'Artix 5870 mining card'; :113 alder7970 'Alder 7970 mining card'; :120 raster1080 'Raster 1080 compute card'; :125 raster4090 'Raster 4090 compute card'; :129 ddr3_2 '2 GB DDR3-1333 mining stick'; :191 psuAT '192 W AT plant supply'; :203 l-nvlink 'Raster Link cluster bridge'. The bench twins keep v-5870, v-7970, v-1080, v-4090, m-ddr3a, p-at150, br-nvlink names.
   - tests/unit/displayNames.test.js:15-23 (no shared name across PARTS + PERIPHERALS) and :25-41 (the seven pairs by id and name). I ran `node --test`: 4/4 pass; 43/43 across displayNames, ramChipset, bench and parodyNames.
   - My own scan of PARTS (745) + PERIPHERALS (20) + MUSEUM_BOARDS (3) found 0 duplicate names. Gap: the test does not include MUSEUM_BOARDS (no collision today).
2. EPYC spelling: PASS, with notes.
   - Repo: the real chip line is spelled EPYC in docs/closed-testing-names.md:67, docs/roadmap.md:82, src/lib/facilities.js:49 and the id sc-epyc7742; no 'AMD Epic' remains (tests/unit/displayNames.test.js:43-48 checks 5 files).
   - Audits: /workspace/audits/real-specs-2026-12-03.csv:643 and :681 now read 'AMD EPYC 7601/7742'. Stale 'AMD Epic' copies remain only in real-specs-2026-12-03.csv.bak-datefix:643,681 and two scratch JSONs (work/specs/report.json, work/photo-check/hits.json).
   - The in-game parody 'Alder Epic 7601/7742/...' (facilities.js:253,296; research.js:286; howto.js:44) intentionally keeps 'Epic'. Flag: 'Epic' is one letter from EPYC (a homophone), so Andrew should confirm it counts as a parody and not a near-copy.
3. WiseMouse Optical year 2000: PASS.
   - src/lib/museum.js:27 year 2000 and spec '2000: ...'; tests/unit/displayNames.test.js:50-54 asserts year 2000 and /^2000:/. (The pre-fix main 7f copy had 1999.)
   - releaseMonths.js and itemInfo.js have no ms-optical entry at all (museum peripherals are not keyed there), so nothing can disagree. docs/game-rules.md:399 mentions the id with no year.
4. RAM price multiplier: PASS, with nuances.
   - Wired: src/lib/benchParts.js:76-91 (STICK_BASE per memory type, STICK_MULT {capacity 0.12, speed 0.12, min 0.85, max 1.25}, stickPriceMult) and :92-94 stick() uses price(year, 0.06 * stickPriceMult(...)).
   - Tested: tests/unit/ramChipset.test.js:63-87 (base = 1, caps, smooth, chip banks and board-only memory stay x1, every stick within the clamp); the six memory tests all pass.
   - My script on all 11 new sticks: simm72-4 x0.920, ddr333 x1.116, ddr2-533 x0.973, ddr3-1066 x0.896, ddr3-1866 x1.132, ddr3-2400 x1.250 (at the cap), ddr4-2400 x1.014, ddr4-3000 x1.132, ddr5-5200 x1.010, ddr5-5600 x1.019, ddr5-6400 x1.125; cost equals price(year, 0.06*mult) for all 11; the 19 chip-bank sticks are exactly x1.
   - Nuance 1: the base is the first MAINSTREAM stick, not the first stick: DDR3's base is 2 GB-1333, so the earlier 1 GB-1066 stick prices below x1 (0.896); same for simm72 (4 MB) and DDR2 (533).
   - Nuance 2: price() rounds, so ddr5-5200/5600 show a ratio of 1.000 against a 1.010/1.019 multiplier (inside the test tolerance).
   - Speed: src/lib/facilities.js:1665-1671 memSpeed = min(stick speed, board memMax, board.memLock ? CPU rating : no cap); tested at tests/unit/bench.test.js:89-90. Nuance: the CPU rating only caps on boards that hold memory to rated speed (memLock), not on every board.
5. Board chipset field and tier: FAIL as worded (field is not on every board); price part PASS.
   - benchParts.js:44-57 board() takes optional chipset/tier; line 244-245 sets six more. Only 17 of 139 boards have a chipset field (the 11 new boards plus b-be6, b-bp6, b-kt7, b-915btx, b-x58c, b-zenith); 11 have a tier. The other 122 are either whole computers (65) or boards whose name already carries the chipset (57), as the comment at benchParts.js:243 says 'catalog only'.
   - No price effect: all 139 boards cost exactly price(year, 0.3) (my script). No test asserts that directly.
   - Tested: tests/unit/ramChipset.test.js:162-169 checks the 17 ids for a chipset string and that any tier is one of entry/mainstream/enthusiast/hedt.
   - Not 'every board' unless Andrew wants the field added to the other 122 (a catalog data task, not done here).
""")
o.append("Known bug (not fixed, as asked): src/lib/itemInfo.js:463 builds 'It needs a ${SOCKET_NAMES[...]} board ...', which reads 'It needs a AM3+ board' (also 'a AM4', 'a AM5', 'a LGA...'); socket names set at facilities.js:1249.\n")
o.append("## Link check\n93 URLs checked with curl and a browser user agent; 89 returned 200. Not 200: linustechtips.com topic (curl got a 403; WebFetch read it fine), corsair.com press release (the fetch got a 403), neowin.net MX518 news (the fetch got a 403), and the http:// Wayback link (the fetch got a 500; the https:// form returned 200). Raw list: work/linkcheck.txt. Two pages were not used because the fetch failed: guru3d K70 review (403) and a BusinessWire press image (no response).\n")
o.append("## Proposed skill lessons (not applied)\n- tet-hardware-audit: when Commons has no photo of the original model, record the press/review page as the photo source and mark the item PARTIAL rather than using a later revision silently.\n- tet-hardware-audit: an old-hardware year is the first retail/ship date; list the announce date beside it (Wooting, 7970, 5970, DDR3).\n- tet-pixel-art-and-icons: new icon rule: zero text and parody markings baked in; record the real badge as reference 'not drawn'.\n- tet-pixel-art-and-icons: keyboards and mice under 'straight front elevation' need a ruling (face-on top face vs thin edge) before the art pass.\n- tet-hardware-audit: do not draw a DIY frame type as a named SKU; pair it with the best dated real product and mark PARTIAL.\n- tet-hardware-audit: check a photo's model/revision and colour (DeathAdder blue vs green, Superlight 2 vs Superlight) before using it for cues.\n- tet-feedback-and-lists: after renames, regenerate the catalog so the 'unknown' list and names match main.\n")
open("reference-lock.md","w").write("\n".join(o))
print(len("\n".join(o)))
