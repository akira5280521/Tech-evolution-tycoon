# Space-tier v5 SotN icons (Grok)

Approved as-is by Andrew on Dec 17, 2026 (10:49 PM CT). 9 icons, 128x128,
copied byte-for-byte (cp, no re-encode or optimizer) from the approved scratch
build in /workspace/scratch/space-icons-v5/icons_v5/:

- icons_v5/rockets.png
- icons_v5/satellites.png
- icons_v5/landers.png
- icons_v5/shuttles.png
- icons_v5/stations.png
- icons_v5/boosters.png
- icons_v5/orbitaldc.png
- icons_v5/asteroids.png
- icons_v5/dyson.png

The ids are the Space rows from the Space Age draft (src/lib/worldSpace.js,
not imported anywhere yet).

## Status: staged only, not wired

- Wiring into public/icons/space/ and scripts/art/v5_locked_icons.txt waits
  on Space Age Stage 3.
- Moon Rocks and worldSpace.js are ON HOLD (Andrew, Dec 17, 2026): do not wire.
- Nothing in public/icons/, scripts/art/v5_locked_icons.txt or src/ changes
  with this staging.

Planned wiring, once Space Age Stage 3 is ready and Andrew says go:
copy the 9 files as-is to public/icons/space/<id>.png, add them to the locked
icon list, and add a size and hash test. Any player-facing Space rows also
need their "?" text, tip, How to Play and release notes in the same PR.

## Notes kept in staging

- stations: bbox x 19-108; sits 1 px inside the x18-110 safe box.
- orbitaldc: bbox x 19-108; sits 1 px inside the x18-110 safe box.
- boosters: body widened for 64 px readability (flagged; kept as approved).
- asteroids: mining craft not to scale (flagged; kept as approved).

Audit on Dec 17, 2026: all 9 are 128x128 on #0D0E20, 50 colors each, no
#FFFFFF or #000000, brightest pixel #FCE296 (dyson), no stray or
anti-aliased pixels, no text, logos or flags, no 3/4 views. Three rebuilds
were byte-identical to these files.

sha256.txt holds the approved hashes (paths relative to this folder) and
matches the scratch originals. SOURCES.txt is the batch's own source list,
unchanged. flags.json is the batch's notes plus the approval status and the
staging notes above; its original "SCRATCH, NOT PUSHED" status is kept as
scratch_status_note. No proofs, reference photos or generator files are
staged here (lean staging).
