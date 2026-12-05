Explicit lamp sites for room sprites (read by scripts/art/room_leds.py).

One file per sprite, `<id>.json`:

    {"sprite": "/rooms/servers/sprites/l-is4", "sites": [[x, y, w, h, "S|L|D|H|P", "#lit", "#dark"], ...]}

A file here replaces the detected or registered lamps for that sprite. Re-run
`python3 scripts/art/room_leds.py` to rewrite src/lib/rooms/roomLeds.js, and
`--check` in CI. The GD-55 registrations for l-nexus5000, l-is4, l-edr and
l-quantum (8 lit ports each, `net_sites` in room_leds.py) are the fallback:
drop a json with the new body's port LEDs here and it replaces them.
