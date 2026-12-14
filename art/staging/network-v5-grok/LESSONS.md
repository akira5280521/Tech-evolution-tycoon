# Lessons - Network batch 9 v5 (Dec 12, 2026; approved by Andrew Dec 12, 2026)
- specs.py reuses soundkit card() (ISA right / PCI-PCIe left brackets, true L:H) plus monkit/casekit boxes; new helpers: rj45(), sfp() cage, ears() rack ears, ledrow(), bnc(), rjc() bracket RJ45, mini/M.2 contacts at pitch 2 with dark pcb gaps.
- 1U faces at true ratio (~8 px tall) have no readable ports at 64 px; 22-30 px tall faces with 4-6 px cages read, flagged as stylisation.
- Small-label cards (M.2, mini PCIe): a dark data-matrix block bottom-right fails the top-left key test; put it top-left/top-right.
- Two-material boxes (beige module, putty cube) need a third colour family (grey plate / dark plinth / dark cable) to reach 3 macro regions.
- Solid single-colour gold edges look like a block at 8x; alternate gold / dark-pcb columns.
- Manifest "exact" was wrong or partial for 13 network items (3705 wrong object, CAT/LocalTalk/WMP54G box shots, SynOptics + Sportster rear, Token Ring/PRO1000/Killer later revisions, Orinoco PC Card only, AQC107 SFP+ card, NVSwitch 2022 system, Cat5000 9-slot chassis). The v1 per-id upload folder had a real Sportster 28800 front photo the v2 manifest missed: check both.
- Approved by Andrew Dec 12, 2026 as drawn, all 7 calls (inferred fronts, era-correct redraws, Orinoco PCI carrier, NVSwitch chip top-down, near-identical pairs, bracketless bus exceptions, replacing all 39). Staged on grok/network-icons-v5; main, public/, PR #229 and release builds untouched; no PR.
- Staging layout mirrors monitors/cases: files only under art/staging/network-v5-grok/, scripts chdir to the staging root, data in scripts/data, proofs/ holds the sheets; regenerate proofs from the staged sheets.py and cmp against the scratch sheets before committing.
