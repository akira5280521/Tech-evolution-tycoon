// The two worlds (Space Age, docs/space-age-plan.md; calls locked by Andrew
// on Dec 18-19, 2026).
//
// Stage 1: run code (income, cycles, costs, managers, upgrades, milestones,
// away pay, the Game rows) reads its rows through ladderOf(state) instead of
// BUSINESSES. Content that is Earth by nature (history cards, era materials
// and research, facilities, save migration, "?" text) keeps BUSINESSES.
//
// Stage 2: two worlds in the save, hidden behind the first fork.
// - Each world has its own cash, lifetime, biz, upgrades and upgradeJob
//   (WORLD_FIELDS). Everything else is shared: investors, forks, tokens,
//   badges, specialties, settings, R&D, materials, rooms, lab, records.
// - The active world's fields stay where they always were (state.cash,
//   state.biz, ...); the other world waits in state.worlds[id], and
//   state.activeWorld says which is which ("earth" by default).
// - Space opens at the first fork (SPACE_UNLOCK) with one Sounding Rocket, and
//   starts over that way at every prestige and fork.
// - Saves are always written Earth-side up (earthView), so every Earth reader
//   in gameSave.js stays as it is; only state.worlds.space and activeWorld
//   are new. Old saves have neither and load as Earth only.
// - A parked world is paid for time away on its own (payWorldAway), up to the
//   player's own away cap (offlineCapMs), apart from the active world's.
//
// Stage 3 C1 (Andrew, Dec 20, 2026): guards and switching, no UI yet.
// - Earth-only content reads Earth's rows wherever they sit (earthBiz) and
//   Earth's run earnings (earthLifetime), so Space on screen never changes the
//   company year, era gates, goals, badges, tips or records.
// - Every parked world carries a paidTo stamp. Going back to a world
//   (enterWorld) or coming back to the app (payParked) pays it like an
//   absence from that stamp: at OFFLINE_RATE, up to the player's own away cap,
//   so the same time is never paid twice. Earth gets its full replay
//   (materials, plants, R&D), Space its managers (payWorldAway).
// The EARTH/SPACE toggle is C2.
import { BUSINESSES, OFFLINE_RATE, isManaged, milestoneMult, milestoneSpeed } from "./gameConfig.js";
import { SPACE_BUSINESSES, SPACE_UNLOCK } from "./worldSpace.js";
import { moonOf, newMoonRun, settleMoonRocks } from "./moonRocks.js";
// The economy (empire.js) hands its functions in when it loads (provideEconomy):
// importing empire.js here would load it before gameConfig.js has finished
// whenever an Earth module that reads earthBiz loads first.
let econ = null;
export function provideEconomy(fns) {
  econ = fns;
}
const empireFactors = (...a) => econ.empireFactors(...a);
const offlineCapMs = (...a) => econ.offlineCapMs(...a);
const replayAway = (...a) => econ.replayAway(...a);

export const WORLD_IDS = ["earth", "space"];
export const WORLD_FIELDS = ["cash", "lifetime", "biz", "upgrades", "upgradeJob"];
// A function, not a table: many Earth modules import this file, and some of
// them load before gameConfig.js has finished (import cycles), so nothing here
// may touch BUSINESSES while the module loads.
const ladderTable = (id) => (id === "earth" ? BUSINESSES : id === "space" ? SPACE_BUSINESSES : null);

export function activeWorldOf(state) {
  return state?.activeWorld === "space" ? "space" : "earth";
}

export function spaceOnScreen(state) {
  return activeWorldOf(state) === "space";
}

// Earth's wallet, on top or parked (Space Age E1, Andrew Dec 20, 2026): HQ,
// room, part, bench, stage and warehouse buys are Earth's and always charge
// Earth cash, and material sales pay it, whichever world is on screen.
function earthWallet(state) {
  return spaceOnScreen(state) ? state?.worlds?.earth || null : state;
}

export function earthCash(state) {
  const c = earthWallet(state)?.cash;
  return Number.isFinite(c) && c > 0 ? c : 0;
}

export function canSpendEarthCash(state, cost) {
  return Number.isFinite(cost) && cost >= 0 && earthCash(state) >= cost;
}

export function spendEarthCash(state, cost) {
  const w = earthWallet(state);
  if (!w || !canSpendEarthCash(state, cost)) return false;
  w.cash -= cost;
  return true;
}

export function addEarthCash(state, amount) {
  const w = earthWallet(state);
  if (!w || !(amount > 0) || !Number.isFinite(amount)) return 0;
  w.cash = (Number.isFinite(w.cash) ? w.cash : 0) + amount;
  return amount;
}

// Earth's business rows, on top or parked.
export function earthBiz(state) {
  if (!spaceOnScreen(state)) return Array.isArray(state?.biz) ? state.biz : [];
  const biz = state?.worlds?.earth?.biz;
  return Array.isArray(biz) ? biz : [];
}

export function ladderFor(id) {
  return ladderTable(id) || BUSINESSES;
}

export function ladderOf(state) {
  return ladderFor(activeWorldOf(state));
}

export function spaceOpen(state) {
  return Math.floor(Number(state?.singularities) || 0) >= SPACE_UNLOCK.singularities;
}

function freshRow(cfg, i) {
  return { id: cfg.id, owned: i === 0 ? 1 : 0, manager: false, managerOff: false, running: false, progress: 0, activeMs: 0 };
}

export function freshSpaceWorld() {
  return { cash: 0, lifetime: 0, biz: SPACE_BUSINESSES.map(freshRow), upgrades: {}, upgradeJob: null };
}

const amount = (n) => (typeof n === "number" && Number.isFinite(n) && n >= 0 ? n : 0);

// One parked world from a save: rows matched by id over that world's ladder,
// so a reordered or longer ladder still loads. Bad values read as a fresh row.
export function readWorld(raw, id) {
  const ladder = ladderTable(id);
  if (!ladder || !raw || typeof raw !== "object" || Array.isArray(raw)) return null;
  const rows = Array.isArray(raw.biz) ? raw.biz : [];
  const biz = ladder.map((cfg, i) => {
    const r = rows.find((row) => row && row.id === cfg.id) || (rows[i] && rows[i].id == null ? rows[i] : null);
    const row = freshRow(cfg, i);
    if (!r || typeof r !== "object") return row;
    row.owned = Math.floor(amount(r.owned));
    row.manager = !!r.manager;
    row.managerOff = !!r.manager && !!r.managerOff;
    row.progress = Math.min(amount(r.progress), cfg.cycleMs);
    row.running = !!r.running && !isManaged(row) && row.owned > 0;
    row.activeMs = amount(r.activeMs);
    return row;
  });
  const upgrades = {};
  if (raw.upgrades && typeof raw.upgrades === "object") {
    for (const cfg of ladder) {
      const u = raw.upgrades[cfg.id];
      if (u && typeof u === "object") upgrades[cfg.id] = { rev: !!u.rev, spd: !!u.spd };
    }
  }
  const job = raw.upgradeJob;
  const upgradeJob =
    job && typeof job === "object" && Number.isFinite(job.readyAt) && Number.isFinite(job.startedAt) && job.readyAt >= job.startedAt && ladder.some((cfg) => cfg.id === job.id)
      ? { ...job }
      : null;
  const out = { cash: amount(raw.cash), lifetime: amount(raw.lifetime), biz, upgrades, upgradeJob };
  if (Number.isFinite(raw.paidTo) && raw.paidTo > 0) out.paidTo = raw.paidTo;
  return out;
}

// When Earth was parked at save time: the moment it was last paid.
export function readEarthPaidTo(raw) {
  const t = raw && typeof raw === "object" ? raw.earthPaidTo : null;
  return Number.isFinite(t) && t > 0 ? t : null;
}

// Saves hold only the parked Space world (Earth is always the top level).
export function readWorlds(raw) {
  const space = raw && typeof raw === "object" ? readWorld(raw.space, "space") : null;
  return space ? { space } : {};
}

export function readActiveWorld(raw) {
  return raw === "space" ? "space" : "earth";
}

export function writeWorlds(worlds) {
  const out = {};
  const space = worlds?.space;
  if (space) {
    out.space = {
      cash: amount(space.cash),
      lifetime: amount(space.lifetime),
      biz: (space.biz || []).map((b, i) => ({
        id: b.id || SPACE_BUSINESSES[i]?.id,
        owned: b.owned || 0,
        manager: !!b.manager,
        managerOff: !!b.managerOff,
        running: !!b.running,
        progress: b.progress || 0,
        activeMs: b.activeMs || 0,
      })),
      upgrades: space.upgrades || {},
      upgradeJob: space.upgradeJob || null,
    };
    if (Number.isFinite(space.paidTo) && space.paidTo > 0) out.space.paidTo = space.paidTo;
  }
  if (Number.isFinite(worlds?.earthPaidTo) && worlds.earthPaidTo > 0) out.earthPaidTo = worlds.earthPaidTo;
  return out;
}

// What a save stores (pack): Earth on top, the parked Space world with its
// paidTo, and, when Space was on screen, when Earth was last paid. The world on
// screen has been earning live, so its stamp is the save moment.
export function saveWorlds(state, now) {
  const view = earthView(state);
  const worlds = writeWorlds(view.worlds);
  if (spaceOnScreen(state)) {
    if (worlds.space) worlds.space.paidTo = now;
    const t = state.worlds?.earth?.paidTo;
    if (Number.isFinite(t) && t > 0) worlds.earthPaidTo = t;
  }
  return { view, worlds };
}

function cloneWorld(w) {
  return w ? { ...w, biz: (w.biz || []).map((b) => ({ ...b })), upgrades: JSON.parse(JSON.stringify(w.upgrades || {})), upgradeJob: w.upgradeJob ? { ...w.upgradeJob } : null } : w;
}

export function cloneWorlds(worlds) {
  const out = {};
  for (const id of WORLD_IDS) if (worlds?.[id]) out[id] = cloneWorld(worlds[id]);
  return out;
}

// Adds the Space world once Space is open (a save from the first fork on, or
// one written before Stage 2). Returns true when it added one.
export function ensureSpace(state) {
  if (!state || !spaceOpen(state)) return false;
  if (!state.worlds || typeof state.worlds !== "object") state.worlds = {};
  if (activeWorldOf(state) === "space" || state.worlds.space) return false;
  state.worlds.space = freshSpaceWorld();
  return true;
}

// Swap which world's fields sit at the top level. Stage 3's toggle calls this.
export function switchWorld(state, id) {
  const from = activeWorldOf(state);
  if (!ladderTable(id) || id === from) return false;
  const target = state.worlds?.[id];
  if (!target) return false;
  const parked = {};
  for (const key of WORLD_FIELDS) parked[key] = state[key];
  for (const key of WORLD_FIELDS) state[key] = target[key];
  const worlds = { ...(state.worlds || {}) };
  delete worlds[id];
  worlds[from] = parked;
  state.worlds = worlds;
  state.activeWorld = id;
  return true;
}

// The state with Earth's fields on top (a copy when Space is active), for
// saving and for anything that must read the Earth run.
export function earthView(state) {
  if (activeWorldOf(state) === "earth") return state;
  const copy = { ...state, worlds: cloneWorlds(state.worlds) };
  switchWorld(copy, "earth");
  return copy;
}

export function earthLifetime(state) {
  return amount(earthView(state)?.lifetime);
}

// A new run (prestige or fork): back to Earth, with a fresh Space when open.
export function resetWorlds(next) {
  newMoonRun(next);
  next.activeWorld = "earth";
  next.worlds = spaceOpen(next) ? { space: freshSpaceWorld() } : {};
  return next;
}

// Time away for a parked world: its managed rows earn their cycles at `rate`
// for up to the player's away cap, like the active world's managers, with the
// shared empire multiplier (investors and forks are shared). Space has no
// materials, so there is no supply to settle. Returns what was paid.
export function payWorldAway(state, id, elapsed, capMs, rate = 1, now = 0) {
  return payRows(state, state?.worlds?.[id], ladderTable(id), elapsed, capMs, rate, now);
}

// Space on screen and the app comes back: its managers are paid the same way
// (Space has no materials, so the Earth replay doesn't apply).
export function paySpaceOnScreen(state, elapsed, capMs, rate = 1, now = 0) {
  if (!spaceOnScreen(state)) return 0;
  return payRows(state, state, SPACE_BUSINESSES, elapsed, capMs, rate, now);
}

// `dry` works out the pay without paying it (parkedOwed's "waiting" cue);
// `mult` is the empire multiplier to use (default: Space's).
function payRows(state, world, ladder, elapsed, capMs, rate, now, { dry = false, mult: given = null } = {}) {
  const ms = Math.min(amount(elapsed), amount(capMs));
  if (!world || !ladder || !(ms > 0) || !(rate > 0)) return 0;
  const mult = Number.isFinite(given) ? given : empireFactors(state, now, { space: true }).total;
  const fast = (state.specialties || []).includes("velocity") ? 1.08 : 1;
  let paid = 0;
  world.biz.forEach((st, i) => {
    const cfg = ladder[i];
    if (!cfg || !st || !(st.owned > 0) || !isManaged(st)) return;
    const up = world.upgrades?.[cfg.id] || {};
    const cycle = cfg.cycleMs / ((up.spd ? 2 : 1) * fast * milestoneSpeed(st.owned));
    const cycles = Math.floor((amount(st.progress) + ms) / cycle);
    if (!dry) st.progress = (amount(st.progress) + ms) % cycle;
    if (cycles <= 0) return;
    paid += cycles * cfg.revenue * (up.rev ? 3 : 1) * st.owned * milestoneMult(st.owned) * mult * rate;
  });
  if (!dry && paid > 0 && Number.isFinite(paid)) {
    world.cash = amount(world.cash) + paid;
    world.lifetime = amount(world.lifetime) + paid;
    if (ladder === SPACE_BUSINESSES) settleMoonRocks(state);
  }
  return Number.isFinite(paid) ? paid : 0;
}

// What the parked world has waiting (the "+$X waiting" cue on the EARTH |
// SPACE switch, Space Age E2, Andrew Dec 21, 2026): { id, amount, ms, exact }
// or null with nothing parked. Nothing is paid. Space parked: its own managed
// rows, exactly as enterWorld will pay them. Earth parked: a light estimate
// from Earth's managed rows at the same rate (the full Earth replay, with
// materials and plants, is too heavy to run every second), so exact is false.
export function parkedOwed(state, now) {
  const id = activeWorldOf(state) === "space" ? "earth" : "space";
  const world = state?.worlds?.[id];
  if (!world || !econ) return null;
  const capMs = offlineCapMs(state);
  const ms = owed(world, now, capMs);
  if (!(ms > 0)) return { id, amount: 0, ms: 0, exact: id === "space" };
  if (id === "space") return { id, amount: payRows(state, world, SPACE_BUSINESSES, ms, capMs, OFFLINE_RATE, now, { dry: true }), ms, exact: true };
  const earth = earthView(state);
  const mult = empireFactors(earth, now).total;
  return { id, amount: payRows(earth, earth, BUSINESSES, ms, capMs, OFFLINE_RATE, now, { dry: true, mult }), ms, exact: false };
}

// Earth's timed events (dilemma, bubble, windfall) don't run while Space is on
// screen, so their times pass. Coming back, any due within the grace moves to
// the end of it, so they don't all fire the moment Earth is back (Space Age
// E2, Andrew Dec 21, 2026: 60 s). Ones due later keep their time.
export const RETURN_GRACE_MS = 60 * 1000;
const EARTH_EVENT_CLOCKS = ["nextDilemmaAt", "nextBubbleAt", "nextWindfallAt"];

export function graceEarthEvents(state, now) {
  const until = now + RETURN_GRACE_MS;
  for (const key of EARTH_EVENT_CLOCKS) {
    const at = state?.[key];
    if (Number.isFinite(at) && at > 0 && at < until) state[key] = until;
  }
}

// Time a parked world is owed: since its paidTo stamp, up to the away cap.
function owed(world, now, capMs) {
  const from = Number.isFinite(world?.paidTo) && world.paidTo > 0 ? world.paidTo : now;
  return Math.min(Math.max(0, now - from), amount(capMs));
}

// Earth parked: its full replay, Earth-side up for the moment.
function replayParkedEarth(state, ms, now) {
  if (!(ms > 0) || !state.worlds?.earth) return { gain: 0 };
  switchWorld(state, "earth");
  let out = { gain: 0 };
  try {
    out = replayAway(state, ms, now, OFFLINE_RATE) || out;
  } finally {
    switchWorld(state, "space");
  }
  return out;
}

// Coming back to the app (or a long stall): every parked world is paid from
// its paidTo stamp and stamped now. Returns the total paid. A `report` object,
// when given, gets what each parked world earned for the welcome-back sheet
// (Space Age E1): report.space = { paid, ms, rocks } and report.earth = the
// Earth replay's own output plus { ms }.
export function payParked(state, now, report = null) {
  const capMs = offlineCapMs(state);
  let total = 0;
  for (const id of WORLD_IDS) {
    const world = state?.worlds?.[id];
    if (!world) continue;
    const ms = owed(world, now, capMs);
    if (id === "space") {
      const rocksBefore = moonOf(state).earned;
      const paid = payWorldAway(state, "space", ms, capMs, OFFLINE_RATE, now);
      total += paid;
      if (report) report.space = { paid, ms, rocks: Math.max(0, moonOf(state).earned - rocksBefore) };
    } else {
      const out = replayParkedEarth(state, ms, now);
      total += out.gain || 0;
      if (report) report.earth = { ...out, ms };
    }
    if (state.worlds[id]) state.worlds[id].paidTo = now;
  }
  return total;
}

// The SPACE block of the welcome-back sheet: Space cash paid while away and
// the Moon Rocks it earned, or null when Space earned nothing.
export function spaceAwayBlock(paid, ms, rocks) {
  const cash = Number.isFinite(paid) && paid > 0 ? paid : 0;
  const got = Number.isFinite(rocks) && rocks > 0 ? Math.floor(rocks) : 0;
  if (!(cash > 0) && !(got > 0)) return null;
  return { paid: cash, ms: amount(ms), rocks: got };
}

// Clocks of a world coming back on screen restart from where its rows are
// (the live timers of the last visit mean nothing now).
function restartClocks(state) {
  if (!Array.isArray(state.biz)) return;
  state.biz = state.biz.map((st) => (st ? { ...st, cycleStart: 0, paidLaps: 0, cycleAt: 0 } : st));
}

// The switch (Stage 3's toggle calls this). The world you go back to is paid
// for the time it was parked, like an absence, then shown; the one you leave
// is stamped now. Returns { paid, ms } or null when it can't switch.
export function enterWorld(state, id, now) {
  const from = activeWorldOf(state);
  const target = state?.worlds?.[id];
  if (!ladderTable(id) || id === from || !target) return null;
  const capMs = offlineCapMs(state);
  const ms = owed(target, now, capMs);
  let paid = 0;
  if (id === "space") {
    paid = payWorldAway(state, "space", ms, capMs, OFFLINE_RATE, now);
    switchWorld(state, "space");
  } else {
    switchWorld(state, "earth");
    if (ms > 0) paid = replayAway(state, ms, now, OFFLINE_RATE)?.gain || 0;
    graceEarthEvents(state, now);
  }
  delete state.paidTo;
  state.worlds[from].paidTo = now;
  restartClocks(state);
  return { paid, ms };
}
