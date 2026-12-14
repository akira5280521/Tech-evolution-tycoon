// Badge pictures (P2 batch, approved by Andrew Dec 14, 2026).
// - 31 badges have their own v5 emblem in public/icons/badges/<badge id>.png
//   (drawn by scripts/art/p2_badges_v5/, v5-locked in scripts/art/v5_locked_icons.txt).
// - 22 Museum badges (21 rooms + Moore's Law) show an exhibit or tech icon
//   that is already in the game, as-is (art/staging/p2-refined-badges-v5/museum_reuse_table.txt).
// Era and mastery badges keep their era icon, and raw-material badges keep the
// icon of the row that makes them (src/lib/empire.js BADGE_DEFS).
// A picture that fails to load falls back to /icons/placeholder-era.png
// (BadgesPage uses onIconError from src/lib/iconFallback.js).

export const BADGE_ART_IDS = [
  "ch-glass",
  "ch-noboss",
  "ch-speed",
  "compute-asci-red",
  "compute-chippewa1",
  "compute-earth-sim",
  "compute-frontier",
  "compute-gigaflop",
  "compute-roadrunner",
  "compute-summit",
  "life-1",
  "life-2",
  "life-3",
  "life-4",
  "life-5",
  "made-hpge",
  "made-ofcopper",
  "made-polysilicon",
  "materials-sold",
  "pr-cable",
  "pr-mainframe",
  "pr-orbital",
  "recalls-all",
  "room-plant",
  "room-upgrades",
  "shortages-all",
  "time-board",
  "time-fork",
  "time-lab",
  "time-prestige",
  "time-streak",
];

export const MUSEUM_BADGE_ICONS = {
  "room-rooms": "/icons/parts/ibm701.png",
  "room-racks": "/icons/parts/rack2u.png",
  "room-compute": "/icons/parts/artix5870.png",
  "room-frames": "/icons/parts/rack-t6.png",
  "room-store": "/icons/parts/ramac.png",
  "room-links": "/icons/parts/l-tokenring.png",
  "room-boards": "/icons/bench/b-altair.png",
  "room-cpus": "/icons/bench/c-6502.png",
  "room-memory": "/icons/bench/m-2102.png",
  "room-graphics": "/icons/bench/v-mda.png",
  "room-displays": "/icons/bench/y-adm3a.png",
  "room-sound": "/icons/bench/s-mockingboard.png",
  "room-cards": "/icons/bench/x-langcard.png",
  "room-power": "/icons/bench/p-atx250.png",
  "room-cases": "/icons/bench/k-attower.png",
  "room-drives": "/icons/bench/d-st506.png",
  "room-media": "/icons/bench/r-8inch.png",
  "room-network": "/icons/bench/o-300.png",
  "room-cooling": "/icons/bench/h-586fan.png",
  "room-keyboards": "/icons/museum/kb-modelm.png",
  "room-mice": "/icons/museum/ms-lisa.png",
  "moore-all": "/icons/tech/20-moores-law.png",
};

export const BADGE_ICONS = {
  ...Object.fromEntries(BADGE_ART_IDS.map((id) => [id, "/icons/badges/" + id + ".png"])),
  ...MUSEUM_BADGE_ICONS,
};

// The badge's own icon (era, mastery, raw material) wins; else its P2 picture.
export function badgeIcon(id, own) {
  return own || BADGE_ICONS[id] || "";
}
