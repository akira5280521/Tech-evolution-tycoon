// The HQ cat, one size in every room (Andrew, Dec 22, 2026): a sitting cat
// is half a standing figure's height, feet on the room's own floor line.
// Every room shares one hand-drawn sprite set (scripts/art/room_cat.py);
// these are the spots it sits in. The pictures have it drawn in; the 3F
// bench draws it as a layer (src/lib/rooms/benchSlots.js).
export const STANDING_FIGURE_H = 50; // the HQ staff figures are 49-51 px tall
export const CAT_RATIO = 0.5;
export const CAT_SIT = { w: 20, h: Math.round(STANDING_FIGURE_H * CAT_RATIO) };
export const CAT_LIE = { w: 26, h: 13 };
export const CAT_DIR = "/rooms/hq/cat";
export const CAT_SPRITES = {
  sit: `${CAT_DIR}/cat-sit.png`,
  lie: `${CAT_DIR}/cat-lie.png`,
  hat: `${CAT_DIR}/cat-hat.png`,
};
// The Santa hat's top-left, from the sitting cat's top-left.
export const CAT_HAT_OFFSET = { x: 2, y: -3 };

// x: the cat's left edge; feet: its lowest row (the floor line it sits on).
export const ROOM_CATS = Object.freeze({
  "lobby-1930s": { src: "/rooms/hq/lobby/lobby-1930s.png", pose: "sit", x: 163, feet: 118 },
  "lobby-1940s": { src: "/rooms/hq/lobby/lobby-1940s.png", pose: "sit", x: 163, feet: 118 },
  "lobby-1950s": { src: "/rooms/hq/lobby/lobby-1950s.png", pose: "sit", x: 163, feet: 118 },
  "lobby-1960s": { src: "/rooms/hq/lobby/lobby-1960s.png", pose: "sit", x: 163, feet: 118 },
  "lobby-1970s": { src: "/rooms/hq/lobby/lobby-1970s.png", pose: "sit", x: 171, feet: 121 },
  "lobby-1980s": { src: "/rooms/hq/lobby/lobby-1980s.png", pose: "sit", x: 165, feet: 117 },
  "lobby-1990s": { src: "/rooms/hq/lobby/lobby-1990s.png", pose: "sit", x: 167, feet: 117 },
  "lobby-2000s": { src: "/rooms/hq/lobby/lobby-2000s.png", pose: "sit", x: 167, feet: 117 },
  "lobby-2010s": { src: "/rooms/hq/lobby/lobby-2010s.png", pose: "sit", x: 169, feet: 117 },
  "lobby-2020s": { src: "/rooms/hq/lobby/lobby-2020s.png", pose: "sit", x: 171, feet: 117 },
  b1: { src: "/rooms/hq/1f-archives.png", pose: "sit", x: 124, feet: 180 },
  "5f": { src: "/rooms/hq/4f-boardroom.png", pose: "sit", x: 167, feet: 160 },
  "2f": { src: "/rooms/hq/3f-rd-lab.png", pose: "sit", x: 297, feet: 167 },
  "3f-start": { layer: "bench", pose: "lie", x: 176, feet: 104 },
  "3f": { layer: "bench", pose: "sit", x: 268, feet: 100 },
});

// The box a cat spot covers: top-left and size.
export function catBox(spot) {
  const size = spot?.pose === "lie" ? CAT_LIE : CAT_SIT;
  return { x: spot.x, y: spot.feet - size.h + 1, w: size.w, h: size.h };
}

// Where the Santa hat goes on a sitting cat.
export function catHatAt(spot) {
  const box = catBox(spot);
  return { x: box.x + CAT_HAT_OFFSET.x, y: box.y + CAT_HAT_OFFSET.y };
}
