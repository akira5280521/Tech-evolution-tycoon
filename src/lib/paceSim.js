// Headless pacing bot. It calls the same buy / hire / open / prestige /
// replayAway functions as the live game, then reports when eras, the first
// prestige, the first fork, and Quantum arrive.

import {
  BUSINESSES,
  ERA_GATE,
  FOREMAN_COST,
  OFFLINE_CAP_MS,
  OFFLINE_RATE,
  costOf,
  ERA_RESEARCH,
  REFINED,
  eraCanOpen,
  eraNeeds,
  eraOpen,
  finishEraBuild,
  frontierEra,
  openEra,
  shortMaterial,
} from "./gameConfig.js";
import {
  autoBuyUpgrade,
  buyStorage,
  buyUpgrade,
  canHireIndex,
  dataPerSecond,
  finishTimedWork,
  incomePerSecond,
  managerPrice,
  refineAmount,
  replayAway,
  startRefine,
  supplyFull,
  upgradeOffer,
  upgradesOf,
} from "./empire.js";
import {
  PARTS,
  STARTER_PART_ID,
  diskToAdd,
  facilityUnlocked,
  liveCounts,
  partCost,
  partMaterials,
  partOpen,
  partRetired,
  plantShort,
  purchasePart,
  roomJob,
  stageJobs,
} from "./facilities.js";
import { RESEARCH, canStartResearch, researchCost, researchLock, researchPrereqs, serverOutput, startResearch } from "./research.js";
import { ERA_YEAR, playerYear } from "./eraYear.js";
import {
  applyFork,
  applyPrestige,
  botPlayHistory,
  buyBusiness,
  buyForeman,
  canFork,
  freshState,
  hireManager,
  prestigeWouldDouble,
} from "./playState.js";

export const QUANTUM_ID = "quantum";
export const SIM_START = 1_700_000_000_000;
// Stop if a profile has not forked by then (well past the ~4 day target).
export const MAX_ELAPSED_MS = 21 * 24 * 60 * 60 * 1000;
const ACTIVE_JUMP_MS = 60 * 1000;
const SESSION_MS = 45 * 60 * 1000;
const IDLE_GAP_MS = 8 * 60 * 60 * 1000;


function researchChain(id) {
  const out = [];
  const seen = new Set();
  const walk = (curId) => {
    const cur = RESEARCH.find((entry) => entry.id === curId);
    if (!cur || seen.has(cur.id)) return;
    seen.add(cur.id);
    for (const pid of researchPrereqs(cur)) walk(pid);
    out.push(cur.id);
  };
  walk(id);
  return out;
}

function neededResearchIds(state) {
  const ids = [];
  for (const cfg of BUSINESSES) {
    const project = ERA_RESEARCH[cfg.id];
    if (project && !(state.techDone || []).includes(project.id)) {
      for (const id of researchChain(project.id)) {
        if (!(state.techDone || []).includes(id) && !ids.includes(id)) ids.push(id);
      }
    }
  }
  return ids;
}

const STARTER_MAX = 6;

function tryStarter(state) {
  const counts = state.facilities?.servers || {};
  if ((counts[STARTER_PART_ID] || 0) >= STARTER_MAX) return false;
  return purchasePart(state, "servers", STARTER_PART_ID).ok === true;
}

// Only the next era-gate project, including its prereqs. Do not skip ahead
// to a later chain (for example SSDs) just because that project is cheaper.
function nextResearchId(state) {
  return neededResearchIds(state)[0] || null;
}

function tryServerRd(state, now) {
  if (tryStarter(state)) return true;
  const id = nextResearchId(state);
  if (!id) return false;
  const entry = RESEARCH.find((row) => row.id === id);
  if (!entry || (Number(state.data) || 0) >= researchCost(entry)) return false;
  const income = incomePerSecond(state, now);
  const budget = Math.max(income * 600, (state.cash || 0) * 0.05);
  const parts = PARTS.filter((part) => part.fits?.includes("servers") && part.rd > 0 && !part.soon)
    .sort((a, b) => (a.cost || 0) - (b.cost || 0));
  const counts = state.facilities?.servers || {};
  for (const part of parts) {
    const cost = partCost(part, counts[part.id] || 0);
    if (!(cost > 0) || cost > budget) continue;
    if (purchasePart(state, "servers", part.id, now).ok) return true;
  }
  return false;
}

function tryResearch(state, now = 0) {
  if (tryServerRd(state, now)) return true;
  const id = nextResearchId(state);
  if (!id) return false;
  if (canStartResearch(state, id) && startResearch(state, id).ok) return true;
  return false;
}

// --- Servers-on profile (opt-in; PR 2, Dec 8, 2026) ------------------------
// The legacy profiles above only ever run the six starter tabulators: the
// starter filter keeps only parts with an `rd` rate (tab601 alone), and
// research follows the era-gate chains only, so no srv-/pwr-/cool- project is
// started and no machine opens (docs/pacing/log.md, "Pace sim: servers on").
// With `servers: true` the bot also researches and buys research machines the
// way a sensible player does. The legacy profiles are untouched by this
// section, so their numbers stay comparable with every earlier pace log.

// Parts the 4F machine room draws as machines (same rule as hqFill.js
// machineRoom: tabulators and servers, as installed).
const MACHINE_KINDS = new Set(["server", "tabulator"]);
const SUPPORT_KINDS = new Set(["power", "cool", "disk", "link"]);
// Spend on one machine plus its support: up to 15 minutes of business income
// or a tenth of the cash on hand, whichever is more.
const SERVER_INCOME_SECONDS = 15 * 60;
const SERVER_CASH_SHARE = 0.1;
// Don't pile up machines that are still being installed.
const MAX_INSTALLING = 2;
// Re-scoring every candidate is expensive; a player looks again about once a
// sim minute (and right after anything changes the room).
const SERVER_LOOK_MS = 60 * 1000;
// Don't spend R&D on a machine project once the next era-gate project is this
// close to affordable: finish the gate first.
const GATE_CLOSE = 0.5;

const researchById = new Map(RESEARCH.map((r) => [r.id, r]));

function serverMachines() {
  return PARTS.filter((p) => p.kind === "server" && p.fits?.includes("servers") && !p.soon);
}

function chainCost(ids) {
  return ids.reduce((sum, id) => sum + researchCost(researchById.get(id)), 0);
}

function missingChain(state, researchId) {
  if (!researchId) return [];
  const done = state.techDone || [];
  return researchChain(researchId).filter((id) => !done.includes(id));
}

// The cheapest research path that opens one support part of a kind (power,
// cool, disk, link) for a machine's room and coolant. [] when one is already
// open; null when nothing of that kind exists yet by year.
function supportChain(state, machine, kind, year) {
  const coolant = machine.coolant || "air";
  let best = null;
  for (const part of PARTS) {
    if (part.kind !== kind || part.soon || !part.fits?.includes("servers")) continue;
    if ((part.year || 0) > year || partRetired(state, part)) continue;
    if ((kind === "power" || kind === "cool") && part.group !== machine.group) continue;
    // Rack servers share work over a rack network, not the 3705 front-end.
    if (kind === "link" && part.group === "room") continue;
    if (kind === "cool" && (part.coolant || "air") !== coolant) continue;
    if (partOpen(state, part)) return [];
    const ids = missingChain(state, part.research);
    const cost = chainCost(ids);
    if (!best || cost < best.cost) best = { ids, cost };
  }
  return best ? best.ids : null;
}

// Every project a machine needs before it can run: its own chain plus power
// and cooling for its room (and disk, and a network for racks).
function machineChain(state, machine, year) {
  const ids = [...missingChain(state, machine.research)];
  const kinds = ["power", "cool", "disk"];
  if (machine.group === "rack") kinds.push("link");
  for (const kind of kinds) {
    const extra = supportChain(state, machine, kind, year);
    if (extra == null) {
      if (kind === "power" || kind === "cool") return null;
      continue;
    }
    for (const id of extra) if (!ids.includes(id)) ids.push(id);
  }
  return ids;
}

// The room's next fix: plantShort's first shortage, or the disk a room needs
// when its network is short with nothing to buy (plantShort reports only the
// first shortage, so a missing disk would hide behind it).
function nextFix(state) {
  const short = plantShort(state, "servers");
  if (short && !short.part && short.kind === "link") {
    const disk = diskToAdd(state, "servers");
    if (disk?.part) return { kind: "disk", group: null, part: disk.part, cost: disk.cost };
  }
  return short;
}

// Most support parts one machine may need (a first rack server can need a
// stack of small fans and supplies). The shop's supportPlan stops at 16.
const BUNDLE_STEPS = 64;
const PLENTY = 1e12;
// Every material a servers part can take, in plenty, for the costing copy.
const PLENTY_SUPPLY = Object.fromEntries(
  [...new Set(PARTS.filter((p) => p.fits?.includes("servers")).flatMap((p) => Object.keys(partMaterials(p) || {})))].map((key) => [key, PLENTY]),
);

// One more unit of a machine with the power, cooling, disk and network it
// needs to run at full speed, bought on a copy of the save with the game's own
// purchasePart and plantShort: { added R&D a second, cost } or null when it
// can't go in. The shop's partValue gives up when a bundle needs more than 16
// parts, which hides every first rack server, so the bot values bundles itself.
export function bundleValue(state, partId, now = 0) {
  const copy = {
    ...state,
    facilities: JSON.parse(JSON.stringify(state.facilities || {})),
    stages: [],
    cash: PLENTY * PLENTY,
    supply: { ...PLENTY_SUPPLY },
  };
  const first = purchasePart(copy, "servers", partId, now);
  if (!first.ok) return null;
  let cost = first.cost - (first.refund || 0);
  for (let i = 0; i < BUNDLE_STEPS; i++) {
    const short = nextFix(copy);
    if (!short) break;
    if (!short.part) {
      // Power or cooling that can't be bought: the machine can't run.
      if (short.kind === "power" || short.kind === "cool") return null;
      break;
    }
    const out = purchasePart(copy, "servers", short.part.id, now);
    if (!out.ok) return null;
    cost += out.cost - (out.refund || 0);
  }
  copy.stages = [];
  const before = serverOutput({ ...state, stages: [] }).perSecond;
  const added = serverOutput(copy).perSecond - before;
  return { added, cost };
}

function unitRatio(state, part, now) {
  const v = bundleValue(state, part.id, now);
  if (!v || !(v.added > 0) || !(v.cost > 0)) return 0;
  return v.added / v.cost;
}

function firstStartable(state, ids) {
  const done = state.techDone || [];
  for (const id of ids) {
    const entry = researchById.get(id);
    if (researchPrereqs(entry).every((pid) => done.includes(pid))) return id;
  }
  return null;
}

export function nextServerResearch(state, now = 0) {
  const year = playerYear(state);
  // First make the best machine already open runnable: its power, cooling,
  // disk (and network for racks).
  let top = null;
  for (const machine of serverMachines()) {
    if (!partOpen(state, machine) || partRetired(state, machine)) continue;
    if (!top || (machine.work || 0) > (top.work || 0)) top = machine;
  }
  if (top) {
    const ids = machineChain(state, top, year);
    const id = ids && ids.length ? firstStartable(state, ids) : null;
    if (id) return { id, target: top.id };
  }
  // A room short of disk or network space with nothing left to buy: research
  // the cheapest one not open yet (a bigger disk, a faster network).
  const short = plantShort(state, "servers");
  if (short && !short.part && (short.kind === "disk" || short.kind === "link")) {
    let pick = null;
    for (const part of PARTS) {
      if (part.kind !== short.kind || part.soon || !part.fits?.includes("servers")) continue;
      if ((part.year || 0) > year || partRetired(state, part) || partOpen(state, part)) continue;
      const ids = missingChain(state, part.research);
      const cost = chainCost(ids);
      if (ids.length && (!pick || cost < pick.cost)) pick = { ids, cost, part };
    }
    const id = pick ? firstStartable(state, pick.ids) : null;
    if (id) return { id, target: pick.part.id };
  }
  // Then the machine whose first unit (with its support) beats the best buy
  // already open by the most R&D a second per dollar, per R&D point of
  // research still to do. Values come from bundleValue, run on the save as it
  // would be with the research done.
  const done = state.techDone || [];
  const open = [];
  for (const machine of serverMachines()) {
    if (partOpen(state, machine) && !partRetired(state, machine)) open.push({ machine, ratio: unitRatio(state, machine, now) });
  }
  open.sort((a, b) => b.ratio - a.ratio);
  const have = open[0]?.ratio || 0;
  let best = null;
  // Better power or cooling for the machines already open: each machine-room
  // computer needs its own generator and air conditioner, and their price
  // climbs with every one owned, so a bigger unit can be worth more than a
  // new machine.
  const lead = open.slice(0, 3);
  const pools = new Set(open.map((o) => `${o.machine.group}|${o.machine.coolant || "air"}`));
  for (const part of PARTS) {
    if ((part.kind !== "power" && part.kind !== "cool") || part.soon || !part.fits?.includes("servers")) continue;
    if ((part.year || 0) > year || partRetired(state, part) || partOpen(state, part)) continue;
    const pool = [...pools].some((key) => {
      const [group, coolant] = key.split("|");
      return part.group === group && (part.kind === "power" || (part.coolant || "air") === coolant);
    });
    if (!pool) continue;
    const ids = missingChain(state, part.research);
    if (!ids.length) continue;
    const hyp = { ...state, techDone: [...done, ...ids] };
    const ratio = Math.max(0, ...lead.map((o) => unitRatio(hyp, o.machine, now)));
    if (!(ratio > have)) continue;
    const cost = chainCost(ids) + 1;
    const score = (ratio - have) / cost;
    if (!best || score > best.score || (score === best.score && cost < best.cost)) best = { machine: part, ids, cost, score };
  }
  for (const machine of serverMachines()) {
    if ((machine.year || 0) > year || partRetired(state, machine) || partOpen(state, machine)) continue;
    const ids = machineChain(state, machine, year);
    if (!ids || !ids.length) continue;
    const ratio = unitRatio({ ...state, techDone: [...done, ...ids] }, machine, now);
    if (!(ratio > have)) continue;
    const cost = chainCost(ids) + 1;
    const score = (ratio - have) / cost;
    if (!best || score > best.score || (score === best.score && cost < best.cost)) best = { machine, ids, cost, score };
  }
  if (!best) return null;
  // Start the first project whose own prerequisites are already done.
  const id = firstStartable(state, best.ids);
  return id ? { id, target: best.machine.id } : null;
}

function noteWait(ctx, reason) {
  if (!ctx) return;
  ctx.waits[reason] = (ctx.waits[reason] || 0) + 1;
}

function tryServersResearch(state, now, ctx) {
  if (state.techJob) return false;
  const gate = nextResearchId(state);
  if (gate && canStartResearch(state, gate) && startResearch(state, gate).ok) return true;
  const gateCost = gate ? researchCost(researchById.get(gate)) : Infinity;
  // Valuing every machine is slow; ask again only when the research, the
  // room or the year has changed.
  const key = `${playerYear(state)}|${(state.techDone || []).length}|${JSON.stringify(state.facilities?.servers || {})}`;
  let next;
  if (ctx && ctx.nextKey === key) next = ctx.next;
  else {
    next = nextServerResearch(state, now);
    if (ctx) {
      ctx.nextKey = key;
      ctx.next = next;
    }
  }
  if (!next) return false;
  const cost = researchCost(researchById.get(next.id));
  // Saving for an era gate the lab can start: hold machine research once the
  // gate is close, unless the machine project leaves enough for it anyway.
  const data = Number(state.data) || 0;
  const gateReady = gate && !researchLock(state, researchById.get(gate));
  if (gateReady && data >= gateCost * GATE_CLOSE && data - cost < gateCost) {
    noteWait(ctx, "R&D saved for the era gate");
    return false;
  }
  if (canStartResearch(state, next.id) && startResearch(state, next.id).ok) {
    if (ctx) ctx.research.push(next.id);
    return true;
  }
  return false;
}

function serverBudget(state, now) {
  const income = incomePerSecond(state, now);
  return Math.max(income * SERVER_INCOME_SECONDS, (state.cash || 0) * SERVER_CASH_SHARE);
}

function installing(state) {
  return stageJobs(state).filter((j) => j.kind === "install" && j.facilityId === "servers").length;
}

function noteBuy(ctx, part, cost, elapsed) {
  if (!ctx) return;
  const kind = MACHINE_KINDS.has(part.kind) ? "machine" : part.kind;
  const row = ctx.buys[kind] || { n: 0, cost: 0 };
  row.n += 1;
  row.cost += cost;
  ctx.buys[kind] = row;
  ctx.lastBuyAt = elapsed;
}

// Materials the next era's bill still needs: a player doesn't spend the
// wafers or copper that OPEN ERA is waiting for on a machine.
function materialReserve(state) {
  const front = frontierEra(state);
  const keep = {};
  if (!(front > 0)) return keep;
  for (const n of eraNeeds(state, front)) {
    if (n.kind === "material" && !n.paid) keep[n.key] = Math.max(keep[n.key] || 0, n.need);
  }
  return keep;
}

function spendsReserve(state, part) {
  const need = partMaterials(part);
  if (!need) return false;
  const keep = materialReserve(state);
  return Object.entries(need).some(([key, n]) => keep[key] && (state.supply?.[key] || 0) - n < keep[key]);
}

function buyPart(state, part, now, ctx) {
  if (spendsReserve(state, part)) {
    noteWait(ctx, "materials kept for the next era");
    return false;
  }
  const out = purchasePart(state, "servers", part.id, now);
  if (!out.ok) return false;
  noteBuy(ctx, part, out.cost - (out.refund || 0), ctx?.elapsed ?? 0);
  return true;
}

// Fill the room's first shortage (power, cooling, network, disk) if the cash
// is there. Machines that can't run are wasted money.
function fixShortage(state, now, ctx) {
  const short = nextFix(state);
  if (!short) return false;
  if (!short.part) {
    noteWait(ctx, `room short of ${short.kind}, nothing open`);
    return false;
  }
  if (!(state.cash >= short.cost)) {
    noteWait(ctx, `room short of ${short.kind}, saving`);
    return false;
  }
  return buyPart(state, short.part, now, ctx);
}

function tryServerMachines(state, now, ctx) {
  if (!facilityUnlocked(state, "servers")) return false;
  if (roomJob(state, "servers")) {
    noteWait(ctx, "servers room under construction");
    return false;
  }
  if (fixShortage(state, now, ctx)) return true;
  if (plantShort(state, "servers")) return false;
  if (installing(state) >= MAX_INSTALLING) {
    noteWait(ctx, "machines installing");
    return false;
  }
  const key = `${(state.techDone || []).length}|${JSON.stringify(state.facilities?.servers || {})}`;
  if (ctx && ctx.lookKey === key && now - ctx.lookAt < SERVER_LOOK_MS) return false;
  if (ctx) {
    ctx.lookKey = key;
    ctx.lookAt = now;
  }
  const budget = serverBudget(state, now);
  let best = null;
  for (const part of serverMachines()) {
    if (!partOpen(state, part) || partRetired(state, part)) continue;
    if (spendsReserve(state, part)) continue;
    const v = bundleValue(state, part.id, now);
    if (!v || !(v.added > 0) || !(v.cost > 0)) continue;
    const score = v.added / v.cost;
    if (!best || score > best.score || (score === best.score && v.cost < best.cost)) best = { part, cost: v.cost, score };
  }
  if (!best) {
    noteWait(ctx, "no machine adds R&D");
    return false;
  }
  if (best.cost > budget || !(state.cash >= best.cost)) {
    noteWait(ctx, "saving for a machine");
    return false;
  }
  if (!buyPart(state, best.part, now, ctx)) return false;
  // Its power, cooling, disk and network, bought right away.
  for (let i = 0; i < BUNDLE_STEPS && fixShortage(state, now, ctx); i++);
  return true;
}

function tryResearchServersOn(state, now, ctx) {
  let acted = false;
  if (tryStarter(state)) acted = true;
  if (tryServersResearch(state, now, ctx)) acted = true;
  if (tryServerMachines(state, now, ctx)) acted = true;
  return acted;
}

// Machines installed in the 4F machine room right now (installs still running
// are not counted, as on the HQ floor), split by kind of room, plus support.
export function machineCounts(state) {
  const counts = liveCounts(state, "servers");
  const out = { total: 0, tab: 0, room: 0, rack: 0, newest: 0, power: 0, cool: 0, disk: 0, link: 0, upgrades: 0, byPart: {} };
  for (const part of PARTS) {
    const n = counts[part.id] || 0;
    if (n <= 0 || !part.fits?.includes("servers")) continue;
    if (MACHINE_KINDS.has(part.kind)) {
      out.total += n;
      if (part.kind === "tabulator") out.tab += n;
      else if (part.group === "rack") out.rack += n;
      else out.room += n;
      out.newest = Math.max(out.newest, part.year || 0);
      out.byPart[part.id] = n;
    } else if (SUPPORT_KINDS.has(part.kind)) out[part.kind] += n;
    else out.upgrades += n;
  }
  return out;
}

// hqFill.js density tiers (read, not imported, so the sim doesn't pull in the
// art layer table): 1, 2, 3-7 -> 3, 8+ -> 4.
export function densityTier(n) {
  if (!(n > 0)) return 0;
  if (n < 3) return n;
  return n < 8 ? 3 : 4;
}

export function machineFamilyOf(newest) {
  if (newest >= 1989) return "rack";
  if (newest >= 1951) return "room";
  return newest > 0 ? "tab" : "none";
}

function newestEraId(state) {
  let id = null;
  (state.biz || []).forEach((row, i) => {
    if ((row?.owned || 0) > 0) id = BUSINESSES[i].id;
  });
  return id;
}

// Per era: the counts the moment it first arrives, and the most machines seen
// while it was the newest era owned (any run).
function noteMachines(result, state) {
  const m = machineCounts(state);
  const era = newestEraId(state);
  const ms = result.machines;
  for (const row of result.eraOrder) {
    if (!ms.atArrival[row.id]) ms.atArrival[row.id] = { ...m, ms: row.ms };
  }
  if (era) {
    const peak = ms.peak[era];
    if (!peak || m.total > peak.total) ms.peak[era] = { ...m, ms: result.elapsed };
  }
  const firsts = ms.firsts;
  if (firsts.mark1 == null && (m.byPart.mark1 || 0) > 0) firsts.mark1 = result.elapsed;
  if (firsts.room == null && m.room > 0) firsts.room = result.elapsed;
  if (firsts.rack == null && m.rack > 0) firsts.rack = result.elapsed;
  if (firsts.three == null && m.total >= 3) firsts.three = result.elapsed;
  if (firsts.eight == null && m.total >= 8) firsts.eight = result.elapsed;
  ms.maxTotal = Math.max(ms.maxTotal, m.total);
}

export function formatDuration(ms) {
  if (!(ms >= 0) || !Number.isFinite(ms)) return "—";
  const s = Math.round(ms / 1000);
  const d = Math.floor(s / 86400);
  const h = Math.floor((s % 86400) / 3600);
  const m = Math.floor((s % 3600) / 60);
  const sec = s % 60;
  if (d > 0) return h ? `${d}d ${h}h` : `${d}d`;
  if (h > 0) return m ? `${h}h ${m}m` : `${h}h`;
  if (m > 0) return sec && m < 10 ? `${m}m ${sec}s` : `${m}m`;
  return `${sec}s`;
}

function indexOf(id) {
  return BUSINESSES.findIndex((b) => b.id === id);
}

function recordEra(result, state, elapsed) {
  (state.biz || []).forEach((row, i) => {
    if ((row?.owned || 0) <= 0) return;
    const id = BUSINESSES[i].id;
    if (result.eras[id] == null) {
      result.eras[id] = elapsed;
      result.eraOrder.push({ id, name: BUSINESSES[i].name, ms: elapsed });
    }
  });
  if (result.quantum == null && (state.biz[indexOf(QUANTUM_ID)]?.owned || 0) > 0) {
    result.quantum = elapsed;
  }
}

function tryHire(state, now) {
  let any = false;
  for (let i = BUSINESSES.length - 1; i >= 0; i--) {
    if (canHireIndex(state, i) && (state.biz[i].commissionUntil || 0) <= now) {
      if (hireManager(state, i, now)) any = true;
    }
  }
  return any;
}

function tryUpgrades(state, now) {
  if (autoBuyUpgrade(state, now)) return true;
  let best = null;
  BUSINESSES.forEach((cfg, i) => {
    const owned = state.biz?.[i]?.owned || 0;
    if (owned <= 0) return;
    const offer = upgradeOffer(i);
    const up = upgradesOf(state, cfg.id);
    for (const kind of ["rev", "spd"]) {
      const piece = offer[kind];
      if (up[kind] || owned < piece.need || !Number.isFinite(piece.cost) || piece.cost > state.cash) continue;
      if (!best || piece.cost < best.cost) best = { i, kind, cost: piece.cost };
    }
  });
  return best ? buyUpgrade(state, best.i, best.kind, now) : false;
}

function tryStorage(state) {
  let any = false;
  for (const key of Object.keys(state.supply || {})) {
    if (supplyFull(state, key) && buyStorage(state, key)) any = true;
  }
  return any;
}

function buyOne(state, index, now) {
  return buyBusiness(state, index, "x1", now).ok;
}

function buyMax(state, index, now) {
  return buyBusiness(state, index, "MAX", now).ok;
}

// One pass of a reasonable active player: the same priority as nextMove,
// plus affordable upgrades, storage when a bin is full, a foreman, and a
// fork once it is actually payable.

// Don't prestige over the next era when it's already close (owned-count
// gate still in progress, or its earnings gate is within 50% of this run).
// Otherwise a doubling point can sit just before a late-era gate and the
// bot never opens that era.
// A refined material the next era needs (polysilicon for Microprocessors,
// say): refine it from the raw one, as a player taps REFINE.
function tryRefine(state, front, now) {
  for (const n of eraNeeds(state, front)) {
    if (n.kind !== "material" || n.met || !REFINED[n.key]) continue;
    if (refineAmount(state, n.key) > 0 && startRefine(state, n.key, now)) return true;
  }
  return false;
}

function shouldDelayPrestige(state) {
  const front = frontierEra(state);
  if (!(front > 0)) return false;
  if (eraCanOpen(state, front)) return true;
  if ((state.biz[front - 1]?.owned || 0) < ERA_GATE) return true;
  const needs = eraNeeds(state, front);
  if (needs.some((n) => n.kind === "research" && !n.met)) return true;
  const earn = needs.find((n) => n.kind === "earn");
  if (earn && !earn.met && earn.need <= earn.have * 1.5) return true;
  return false;
}

// opts.servers: the opt-in servers-on profile (research and buy research
// machines). opts.ctx carries its counters between calls.
export function act(state, now, opts = {}) {
  let acted = false;

  botPlayHistory(state, now);

  if (opts.servers ? tryResearchServersOn(state, now, opts.ctx) : tryResearch(state, now)) acted = true;
  if (tryHire(state, now)) acted = true;

  const short = shortMaterial(state);
  if (short) {
    const maker = BUSINESSES[short.maker];
    const up = upgradesOf(state, maker.id);
    const offer = upgradeOffer(short.maker);
    if (!up.rev && Number.isFinite(offer.rev.cost) && state.cash >= offer.rev.cost) {
      if (buyUpgrade(state, short.maker, "rev", now)) return true;
    }
    if (canHireIndex(state, short.maker) && (state.biz[short.maker].commissionUntil || 0) <= now) {
      if (hireManager(state, short.maker, now)) return true;
    }
    if (eraOpen(state, short.maker) && buyOne(state, short.maker, now)) return true;
  }

  if (tryHire(state, now)) acted = true;

  for (let i = 1; i < BUSINESSES.length; i++) {
    if (!eraOpen(state, i) || (state.biz[i]?.owned || 0) > 0) continue;
    if (buyOne(state, i, now)) return true;
    break;
  }

  const front = frontierEra(state);
  if (front > 0) {
    if (eraCanOpen(state, front) && openEra(state, front, now)) return true;
    if (tryRefine(state, front, now)) acted = true;
    const prev = front - 1;
    const have = state.biz[prev]?.owned || 0;
    if (have < ERA_GATE && eraOpen(state, prev) && buyMax(state, prev, now)) return true;
  }

  if (prestigeWouldDouble(state) && !shouldDelayPrestige(state)) {
    const result = applyPrestige(state, now);
    if (result) return { state: result.next, prestige: true, gained: result.gained };
  }

  if (!state.foreman && state.cash >= FOREMAN_COST && buyForeman(state)) acted = true;

  if (tryUpgrades(state, now)) acted = true;
  if (tryStorage(state)) acted = true;

  if (canFork(state)) {
    const result = applyFork(state, now);
    if (result) return { state: result.next, fork: true, bill: result.bill };
  }

  // Put new cash into the newest open row first (the one a player is
  // climbing), then any cheaper earlier row that still pays back.
  for (let i = BUSINESSES.length - 1; i >= 0; i--) {
    if (!eraOpen(state, i)) continue;
    const cost = costOf(BUSINESSES[i], state.biz[i]?.owned || 0, 1, state);
    if (Number.isFinite(cost) && cost <= state.cash && buyMax(state, i, now)) return true;
  }

  return acted;
}

function applyAct(state, now, result, opts = {}) {
  if (opts.ctx) opts.ctx.elapsed = result.elapsed;
  const out = act(state, now, opts);
  if (out && out.state) {
    result.state = out.state;
    if (out.prestige && result.firstPrestige == null) result.firstPrestige = result.elapsed;
    if (out.fork && result.firstFork == null) result.firstFork = result.elapsed;
    return { state: out.state, acted: true, reset: true };
  }
  return { state, acted: !!out, reset: false };
}

function advance(state, elapsed, end, rate, active) {
  finishTimedWork(state, end);
  // The OPEN ERA set-up bar is finished by the game's tick (useGame), not by
  // finishTimedWork, so the sim has to finish it too. Without this the sim's
  // first run never opened Mainframes (T5 item 29).
  finishEraBuild(state, end);
  const slices = elapsed <= 2 * 60 * 1000 ? Math.max(12, Math.ceil(elapsed / 2000)) : undefined;
  const opts = active ? { alsoManual: true, slices } : { slices };
  replayAway(state, elapsed, end, rate, opts);
  const data = dataPerSecond(state) * (elapsed / 1000) * rate;
  if (data > 0) state.data = (state.data || 0) + data;
}

function waitMs(state, now, cap, servers = false) {
  let wait = cap;
  // Servers-on: also wake when a machine install or the room build finishes.
  if (servers) {
    for (const job of stageJobs(state)) {
      const left = (job.readyAt || 0) - now;
      if (left > 0 && left < wait) wait = left;
    }
  }
  for (const st of state.biz || []) {
    const left = (st.commissionUntil || 0) - now;
    if (left > 0 && left < wait) wait = left;
  }
  const job = state.upgradeJob || state.researchJob || state.projectJob || state.refineJob;
  if (job?.readyAt) {
    const left = job.readyAt - now;
    if (left > 0 && left < wait) wait = left;
  }
  const income = incomePerSecond(state, now);
  if (income > 0) {
    const front = frontierEra(state);
    if (front > 0 && eraOpen(state, front - 1)) {
      const have = state.biz[front - 1]?.owned || 0;
      const cost = costOf(BUSINESSES[front - 1], have, 1, state);
      if (Number.isFinite(cost) && cost > state.cash) {
        const need = (cost - state.cash) / income * 1000;
        if (need > 0 && need < wait) wait = need;
      }
    }
    for (let i = BUSINESSES.length - 1; i >= 0; i--) {
      if (!canHireIndex(state, i) && state.biz[i]?.owned > 0 && !state.biz[i].manager) {
        const price = managerPrice(state, i);
        if (price > state.cash && income > 0) {
          const need = (price - state.cash) / income * 1000;
          if (need > 0 && need < wait) wait = need;
        }
      }
    }
  }
  return Math.max(250, wait);
}

function blankResult(profile) {
  return {
    profile,
    eras: {},
    eraOrder: [],
    firstPrestige: null,
    firstFork: null,
    quantum: null,
    elapsed: 0,
    playMs: 0,
    steps: 0,
    stopped: null,
    state: null,
  };
}

function serversCtx() {
  return { elapsed: 0, waits: {}, buys: {}, research: [], lastBuyAt: null, lookKey: null, lookAt: -Infinity, nextKey: null, next: null };
}

function done(result) {
  return result.firstFork != null && result.quantum != null;
}

export function runProfile(profile, options = {}) {
  const start = options.start ?? SIM_START;
  const maxElapsed = options.maxElapsed ?? MAX_ELAPSED_MS;
  let now = start;
  let state = freshState(now);
  const result = blankResult(profile);
  result.state = state;
  const servers = options.servers === true;
  const opts = servers ? { servers: true, ctx: serversCtx() } : {};
  if (servers) {
    result.servers = true;
    result.machines = { atArrival: {}, peak: {}, firsts: {}, maxTotal: 0 };
  }
  const track = (st) => {
    recordEra(result, st, result.elapsed);
    if (servers) noteMachines(result, st);
  };

  const session = profile === "idle" ? SESSION_MS : Infinity;
  const gap = profile === "idle" ? IDLE_GAP_MS : 0;
  let inSession = 0;

  while (result.elapsed < maxElapsed && result.steps < 2_000_000) {
    result.steps += 1;
    track(state);
    if (done(result)) break;

    // Spend as many actions as we can at this instant (prestige/fork may
    // replace state).
    let loops = 0;
    while (loops < 40) {
      loops += 1;
      const next = applyAct(state, now, result, opts);
      state = next.state;
      result.state = state;
      if (!next.acted) break;
      track(state);
      if (done(result)) break;
    }
    if (done(result)) break;

    if (profile === "idle" && inSession >= session) {
      const away = Math.min(gap, OFFLINE_CAP_MS);
      advance(state, away, now + away, OFFLINE_RATE, false);
      now += away;
      result.elapsed += away;
      inSession = 0;
      continue;
    }

    const cap = profile === "active" ? ACTIVE_JUMP_MS : Math.min(ACTIVE_JUMP_MS, session - inSession || ACTIVE_JUMP_MS);
    const jump = Math.min(waitMs(state, now, cap, servers), cap, maxElapsed - result.elapsed);
    if (!(jump > 0)) break;
    advance(state, jump, now + jump, 1, true);
    now += jump;
    result.elapsed += jump;
    result.playMs += jump;
    state.playMs = (state.playMs || 0) + jump;
    if (profile === "idle") inSession += jump;
  }

  track(state);
  if (!result.stopped) {
    if (done(result)) result.stopped = "done";
    else if (result.elapsed >= maxElapsed) result.stopped = "cap";
    else result.stopped = "steps";
  }
  if (servers) {
    result.serverStats = { waits: opts.ctx.waits, buys: opts.ctx.buys, research: opts.ctx.research };
    result.machines.final = machineCounts(state);
  }
  return result;
}

export function runPacing(options = {}) {
  const active = runProfile("active", options);
  const idle = runProfile("idle", options);
  return { active, idle, startedAt: options.start ?? SIM_START };
}

export function reportMarkdown(run, { title = "Pacing report", note = "" } = {}) {
  const lines = [];
  lines.push(`# ${title}`);
  lines.push("");
  if (note) {
    lines.push(note);
    lines.push("");
  }
  lines.push(`Generated from the live game rules in \`src/lib\` (not a copy of the formulas).`);
  lines.push("");
  const profiles = [
    ["Nonstop (active)", run.active],
    ["Casual (idle sessions)", run.idle],
  ];
  for (const [label, r] of profiles) {
    lines.push(`## ${label}`);
    lines.push("");
    lines.push(`Stopped: ${r.stopped}. Elapsed ${formatDuration(r.elapsed)} (${r.elapsed} ms). Active play ${formatDuration(r.playMs)}.`);
    lines.push("");
    lines.push("| Milestone | Time |");
    lines.push("|---|---|");
    lines.push(`| First prestige | ${formatDuration(r.firstPrestige)} |`);
    lines.push(`| Nonstop to Quantum | ${formatDuration(r.quantum)} |`);
    lines.push(`| First fork | ${formatDuration(r.firstFork)} |`);
    lines.push("");
    lines.push("Era arrivals:");
    lines.push("");
    lines.push("| Era | Time |");
    lines.push("|---|---|");
    for (const row of r.eraOrder) {
      lines.push(`| ${row.name} | ${formatDuration(row.ms)} |`);
    }
    lines.push("");
  }
  return `${lines.join("\n")}\n`;
}

// Both modes side by side: the legacy starter-only bot and servers on.
export function runCompare(options = {}) {
  const base = runPacing(options);
  const on = runPacing({ ...options, servers: true });
  return { base, on };
}

function eraYearOf(id) {
  return ERA_YEAR[id] ?? null;
}

function countLine(m) {
  if (!m) return "—";
  return `${m.total} (tab ${m.tab}, room ${m.room}, rack ${m.rack}) tier ${densityTier(m.total)} ${machineFamilyOf(m.newest)}${m.newest ? ` ${m.newest}` : ""}`;
}

// One line per era: exact machines installed in the 4F machine room when the
// era first arrives, and the most seen while it was the newest era (any run).
export function machineLines(r) {
  if (!r?.machines) return [];
  return r.eraOrder.map((row) => {
    const at = r.machines.atArrival[row.id];
    const peak = r.machines.peak[row.id];
    const year = eraYearOf(row.id);
    return `${row.name}${year ? ` (${year})` : ""} @ ${formatDuration(row.ms)}: arrival ${countLine(at)}; peak ${countLine(peak)}`;
  });
}

function drift(a, b) {
  if (!(a >= 0) || !(b >= 0)) return "—";
  const d = b - a;
  const pct = a > 0 ? Math.round((d / a) * 100) : 0;
  return `${d < 0 ? "-" : "+"}${formatDuration(Math.abs(d))} (${pct > 0 ? "+" : ""}${pct}%)`;
}

export function compareMarkdown(cmp, { title = "Pace sim: starter-only vs servers on" } = {}) {
  const lines = [`## ${title}`, ""];
  lines.push("| Profile | Milestone | Starter-only (legacy) | Servers on | Drift |");
  lines.push("|---|---|---|---|---|");
  for (const [label, key] of [["Nonstop", "active"], ["Casual", "idle"]]) {
    const a = cmp.base[key];
    const b = cmp.on[key];
    for (const [name, field] of [["First prestige", "firstPrestige"], ["Quantum", "quantum"], ["First fork", "firstFork"]]) {
      lines.push(`| ${label} | ${name} | ${formatDuration(a[field])} | ${formatDuration(b[field])} | ${drift(a[field], b[field])} |`);
    }
    lines.push(`| ${label} | Stopped | ${a.stopped} | ${b.stopped} | |`);
  }
  lines.push("");
  for (const [label, key] of [["Nonstop", "active"], ["Casual", "idle"]]) {
    const r = cmp.on[key];
    const a = cmp.base[key];
    lines.push(`### ${label}, servers on: era arrivals and 4F machines installed`);
    lines.push("");
    lines.push("Counts are exact machines installed (tabulators + servers, installs still running not counted), split tab/room/rack; tier is the hqFill density tier (1, 2, 3 = 3-7, 4 = 8+).");
    lines.push("");
    lines.push("```");
    for (const line of machineLines(r)) lines.push(line);
    lines.push("```");
    lines.push("");
    const f = r.machines.firsts;
    lines.push(`First Mark 1 ${formatDuration(f.mark1)}; first room machine ${formatDuration(f.room)}; first rack ${formatDuration(f.rack)}; 3+ machines ${formatDuration(f.three)}; 8+ machines ${formatDuration(f.eight)}; most machines at once ${r.machines.maxTotal}.`);
    lines.push("");
    const buys = Object.entries(r.serverStats.buys).map(([k, v]) => `${k} ${v.n}`).join(", ") || "none";
    lines.push(`Buys: ${buys}. Machine projects researched: ${r.serverStats.research.length}. Final room: ${countLine(r.machines.final)}.`);
    const waits = Object.entries(r.serverStats.waits).sort((x, y) => y[1] - x[1]).map(([k, v]) => `${k} ${v}`).join("; ");
    lines.push(`Wait reasons (bot passes): ${waits || "none"}.`);
    lines.push("");
    lines.push("| Era | Starter-only | Servers on | Drift |");
    lines.push("|---|---|---|---|");
    for (const row of r.eraOrder) {
      const base = a.eras[row.id];
      lines.push(`| ${row.name} | ${formatDuration(base)} | ${formatDuration(row.ms)} | ${drift(base, row.ms)} |`);
    }
    lines.push("");
  }
  return `${lines.join("\n")}\n`;
}
