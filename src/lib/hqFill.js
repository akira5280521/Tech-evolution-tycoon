// Which prop layers a layered HQ room shows (docs/game-rules.md, Art:
// "Dynamic room fill"; owner, Dec 7, 2026). Pure functions over the stock and
// jobs that already exist: no save fields, no game math. The art and each
// layer's anchor come from src/lib/hqLayers.js (scripts/art/hq_rooms_v5.py).
import { HQ_ROOM_LAYERS as V5_ROOM_LAYERS } from "./hqLayers.js";
import { B1_LAYERS } from "./b1Layers.js";
import { RD_LAYERS } from "./rdLayers.js";
import { EXEC_LAYERS } from "./execLayers.js";
import { AI_WING_LAYERS } from "./aiWingLayers.js";
import { RESEARCH } from "./research.js";
import { ARCHIVE_DECADES, archiveSummary } from "./archiveRoom.js";

// Every layered HQ room: the v5 kit rooms plus B1 (the approved archive
// picture with its own layers, scripts/art/b1_archives.py), and the 4F AI
// WING ("ai", the cluster's room on its facility page; scripts/art/ai_wing.py).
export const HQ_ROOM_LAYERS = { ...V5_ROOM_LAYERS, b1: B1_LAYERS, "2f": RD_LAYERS, "5f": EXEC_LAYERS, ai: AI_WING_LAYERS };
import { warehouseShelves } from "./warehouse.js";
import { supplyCap } from "./empire.js";
import { PARTS, liveCounts } from "./facilities.js";
import { roomStatus } from "./roomStatus.js";

// HQ floor id to layered room.
export const LAYERED_ROOMS = { storage: "b2", game: "1f", plants: "4f", progress: "b1", rd: "2f", boost: "5f" };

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

// 2F R&D Lab (owner, Dec 18, 2026): the lab fills with the share of the tech
// tree researched (tech research only), and comes alive while a tech job
// runs. Display only: reads techDone, techJob and techJob2.
const TECH_TOTAL = RESEARCH.filter((r) => !r.soon).length;
const TECH_IDS = new Set(RESEARCH.filter((r) => !r.soon).map((r) => r.id));
export function researchShare(state) {
  const done = Array.isArray(state?.techDone) ? new Set(state.techDone.filter((id) => TECH_IDS.has(id))).size : 0;
  return TECH_TOTAL ? done / TECH_TOTAL : 0;
}
export function researchRunning(state) {
  return [state?.techJob, state?.techJob2].some((j) => j && typeof j === "object" && !(Number(j.progressMs) >= Number(j.durationMs)));
}

// 5F Executive Suite (owner, Dec 18, 2026): a boost is running. Display only.
export function boostingNow(state, now) {
  const until = Number(state?.boostUntil) || 0;
  return Number.isFinite(now) && now < until;
}

// A refining batch is running: there is a job and its finish time hasn't
// come yet (a job left past readyAt is done, waiting to be collected).
export function refiningNow(state, now) {
  const job = state?.refineJob;
  if (!job) return false;
  return Number.isFinite(job.readyAt) && Number.isFinite(now) ? now < job.readyAt : true;
}

// 4F AI WING, the cluster (owner, Dec 18, 2026). The hardware family follows
// the newest data-centre card (cluster-only cards: P100 to H100 are 8-GPU
// baseboard nodes, 2024's B200 the liquid-cooled racks); with consumer cards
// only (the ones the mine takes too) it is the PCIe boxes. Density by cards
// installed: 1-3, 4-7, 8-15, 16+. Lamps follow 4F's rule on the cluster's
// POWER and HEAT bars (amber until SHORT_CLEAR); green while it computes.
export const AI_NVL_YEAR = 2024;
export const AI_TIER_EDGES = [1, 4, 8, 16];

export function aiCluster(state) {
  const counts = liveCounts(state, "cluster");
  let n = 0;
  let newestDc = 0;
  for (const part of PARTS) {
    const c = counts[part.id] || 0;
    if (c <= 0 || part.kind !== "gpu" || !part.fits?.includes("cluster")) continue;
    n += c;
    if (!part.fits.includes("mine")) newestDc = Math.max(newestDc, part.year || 0);
  }
  return { n, newestDc };
}

export function aiFamily(newestDc) {
  if (!(newestDc > 0)) return "pcie";
  return newestDc >= AI_NVL_YEAR ? "nvl" : "sxm";
}

export function aiDensity(n) {
  return AI_TIER_EDGES.filter((e) => n >= e).length;
}

export function aiLamps(state, n, prevLed = null, status = null) {
  if (!(n > 0)) return "off";
  const bars = (status || roomStatus(state, "cluster"))?.bars || [];
  const get = (id) => bars.find((b) => b.id === id);
  const limits = [get("power"), get("heat")].filter((b) => b && b.need > 0);
  const below = limits.some((b) => b.made < b.need);
  const clear = limits.every((b) => b.made >= b.need * SHORT_CLEAR);
  if (below || (prevLed === "amber" && !clear)) return "amber";
  return (get("compute")?.made || 0) > 0 ? "green" : "off";
}

export function aiImmersion(state) {
  return (liveCounts(state, "cluster").immersion || 0) > 0;
}

// What the room shows now. `prev` is the last selection shown (or null).
// extra: what the room can't read from the save (B1: { waiting }, from prefs).
export function roomSelection(room, state, prev = null, now = Date.now(), extra = {}) {
  if (room === "b2") return { tier: heldLevel(warehouseFill(state), FILL_EDGES, prev?.tier) };
  if (room === "1f") {
    return {
      refining: refiningNow(state, now),
      sand: 1 + heldLevel(stockRatio(state, "sand"), THIRDS, prev ? prev.sand - 1 : null),
      coils: 1 + heldLevel(stockRatio(state, "copper"), THIRDS, prev ? prev.coils - 1 : null),
      glass: 1 + heldLevel(stockRatio(state, "glass"), FILL_EDGES, prev ? prev.glass - 1 : null),
    };
  }
  if (room === "b1") {
    const a = archiveSummary(state);
    const sel = { tier: heldLevel(a.share, FILL_EDGES, prev?.tier), waiting: extra?.waiting ? 1 : 0 };
    for (const d of ARCHIVE_DECADES) sel[`d${d}`] = a.lit.includes(d) ? 1 : 0;
    return sel;
  }
  if (room === "5f") return { boosting: boostingNow(state, now) ? 1 : 0 };
  if (room === "2f") {
    return { tier: heldLevel(researchShare(state), FILL_EDGES, prev?.tier), running: researchRunning(state) ? 1 : 0 };
  }
  if (room === "4f") {
    const m = machineRoom(state);
    return { family: machineFamily(m.newest), tier: machineDensity(m.n), led: machineLamps(state, m, prev?.led) };
  }
  if (room === "ai") {
    const a = aiCluster(state);
    return {
      family: aiFamily(a.newestDc),
      tier: aiDensity(a.n),
      led: aiLamps(state, a.n, prev?.led),
      immersion: aiImmersion(state) ? 1 : 0,
    };
  }
  return {};
}

export function selectionKey(sel) {
  return Object.keys(sel).sort().map((k) => `${k}:${sel[k]}`).join(",");
}

// B2, 1F and 4F hold each picture a little (owner, Dec 17, 2026), on top
// of the 3% level hysteresis (and 4F's SHORT_CLEAR amber hold): a new look
// stays at least MIN_STAY_MS, and the fire stays lit REFINE_COOL_MS after a
// batch ends, so back-to-back batches, a bin bobbing round an edge or a
// machine count changing in a burst never flicker the room.
export const MIN_STAY_MS = 2000;
export const REFINE_COOL_MS = 1500;
const HELD_ROOMS = new Set(["b2", "1f", "4f", "b1", "2f", "5f", "ai"]);

// The room's view: `{ sel, at, litUntil }`, where `at` is when `sel` went up
// and `litUntil` keeps the fire lit after a batch. Pass the last view (or
// null) and `now`; returns the same object when nothing changes.
export function nextRoomView(room, state, prev, now, extra = {}) {
  let sel = roomSelection(room, state, prev?.sel ?? null, now, extra);
  if (!HELD_ROOMS.has(room)) {
    return prev && selectionKey(prev.sel) === selectionKey(sel) ? prev : { sel, at: now, litUntil: 0 };
  }
  let litUntil = prev?.litUntil || 0;
  if (room === "1f") {
    if (sel.refining) litUntil = now + REFINE_COOL_MS;
    else if (now < litUntil) sel = { ...sel, refining: true };
  }
  if (!prev) return { sel, at: now, litUntil };
  const same = selectionKey(sel) === selectionKey(prev.sel);
  if (same || now - prev.at < MIN_STAY_MS) {
    return litUntil === prev.litUntil ? prev : { ...prev, litUntil };
  }
  return { sel, at: now, litUntil };
}

// The strip frame a moving layer shows at room-clock frame `clock`. Layers
// without frames, and every layer under reduced motion, show frame 0.
export function layerFrame(layer, clock, reduce = false) {
  if (!layer?.frames || reduce || !Array.isArray(layer.seq) || !layer.seq.length) return 0;
  const i = ((Math.floor(clock) % layer.seq.length) + layer.seq.length) % layer.seq.length;
  const f = layer.seq[i];
  return Number.isInteger(f) && f >= 0 && f < layer.frames ? f : 0;
}

// One room-clock loop that every strip's sequence divides evenly, so no
// strip jumps when the clock wraps.
export function roomLoop(room) {
  const gcd = (a, b) => (b ? gcd(b, a % b) : a);
  let loop = 1;
  for (const l of HQ_ROOM_LAYERS[room]?.layers || []) {
    if (l.frames && l.seq?.length) loop = (loop * l.seq.length) / gcd(loop, l.seq.length);
  }
  return loop;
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
