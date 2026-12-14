# Lessons - Cooling batch 4 v5 (Dec 11, 2026)
- coolkit.py adds fan() (square/round/no frame, swept blades, hub emblem, RGB hue ring), finsH/finsV (grooves on EVEN rows/cols in the SAME //48 family so the stack stays one region at 64 px), tubeH/V + ribs, grilleH/V, perf, tower(). Ramps are checked for one //48 family (BADF list).
- A python kwarg named ring shadowed the storagekit ring() helper (TypeError): name it rgb.
- Round radial-fin coolers (Orb, CNPS7000) collapse to 1-2 regions at 64 px: put a solid contrasting rim ring (copper) around the fan and a big hub disc (r 8-11) in a third family.
- Black fan band on top of a heatsink (PAL8045) or a black radiator top (LF II 420) fails the TL key-light check: lift to gunmetal with base .6 / gain .8, keep black parts lower-right.
- Tower coolers straight-on = fan face; twin towers cannot show depth, so separate them by fan frame shape (square vs round NF-A15), fan colour, width, tip count, top cap and base.
- AIOs: tubes must visibly enter the pump; check at 6-8x, not only 64 px.
- Long diagonal 1 px accents read as stray lines at 8x; use straight 1 px lines.
