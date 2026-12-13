# CPU batch v5 SotN: lessons (Dec 11, 2026, Grok Game Dev, SCRATCH)
Carried forward from gpu-batch-v5 (60/0/0): family-coherent fills, zlib.crc32 seeds only, odd-row/odd-col aware
pin rows, in-family grain to reach 48 colours, deaa-free ground edges, 8x review of every icon before showing.

New for CPUs
- Pin rows (DIP/QFP/PLCC): a solid 3-row lead-frame shoulder in ONE colour (ramp step 2) next to the body, teeth
  2 px wide on even x. The shoulder keeps each row one macro region at 64 px; lit/shaded teeth alone split into
  colour families and vanish (first pass: 9 DIPs had only 2 regions).
- Edge treatment copied from the c-68030 style ref: ink | slab (26,32,48) | blue rim (70,104,168)/(120,170,230) | ink
  on the lower-right, then SH drop shadow. Skip the slab/rim under pin TEETH (rim on a comb reads as noise).
- Colour floor: grain variants must be allowed on dithered pixels (any pixel whose 8 neighbours are object, not
  ground/edge). Requiring "4 identical neighbours" left dark plastic DIPs stuck at 31-47 colours. Result: 50 on all.
- Plain ceramic PGAs (386/486/68040/K5/C6/P54C/MMX/5x86...) read as a flat square at 64 px with only a thin seal
  line. Fix: darker chamfered edge band + lighter inner top (2 px seal step) + 7 px gold pin-1 index.
- Pin-fin heatsinks (486DX2, Cx5x86): paint a dark heatsink base first, then 2x2 fins on a 4 px grid; fins on bare
  ceramic looked like a dot pattern.
- LGA substrate key notches: draw them as dark recesses inside the substrate. Cutting them to ground made the
  outline pass draw little ink/rim hooks.
- Intel LGA IHS: plateau ~76-80% of the IHS (photos), ears at mid-height; LGA1700/1851 get taller ears.
- Size mapping: square packages 2 px/mm, capped at 87 px (ink/rim needs 4 px inside the 18-110 box); packages
  under 36 mm are lifted toward 72 px (px = 72-(72-2mm)*0.4) so PLCC/QFP parts still read at 64 px; order kept.
- Family photos (17 ids share 8 photos): one icon per photo, mapped in icon_id_map.json. Sibling SKUs look the same
  in reality and have no text, so they are not artificially varied.
- tesseract is still not installed, so icon_text_check.py (OCR) could not run; no glyphs are drawn anywhere.
- Output folder is icons_v5/, never out/ (a box refresh wipes folders named out/build/dist).

## Round 2 (Andrew's Dec 11, 1:29 AM audit: 56 passed, redo list = 16 IHS + 9 ceramics + c-68040 check)
- Redo code lives in NEW files (pkgs2.py, specs2.py; build.py does S.update(S2)). cpukit.py/pkgs.py only got one
  new ramp (lgreen2), so the 49 approved icons rebuild byte-identical to round 1 (checked against qa/sha256_round1.txt).
- Name map for his list: c-d965->c-dual, lga1155/1150/1200/1700-core->the -i7/-i9 keys, lga1851->c-285k, c-mmx->c-586mmx.
- IHS generations need SEVERAL cues at once to differ at 64 px: one shared scale (87 px = 45 mm, so 1366/1700/1851
  are taller and 1366 bigger), substrate shade per photo, wing geometry (mid ears 775, long shallow 1156, stepped 1150,
  corner-cut 1151, split wings 1200, big tabs 1366), key-notch height, gold pad placement and pin-1 corner.
- AMD = edge-to-edge plate with a chamfer (3/4/6/10 px for AM4/AM3/939/AM2+) and a darker bevel band; no ears.
- Square IHS parts keep a square raised top (ph <= 1.04*pw); a portrait plateau on a square IHS read wrong.
- Gold pads must be painted after the IHS and only on visible substrate, or the IHS covers them.
- Random 2D-code patches can look like letters (one read as a Cyrillic letter): use a solid frame + regular checker.
- Plain ceramics: dark chamfered edge -> mid step -> 1 px braze seam -> raised lid with its own bevel, then 2 px
  mark bars on odd rows (survive the 64 px nearest downscale), logo/compat blocks and pin-1 cut/dot per photo.
