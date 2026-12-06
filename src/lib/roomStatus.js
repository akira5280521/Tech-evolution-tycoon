// Room status panels (T5 item 53): a few bars per room, each against its
// limit, so the player can see at a glance what holds a room back. Display
// only: every number comes from the same stock the game already runs on.
//
// Research servers show real figures from MACHINE_SPECS: power draw in kW
// (which is also the heat the room must remove), compute in FLOPS. The
// limits keep the game's own rules: a room with half the generators it needs
// can supply half its machines' real draw.
import { mineRamNeed, PARTS, benchMemoryFix, coolPick, diskToAdd, lockedBetterCool, TIERS, partMax, benchJob, benchStock, liveCounts, memSize, plantShort, plantStock, readFacilities, stageJobs } from "./facilities.js";
import { researchItem, researchLock, techJobs, techQueue } from "./research.js";
import { MACHINE_SPECS, fmtBytes, fmtFlops, fmtKw } from "./machineSpecs.js";

const EPS = 1e-6;

// The machine room lists its bars in the machine cards' order (speed, memory,
// storage, power), then COOLING against the heat it must remove, then HEAT,
// the by-product (tester, Dec 6, 2026).
export const SERVER_BAR_ORDER = ["compute", "memory", "storage", "power", "cooling", "heat", "network"];

// Machine-room bars top out at the next round number (1, 2 or 5 x 10^n) past
// the larger figure. Scaled to the larger figure itself, the marker sat in the
// same place whenever demand led ("the little pointer on the stat bars are
// all maxed"); now 286 kW sits at 57% of a 500 kW bar and moves with demand.
export function barTop(x) {
  if (!(x > 0)) return 1;
  const want = x * 1.1;
  const p = 10 ** Math.floor(Math.log10(want));
  for (const k of [1, 2, 5, 10]) if (k * p >= want * (1 - 1e-12)) return k * p;
  return 10 * p;
}
const COOLANT = { air: "air", freon: "Freon", fluorinert: "Fluorinert", water: "chilled-water" };
const GROUP = { room: "machine room", rack: "racks" };

// Each bar (Andrew, Dec 3, 2026): the FILL is what the room produces or has
// (compute running, storage, cooling, power supplied, network carried) and
// the white MARKER sits at what the room needs (installed compute, data,
// heat, draw, traffic), so the marker moves as the need moves. The scale
// runs a little past the larger of the two, so the marker stays on screen
// when the need is past what's made. A bar is short (red) exactly when the
// fill ends left of the marker. The text reads "made / needed".
function bar(id, label, icon, made, need, text, extra = {}) {
  const m = Math.max(0, Number(made) || 0);
  const n = Math.max(0, Number(need) || 0);
  const top = extra.round ? barTop(Math.max(m, n)) : Math.max(m, n) * 1.15 || 1;
  // With no demand the marker is hidden, so a fill scaled to unused supply
  // reads as "full" or over cap (empty mine: 750 W / 0 W with a packed bar).
  return { id, label, icon, made: m, need: n, text, fill: n > 0 || extra.byproduct ? m / top : 0, mark: n / top, bad: false, alert: null, ...extra };
}

// `part` is the part the alert tells the player to add: tapping the alert
// opens that part's row in the room's shop (RoomStatus, FacilitiesPage).
function short(b, alert, part = null, facilityId = null) {
  b.bad = true;
  b.alert = alert;
  b.fix = part && facilityId ? { facilityId, partId: part.id, kind: part.kind } : null;
  return b;
}

// Compute running below what's installed is red too (the fill stops short
// of its marker); the bar that causes it (power, heat, network) carries the
// alert, so this one has none.
function belowInstalled(b) {
  if (b.need > 0 && b.made < b.need * 0.999) b.bad = true;
  return b;
}

// When nothing more can be bought for a shortfall (every matching part is
// at its live cap), say so instead of "add more". With a live cap that covers the room, this should not fire for cooling or power.
function cappedOut(counts, kind, group, coolant) {
  const parts = PARTS.filter((p) => p.kind === kind && p.fits.includes("servers") && p.group === group && (kind !== "cool" || (p.coolant || "air") === coolant));
  if (!parts.length) return null;
  if (!parts.every((p) => (counts[p.id] || 0) >= partMax(p, "servers", counts))) return null;
  return parts.map((p) => `${counts[p.id] || 0} ${p.name}${(counts[p.id] || 0) === 1 ? "" : "s"}`).join(", ");
}

function addText(name, fallback, capped) {
  if (name) return `add ${/^[AEIOU]/i.test(name) ? "an " : "a "}${name}`;
  if (capped) return `${capped} is the most you can own right now`;
  return `add ${fallback}`;
}

function partName(short, kind) {
  return short?.kind === kind && short.part ? short.part.name : null;
}

function partOf(short, kind) {
  return short?.kind === kind && short.part ? short.part : null;
}

function alertText(what, name, fallback) {
  return `${what} short: add ${name ? (/^[AEIOU]/i.test(name) ? "an " : "a ") + name : fallback}`;
}

function serverStatus(state, counts) {
  const s = plantStock(counts, "servers");
  const shortPart = plantShort(state, "servers");
  // Real kW and FLOPS per group, from the machines installed.
  const real = { room: { kw: 0, by: {} }, rack: { kw: 0, by: {} } };
  let flops = 0;
  let running = 0;
  let online = 0;
  let memBytes = 0;
  let memRunning = 0;
  let heatRunning = 0;
  for (const part of PARTS) {
    const n = counts[part.id] || 0;
    if (n <= 0 || !part.fits.includes("servers")) continue;
    if (part.kind === "tabulator") online += n;
    if (part.kind !== "server") continue;
    online += n;
    const spec = MACHINE_SPECS[part.id];
    const kw = (spec?.kw ?? (part.watts || 0) / 1000) * n;
    const g = real[part.group];
    if (!g) continue;
    const coolant = part.coolant || "air";
    g.kw += kw;
    g.by[coolant] = (g.by[coolant] || 0) + kw;
    const f = (spec?.flops || 0) * n;
    flops += f;
    memBytes += (spec?.memBytes || 0) * n;
    const gs = s.groups[part.group];
    const share = (gs?.speed ?? 0) * (part.group === "rack" ? s.netFactor : 1);
    running += f * share;
    memRunning += (spec?.memBytes || 0) * n * share;
    heatRunning += kw * share;
  }
  // Supply and cooling in real kW: the game's ratio of what's installed to
  // what's needed, applied to the real draw.
  //
  // Power is shared only inside a room (machine room, racks) and each coolant
  // cools only its own machines (facilities.js stock()), so spare air
  // cooling in the racks can't cool a chilled-water machine. The bar used to
  // add every coolant's capacity together (Dec 2022 tester save: 15.3 MW of
  // cooling for 6.12 MW of heat) while the alert looked at chilled water
  // alone. Now, while a room is short of power its fill counts only the
  // supply that reaches machines, and while a coolant is short the HEAT bar
  // is that coolant's pool (see below), so each ends left of its marker and
  // agrees with its alert; with nothing short it shows the full capacity.
  let draw = 0;
  let supplyAll = 0;
  let supplyUsable = 0;
  let heat = 0;
  let coolAll = 0;
  let powerShort = null;
  let coolShort = null;
  for (const [id, g] of Object.entries(s.groups)) {
    const r = real[id];
    if (g.watts <= 0) continue;
    draw += r.kw;
    const made = r.kw * (g.power / g.watts);
    supplyAll += made;
    supplyUsable += Math.min(made, r.kw);
    if (g.power + EPS < g.watts && !powerShort) powerShort = { group: id, made, need: r.kw };
    for (const [coolant, c] of Object.entries(g.by)) {
      if (c.watts <= 0) continue;
      const kw = r.by[coolant] || 0;
      const cooled = kw * (c.cool / c.watts);
      heat += kw;
      coolAll += cooled;
      if (c.cool + EPS < c.watts && !coolShort) coolShort = { group: id, coolant, made: cooled, need: kw };
    }
  }
  const supply = powerShort ? supplyUsable : supplyAll;
  const bars = [];
  // Compute: running FLOPS against what the installed machines could run.
  const compute = belowInstalled(bar("compute", "COMPUTE", "cpu", running, flops, `${fmtFlops(running)} / ${fmtFlops(flops)}`, { tone: "blue", round: true }));
  bars.push(compute);
  // Memory: what the running machines have against what's installed. Like
  // compute, it fills only while the room has the power and cooling to run.
  if (memBytes > 0) bars.push(belowInstalled(bar("memory", "MEMORY", "ram", memRunning, memBytes, `${fmtBytes(memRunning)} / ${fmtBytes(memBytes)}`, { tone: "green", round: true })));
  const storage = bar("storage", "STORAGE", "disk", s.storage * 1e9, s.need * 1e9, `${fmtBytes(s.storage * 1e9)} / ${fmtBytes(s.need * 1e9)}`, { tone: "green", round: true });
  if (s.need > 0 && s.storage < s.need) {
    // The right disk, even when power or cooling is short first (shortPart is
    // only the first shortage).
    const disk = diskToAdd(state, "servers", counts)?.part || null;
    short(storage, disk ? alertText("Storage", disk.name, "") : "Storage short: no disk to add yet; research a bigger one in R&D", disk, "servers");
  }
  bars.push(storage);
  // Heat: cooling is what's made, the machines' heat is what's needed. While a
  // coolant is short the bar is that pool (the same made and needed the alert
  // prints), not the room total: each coolant cools only its own machines, and
  // the total (8.96 / 10.9 MW on the Dec 2022 tester save) beside an alert
  // reading 4 / 6.33 MW looked like two different answers. With nothing short
  // it is every coolant together.
  // COOLING is the room's cooling against the heat it must remove; HEAT,
  // below it, is the by-product the machines give off, with no marker.
  const coolMade = coolShort ? coolShort.made : coolAll;
  const heatNeed = coolShort ? coolShort.need : heat;
  // While one coolant's pool is short the bar is that pool, so it names it.
  const pool = coolShort ? ` ${COOLANT[coolShort.coolant] || coolShort.coolant}` : "";
  const heatBar = bar("cooling", "COOLING", "cool", coolMade, heatNeed, `${fmtKw(coolMade)} / ${fmtKw(heatNeed)}${pool}`, { tone: "ice", round: true });
  if (coolShort) {
    const what = `${COOLANT[coolShort.coolant] || coolShort.coolant} cooling`;
    const name = partName(shortPart, "cool");
    const lead = `${what[0].toUpperCase()}${what.slice(1)} short in the ${GROUP[coolShort.group]} (${fmtKw(coolShort.made)} for ${fmtKw(coolShort.need)} of heat): `;
    // A bigger part that isn't researched yet can be the better buy: the
    // chilled-water loop costs 1.35x more with every loop, the coolant unit
    // starts at $50B and is worth five. Point at its TECH row.
    const pick = coolPick(state, coolShort.group, coolShort.coolant);
    const locked = lockedBetterCool(state, { kind: "cool", group: coolShort.group, coolant: coolShort.coolant }, pick, (part) => {
      const entry = researchItem(part.research);
      return !!entry && !entry.soon && researchLock(state, entry) === null;
    });
    if (locked) {
      const entry = researchItem(locked.part.research);
      const running = techJobs(state).some((j) => j.id === entry.id) || techQueue(state).includes(entry.id);
      const loops = `${locked.part.cool} ${pick?.part.name.toLowerCase() || `${COOLANT[coolShort.coolant]} loop`}s`;
      short(heatBar, `${lead}${running ? `${entry.name} is on its way in TECH` : `research ${entry.name} in TECH`} for the ${locked.part.name}, which cools as much as ${loops}`, null, null);
      heatBar.fix = { facilityId: "servers", partId: locked.part.id, kind: "cool", techId: entry.id };
    } else {
      // Name the real shortfall: which coolant, which room, and by how much.
      const capped = name ? null : cappedOut(counts, "cool", coolShort.group, coolShort.coolant);
      short(heatBar, `${lead}${addText(name, `more ${what}`, capped)}`, partOf(shortPart, "cool"), "servers");
    }
  }
  bars.push(heatBar);
  // HEAT: what the running machines give off now (idle machines give off
  // none); the scale is the full load, so the fill shows how much of it runs.
  const heatNow = bar("heat", "HEAT", "heat", heatRunning, 0, fmtKw(heatRunning), { tone: "orange", byproduct: true });
  const heatTop = barTop(heat);
  heatNow.fill = heat > 0 ? heatRunning / heatTop : 0;
  bars.push(heatNow);
  const power = bar("power", "POWER", "bolt", supply, draw, `${fmtKw(supply)} / ${fmtKw(draw)}`, { tone: "yellow", round: true });
  if (powerShort) {
    const name = partName(shortPart, "power");
    const capped = name ? null : cappedOut(counts, "power", powerShort.group);
    short(power, `Power short in the ${GROUP[powerShort.group]} (${fmtKw(powerShort.made)} for ${fmtKw(powerShort.need)}): ${addText(name, "more power", capped)}`, partOf(shortPart, "power"), "servers");
  }
  bars.push(power);
  // Say on the compute bar why it runs short; the alert sits on the bar that
  // causes it, below ("I have servers and it shows no compute").
  if (compute.bad) {
    const why = [powerShort && "power", coolShort && "cooling", s.need > 0 && s.storage < s.need && "storage", s.netFactor < 0.999 && "network"].filter(Boolean);
    const lead = running <= 0 ? "Machines idle" : `Running at ${Math.round((running / flops) * 100)}%`;
    if (why.length) compute.hint = `${lead}: ${why.length > 1 ? `${why.slice(0, -1).join(", ")} and ${why.at(-1)}` : why[0]} short (see below)`;
  }
  const rackWork = s.groups.rack.work;
  if (rackWork > 0) {
    const carried = Math.min(s.linkCap, rackWork);
    const net = bar("network", "NETWORK", "link", s.linkCap, rackWork, `${Math.round((carried / rackWork) * 100)}% of rack traffic`, { tone: "blue", round: true });
    if (s.netFactor < 0.999) short(net, alertText("Network", partName(shortPart, "link"), "a network switch"), partOf(shortPart, "link"), "servers");
    bars.push(net);
  }
  const at = (b) => SERVER_BAR_ORDER.indexOf(b.id);
  return { online, memBytes, bars: bars.sort((a, b) => at(a) - at(b)) };
}

function cardPlantStatus(state, counts, facilityId) {
  const s = plantStock(counts, facilityId);
  const shortPart = plantShort(state, facilityId);
  const mine = facilityId === "mine";
  const bars = [];
  const runningWork = s.work * s.speed;
  const idle = s.gpus <= 0;
  const unit = mine ? "MH/s" : "TFLOPS";
  const hashText = idle ? `0 ${unit} · no cards` : `${Math.round(runningWork)} / ${s.work} ${unit}`;
  bars.push(belowInstalled(bar(mine ? "hash" : "compute", mine ? "HASH" : "COMPUTE", "cpu", runningWork, s.work, hashText, { tone: "blue" })));
  const heatText = idle ? `${fmtKw(s.cool / 1000)} · no cards` : `${fmtKw(s.cool / 1000)} / ${fmtKw(s.watts / 1000)}`;
  const heat = bar("heat", "HEAT", "heat", s.cool, s.watts, heatText, { tone: "orange" });
  if (s.watts > 0 && s.cool < s.watts) short(heat, alertText("Cooling", partName(shortPart, "cool"), "a cooler"), partOf(shortPart, "cool"), facilityId);
  const powerText = idle ? `${fmtKw(s.power / 1000)} · no cards` : `${fmtKw(s.power / 1000)} / ${fmtKw(s.watts / 1000)}`;
  const power = bar("power", "POWER", "bolt", s.power, s.watts, powerText, { tone: "yellow" });
  if (s.watts > 0 && s.power < s.watts) short(power, alertText("Power", partName(shortPart, "power"), "a power supply"), partOf(shortPart, "power"), facilityId);
  bars.push(power, heat);
  // Memory: the mine needs 4 GB on its DDR3 board, 16 GB on DDR4; the
  // cluster wants the RAM of the next model its cards could train.
  const fit = TIERS.find((t) => s.vram >= t.vram && s.ram >= t.ram);
  const mineWant = mine ? mineRamNeed(counts) : 0;
  const want = mine ? mineWant : Math.max(32, (TIERS.slice().reverse().find((t) => s.vram >= t.vram && s.ram < t.ram) || fit || TIERS[TIERS.length - 1]).ram);
  const memText = idle ? `${s.ram} GB · no cards` : `${s.ram} / ${want} GB`;
  const mem = bar("memory", "MEMORY", "ram", s.ram, idle ? 0 : want, memText, { tone: "green" });
  if (s.gpus > 0 && (mine ? s.ram < mineWant : !fit)) short(mem, alertText("Memory", partName(shortPart, "ram"), "more RAM"), partOf(shortPart, "ram"), facilityId);
  bars.push(mem);
  if (!mine && s.gpus > 1) {
    const carried = Math.min(s.linkCap, s.work);
    const net = bar("network", "NETWORK", "link", s.linkCap, s.work, `${Math.round((carried / s.work) * 100)}% of card traffic`, { tone: "blue" });
    if (s.netFactor < 0.999) short(net, alertText("Network", partName(shortPart, "link"), "a card link"), partOf(shortPart, "link"), facilityId);
    bars.push(net);
  }
  return { online: s.gpus, bars };
}

function benchStatus(state, counts) {
  const b = benchStock(counts, { oc: state?.benchOc !== false });
  const bars = [];
  bars.push(belowInstalled(bar("compute", "SPEED", "cpu", b.cpuPerf, b.cpu ? b.cpu.perf * (b.ocOn ? 1.1 : 1) : 0, b.cpu ? `${Math.round((b.cpuPerf / (b.cpu.perf || 1)) * 100)}% of the ${b.cpu.name}` : "No CPU", { tone: "blue" })));
  // Memory in the bench's own words (KB, MB), and no "0 B / 0 B" (it read
  // like "08/08" in the status font) before there's a CPU to want any.
  const mem = bar("memory", "MEMORY", "ram", b.ramMb * 1e6, b.needMb * 1e6, b.cpu ? `${memSize(b.ramMb)} / ${memSize(b.needMb)}` : `${memSize(b.ramMb)} · no CPU yet`, { tone: "green" });
  if (b.cpu && b.ramMb < b.needMb) {
    mem.bad = true;
    mem.alert = benchMemoryFix(state, counts, b)?.alert || "Memory short";
  }
  bars.push(mem);
  const heat = bar("heat", "HEAT", "heat", b.coolCap, b.heat, `${Math.round(b.coolCap)} / ${Math.round(b.heat)} W`, { tone: "orange" });
  if (b.cpu && b.heat > 5 && b.coolCap < b.heat) {
    heat.bad = true;
    heat.alert = "Cooling short: add a CPU cooler that fits";
  }
  bars.push(heat);
  if (b.board && (!b.board.builtin || b.board.builtinWatts > 0)) {
    const power = bar("power", "POWER", "bolt", b.supply || 0, b.draw, `${b.supply || 0} / ${Math.round(b.draw)} W`, { tone: "yellow" });
    if (b.draw > (b.supply || 0)) {
      power.bad = true;
      power.alert = b.board.builtin ? "Power short: the built-in supply is too small" : "Power short: add a bigger power supply";
    }
    bars.push(power);
  }
  return { online: b.cpu ? 1 : 0, bars };
}

// { online, bars: [{ id, label, icon, made, need, text, fill, mark, bad, alert, tone }] }
export function roomStatus(state, facilityId) {
  // Machines still coming online don't count yet (T5 item 61).
  const counts = liveCounts({ ...state, facilities: readFacilities(state?.facilities) }, facilityId);
  const installing = stageJobs(state).filter((j) => j.kind === "install" && j.facilityId === facilityId).length;
  let out = { online: 0, bars: [] };
  if (facilityId === "servers") out = serverStatus(state, counts);
  else if (facilityId === "mine" || facilityId === "cluster") out = cardPlantStatus(state, counts, facilityId);
  else if (facilityId === "bench") {
    out = benchStatus(state, counts);
    if (benchJob(state)) out.online = 0;
  }
  return { ...out, installing };
}

// What one power or cooling part gives, for its card in the machine room
// (tester, Dec 6, 2026: support parts showed no output figure). Rack parts are
// rated in watts. Room parts are rated in machines: one unit runs or cools
// one machine-room computer (a UPS three), so the kW it comes to depends on
// the machines installed; with some installed, say roughly how much.
const COOLANT_WORD = { air: "air", freon: "Freon", fluorinert: "Fluorinert", water: "chilled-water" };
export function supplyReadout(state, part) {
  if (!part || !["power", "cool"].includes(part.kind) || !part.fits?.includes("servers")) return null;
  const units = part.kind === "power" ? part.power || 0 : part.cool || 0;
  if (!(units > 0)) return null;
  if (part.group === "rack") return `+${fmtKw(units / 1000)} of ${part.kind === "power" ? "power" : "cooling"} for the racks`;
  const counts = liveCounts({ ...state, facilities: readFacilities(state?.facilities) }, "servers");
  const coolant = part.coolant || "air";
  let kw = 0;
  let size = 0;
  for (const machine of PARTS) {
    const n = counts[machine.id] || 0;
    if (n <= 0 || machine.kind !== "server" || machine.group !== "room") continue;
    if (part.kind === "cool" && (machine.coolant || "air") !== coolant) continue;
    kw += (MACHINE_SPECS[machine.id]?.kw ?? (machine.watts || 0) / 1000) * n;
    size += (machine.watts || 1) * n;
  }
  const what = part.kind === "power" ? "Powers" : "Cools";
  const who = `${units} ${part.kind === "cool" && coolant !== "air" ? `${COOLANT_WORD[coolant] || coolant}-cooled ` : ""}machine-room computer${units === 1 ? "" : "s"}`;
  const about = size > 0 ? `, about ${fmtKw((kw / size) * units)} for your machines` : "";
  return `${what} ${who}${about}.`;
}
