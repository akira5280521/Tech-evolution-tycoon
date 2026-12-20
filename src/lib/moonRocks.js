// Moon Rocks (Space Age Stage 4; calls locked by Andrew on Dec 18-20, 2026).
//
// - Earned live from the Space world's run earnings, the same shape as
//   investors: floor(sqrt(Space lifetime / MOON_UNIT)). Each one is kept the
//   moment it's earned, through prestige and forks. They're never sold: no
//   money buys them.
// - Spent in BOOST > BONUSES on three permanent Earth boosts. Within a track
//   the levels add; the tracks multiply (each works on its own thing):
//     income   +2% Earth income per level, up to 50 levels (+100%)
//     cycles   1% faster Earth cycles per level, up to 25 levels
//     research 2% cheaper R&D for TECH research per level, up to 20 (-40%)
//   Level n costs n rocks.
// - Space itself gets none of these: the boosts are Earth's.
// MOON_UNIT is set so the first rock comes after about an hour of active play
// in the first Space run (scripts/sim/space.js).
export const MOON_UNIT = 1.25e8;

// The approved Option A icon (Dec 20, 2026), locked in v5_locked_icons.txt.
export const MOON_ROCKS_ICON = "/icons/moonrocks.png";

export const MOON_BOOSTS = [
  { id: "income", label: "EARTH INCOME", per: 0.02, cap: 50 },
  { id: "cycles", label: "EARTH CYCLES", per: 0.01, cap: 25 },
  { id: "research", label: "R&D COSTS", per: 0.02, cap: 20 },
];

export function moonRocksFor(spaceLifetime) {
  if (!Number.isFinite(spaceLifetime) || spaceLifetime <= 0) return 0;
  const n = Math.floor(Math.sqrt(spaceLifetime / MOON_UNIT));
  return Number.isFinite(n) && n > 0 ? n : 0;
}

// Space run earnings for the next rock (what moonRocksFor needs for one more).
export function nextMoonRockAt(run) {
  const n = Math.max(0, Math.floor(Number(run) || 0)) + 1;
  return n * n * MOON_UNIT;
}

const whole = (n) => (Number.isFinite(n) && n > 0 ? Math.floor(n) : 0);

// A save's Moon Rocks: undefined, bad or old values read as none.
export function readMoonRocks(raw) {
  const r = raw && typeof raw === "object" && !Array.isArray(raw) ? raw : {};
  const lv = r.levels && typeof r.levels === "object" ? r.levels : {};
  const levels = {};
  for (const b of MOON_BOOSTS) levels[b.id] = Math.min(b.cap, whole(lv[b.id]));
  return { have: whole(r.have), earned: whole(r.earned), spent: whole(r.spent), run: whole(r.run), levels };
}

export function moonOf(state) {
  if (!state) return readMoonRocks(null);
  if (!state.moonRocks || typeof state.moonRocks !== "object" || !state.moonRocks.levels) state.moonRocks = readMoonRocks(state.moonRocks);
  return state.moonRocks;
}

function spaceLifetime(state) {
  const life = state?.activeWorld === "space" ? state.lifetime : state?.worlds?.space?.lifetime;
  return Number.isFinite(life) && life > 0 ? life : 0;
}

// Pays the rocks this Space run has earned so far and not yet paid.
// Returns how many were added.
export function settleMoonRocks(state) {
  if (!state) return 0;
  const want = moonRocksFor(spaceLifetime(state));
  const m = moonOf(state);
  if (want <= m.run) return 0;
  const add = want - m.run;
  m.have += add;
  m.earned += add;
  m.run = want;
  return add;
}

// A new Space run (prestige or fork) starts counting from zero; what was
// earned stays.
export function newMoonRun(state) {
  moonOf(state).run = 0;
}

export function moonBoost(id) {
  return MOON_BOOSTS.find((b) => b.id === id) || null;
}

export function moonLevel(state, id) {
  const b = moonBoost(id);
  return b ? Math.min(b.cap, whole(state?.moonRocks?.levels?.[id])) : 0;
}

// The next level of a track: its cost in rocks, or null at the cap.
export function moonNext(state, id) {
  const b = moonBoost(id);
  if (!b) return null;
  const level = moonLevel(state, id);
  if (level >= b.cap) return null;
  return { level: level + 1, cost: level + 1 };
}

export function buyMoonBoost(state, id) {
  const next = moonNext(state, id);
  const m = moonOf(state);
  if (!next || m.have < next.cost) return false;
  m.have -= next.cost;
  m.spent += next.cost;
  m.levels[id] = next.level;
  return true;
}

const earth = (state) => state?.activeWorld !== "space";

// Earth income: +2% a level. Space gets nothing.
export function moonIncomeMult(state) {
  return earth(state) ? 1 + 0.02 * moonLevel(state, "income") : 1;
}

// Earth cycles: 1% faster a level (a cycle takes 1 / (1 + 0.01 x level)).
export function moonSpeedMult(state) {
  return earth(state) ? 1 + 0.01 * moonLevel(state, "cycles") : 1;
}

// TECH research costs: 2% less a level, R&D is Earth's whichever world is on screen.
export function moonResearchMult(state) {
  return 1 - 0.02 * moonLevel(state, "research");
}

export function moonEffectText(id, level) {
  if (id === "income") return `+${2 * level}% Earth income`;
  if (id === "cycles") return `${level}% faster Earth cycles`;
  if (id === "research") return `${2 * level}% cheaper TECH research`;
  return "";
}
