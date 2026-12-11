# Lessons - RAM batch 2A v5 (Dec 11 2026)
- icon_qa macro regions use //48 colour families at 64 px NEAREST; dark chips merge with the ink outline into one region, and key-lit PCBs fragment across families. Thin true-ratio sticks (DIMM/SIMM ~4.3:1) struggle to reach 3 regions: a light label plate or a distinct heatspreader is the cheapest extra landmark.
- Gold edge fingers in the bottom-right make the TL-vs-BR key-light check fail on sticks; a diagonal PCB specular streak in the TL helps; darkening the right half of the fingers made a visible seam (rejected).
- Shared family photos (16-pin DIP x5, SIMM30 x3, SDRAM x3, etc.) need per-item differentiation via chip count/package/PCB hue; log each as a visual choice in flags.json.
- Box connection drops on long multi-step shell calls: write patches to files first, then run short commands.
- Keep outputs in icons_v5/ and var/ (never out/build/dist).

## Round 2 (Dec 11 2026 PM)
- PIL NEAREST 128->64 samples ODD columns/rows (src = 2i+1). Put edge-finger "on" columns and DIP pins on odd x so they survive at 64 px; R1 fingers on even x vanished into the dark gap colour.
- Keep each big landmark (PCB body, gold/tin fingers, label plate) inside ONE //48 colour family (4 hue-shifted steps within the 48-wide bin) so icon_qa counts it as one macro region; put the TL bevel / highlight colours outside the family on purpose.
- Notches split finger rows into separate regions; a label plate (>=22x9 px) is the dependable third landmark on thin sticks.
- TL-vs-BR key-light check on sticks: a light label in the upper-left, a 2 px TL PCB bevel, chip top-edge highlights, and a dithered one-step falloff on the right half of the fingers fix it with no visible seam (a hard half-width darkening made a seam in R1).
- A darker steel bracket (one family ~100-142) instead of bright silver keeps right-hand brackets from tipping BR brightness.
- Overview sheets: give labels their own band below each icon (>=30 px) so text never touches icons or the next row.
- Round overrides in a separate file (specs_r2.py) keep untouched icons byte-identical.

## Batch 2B lessons (Dec 11, 2026)
- Tall profiled spreaders (fins/teeth/saw) must clear PCB pixels above the profile top per column, otherwise green PCB shows in the gaps.
- Staircase chamfers falling to the right create detached rim dots after finish(); keep chamfers on the lit TL side and use a square step on the right.
- Labels/light plates go upper-left and dark plates right to keep TL brighter than BR (icon_qa TL warning).
- Keep each spreader in one //48 colour family; gold accent must be yellow-gold, not orange (clashes with copper DDR400).
- Manifest ddr5-dimm photo is a SODIMM and ddr3-dimm photo is a registered ECC DIMM - check form factor before trusting family photos.
- Separate neighbours by PCB colour/spreader profile (ddr2-533 green vs ddr3_2 blue; ddr5-5200 gunmetal vs ddr5-5600 blue wing).
