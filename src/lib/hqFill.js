// Which prop layers a layered HQ room shows (docs/game-rules.md, Art:
// "Dynamic room fill"; owner, Dec 7, 2026). Pure functions over the stock and
// jobs that already exist: no save fields, no game math. The art and each
// layer's anchor come from src/lib/hqLayers.js (scripts/art/hq_rooms_v5.py).
import { HQ_ROOM_LAYERS } from "./hqLayers.js";
import { warehouseShelves } from "./warehouse.js";
import { supplyCap } from "./empire.js";
import { PARTS, liveCounts } from "./facilities.js";
import { roomStatus } from "./roomStatus.js";

// HQ floor id to layered room.
export const LAYERED_ROOMS = { storage: "b2", game: "1f", plants: "4f" };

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

// 4F machine room (owner, Dec 8, 2026). The look follows the newest machine
// installed, by its year: punch-card tabulators before 1951, machine-room
// computers to 1988, racks from 1989 (the "room" group runs to the 2020s
// supercomputers, so the group alone would show tape drives in 2022).
export const ERA_ROOM = 1951;
export const ERA_RACK = 1989;
// Density by machines installed: 1, 2, a few (3-7), many (8+).
export const DENSITY_MID = 3;
export const DENSITY_HIGH = 8;
// Amber turns on when power or cooling is below need, and clears only once
// both are this far above it, so a room right at its limit doesn't blink.
export const SHORT_CLEAR = 1.03;

const MACHINE_KINDS = new Set(["server", "tabulator"]);

export function machineRoom(state) {
  const counts = liveCounts(state, "servers");
  let n = 0;
  let newest = 0;
  let tabs = 0;
  for (const part of PARTS) {
    const c = counts[part.id] || 0;
    if (c <= 0 || !MACHINE_KINDS.has(part.kind) || !part.fits?.includes("servers")) continue;
    n += c;
    if (part.kind === "tabulator") tabs += c;
    newest = Math.max(newest, part.year || 0);
  }
  return { n, newest, tabs };
}

export function machineFamily(newest) {
  if (newest >= ERA_RACK) return "rack";
  if (newest >= ERA_ROOM) return "room";
  return "tab";
}

export function machineDensity(n) {
  if (!(n > 0)) return 0;
  if (n < DENSITY_MID) return n;
  return n < DENSITY_HIGH ? 3 : 4;
}

// Lamps: off (nothing running), green (running), amber (power or cooling
// short, held until SHORT_CLEAR). Tabulators need no power or cooling and
// always run.
export function machineLamps(state, room, prevLed = null, status = null) {
  if (!(room.n > 0)) return "off";
  const bars = (status || roomStatus(state, "servers"))?.bars || [];
  const get = (id) => bars.find((b) => b.id === id);
  const limits = [get("power"), get("cooling")].filter((b) => b && b.need > 0);
  const below = limits.some((b) => b.made < b.need);
  const clear = limits.every((b) => b.made >= b.need * SHORT_CLEAR);
  const short = below || (prevLed === "amber" && !clear);
  if (short) return "amber";
  const compute = get("compute");
  const running = (compute?.made || 0) > 0 || room.tabs === room.n;
  return running ? "green" : "off";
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
  if (room === "4f") {
    const m = machineRoom(state);
    return { family: machineFamily(m.newest), tier: machineDensity(m.n), led: machineLamps(state, m, prev?.led) };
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
    if (l.family && l.family !== sel.family) return false;
    if (l.tiers && !l.tiers.includes(sel.tier)) return false;
    return Object.entries(l.state || {}).every(([k, v]) => sel[k] === v);
  });
}
