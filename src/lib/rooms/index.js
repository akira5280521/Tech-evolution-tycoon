import { BENCH_ROOM } from "./benchSlots.js";
import { SERVERS_ROOM } from "./serversRoom.js";
import { PARTS } from "../facilities.js";
import { placeholderRacks } from "./placeholderRacks.js";
export { PLACEHOLDER_RACK_Z } from "./placeholderRacks.js";

export { BENCH_ROOM } from "./benchSlots.js";
export { SERVERS_ROOM } from "./serversRoom.js";
export {
  ROOM_MILESTONES,
  conditionMet,
  pickVariant,
  pickPlacements,
  pickBase,
  resolveServersStage,
  stageMatches,
  generatorOwned,
  partOwned,
  normalizeMonitorDisplay,
  resolveMonitorMode,
  screenKey,
  monitorFlickerKind,
  MONITOR_MODES,
} from "./roomConditions.js";
export { SERVERS_STAGE_DEFS } from "./serversRoom.js";
export {
  STORAGE_ROOM,
  STORAGE_GROUPS,
  STORAGE_SPRITES,
  storageLayout,
  storageGroup,
  storageSummary,
} from "./storageRoom.js";

export const ROOMS = {
  bench: BENCH_ROOM,
  servers: SERVERS_ROOM,
  mine: { facilityId: "mine", ready: true, custom: true, width: 360, height: 200, slots: [] },
  // The 4F AI WING (Dec 18, 2026): drawn as the layered room "ai" (lib/hqFill.js).
  cluster: { facilityId: "cluster", ready: true, custom: true, width: 360, height: 200, slots: [] },
};

// Generic stand-in racks for owned server computers that have no room picture
// (see placeholderRacks.js). Only the machine room has them.
export function placeholdersFor(room, state) {
  return room?.facilityId === "servers" ? placeholderRacks(state, roomUnlockIds(room)) : [];
}

export function roomFor(facilityId) {
  return ROOMS[facilityId] || null;
}

// Every unlockId in a room's slots (and the bench contained-part notes are
// not required to be present as sprites, but slot variants must map).
export function roomUnlockIds(room) {
  const ids = new Set();
  for (const slot of room?.slots || []) {
    if (slot.unlockId) ids.add(slot.unlockId);
    for (const variant of slot.variants || []) {
      if (variant.unlockId) ids.add(variant.unlockId);
    }
  }
  return [...ids];
}

export function unknownUnlockIds(room) {
  const known = new Set(PARTS.map((p) => p.id));
  return roomUnlockIds(room).filter((id) => !known.has(id));
}
export { mineLayout, rackInfo, mineSequence, mineFrames, mineBase, MINE_FRAMES } from "./mineRoom.js";
