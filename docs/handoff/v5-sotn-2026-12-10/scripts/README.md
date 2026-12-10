# Reusable scripts (Grok, Dec 10, 2026). No secrets in any file.

## icon_qa.py  (NEW today; read-only checker, Pillow + numpy)
Automatable QA for 128x128 hardware icons and 360x200 room sprites.
  python3 icon_qa.py public/icons/museum/*.png          # icons: hard FAILs + recommended-threshold warns
  python3 icon_qa.py --sprite 360x200 --anchor 14,131 sprite.png   # room sprite: binary alpha + rows 76-167
Checks: 128x128; 48-64 colours (whole image, same count as scripts/art/rulebook_check.py); no #FFFFFF; nothing
brighter than #FDFBF7; no (0,0,0); non-ground pixels inside 14-114 (FAIL) and 18-110 (warn); RGBA alpha only 0/255;
caption-like text rows (heuristic, not OCR); stray floating pixels; ground-blend edge pixels (AA heuristic);
64 px silhouette read (nearest 2x down/up IoU); macro regions at 64 px; key light top-left.
Calibration run: c-6510 and c-68030 PASS, b-orchard1 WARN (bbox x17), bench/v-4090.png FAIL (12 colours, "4090" caption,
bbox 3-119). The 20 museum icons at ae9748d: see ../museum-baseline-ae9748d.txt (all 20 FAIL the 14-114 box; 13 also FAIL
colours and caption). Thresholds marked "(rec)" are my recommended values, not numbers recorded in the repo.
Limits: not OCR (the repo's scripts/art/icon_text_check.py needs tesseract, which is NOT installed on the box); the
caption heuristic flagged 148 of 559 bench icons on ae9748d, spot-checked 4 (k-haf932, a-apocalypse, h-d14, d-7200-10:
all carry a real baked caption), the other 144 were not individually checked.

## rooms-v3/  (the engine actually used for the v5 SotN B2 / 1F mockups, Dec 7, 2026)
- eng3.py  palette-locked material ramps + shade-index buffer; Bayer-4x4 ordered dither at 25/50/75 % where a light
           field crosses a ramp step; output is always an exact ramp entry (no blending). Scene/paint/outline/rim/pool/cone.
- pal3.py  the shared ramps (ink, skin, brass, steel, iron, wood, cat ...).
- comp3.py modular compositor: base plate + sprite PNGs at fixed anchors + cast-shadow PNGs; binary alpha paste.
These import-run as-is (python3 -c "import eng3, comp3, pal3"). They are the ROOM engine; hardware icons in the repo use
Claude's scripts/art pipeline instead (see ../pipeline.md section 1).

## reference-only/  (hard-coded to /workspace/mockups/...; depend on room content modules NOT copied)
build_v3m.py (state composites, anchors.json, dual safe-zone check, overlay, 8x QA tiles), modbuild.py, and the v2-era
qa_isolated_pixels_v2.py. Copied so the QA logic can be read; they will not run elsewhere without the room modules.
