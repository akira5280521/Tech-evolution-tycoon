// Shared access to the game's localStorage save slot, used by the game screen
// (read/write) and the settings screen (read-only analytics).

import { BUSINESSES, ERA_GATE, blankSupply, managerNeed, normalizeBuyMode, readEraBuild, readGateHold } from "./gameConfig.js";
import { readStages } from "./stages.js";
import { readRigs } from "./rigs.js";
import { backupDue, backupSave } from "./saveBackups.js";
import { readActiveWorld, readEarthPaidTo, readWorlds } from "./world.js";
import { readMoonRocks } from "./moonRocks.js";

export const SAVE_KEY = "pc-tycoon-save-v1";

// v1 banked investors with sqrt(lifetime / 1e6). v2 uses sqrt(lifetime / 1e12),
// which is exactly 1000× fewer investors for the same lifetime. Saves without
// a version are v1 and are rescaled once on read. v3 keeps every badge the
// older, easier rules had already granted. v4 inserted the sand → wafer chain
// in front of Vacuum Tubes. v5 stores each row with its era id and puts the
// rows in historical order, adding the paper, glass, filament and germanium
// rows; older saves are matched to rows by their old position. v6 adds the
// Timber Camp as the first row (wood for the Paper Mill). v7 adds the
// Jacquard Loom (1804) between the Paper Mill and Punch Cards. v8 inserts the
// closed-testing eras (relay, mainframes, minicomputers, consoles, dial-up,
// cloud, smartphones, AI) and keeps each older row on its id. v9 adds the
// starter-goal checklist. Goals already true are filled in without paying.
// v10 adds the facility plants. A save from before v10 has no parts, so the
// plants start empty. v11 adds the research tree. A chip generation the
// player had already reached by owning enough of that row stays researched.
// v13 inserts Radio Valves (c. 1920) after the tube materials and before
// Relay Computers, and moves sand, copper, glass and filament earlier so
// they feed the radio era. Existing rows are matched by id; bestEra is
// remapped from the v12 index. v14 adds the Rigs garage: cosmetic snapshots
// of the PC on the Build Bench, kept through prestige like the museum. A
// save from before v14 has no builds. v15 adds early-era contracts and the
// moth / Moore's Law story events. Older saves start with none in progress.
// v16 puts TECH in date order with release months: older saves fill in the
// projects now before ones they finished, and a late save still on punch
// cards gets its first research server. v18 gives each of the five server-room
// cooling and power parts its own TECH project: older saves that already
// researched the computer those parts used to hide under keep them open.
// v19 makes each Chippewa machine require its matching cooling project first;
// a save that already finished the computer is granted that cooling.
export const SAVE_VERSION = 20;
const V1_INVESTOR_DIVISOR = 1000;
// Row order of each older save version.
const V4_ORDER = ["sand", "copper", "silicon", "wafers", "tubes", "punchcards", "transistors", "ics", "cpu", "homepc", "gpu", "rgb", "quantum"];
const V3_ORDER = V4_ORDER.slice(4);
const V5_ORDER = ["sand", "copper", "paper", "punchcards", "glass", "filament", "tubes", "germanium", "transistors", "silicon", "wafers", "ics", "cpu", "homepc", "gpu", "rgb", "quantum"];
// Rows that did not exist in an older save, and the era that needs each one.
// A player who already reached that era gets the row started for them.
const V4_MATERIALS = ["sand", "copper", "silicon", "wafers"];
const NEW_IN_V5 = { paper: "punchcards", glass: "tubes", filament: "tubes", germanium: "transistors" };
const NEW_IN_V6 = { timber: "paper" };
const NEW_IN_V7 = { loom: "punchcards" };
const NEW_IN_V8 = {
  relay: "sand",
  mainframes: "germanium",
  minis: "cpu",
  consoles: "gpu",
  dialup: "gpu",
  cloud: "rgb",
  phones: "rgb",
  ai: "quantum",
};
// Eras added in v12, between ones players may already have passed.
const NEW_IN_V12 = { supercomputers: "dialup", workstations: "dialup", laptops: "dialup", multimedia: "gpu", accel3d: "gpu", tablets: "rgb" };
// Radio Valves sits historically before Relay. A player who already owns
// Relay (or anything after it) has passed that gap, so seed the new row.
const NEW_IN_V13 = { radios: "relay" };
// Row order of a v12 save (bestEra is an index into it).
const V12_ORDER = ["timber", "paper", "loom", "punchcards", "relay", "sand", "copper", "glass", "filament", "tubes", "mainframes", "germanium", "transistors", "silicon", "wafers", "ics", "minis", "cpu", "homepc", "consoles", "supercomputers", "workstations", "laptops", "dialup", "multimedia", "accel3d", "gpu", "cloud", "phones", "tablets", "rgb", "ai", "quantum", "vr", "chatbots", "supercluster"];
// Row order of a v8-v11 save (bestEra is an index into it).
const V11_ORDER = ["timber", "paper", "loom", "punchcards", "relay", "sand", "copper", "glass", "filament", "tubes", "mainframes", "germanium", "transistors", "silicon", "wafers", "ics", "minis", "cpu", "homepc", "consoles", "dialup", "gpu", "cloud", "phones", "rgb", "ai", "quantum", "vr", "chatbots", "supercluster"];
// bestEra in a v7 save is an index into this order.
export const V7_ORDER = ["timber", "paper", "loom", "punchcards", "sand", "copper", "glass", "filament", "tubes", "germanium", "transistors", "silicon", "wafers", "ics", "cpu", "homepc", "gpu", "rgb", "quantum"];
const SEED_OWNED = { sand: 8, copper: 4, silicon: 2, wafers: 1, paper: 2, glass: 2, filament: 2, germanium: 2, timber: 2 };
// Stock to start a seeded row's material with, keyed by row id.
const SEED_SUPPLY = { sand: 80, copper: 40, silicon: 24, wafers: 12, paper: 20, glass: 20, filament: 20, germanium: 20, timber: 20 };

function finiteNumber(n, fallback = 0) {
  if (typeof n !== "number" || !Number.isFinite(n) || n < 0) return fallback;
  return n;
}

// A save written by a NEWER build than this one (a closed-testing rollback, an
// older phone restoring a cloud or pasted save, a backup from a later build).
// It is loaded as-is: none of this build's upgrade steps run on it (they are
// all "older than N"), the fields this build knows are read normally, and
// `newerVersion` marks it. On write, stampNewerSave keeps its version number
// and every top-level field this build doesn't know, so a later build finds
// its own data still there instead of a silently downgraded v20 save. The
// untouched original is also kept once in NEWER_KEY (keepNewerSave).
export function newerSaveVersion(data) {
  const v = Number(data?.version);
  return Number.isFinite(v) && v > SAVE_VERSION ? Math.floor(v) : null;
}

// The save about to be written, re-stamped for a newer save loaded this
// session: its version (never lowered) and its unknown top-level fields, with
// this build's values winning for every field it writes itself.
export function stampNewerSave(packed, newer) {
  if (!packed || !newer || !(newer.version > SAVE_VERSION)) return packed;
  const extra = newer.extra && typeof newer.extra === "object" ? newer.extra : {};
  const kept = {};
  for (const [key, value] of Object.entries(extra)) if (!(key in packed)) kept[key] = value;
  return { ...kept, ...packed, version: Math.max(newer.version, SAVE_VERSION) };
}

// Return a save the game can load: finite, non-negative fields, progress kept
// inside one cycle, and v1 investor banks divided by 1000. Null when the
// payload isn't an object. A newer-build save loads the same way, with
// `newerVersion` set (see newerSaveVersion).
export function migrateSave(data) {
  if (!data || typeof data !== "object") return null;
  const version = Number.isFinite(data.version) ? data.version : 1;
  const newerVersion = newerSaveVersion(data);
  let investors = finiteNumber(data.investors, 0);
  if (version < 2) investors = Math.floor(investors / V1_INVESTOR_DIVISOR);
  else investors = Math.floor(investors);

  const bizIn = Array.isArray(data.biz) ? data.biz : [];
  const order = version < 4 ? V3_ORDER : version < 5 ? V4_ORDER : null;
  const rowsById = {};
  bizIn.forEach((row, i) => {
    if (!row || typeof row !== "object") return;
    const id = order ? order[i] : typeof row.id === "string" ? row.id : BUSINESSES[i]?.id;
    if (id && !rowsById[id]) rowsById[id] = row;
  });
  const ownedOf = (id) => Math.floor(finiteNumber(rowsById[id]?.owned, 0));
  const progressed = investors > 0 || Object.entries(rowsById).some(([id, row]) => {
    const owned = finiteNumber(row?.owned, 0);
    // The free starter row (sand before v6, timber from v6) doesn't count.
    return id === "sand" || id === "timber" ? owned > 1 : owned > 0;
  });
  // Which rows to start for the player, so a row they already reached is not
  // stranded behind a material row they never had.
  const seed = new Set();
  if (version < 4 && progressed) V4_MATERIALS.forEach((id) => seed.add(id));
  if (version < 5) {
    for (const [id, needs] of Object.entries(NEW_IN_V5)) {
      if (ownedOf(needs) > 0 || (version < 4 && progressed)) seed.add(id);
    }
  }
  if (version < 6) {
    for (const [id, needs] of Object.entries(NEW_IN_V6)) {
      // A save from before v5 had no paper row yet; it gets paper seeded
      // above whenever it reached punch cards, so check that too.
      if (ownedOf(needs) > 0 || seed.has(needs)) seed.add(id);
    }
  }
  if (version < 7) {
    for (const [id, needs] of Object.entries(NEW_IN_V7)) {
      // Anyone who reached punch cards (or got them seeded above) already
      // passed the loom's place in history, so it starts with its weaver.
      if (ownedOf(needs) > 0 || seed.has(needs)) seed.add(id);
    }
  }
  if (version < 8) {
    for (const [id, needs] of Object.entries(NEW_IN_V8)) {
      // A player who already owns the era after a new row has passed that
      // gap. Start the new row so the ladder they are on stays open.
      if (ownedOf(needs) > 0 || seed.has(needs)) seed.add(id);
    }
  }
  if (version < 12) {
    for (const [id, needs] of Object.entries(NEW_IN_V12)) {
      if (ownedOf(needs) > 0 || seed.has(needs)) seed.add(id);
    }
  }
  if (version < 13) {
    for (const [id, needs] of Object.entries(NEW_IN_V13)) {
      if (ownedOf(needs) > 0 || seed.has(needs)) seed.add(id);
    }
  }
  const biz = BUSINESSES.map((cfg, i) => {
    if (seed.has(cfg.id)) {
      // Enough owned that the started manager meets the hiring rule.
      return { id: cfg.id, owned: Math.max(SEED_OWNED[cfg.id] || 1, managerNeed(i)), manager: true, running: false, progress: 0, activeMs: 0, commissionUntil: 0 };
    }
    const row = rowsById[cfg.id] || {};
    // Every new game starts with one of the first row; older saves get it too.
    const fallback = i === 0 && !rowsById[cfg.id] && version < 6 ? 1 : 0;
    return {
      id: cfg.id,
      owned: Math.max(fallback, Math.floor(finiteNumber(row.owned, 0))),
      manager: !!row.manager,
      managerOff: !!row.manager && !!row.managerOff,
      running: !!row.running,
      progress: Math.min(finiteNumber(row.progress, 0), cfg.cycleMs),
      activeMs: finiteNumber(row.activeMs, 0),
      commissionUntil: finiteNumber(row.commissionUntil, 0),
      commissionMs: Math.min(3 * 60e3, finiteNumber(row.commissionMs, 0)),
    };
  });
  const supply = blankSupply();
  if (version >= 4 && data.supply && typeof data.supply === "object") {
    for (const key of Object.keys(supply)) supply[key] = finiteNumber(data.supply[key], 0);
  }
  for (const id of seed) {
    const makes = BUSINESSES.find((cfg) => cfg.id === id)?.makes || {};
    for (const key of Object.keys(makes)) {
      if (key in supply && SEED_SUPPLY[id]) supply[key] = Math.max(supply[key] || 0, SEED_SUPPLY[id]);
    }
  }
  const job = (raw) => {
    if (!raw || typeof raw !== "object") return null;
    if (!Number.isFinite(raw.readyAt) || !Number.isFinite(raw.startedAt) || raw.readyAt < raw.startedAt) return null;
    return raw;
  };

  const lastSeen = typeof data.lastSeen === "number" && Number.isFinite(data.lastSeen) ? data.lastSeen : undefined;
  const briefingDay = typeof data.briefingDay === "string" && /^\d{4}-\d{2}-\d{2}$/.test(data.briefingDay) ? data.briefingDay : null;
  return {
    version: SAVE_VERSION,
    newerVersion,
    cash: finiteNumber(data.cash, 0),
    lifetime: finiteNumber(data.lifetime, 0),
    // Space Age Stage 2 (lib/world.js): saves are written Earth-side up, so
    // only the parked Space world and which world was on screen are new.
    // Older saves have neither: Earth only.
    worlds: readWorlds(data.worlds),
    activeWorld: readActiveWorld(data.activeWorld),
    earthPaidTo: readEarthPaidTo(data.worlds),
    // Moon Rocks (Space Age Stage 4): kept forever; older saves have none.
    moonRocks: readMoonRocks(data.moonRocks),
    investors,
    lastSeen,
    briefingDay,
    streak: Math.max(1, Math.floor(finiteNumber(data.streak, 1))),
    supply,
    // Lifetime material totals for the badges (none counted before them).
    materialsMade: Object.fromEntries(Object.keys(supply).map((key) => [key, finiteNumber(data.materialsMade?.[key], 0)]).filter(([, n]) => n > 0)),
    materialsSold: finiteNumber(data.materialsSold, 0),
    // Bigger material bins, by material (added with storage caps).
    storage: Object.fromEntries(
      Object.keys(supply).map((key) => [key, Math.min(12, Math.floor(finiteNumber(data.storage?.[key], 0)))]).filter(([, n]) => n > 0),
    ),
    // Eras open this run. Saves from before the earnings threshold keep every
    // era that was open under the old rule (owning ERA_GATE of the one before).
    erasOpened: Array.isArray(data.erasOpened)
      ? data.erasOpened.filter((id) => BUSINESSES.some((cfg) => cfg.id === id))
      : BUSINESSES.filter((cfg, i) => i > 0 && (biz[i]?.owned || 0) === 0 && (biz[i - 1]?.owned || 0) >= ERA_GATE).map((cfg) => cfg.id),
    // An era being set up after OPEN ERA: { id, startedAt, readyAt }, or none.
    eraBuild: readEraBuild(data.eraBuild),
    // Earnings a shift away set aside from the era earn gates (Design B).
    gateHold: readGateHold(data.gateHold),
    // Servers being installed, rooms being built, the bench PC being set up
    // (T5 items 61 and 62). Older saves have none, and every open room built.
    stages: readStages(data.stages),
    roomsBuilt: Array.isArray(data.roomsBuilt) ? data.roomsBuilt.filter((id) => typeof id === "string") : null,
    // A historical shortage under way: { key, until }, or none.
    shortage: data.shortage && typeof data.shortage === "object" && typeof data.shortage.key === "string" && Number.isFinite(data.shortage.until) ? { key: data.shortage.key, until: data.shortage.until } : null,
    // A recall being ridden out: { era, until }, or none.
    recall: data.recall && typeof data.recall === "object" && BUSINESSES.some((cfg) => cfg.id === data.recall.era) && Number.isFinite(data.recall.until) ? { era: data.recall.era, until: data.recall.until } : null,
    // Eras whose material is paid (once, ever). Older saves: filled in on load.
    erasPaid: Array.isArray(data.erasPaid) ? data.erasPaid.filter((id) => BUSINESSES.some((cfg) => cfg.id === id)) : null,
    foreman: version < 4 ? progressed : !!data.foreman,
    sawPit: version < 4 ? progressed : !!data.sawPit,
    researchJob: version < 4 ? null : job(data.researchJob),
    upgradeJob: version < 4 ? null : upgradeJob(job(data.upgradeJob), version),
    projectJob: version < 4 ? null : job(data.projectJob),
    refineJob: job(data.refineJob),
    orientation: data.orientation === "portrait" || data.orientation === "landscape" ? data.orientation : "auto",
    buyMode: normalizeBuyMode(data.buyMode),
    rigs: readRigs(data.rigs),
    meta: data,
    biz,
  };
}

// An upgrade being installed names its row. Saves from v6 on store the era id;
// older ones only the position in that version's order, so map it across.
function upgradeJob(raw, version) {
  if (!raw) return null;
  const known = typeof raw.id === "string" && BUSINESSES.some((cfg) => cfg.id === raw.id);
  const id = known ? raw.id : version < 5 ? V4_ORDER[raw.index] : version < 6 ? V5_ORDER[raw.index] : BUSINESSES[raw.index]?.id;
  const index = BUSINESSES.findIndex((cfg) => cfg.id === id);
  if (index < 0 || (raw.kind !== "rev" && raw.kind !== "spd")) return null;
  return { ...raw, index, id };
}

// A v7 bestEra is an index into V7_ORDER. Later saves already use the new index.
export function remapBestEra(index, version) {
  if (index == null || !(version < 13)) return index;
  const order = version < 8 ? V7_ORDER : version < 12 ? V11_ORDER : V12_ORDER;
  const id = order[Math.floor(index)];
  const at = BUSINESSES.findIndex((cfg) => cfg.id === id);
  return at >= 0 ? at : index;
}

// The save slot as it stands: { status: "empty" } when there is no save,
// { status: "ok", data, raw } for one that loads, and { status: "corrupt", raw }
// for text that is there but can't be read (cut short, edited, or not a
// save). A corrupt slot is left alone: the game used to treat it like no save
// and the next autosave wrote a new game over it (audit Dec 5, 2026).
export function readSaveSlot(storage = typeof window !== "undefined" ? window.localStorage : null) {
  let raw = null;
  try {
    raw = storage ? storage.getItem(SAVE_KEY) : null;
  } catch {
    return { status: "empty" };
  }
  if (!raw) return { status: "empty" };
  try {
    const data = migrateSave(JSON.parse(raw));
    return data ? { status: "ok", data, raw } : { status: "corrupt", raw };
  } catch {
    return { status: "corrupt", raw };
  }
}

// The untouched text of a newer-build save, kept once (the first time this
// build meets that version) so it can always be recovered by hand.
export const NEWER_KEY = "pc-tycoon-save-newer-v1";
export function keepNewerSave(raw, version, storage = typeof window !== "undefined" ? window.localStorage : null) {
  if (typeof raw !== "string" || !raw || !storage || !(version > SAVE_VERSION)) return false;
  try {
    const prev = JSON.parse(storage.getItem(NEWER_KEY) || "null");
    if (prev && prev.version >= version) return false;
    storage.setItem(NEWER_KEY, JSON.stringify({ version, at: Date.now(), raw }));
    return true;
  } catch {
    return false;
  }
}

export function getSaveData() {
  const slot = readSaveSlot();
  return slot.status === "ok" ? slot.data : null;
}

// A copy of an unreadable save, kept before the player replaces it with a
// backup or a new game, so it can still be sent in or recovered by hand.
export const CORRUPT_KEY = "pc-tycoon-save-corrupt-v1";
export function keepCorruptSave(raw, storage = typeof window !== "undefined" ? window.localStorage : null) {
  if (typeof raw !== "string" || !raw || !storage) return false;
  try {
    storage.setItem(CORRUPT_KEY, raw);
    return true;
  } catch {
    return false;
  }
}

// Writes the save. Returns false when storage refused it (full or blocked),
// so the game can tell the player instead of failing silently.
export function writeSaveData(data, { backup = "auto" } = {}) {
  // Snapshot what is about to be replaced: forced before a restore or reset,
  // otherwise at most every 10 minutes.
  if (backup === "force" || (backup === "auto" && backupDue())) {
    try {
      const prev = window.localStorage.getItem(SAVE_KEY);
      if (prev) backupSave(JSON.parse(prev), Date.now(), backup === "force");
    } catch {
      /* no previous save to keep */
    }
  }
  try {
    window.localStorage.setItem(SAVE_KEY, JSON.stringify(data));
    return true;
  } catch {
    return false;
  }
}

export function clearSaveData() {
  try {
    const prev = window.localStorage.getItem(SAVE_KEY);
    if (prev) backupSave(JSON.parse(prev), Date.now(), true);
  } catch {
    /* nothing to keep */
  }
  try {
    window.localStorage.removeItem(SAVE_KEY);
  } catch {
    /* nothing stored */
  }
}
