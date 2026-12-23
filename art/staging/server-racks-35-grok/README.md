# 35 placeholder server racks - room sprites, v5 SotN (Grok, Draft PR C, for review)

Staging only: nothing here is wired into public/ or the game. The grey stand-in
`public/rooms/servers/sprites/placeholder-rack.png` and `src/lib/rooms/placeholderRacks.js`
are unchanged until Andrew signs off on the batched contact sheets. Not locked in
`scripts/art/v5_locked_icons.txt`.

## What these are
`src/lib/rooms/placeholderRacks.js` lists 35 server computers with no room picture of
their own (unsprited()). Each owned one stands in the machine room's back row as the
generic grey rack. These 35 sprites are bespoke straight-on front elevations, one per id,
modelled on the approved v5 SotN part icons (`public/icons/parts/<id>.png`, Batches 11A-11C)
and the reference photos used for them.

## Format (matches the shipped rack sprites rack1 / rack4 / altra)
- 48x97 RGBA, transparent background, 4 px side padding on full-width racks.
- Body rows 0..91; baked contact shadow rows 92..96 copied from rack1.png (clipped to each
  sprite's footprint, so narrow cabinets get a narrower shadow).
- In game the placeholder slots draw the sprite at 36x73 (0.75x of 48x97), same as today.

## Style
Pure 32-bit SotN: warm top-left key, cool lower-right bounce rim, 4x4 Bayer dithered band
steps, sparse in-family grain, tinted ink outline #0B0D14, no #FFFFFF / #000000, brightest
pixel below #FDFBF7, <= 64 colours per sprite (43-63), no anti-aliasing, no text or labels.

## Rebuild
    cd scripts && python3 build.py <outdir>   # shadow reference: repo public/rooms/servers/sprites/rack1.png
    cd <outdir> && sha256sum -c ../scripts/sha256_sprites.txt
3/3 rebuilds are byte-identical.

Status: WAITING FOR ANDREW'S REVIEW (contact sheets). Not approved, not wired.
