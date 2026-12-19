// Research Servers: the STORAGE room (approved by Andrew, Dec 4, 2026).
//
// Like the other layered rooms, an era backdrop that changes with the era,
// filled with the storage the player actually owns. Each part is drawn as the
// media or drive itself (tape drive with reels, the RAMAC disk cabinet, disk
// packs, cartridges, landscape hard drives), flat and straight-on, from
// reference photos. Art: scripts/art/storage_room.py -> public/rooms/servers-storage/.
//
// Layout rules:
// - The era group follows the player's newest era year (playerYear).
// - Cabinets stand on the floor (cap 3), small media and drives sit on the
//   shelving unit (cap 6, two rows of 3). Newest parts first by year.
// - A part is drawn once; owning 2 or more adds an "xN" chip.
// - Part types that don't fit become one "+N" chip at the end of the zone.
// - Items get equal edge-to-edge gaps, with margins equal to the gap, and sit
//   on their floor or shelf line (the 2 px contact shadow is in the sprite).
import { PARTS } from "../facilities.js";
import { playerYear } from "../eraYear.js";
import { partOwned } from "./roomConditions.js";

export const STORAGE_ART = "/rooms/servers-storage";

const YEAR = Object.fromEntries(PARTS.map((p) => [p.id, p.year]));

// Era groups by the player's newest era year. `to` is the last year of the group.
export const STORAGE_GROUPS = [
  { id: "g1", name: "Reel and pack age", from: 0, to: 1975 },
  { id: "g2", name: "Mainframe disk age", from: 1976, to: 1989 },
  { id: "g3", name: "Open systems age", from: 1990, to: 2005 },
  { id: "g4", name: "Network and flash age", from: 2006, to: Infinity },
];

// Art size of each part's sprite in room pixels (the PNG is 2 px taller for
// its contact shadow). Printed by scripts/art/storage_room.py.
export const STORAGE_SPRITES = {
  tape: { zone: "floor", w: 30, h: 58 },
  ramac: { zone: "floor", w: 48, h: 56 },
  pack2311: { zone: "shelf", w: 26, h: 19 },
  pack3330: { zone: "shelf", w: 28, h: 23 },
  disk3380: { zone: "floor", w: 32, h: 52 },
  tape3480: { zone: "shelf", w: 22, h: 22 },
  nearline: { zone: "floor", w: 52, h: 62 },
  disk3390: { zone: "floor", w: 32, h: 48 },
  symm: { zone: "floor", w: 32, h: 54 },
  barracuda2: { zone: "shelf", w: 36, h: 23 },
  faserver: { zone: "floor", w: 30, h: 42 },
  disk10k: { zone: "shelf", w: 34, h: 22 },
  lto1: { zone: "shelf", w: 24, h: 24 },
  cheetah15: { zone: "shelf", w: 34, h: 22 },
  thumper: { zone: "shelf", w: 36, h: 15 },
  hdd1t: { zone: "shelf", w: 33, h: 21 },
  iodrive: { zone: "shelf", w: 36, h: 17 },
  pod: { zone: "shelf", w: 36, h: 15 },
  he6: { zone: "shelf", w: 33, h: 21 },
  flasharray: { zone: "shelf", w: 36, h: 14 },
  ssd2t: { zone: "shelf", w: 30, h: 18 },
  // Borrowed storage-room placeholder sprites for the server storage R&D gap parts.
  disk1301: { zone: "floor", w: 48, h: 56, file: "ramac" },
  disk2314: { zone: "floor", w: 32, h: 52, file: "disk3380" },
  disk3340: { zone: "floor", w: 32, h: 52, file: "disk3380" },
  disk3350: { zone: "floor", w: 32, h: 52, file: "disk3380" },
  ra81: { zone: "floor", w: 32, h: 52, file: "disk3380" },
  lto3: { zone: "shelf", w: 24, h: 24, file: "lto1" },
};
export const SHADOW_ROWS = 2;

// Same 24-frame, 70 ms loop as the old machine-room tape-2 strip.
export const TAPE_ANIM = { frames: 24, durationMs: 70, kind: "strip" };

// Disks that move (GD-55, scripts/art/room_anim2.py): <part>-strip.png beside the
// sprite, same 24 frames at 70 ms. RAMAC and the packs show platters and the access
// arm / heads; the bare drives show the spinning platter. Solid-state parts (ssd2t,
// iodrive, flasharray, pod) never spin; cabinets keep their lamps only.
// The RAMAC arm and the pack heads seek at irregular times, so their strips are 120 frames
// (the 120-frame light loop, 8.4 s), not 24. Everything else keeps the 24-frame turn.
export const PACK_ANIM = { frames: 120, durationMs: 70, kind: "strip" };
export const PACK_STRIP_PARTS = ["ramac", "pack2311", "pack3330"];
export const STORAGE_STRIP_PARTS = ["ramac", "pack2311", "pack3330", "barracuda2", "disk10k", "cheetah15", "hdd1t", "he6"];

export const STORAGE_ROOM = {
  facilityId: "servers",
  view: "storage",
  ready: true,
  width: 360,
  height: 200,
  floor: { x0: 54, x1: 200, feet: 160, cap: 3 },
  shelf: { x0: 211, x1: 340, rows: [126, 154], perRow: 3, cap: 6 },
};

// Width of a chip in room pixels (3x5 glyphs, 1 px spacing, 2 px padding a side).
export function chipWidth(text) {
  return String(text).length * 4 - 1 + 4;
}

export function storageGroupFor(year) {
  const y = Number(year) || 0;
  return STORAGE_GROUPS.find((g) => y >= g.from && y <= g.to) || STORAGE_GROUPS[0];
}

export function storageGroup(state) {
  return storageGroupFor(playerYear(state));
}

export function storageBase(group) {
  return `${STORAGE_ART}/base-${group.id}.png`;
}

export function storageArtGroup(group, partId) {
  // Each group has sprites for the parts from its years and earlier. A part
  // newer than the backdrop (an odd old save) uses its own era's lighting.
  const year = YEAR[partId] || 0;
  return year <= group.to ? group : storageGroupFor(year);
}

export function storageSprite(group, partId) {
  const artId = STORAGE_SPRITES[partId]?.file || partId;
  return `${STORAGE_ART}/${storageArtGroup(group, artId).id}/${artId}.png`;
}

export function storageTapeStrip(group) {
  return `${STORAGE_ART}/${storageArtGroup(group, "tape").id}/tape-strip.png`;
}

// { partId: count } of the storage the player owns (count > 0 only).
export function ownedStorage(state) {
  const out = {};
  for (const id of Object.keys(STORAGE_SPRITES)) {
    const n = partOwned(state, "servers", id);
    if (n > 0) out[id] = n;
  }
  return out;
}

// Which parts show, newest first within each zone, and how many types overflow.
export function selectStorage(owned) {
  const byYear = (a, b) => (YEAR[a] || 0) - (YEAR[b] || 0) || a.localeCompare(b);
  const ids = Object.keys(owned).filter((id) => STORAGE_SPRITES[id] && owned[id] > 0);
  const floorAll = ids.filter((id) => STORAGE_SPRITES[id].zone === "floor").sort(byYear);
  const shelfAll = ids.filter((id) => STORAGE_SPRITES[id].zone === "shelf").sort(byYear);
  const { cap: floorCap } = STORAGE_ROOM.floor;
  const { cap: shelfCap, perRow } = STORAGE_ROOM.shelf;
  const floor = floorAll.slice(-floorCap);
  const shelf = shelfAll.slice(-shelfCap);
  // The newest three go on the top shelf, the older ones on the bottom shelf.
  const top = shelf.slice(-perRow);
  const bottom = shelf.slice(0, Math.max(0, shelf.length - perRow));
  return {
    floor,
    floorMore: floorAll.length - floor.length,
    shelfTop: top,
    shelfBottom: bottom,
    shelfMore: shelfAll.length - shelf.length,
  };
}

// Equal edge-to-edge gaps, margins equal to the gap. items: [{ key, w }] -> { key: centre x }.
export function evenCentres(items, lo, hi) {
  const used = items.reduce((sum, it) => sum + it.w, 0);
  const gap = (hi - lo - used) / (items.length + 1);
  const out = {};
  let x = lo + gap;
  for (const it of items) {
    out[it.key] = Math.round(x + it.w / 2);
    x += it.w + gap;
  }
  return out;
}

// Everything the storage room draws now:
// { group, base, items: [{ partId, zone, x, y, w, h, sprite, count }],
//   chips: [{ kind: "count" | "more", partId?, text, cx, bottom, zone }] }
// Coordinates are room pixels on the 360x200 canvas. `h` includes the shadow rows.
export function storageLayout(state) {
  const group = storageGroup(state);
  const owned = ownedStorage(state);
  const sel = selectStorage(owned);
  const items = [];
  const chips = [];
  const place = (partId, cx, line, zone) => {
    const art = STORAGE_SPRITES[partId];
    const x = Math.round(cx - art.w / 2);
    const y = line - art.h + 1;
    const item = { partId, zone, x, y, w: art.w, h: art.h + SHADOW_ROWS, sprite: storageSprite(group, partId), count: owned[partId] };
    if (partId === "tape") {
      item.strip = storageTapeStrip(group);
      item.animation = TAPE_ANIM;
    } else if (STORAGE_STRIP_PARTS.includes(partId)) {
      item.strip = storageSprite(group, partId).replace(/\.png$/, "-strip.png");
      item.animation = PACK_STRIP_PARTS.includes(partId) ? PACK_ANIM : TAPE_ANIM;
    }
    items.push(item);
    if (owned[partId] >= 2) chips.push({ kind: "count", partId, zone, text: `x${owned[partId]}`, cx: x + art.w - 3, bottom: line + 3 });
  };
  const row = (ids, more, lo, hi, line, zone) => {
    const list = ids.map((id) => ({ key: id, w: STORAGE_SPRITES[id].w }));
    const moreText = `+${more}`;
    // The +N tag gets 10 px more than its text and sits at the right of its
    // space, so the xN chip hanging off the item before it never touches it.
    if (more > 0) list.push({ key: "+more", w: chipWidth(moreText) + 10 });
    if (!list.length) return;
    const centres = evenCentres(list, lo, hi);
    for (const it of list) {
      if (it.key === "+more") chips.push({ kind: "more", zone, text: moreText, cx: Math.round(centres[it.key] + it.w / 2 - 8), bottom: line });
      else place(it.key, centres[it.key], line, zone);
    }
  };
  const { floor, shelf } = STORAGE_ROOM;
  row(sel.floor, sel.floorMore, floor.x0, floor.x1, floor.feet, "floor");
  row(sel.shelfTop, 0, shelf.x0, shelf.x1, shelf.rows[0], "shelf");
  row(sel.shelfBottom, sel.shelfMore, shelf.x0, shelf.x1, shelf.rows[1], "shelf");
  return { group, base: storageBase(group), items, chips, owned, selection: sel };
}

// One line for screen readers and the room's label.
export function storageSummary(state) {
  const owned = ownedStorage(state);
  const ids = Object.keys(owned);
  if (!ids.length) return "Storage room: no tape or disk storage bought yet.";
  const name = Object.fromEntries(PARTS.map((p) => [p.id, p.name]));
  return `Storage room: ${ids
    .sort((a, b) => (YEAR[b] || 0) - (YEAR[a] || 0))
    .map((id) => `${owned[id]} × ${name[id] || id}`)
    .join(", ")}.`;
}

// Frames of the room's shared loop: a whole number of every strip's length (24 and 120) and of the
// light loop, so no strip or lamp restarts mid-pattern when the counter wraps.
export function storageLoopFrames(layout, ledFrames = 0) {
  const gcd = (a, b) => (b ? gcd(b, a % b) : a);
  const lcm = (a, b) => (a / gcd(a, b)) * b;
  let n = TAPE_ANIM.frames;
  for (const it of layout.items) if (it.animation?.frames) n = lcm(n, it.animation.frames);
  if (ledFrames) n = lcm(n, ledFrames);
  return n;
}
