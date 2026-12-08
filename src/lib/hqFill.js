// Which prop layers a layered HQ room shows (docs/game-rules.md, Art:
// "Dynamic room fill"; owner, Dec 7, 2026). Pure functions over the stock and
// jobs that already exist: no save fields, no game math. The art and each
// layer's anchor come from src/lib/hqLayers.js (scripts/art/hq_rooms_v5.py).
import { HQ_ROOM_LAYERS } from "./hqLayers.js";
import { warehouseShelves } from "./warehouse.js";
import { supplyCap } from "./empire.js";

// HQ floor id to layered room.
export const LAYERED_ROOMS = { storage: "b2", game: "1f" };

// B2 fill tiers: 0-25, 25-50, 50-75 and 75-100% of the warehouse's room.
export const FILL_EDGES = [0.25, 0.5, 0.75];
// 1F stock pictures: sand and copper in thirds (1-3), glass in quarters (1-4).
export const THIRDS = [1 / 3, 2 / 3];
// A level changes only once the stock is this far past the edge, so a bin
// sitting on an edge doesn't swap the picture back and forth every tick.
export const LEVEL_HOLD = 0.03;

export function layeredRoom(floorId) {
  const room = LAYERED_ROOMS[floorId];
  return room && HQ_ROOM_LAYERS[room] ? room : null;
}

// How many edges a ratio has passed (0..edges.length), holding `prev` until
// the ratio is LEVEL_HOLD past an edge.
export function heldLevel(ratio, edges, prev = null) {
  const r = Number.isFinite(ratio) ? ratio : 0;
  if (!Number.isInteger(prev) || prev < 0 || prev > edges.length) return edges.filter((e) => r >= e).length;
  let level = prev;
  while (level < edges.length && r >= edges[level] + LEVEL_HOLD) level += 1;
  while (level > 0 && r < edges[level - 1] - LEVEL_HOLD) level -= 1;
  return level;
}

// How full the warehouse is: stock on every shelf on view against the room
// its bins have (stock past a bin counts only up to the bin).
export function warehouseFill(state) {
  let have = 0;
  let cap = 0;
  for (const s of warehouseShelves(state)) {
    if (!(s.cap > 0)) continue;
    have += Math.min(Math.max(0, s.have || 0), s.cap);
    cap += s.cap;
  }
  return cap > 0 ? have / cap : 0;
}

function stockRatio(state, key) {
  const cap = supplyCap(state, key);
  return cap > 0 ? (state?.supply?.[key] || 0) / cap : 0;
}

// What the room shows now. `prev` is the last selection shown (or null).
export function roomSelection(room, state, prev = null) {
  if (room === "b2") return { tier: heldLevel(warehouseFill(state), FILL_EDGES, prev?.tier) };
  if (room === "1f") {
    return {
      refining: !!state?.refineJob,
      sand: 1 + heldLevel(stockRatio(state, "sand"), THIRDS, prev ? prev.sand - 1 : null),
      coils: 1 + heldLevel(stockRatio(state, "copper"), THIRDS, prev ? prev.coils - 1 : null),
      glass: 1 + heldLevel(stockRatio(state, "glass"), FILL_EDGES, prev ? prev.glass - 1 : null),
    };
  }
  return {};
}

export function selectionKey(sel) {
  return Object.keys(sel).sort().map((k) => `${k}:${sel[k]}`).join(",");
}

// The layers to draw, back to front.
export function roomLayers(room, sel) {
  const info = HQ_ROOM_LAYERS[room];
  if (!info) return [];
  return info.layers.filter((l) => {
    if (l.tiers && !l.tiers.includes(sel.tier)) return false;
    return Object.entries(l.state || {}).every(([k, v]) => sel[k] === v);
  });
}
