# Lessons - Batch 11C servers v5 (Dec 13, 2026; not yet audited)
- Mining/compute cards that are the same real card as an approved Graphics v5 icon: reuse the Graphics spec (with c.lip='gun' as build_v2 does) to get a byte-identical icon; check with cmp against main.
- gpukit.save() also writes a _8x.png next to the icon: delete it or it pollutes icons_v5 and the SHA count.
- Open frames (mining racks) show the cool bounce rim floating inside openings: give the frame a dark back panel.
- Manifest "exact" can still be the wrong object (tensorV100 = GeForce RTX photo, tensorB200 = DGX chassis, sa-c870 = box): always eyeball the refsheet.
- Same-package pairs (EPYC 7601/7742) separate cleanly by carrier vs bare package when the photos show both.
