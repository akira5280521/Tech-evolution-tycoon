// What buying one part would add right now: cash a second for the mine and
// cluster, R&D a second (and away-bank hours) for the research servers. A part
// is judged with the cheapest power, cooling, memory and disk it needs to run,
// the same way the best-next-part suggestion judges it.

import { PARTS, SHARE_CAP, benchStock, facilityReport, fitPart, memSize, partMax, partPlantOpen, plantShort, roomSupplyShortfall, serverStock, supportPlan, unitPlan } from "./facilities.js";
import { awayBankHours, serverOutput } from "./research.js";
import { earthBiz } from "./world.js";

// The page asks for every row's value on every tick; the answer only moves
// when the plant, the research or (roughly) the business income changes, so
// keep recent answers.
const cache = new Map();
function cacheKey(state, facilityId, partId, biz) {
  const done = state?.techDone || [];
  const counts = JSON.stringify(state?.facilities?.[facilityId] || {});
  const coarse = biz > 0 ? Number(biz.toPrecision(2)) : 0;
  return `${facilityId}|${partId}|${counts}|${done.length}|${done[done.length - 1] || ""}|${coarse}|${state?.benchOc !== false}|${earthBiz(state).filter((b) => b?.owned > 0).length}`;
}

export function partValue(state, facilityId, partId, businessPerSecond) {
  const key = cacheKey(state, facilityId, partId, businessPerSecond);
  if (cache.has(key)) return cache.get(key);
  const value = computePartValue(state, facilityId, partId, businessPerSecond);
  if (cache.size > 2000) cache.clear();
  cache.set(key, value);
  return value;
}

function computePartValue(state, facilityId, partId, businessPerSecond) {
  const part = PARTS.find((p) => p.id === partId);
  if (!part || part.soon || !part.fits.includes(facilityId) || !partPlantOpen(state, facilityId, part)) return null;
  const owned = state?.facilities?.[facilityId]?.[partId] || 0;
  if (owned >= partMax(part, facilityId, state?.facilities?.[facilityId] || {})) return { maxed: true };
  const fit = fitPart(state?.facilities?.[facilityId] || {}, facilityId, partId);
  if (fit.reason) return { added: 0, why: fit.reason };
  if (facilityId !== "servers" && facilityReport(state, businessPerSecond).share >= SHARE_CAP - 1e-12) {
    return { added: 0, why: `The plants are at the ${Math.round(SHARE_CAP * 100)}% cap.` };
  }
  // A machine room already short of something: judge each card on its own.
  // A part that fills one of the shortages shows what one more adds; any
  // other part says what has to come first. Before, every card carried the
  // whole room's fix (tester, Dec 6, 2026: a $13.5K part showed a $118M bundle).
  if (facilityId === "servers") {
    const shorts = roomShortages(state);
    if (shorts.length) {
      const fixes = shorts.some((sh) => fillsShortage(part, sh));
      if (!fixes) return { kind: "rd", added: 0, awayHours: 0, why: `Adds nothing yet: the room is short of ${shortList(shorts)} first.` };
      const one = unitPlan(state, facilityId, partId);
      if (!one) return { added: 0, why: "There are no more parts to power or cool it." };
      const added = serverOutput(one.state).perSecond - serverOutput(state).perSecond;
      const awayHours = awayBankHours(one.state) - awayBankHours(state);
      const others = shorts.filter((sh) => !fillsShortage(part, sh));
      return {
        kind: "rd",
        added: Math.max(0, added),
        awayHours: Math.max(0, awayHours),
        cost: one.cost,
        extras: [],
        alone: true,
        more: roomSupplyShortfall(one.state?.facilities?.servers || {}, part),
        why: added > 0 || awayHours > 0 ? null : others.length ? `One more adds nothing yet: the room is short of ${shortList(others)} first.` : "One more adds nothing on its own yet.",
      };
    }
  }
  // supportPlan buys the part plus whatever else the plant needs, in at most
  // 16 extra buys. A room still dozens of loops short has no such plan, but
  // one more unit can still help: value that unit on its own instead of
  // saying there is nothing left to buy (tester clip, Dec 5, 2026).
  let plan = supportPlan(state, facilityId, partId);
  const alone = !plan;
  if (alone) plan = unitPlan(state, facilityId, partId);
  if (!plan) return { added: 0, why: "There are no more parts to power or cool it." };
  const more = alone ? roomSupplyShortfall(plan.state?.facilities?.[facilityId] || {}, part) : 0;
  if (facilityId === "servers" || facilityId === "bench") {
    const added = serverOutput(plan.state).perSecond - serverOutput(state).perSecond;
    const awayHours = awayBankHours(plan.state) - awayBankHours(state);
    return {
      kind: "rd",
      added: Math.max(0, added),
      awayHours: Math.max(0, awayHours),
      cost: plan.cost,
      extras: plan.extras,
      alone,
      more,
      why: added > 0 || awayHours > 0 ? null : alone ? aloneWhy(part, state, facilityId) : facilityId === "bench" ? benchNotNeeded(part, state) : notNeeded(part, facilityId),
    };
  }
  const before = facilityReport(state, businessPerSecond);
  const after = facilityReport(plan.state, businessPerSecond);
  const added = Math.max(0, after.perSecond - before.perSecond);
  const capped = before.share >= SHARE_CAP - 1e-12;
  return {
    kind: "cash",
    added,
    share: Math.max(0, after.share - before.share),
    cost: plan.cost,
    extras: plan.extras,
    notes: plan.notes || [],
    payback: added > 0 ? plan.cost / added : null,
    alone,
    more,
    why: added > 0 ? null : capped ? `The plants are at the ${Math.round(SHARE_CAP * 100)}% cap.` : alone ? aloneWhy(part, state, facilityId) : notNeeded(part, facilityId),
  };
}

// "2x Case fans and a 750 W supply" style list of the extras a part needs.
export function extrasText(extras) {
  const counts = new Map();
  for (const name of extras || []) counts.set(name, (counts.get(name) || 0) + 1);
  const parts = [...counts].map(([name, n]) => (n > 1 ? `${n}x ${name}` : name));
  if (parts.length <= 1) return parts.join("");
  return `${parts.slice(0, -1).join(", ")} and ${parts.at(-1)}`;
}

// Why a bench part adds nothing, in words about this PC (GD-15 item 15c):
// never a bare "Adds nothing".
export function benchNotNeeded(part, state) {
  const counts = state?.facilities?.bench || {};
  const b = benchStock(counts, { oc: state?.benchOc !== false });
  const on = (kind) => PARTS.find((p) => p.kind === kind && p.fits.includes("bench") && (counts[p.id] || 0) > 0) || null;
  const cur = on(part.kind);
  if (part.kind === "board") return "Adds nothing by itself: it's the CPU in it that counts.";
  if (!b.board) return "Adds nothing until a board and CPU are on the bench.";
  if (part.kind === "cpu") return `Adds nothing: it isn't faster than the ${b.cpu?.name || "CPU"} on the bench.`;
  if (!b.cpu) return "Adds nothing until a CPU is on the bench.";
  if (part.kind === "stick") return `Adds nothing now: the ${b.cpu.name} has the ${memSize(b.needMb)} it needs.`;
  if (part.kind === "psu") return `Adds nothing now: the PC draws ${Math.round(b.draw)} W and its ${b.supply} W supply covers that.`;
  if (part.kind === "cooler") {
    return b.heat <= b.coolCap
      ? `Adds nothing now: the ${b.cpu.name} makes ${Math.round(b.heat)} W and ${b.cooler ? `the ${b.cooler.name} moves ${b.coolCap} W` : "runs cool without a cooler"}.`
      : `Adds nothing: it can't move the ${Math.round(b.heat)} W the ${b.cpu.name} makes any better.`;
  }
  if (part.kind === "video" || part.kind === "accel") {
    if (b.bottleneck === "cpu" || b.gfx >= b.cpuPerf) return `Adds nothing now: the ${b.cpu.name} can't feed faster graphics; a faster CPU first.`;
    return `Adds nothing: it isn't faster than the ${b.card?.name || "graphics"} on the bench.`;
  }
  if (part.kind === "monitor") {
    if (b.ownScreen && !(part.bonus > 0)) return "Adds nothing: the computer already makes its picture on the TV.";
    if (b.screenOn && !b.screenCapped) return `Adds nothing now: the ${b.monitor.name} already shows all the graphics.`;
    return `Adds nothing: it shows no more than the ${b.monitor?.name || "screen"} on the bench.`;
  }
  if (part.kind === "fpu") return b.cpu.noFpu ? `Adds nothing: it doesn't fit the ${b.board.name}'s math socket.` : `Adds nothing: the ${b.cpu.name} has floating point built in.`;
  if (part.kind === "drive") return `Adds nothing now: the ${b.drive?.name || "disk"} is already as fast as the ${b.cpu.name} needs.`;
  if (part.kind === "case") return cur ? `Adds nothing over the ${cur.name}: the same airflow and the same fit.` : "Adds nothing: the board doesn't fit it.";
  if (cur) return `Adds nothing over the ${cur.name} already on the bench.`;
  return `Adds nothing to this PC: the ${b.board.name} can't use it.`;
}

// Why one unit bought on its own adds nothing yet, when the whole plan of
// extras is too long to buy in one go: another need comes first.
const KIND_WORD = { power: "power", cool: "cooling", disk: "storage", link: "network", ram: "memory" };
function aloneWhy(part, state, facilityId) {
  const first = facilityId === "servers" ? plantShort(state, facilityId) : null;
  if (first && first.kind !== part.kind) return `One more adds nothing yet: the room is short of ${KIND_WORD[first.kind] || first.kind} first.`;
  return "One more adds nothing on its own yet: the parts it needs come first.";
}

function notNeeded(part, facilityId) {
  if (part.kind === "power") return "Not needed now: there's power to spare.";
  if (part.kind === "cool") return "Not needed now: there's cooling to spare.";
  if (part.kind === "ram") return facilityId === "mine" ? "Not needed now: the mine has the memory it needs." : "Not needed now: there's enough memory for the model.";
  if (part.kind === "disk") return "Adds nothing now: the away bank is at its 8-hour limit.";
  if (part.kind === "stick") return "Adds nothing now: the CPU has the memory it needs.";
  if (part.kind === "board") return "Adds nothing by itself: it's the CPU in it that counts.";
  if (part.kind === "cpu") return "Adds nothing over the CPU on the bench now.";
  if (["smem", "scpu", "saccel"].includes(part.kind)) {
    return part.group === "room" ? "Adds nothing until a machine-room computer is running." : "Adds nothing until a rack server is running.";
  }
  if (part.kind === "link") return "Adds nothing now: the network already carries all the servers' work.";
  return "Adds nothing right now.";
}

// Every shortage in the machine room, not just the first: power per room,
// cooling per coolant, then network and storage.
const COOLANT_NAME = { air: "air", freon: "Freon", fluorinert: "Fluorinert", water: "chilled-water" };
function roomShortages(state) {
  const stocked = serverStock(state?.facilities?.servers || {});
  const out = [];
  for (const [group, g] of Object.entries(stocked.groups)) {
    if (g.watts <= 0) continue;
    if (g.power < g.watts) out.push({ kind: "power", group });
    for (const [coolant, c] of Object.entries(g.by)) if (c.watts > 0 && c.cool < c.watts) out.push({ kind: "cool", group, coolant });
  }
  if (stocked.netFactor < 0.999) out.push({ kind: "link", group: null });
  if (stocked.need > 0 && stocked.storage < stocked.need) out.push({ kind: "disk", group: null });
  return out;
}

function fillsShortage(part, sh) {
  if (part.kind !== sh.kind) return false;
  if (sh.group && part.group !== sh.group) return false;
  return sh.kind !== "cool" || (part.coolant || "air") === sh.coolant;
}

function shortList(shorts) {
  const words = [...new Set(shorts.map((sh) => (sh.kind === "cool" ? `${COOLANT_NAME[sh.coolant] || sh.coolant} cooling` : KIND_WORD[sh.kind] || sh.kind)))];
  return words.length > 1 ? `${words.slice(0, -1).join(", ")} and ${words.at(-1)}` : words[0];
}
