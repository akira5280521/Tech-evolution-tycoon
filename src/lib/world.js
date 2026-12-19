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
// Nothing here switches worlds in play yet: that is Stage 3 (the toggle).
import { BUSINESSES, isManaged, milestoneMult, milestoneSpeed } from "./gameConfig.js";
import { SPACE_BUSINESSES, SPACE_UNLOCK } from "./worldSpace.js";
import { empireFactors } from "./empire.js";

export const WORLD_IDS = ["earth", "space"];
export const WORLD_FIELDS = ["cash", "lifetime", "biz", "upgrades", "upgradeJob"];
const LADDERS = { earth: BUSINESSES, space: SPACE_BUSINESSES };

export function activeWorldOf(state) {
  return state?.activeWorld === "space" ? "space" : "earth";
}

export function ladderFor(id) {
  return LADDERS[id] || BUSINESSES;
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
  const ladder = LADDERS[id];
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
  return { cash: amount(raw.cash), lifetime: amount(raw.lifetime), biz, upgrades, upgradeJob };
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
  }
  return out;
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
  if (!LADDERS[id] || id === from) return false;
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
  next.activeWorld = "earth";
  next.worlds = spaceOpen(next) ? { space: freshSpaceWorld() } : {};
  return next;
}

// Time away for a parked world: its managed rows earn their cycles at `rate`
// for up to the player's away cap, like the active world's managers, with the
// shared empire multiplier (investors and forks are shared). Space has no
// materials, so there is no supply to settle. Returns what was paid.
export function payWorldAway(state, id, elapsed, capMs, rate = 1, now = 0) {
  const world = state?.worlds?.[id];
  const ladder = LADDERS[id];
  const ms = Math.min(amount(elapsed), amount(capMs));
  if (!world || !ladder || !(ms > 0) || !(rate > 0)) return 0;
  const mult = empireFactors(state, now).total;
  const fast = (state.specialties || []).includes("velocity") ? 1.08 : 1;
  let paid = 0;
  world.biz.forEach((st, i) => {
    const cfg = ladder[i];
    if (!cfg || !st || !(st.owned > 0) || !isManaged(st)) return;
    const up = world.upgrades?.[cfg.id] || {};
    const cycle = cfg.cycleMs / ((up.spd ? 2 : 1) * fast * milestoneSpeed(st.owned));
    const cycles = Math.floor((amount(st.progress) + ms) / cycle);
    st.progress = (amount(st.progress) + ms) % cycle;
    if (cycles <= 0) return;
    paid += cycles * cfg.revenue * (up.rev ? 3 : 1) * st.owned * milestoneMult(st.owned) * mult * rate;
  });
  if (paid > 0 && Number.isFinite(paid)) {
    world.cash = amount(world.cash) + paid;
    world.lifetime = amount(world.lifetime) + paid;
  }
  return Number.isFinite(paid) ? paid : 0;
}
