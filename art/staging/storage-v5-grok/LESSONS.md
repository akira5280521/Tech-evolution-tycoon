# Lessons - Storage batch 3A v5 (Dec 11, 2026)
- Catalog Drives = 56 (>50): split chronologically at 2006/2007 (30 / 26). Floppy/optical/tape media live in "Other".
- Silver 3.5-inch HDD covers all look alike at 64 px: separate by label size/position, a coloured label band or logo block
  (blue, red, green, yellow stickers), base/frame band colour (black, gunmetal, lavender), hub position, and connector type
  (MFM gold tongue, IDE 40-pin + white molex, SCSI-50, SCSI-68 alu shroud, SCA thin, SATA pair).
- Dome/platter rings must be clipped to the cover rectangle or they leak onto the ground at top/left.
- Disc threshold rad^2+0.6*rad leaves 1 px nubs at the cardinal points; use +0.35*rad.
- A ring in the cover's own family (alu[0] on alu) is invisible at 64 px; use gun or a HI arc, 2 px wide.
- TL-vs-BR fails came from dark parts in the top-left (black HDA, black chips, dark drive bays): move dark blocks to
  the lower-right and light plates/shields to the upper-left, or lift black to gunmetal with a higher key gain.
- Black-cover drives need a third landmark in another family (alu/alud cap or plate >=200 px at 128) to reach 3 regions.
- Ribbed covers split into strips; a dome ring crossing the ribs fragments them below 40 px - use a big hub disc instead.
- Reuse cpukit finish() (ink, slab, cool rim) and 4-step in-family ramps from the RAM batch; output only to icons_v5/ and var/.

## Batch 3B (Dec 11, 2026 PM)
- M.2 sticks (~28 px tall) need 3 regions in different //48 families: black PCB, a dark-grey (gun) label, plus an accent
  block >=16x16 (red/orange/alu controller) or a >=7-row copper/white bar; 1-2 px accent lines never count.
- Gold M.2 fingers: 8 px wide, contacts on odd rows (NEAREST keeps them), M-key gap near the bottom so the upper run
  stays >=40 px at 64; soften the lower half one dithered step for the TL key-light check.
- Heatsink fins alternating 2 px families vanish into 1 px stripes at 64 px (0 regions). Use one base family with grooves
  on EVEN columns (visible at 128, solid at 64) plus solid cap/badge blocks.
- When a heatsink covers the stick, extend it over the screw-notch end or the PCB shows as detached stubs.
- Black-on-black 2.5in SSDs: add a large panel in a second dark family (gun) plus an emblem block to reach 3 regions.
- Dark sled/handle on the left loses the TL light check: use gunmetal at high key gain and keep labels left, dark recess right.
