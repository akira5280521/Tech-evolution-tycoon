# Lessons - Cases batch 7 v5 (Dec 12, 2026; approved)
- casekit.py (on powerkit/coolkit/storagekit/cpukit) adds fbox(), feet(), bay() (blank/cd/fdd/mesh/sled 5.25 faces), fdd35(), vslots/hslots, perf_over(), led(), button(), keylock(), glass(), gloss() (diagonal one-step specular band), slats() (wood), hexring(), rgbfan(), litfan().
- Perforation drawn at even x/y disappears or dominates at 64 px (nearest sampling picks even pixels): perforate only the mesh tag, use chk/hex, and draw fan rings AFTER the perforation or the rings break into dotted glyph-like arcs.
- Big same-period diagonal facets read as stripes; a per-cell triangle split (column parity XOR diagonal) reads as faceted mesh.
- White cases need a second light family (ltg grey side frame/base) to reach 3 macro regions; separate handle pieces (Cosmos) must connect into one frame to count.
- Manifest photos for cases are often the wrong era/product (atdesk, attower, matx, atxfull rear, 2014 HAF Stacker, PC-60FN reissue, O11D Mini): inspect every photo; draw era-correct and flag INFERRED.
- Near-identical real fronts (North vs North XL, R4 vs Define S) need a real colour SKU or ratio/vent/LED cues, flagged for Andrew. Andrew chose the real Titanium Grey R4 colourway to split it from black monoliths.
- Colour ramps must stay inside ONE //48 family: the Titanium Grey ramp (106,112,126)-(138,142,143) passes, a 148 channel would not (build asserts it). Keep a single-ramp redraw isolated so the other icons stay byte-identical (verify with SHA-256 diff against the audited set).
- A mid-grey door panel between dark vent strips plus a darker outer frame reads as brushed titanium at 64 px and stays clearly darker than the silver P180 and clearly lighter than black cases.
- Camera: straight front elevation for all 36 cases, including glass dual-chamber cases and the open bench (Andrew, Dec 12: no side-view exceptions).
