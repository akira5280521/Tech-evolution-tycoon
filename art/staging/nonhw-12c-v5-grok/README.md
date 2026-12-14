# Batch 12C: research-row icons, v5 SotN (SCRATCH review build)

Grok Game Dev, Sun Dec 13 2026 (CT). Nothing pushed; no branch, commit or PR. Clone at ./repo = main e3d699c (untouched, git status clean).
PR #244 branch (d39c596) was only fetched read-only to compare against the v5 hardware icons.

## Scope (confirmed from code)
node var/rows.mjs runs researchRows over every tab and keeps rows where researchUnlocks(id)[0].icon is empty: exactly 26 rows.
ResearchPage.jsx:258-265 shows opens[0].icon when the row opens a part, else <PixelMark id={entry.id}/> (ResearchPage.jsx:41).
PixelMark is a seeded 16x16 speckle; because its LCG low 3 bits cycle with period 8, it really renders as 1-2 lit columns (proofs/before_after_12c.png uses the real JS loop, var/pixelmark.mjs).

## Wiring later (not done)
Nothing in research.js gives a row its own icon. A later wiring PR needs e.g. an `icon` field on these 26 items (or a RESEARCH_ICONS map) and
ResearchPage to prefer entry.icon before PixelMark, plus a test. Proposed files: public/icons/research/<id>.png. The 32 css slot draws the
image at scale-[1.4] (same crop as PartRow), so art sits inside x18-110 / y18-110.

## Files
icons_v5/<id>_v5sotn.png (26), icon_id_map.json, flags.json, SOURCES.txt, MANIFEST.md, QA_SUMMARY.md, qa/, proofs/, scripts/ (specs12c.py + 12B/12A kit chain)

## Rebuild
python3 scripts/build.py && python3 scripts/qa/run12c.py && python3 scripts/mkdocs12c.py && python3 scripts/sheets12c.py

## Andrew's decision (Dec 13, 2026): APPROVED AS DRAWN
Calls 1-6 accepted with no art changes: the 4 alternate views (tab-hollerith press, net-imp panel, case-s100 lid-off, cpu-4bit package);
the 2 key-light WARNs (net-wifi, net-n) as advisory; all 13 INFERRED icons; mem-ddr6 as a CAMM2-style module (SYMBOLIC);
mine-opencl coin (SYMBOLIC); arm-a15 vs arm-n1 and the 3 memory close-ups kept as drawn. All logged in flags.json.
Staged lean (no proofs/, no __pycache__, no var/) on branch grok/nonhw-12c-icons-v5 under art/staging/nonhw-12c-v5-grok/, no PR.

## APPROVED WIRING PLAN (later non-hardware wiring PR only; public/ untouched now)
- Files: public/icons/research/<id>.png for the 26 ids (new folder).
- Data: add an icon: "/icons/research/<id>.png" field to those 26 rows in src/lib/research.js (or an equivalent RESEARCH_ICONS map).
- UI: ResearchPage.jsx (lines 258-265) prefers entry.icon before falling back to <PixelMark id={entry.id}/>.
- Add a unit test that every research row with no opened-part icon resolves to a 128x128 PNG, and update tutorial/How to Play if anything a player reads changes.

## BUGS TO FIX WHEN research.js IS WIRED (found Dec 13, 2026; not fixed, src/ untouched)
1. PixelMark stripes: src/components/game/ResearchPage.jsx lines 41-58 is the PixelMark function. Its step
   n = (n * 1664525 + 1013904223) >>> 0 (line 47) and the test (n & 7) !== 0 (line 49) use the low 3 bits of a power-of-two LCG,
   which repeat every 8 steps. The result is 1-2 lit vertical stripes per mark instead of speckle.
   Fix idea: use bits from the high part of n (e.g. n >>> 16) or a better mix; check every row's mark.
2. tab-hollerith year: src/lib/research.js line 129 has year: 1 for "Hollerith tabulator" (its spec says 1890), so it should be 1890.
   Check FIRST_RESEARCH_ID (line 393), the year-display guard entry.year >= 1000 in ResearchPage.jsx, era/unlock logic and old-save tests before changing it.
