# P2 refined materials + badges (v5 SotN, Grok)

Approved by Andrew on Dec 14, 2026. 34 new 128x128 v5 icons, copied byte-for-byte
(cp, no re-encode or optimizer) from the approved scratch build:

- 3 refined material icons: public/icons/polysilicon.png, ofcopper.png, hpge.png
  (game keys from REFINED in src/lib/gameConfig.js; shown on the B2 warehouse shelves).
- 31 badge emblems: public/icons/badges/<badge id>.png (29 non-Museum badges plus the
  two new Museum emblems room-upgrades and room-plant). The generator writes them as
  badge-<badge id>.png; the repo drops the prefix inside the badges/ folder.
- 22 Museum badges (21 rooms + moore-all) reuse an existing v5 exhibit or tech icon as-is;
  see museum_reuse_table.txt (all 22 targets exist and are v5-locked on 8d39a6e).

Wiring: src/lib/badgeIcons.js (BADGE_ICONS), badgeList() in src/lib/empire.js,
REFINED[key].icon + materialIcon() in src/lib/warehouse.js. BadgesPage and WarehousePage
use onIconError, so a picture that fails to load falls back to /icons/placeholder-era.png.

All 34 are listed in scripts/art/v5_locked_icons.txt (870 -> 904). sha256.txt holds the
approved hashes (repo paths); tests/unit/p2BadgesV5.test.js checks them.

Generator: scripts/art/p2_badges_v5/ (build.py = refined icons + first badges, build2.py =
remaining badges, cpukit.py = the v5 engine). Pillow only, zlib.crc32 seeds, so rebuilds are
byte-identical (checked 3 rebuilds, 34/34). Run it only into a scratch folder:

    python3 scripts/art/p2_badges_v5/build.py /tmp/p2 && python3 scripts/art/p2_badges_v5/build2.py /tmp/p2

SOURCES.txt and flags.json are the batch's own notes from the scratch build (their
"SCRATCH, NOT PUSHED" status lines predate Andrew's approval).
