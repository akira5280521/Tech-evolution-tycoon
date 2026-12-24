// Back-row stand-ins for machine-room and rack computers that have no room
// picture of their own in serversRoom.js (audit follow-up, Dec 4, 2026).
//
// 35 server parts have no sprite in serversRoom.js (IBM 701, CDC 6600, Fugaku,
// DL380 and others). The room stages key off a few "trigger" machines, so a
// player who owned only those machines saw an empty room. Since Dec 23, 2026
// (Draft PR #298, approved by Andrew) each of the 35 has its own v5 SotN
// sprite, public/rooms/servers/sprites/<partId>.png, drawn by
// scripts/art/server_racks_35/build.py. A machine without one still stands in
// as the plain grey rack (placeholder-rack.png), the fallback.
import { PARTS } from "../facilities.js";

export const PLACEHOLDER_RACK_SPRITE = "/rooms/servers/sprites/placeholder-rack.png";
// The 35 server computers with their own back-row sprite (same 48 x 97 canvas
// as the grey rack, drawn at 36 x 73 in the slot).
export const STAND_IN_SPRITE_IDS = [
  "ibm701", "ibm650", "ibm704", "ibm1401", "pdp1", "cdc6600", "pdp8", "pdp10", "cdc7600",
  "tandem", "ibm3081", "ibm3090", "microvax", "cm2", "as400", "systempro", "beowulf", "asciRed",
  "deepblue", "corkboard", "dl380", "z900", "rlx", "bladecenter", "earthsim", "bgl",
  "t2000", "pe2950", "roadrunner", "r710", "kcomputer", "ocp1", "xk7", "fugaku", "z16",
];
const STAND_IN_SPRITES = new Set(STAND_IN_SPRITE_IDS);
export function standInSprite(partId) {
  return STAND_IN_SPRITES.has(partId) ? `/rooms/servers/sprites/${partId}.png` : PLACEHOLDER_RACK_SPRITE;
}
// Drawn at three quarters of the real racks' 48 x 97 so a few fit behind the machines.
export const PLACEHOLDER_RACK_SIZE = { w: 36, h: 73 };
// Where they stand (room units, 360 x 200): the back row of the floor, on
// both sides of the stage's main machines, which stand in front of them.
export const PLACEHOLDER_RACK_SPOTS = [
  { x: 52, y: 82 },
  { x: 88, y: 82 },
  { x: 232, y: 82 },
  { x: 268, y: 82 },
];
// Above the filing cabinets (12), below every power, cooling and machine layer (24+).
export const PLACEHOLDER_RACK_Z = 13;

function ownedCount(state, partId) {
  return Math.max(0, Math.floor(Number(state?.facilities?.servers?.[partId]) || 0));
}

// Server computers that have no picture of their own in the room.
export function unsprited(roomUnlockIds) {
  const have = new Set(roomUnlockIds);
  return PARTS.filter((p) => p.fits.includes("servers") && p.kind === "server" && !have.has(p.id));
}

// Back-row stand-ins to draw now: one per owned machine type without a stage
// sprite, the newest machines first, as many as there are spots.
// [{ partId, name, x, y, w, h, sprite }]
export function placeholderRacks(state, roomUnlockIds) {
  const owned = unsprited(roomUnlockIds)
    .filter((p) => ownedCount(state, p.id) > 0)
    .sort((a, b) => b.year - a.year || a.id.localeCompare(b.id));
  return owned.slice(0, PLACEHOLDER_RACK_SPOTS.length).map((p, i) => ({
    partId: p.id,
    name: p.name,
    ...PLACEHOLDER_RACK_SPOTS[i],
    ...PLACEHOLDER_RACK_SIZE,
    sprite: standInSprite(p.id),
  }));
}
