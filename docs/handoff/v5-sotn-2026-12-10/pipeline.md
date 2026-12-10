# How the v5 Pure 32-bit SotN rooms and icons were made (Grok / Game Dev, Dec 10, 2026 CT)

Grounded in files on the box, the repo at ae9748d and Andrew's Drive docs. "(rec)" = recommended, not recorded.

## Who made what (read first)
- Grok (me) built the v5 SotN **room mockups B2 Vault and 1F Refining** (Dec 7): `/workspace/mockups/rooms-b2-1f-2026-12-07/v3/`, hero files
  "Grok - Room_B2_Vault_v5 SotN.png" (124 colours) and "Grok - Room_1F_Refining_v5 SotN.png" (104 colours), all code-drawn.
- Grok made NO v5 hardware-icon batch. The 128x128 icons in the repo come from Claude's `scripts/art/icon_*.py` (helpers `icon_batch0/1.py`).
  The icon half below therefore documents Claude's pipeline plus Andrew's locked rules; it is not a Grok pipeline.
- The v5 rooms shipped in the repo come from Claude's `scripts/art/hq_rooms_v5.py`; which of the two room sets Andrew approved is not recorded in any file.
- Approval status: icons from Boards mini-batches 1-4, Icon Batch 3a rework v2 and Batch 3c are marked approved in the Gemini tracker. My v3 rooms: approval not recorded. Anything AI-sheet based (the Dec 7 beige tower, the AI B2/1F layout sheet) is a TEMPORARY PLACEHOLDER.

## 1. Generator, pipeline, scripts
Rooms (Grok): pure Python + Pillow, no image model.
1. `pal3.py` hue-shifted ramps (3-6 steps each). `eng3.py`: every pixel stores (material, shade step); light fields per region (warm Lw, cool Lc);
   value v = S + sens*L - sh*1.6; where v falls between steps, a fractional step is quantised to quarters (0/25/50/75/100 %) and compared to a 4x4 Bayer
   matrix; otherwise rounded. Output is always an exact ramp entry: no blending, no AA, no blur, no sharpening, no downscale, no quantise step.
2. Tinted outline: ink step 2 on lit top/left, step 0 on bottom/right; 1 px rim on top/left; `form()` adds +hi on left third and top row, -lo on right third.
3. Cast shadow: offset (+2 x, +1 y) at strength 0.6 plus a 3-row contact band (0.9, 0.9, 0.5), saved as separate `_shadow.png`.
4. `modbuild.py` / `build_v3m.py` / `comp3.py`: one base plate per light state (`b2_base_on`, `f1_base_idle`, `f1_base_active`: architecture + empty racks),
   prop sprites at fixed anchors (`anchors.json`), composite order base -> shadows -> bodies by z, binary alpha, nearest-neighbour paste.
   1F kiln glow is an overlay: idle + overlay == active, pixel exact. States: B2 tiers 0-25/25-50/50-75/75-100 %, 1F idle_low, idle_mid, active_mid3, active_full.
5. Characters (40-52 px, 5-6 heads) and the cat are hand-authored ASCII pixel maps mapped to ramp steps (`chars3.py`); props are code-generated; placement by hand in the room modules.
6. QA built in: dual safe zone (A rows 76-167; B centre box x90-269 / y30-169 for focal props), 8x tiles, phone 1x crops, isolated-pixel detector, v2-vs-v3 sheet.
Icons (Claude, repo): `Icon` (put/box/dither/outline/rim) + ramp dict `R`; `richen()` (L=(-0.55,-0.65,0.52), half-ramps 3n-2 colours, Bayer 4x4, clamp +/-5,
specular on metal, cool bounce); `finish()` (shadow apart, richen, outline, cold rim (70,104,168), paint on ground (13,14,32)); `cap_colours(64)`; `save_small`
(exact nearest-neighbour); checks `rulebook_check.py`, `icon_text_check.py` (tesseract OCR; not installed on this box), `shrink_icons.py --check`.
Image models: Retro Diffusion was NOT used for v5. Last spend $0.60 on Dec 3 (3 HQ floors, RD Core 360x200, `rooms/scripts/rd_generate.py`); rule: estimate and Andrew's OK before any spend.
GenerateImage was used only for layout placeholders (AI B2/1F sheet; Dec 7 beige tower). Snapping that to a 128 grid with a 20-colour palette washed out the colours, so that method was rejected.
Background/alpha: room sprites RGBA alpha 0/255 only; repo icons are opaque on ground (13,14,32).

## 2. Canvas, palette, pixel discipline
Rooms 360x200 native, `image-rendering: pixelated`, object-position 50% 70% in FloorArt. Icons 128x128. Icon palette 48-64 colours counted over the whole image (rulebook_check),
4-6 value steps per material (half-ramps), highlights <= #FDFBF7, no #FFFFFF, no (0,0,0). Rooms: no recorded colour cap (heroes 124 / 104). Dither: ordered Bayer only at step boundaries.
Outlines tinted (ink ramp), selective. Light: warm key top-left, cool bounce lower-right, 1 px spec rim, deep shadow #0d0b1e / #05040d. Edge sharpening: none was used anywhere.

## 3. Framing and constraints
Top-down for boards/CPUs/laid-flat cards, front elevation for front-panel systems/GPUs/RAM/cases/racks, keyboards and mice TOP FACE FLAT (Andrew, Dec 8). About 5 macro landmarks
inside x18-110 / y18-110 (pins, tags, shadows may bleed to 14-114), must survive the 1.4x PartRow crop (centre ~91 px) and read at 64 px. Zero text/logos/parody marks (ROC included).
Reference photo first, flag unconfirmed details. Rooms: flat straight-on cross-section, key action rows 76-167, no 3/4.

## 4. Spec and prompt template
See `claude-spec.txt` (self-contained: locked rules, build recipe, per-icon block, QA checklist, exact D-10 ids with prefilled landmarks and flags, conflicts).
No generative prompt is used: Claude's lane draws in code. If an image model is ever approved for a draft, use this prompt skeleton and label the result a TEMPORARY PLACEHOLDER:
"Pixel-art hardware icon, <real model>, flat <top-down | front elevation> orthographic, no perspective, 128x128 grid, 48-64 colours, warm top-left key light,
cool lower-right bounce, 1px specular rim, ordered-dither shading, tinted outlines, deep-indigo ground #0D0E20, no text, no logos, no letters, no gradients, no anti-aliasing."
(rec; never used for a shipped icon.)

## Museum baseline at ae9748d (icon_qa.py; full output in museum-baseline-ae9748d.txt)
All 20 FAIL the 14-114 box. Group A (13, baked captions, 7-17 colours): kb-60he kb-asr33 kb-extended kb-g15 kb-k70 kb-modelf kb-modelm kb-natural ms-alto ms-green ms-lisa ms-mx518 ms-wooden.
Group B (5, no text, 3/4 on pad): ms-deathadder ms-intellimouse ms-mouseman ms-optical ms-superlight. Group C (2, flat-ish, bbox only): kb-blackwidow kb-magic.
Also: bench/v-4090.png is a 12-colour placeholder with a baked "4090" caption; 148 of 559 bench icons carry a baked caption by my heuristic (4 spot-checked, all real).

## Honest gaps (not recorded)
- Approval status of my v3 rooms; which room set Andrew approved. - I have no v5 icon pipeline of my own. - No per-room colour budget.
- No downscale/quantise/sharpen step exists in the v5 rooms (so none to report). - Icon light angle is recorded only as Claude's vector L=(-0.55,-0.65,0.52).
- icon_qa.py thresholds marked (rec) are mine, not repo numbers; it is on the box, not in the repo. - OCR check not run here (no tesseract).
- Identity of the "Raster 4090 reference icon" unconfirmed (parts/raster4090.png is a dark mine-rig card; bench/v-4090.png is a placeholder).
- Photo gaps: PARTIAL photos for kb-natural kb-g15 kb-blackwidow kb-magic ms-wooden ms-mouseman ms-intellimouse ms-optical ms-deathadder.
- Gemini per-item sheet read for universal rules only (safe zone, 48-64, #FDFBF7, linear 64 px check, zero-text); its per-item tables were not cross-checked against the lock.
