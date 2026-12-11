# Motherboard batch v5 SotN: lessons (Dec 11, 2026, Grok Game Dev, SCRATCH)
Carried forward: cpukit edge pass (ink | slab | blue rim | ink), Bayer only at step boundaries, balance() to 50
colours, zlib.crc32 seeds, icons_v5/ never out/.

- About 37 of the 137 "Motherboards and systems" photos show a whole computer, not a board. They are drawn the
  way the photo shows them: monitor/desktop systems as a straight front elevation (game-rules front-panel rule),
  keyboard computers with the top face flat to the camera (keyboard rule). Drawing a board for them would be a guess.
- Board items are placed in board-fraction coords and mapped through a 90 deg turn (rot) so a board photographed
  with I/O on top keeps that orientation. Lighting is computed in screen space, so it stays top-left.
- Armor/shrouds must be drawn BEFORE slots (slots sit on top, like M.2 shields between slots) and the coin cell
  dropped under armor; drawn after, they hid slots and a battery floated on the armor.
- Black-on-black modern boards drop to 2 macro regions at 64 px: give them at least one light family (silver
  I/O shroud, alu chipset plate or steel PCIe armor). Printed PCB stripes (deco) can break the PCB into
  sub-40 px pieces; check regions after adding them.
- Key-light check fails on systems whose light material is at the bottom (cream keyboard under a dark screen):
  raise the key gain (kg 1.8-2.6) instead of changing the layout.
- Template layouts make 2015+ black ATX boards drift toward clones; they need per-photo armor geometry, not
  only accent colours (see self-audit list in the report).
- 8x review caught chip blocks overlapping slot rows (430fx, 440lx, mvp3): place chips outside slot_area.
- Heatpipes (pipe items) must route around the socket; on rotated boards check the mapped position at 8x (b-p45 pipe crossed the socket).

## Round 2 lessons (2026-12-11)
- A single "modern" template produced clones at 64 px. Give every post-2015 board its own combination of I/O shroud shape, VRM shape, PCIe row string, chipset armor shape and accent spot (tmpl.modern2), and check the 64 px overview for neighbour lookalikes.
- Accents must be dithered and bevelled with a streak (item 'neon'), never flat rectangles.
- Full-board printed horizontal lines read as extra slots at 64 px. Keep printed graphics to small patches.
- Lines meant to sit over armor need an explicit flag; the 'stripes' item only draws over bare PCB by default (that's why the NeXT grid and the slash-chipset stripes were silently missing).
- Whole systems with a CRT: draw the chassis, not the monitor. Beige chassis need a distinct dark band (bezel, top stripe, garage, base) to read apart at 64 px.
- Dark-on-dark objects (NeXT cube) need kg ~1.6 key light, a warm TL bevel and a cool rim to pass the key-light check.
- Shared-photo families should be split into separate icons, each with its own era-correct silhouette.
- Changing a shared item (armor band/gain) changes old icons too. Diff against var/icons_round1 and report the side effects.
- Consecutive retro boards: differentiate them by PCB shade ramp (emer/kelly/lgreen2/forest/tan/ochre2/ypcb/phen) and heatsink colour before changing their layout.

## Round 3 lessons (2026-12-11)
- Raising the I/O shroud and wide VRM covers 2-3 px above the top board edge gives dark modern boards distinct notched silhouettes at 64 px. Leftward or rightward overhangs leave 1 px rim and shadow nubs at the junction, so use them only where needed.
- Lowering the key light (kg) can merge macro regions at 64 px. Re-run QA after any kg change; bright metal (hsgraph/hstit) and kg 1.15-1.3 keep the regions apart.
- Beige systems and keyboard computers separate best by size (cap) and aspect ratio, then by body tone and key colour.
- For the shared-photo Deskpro 386 pair, drawing the open case from the photo top-down (board, PSU, bays) reads far better than another beige front.
- Always diff against a rebuilt previous-round baseline (var/icons_round2) to get the exact list of changed icons.
- Never run overview.py without a filename argument while earlier-round sheets must stay unchanged.
