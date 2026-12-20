#!/usr/bin/env node
// Space Age pacing (Moon Rocks, Dec 20, 2026): plays the first Space run right
// after the first fork with the game's own rules, an active player tapping
// every row and buying greedily (the best payback first, managers as soon as
// they're affordable), and reports when Moon Rocks 1, 5 and 25 arrive with the
// current MOON_UNIT, plus what MOON_UNIT would put rock 1 at one hour.
// Earth pacing is scripts/sim/pace.js; this world never touches Earth.
//   node scripts/sim/space.js [hours=6]
import { SPACE_BUSINESSES } from "../../src/lib/worldSpace.js";
import { costOf, managerNeed } from "../../src/lib/gameConfig.js";
import { applyFork, buyBusiness, freshState, hireManager } from "../../src/lib/playState.js";
import { creditCycles, effectiveCycleMs, forkCost, managerPrice } from "../../src/lib/empire.js";
import { enterWorld } from "../../src/lib/world.js";
import { MOON_UNIT, moonOf, moonRocksFor, settleMoonRocks } from "../../src/lib/moonRocks.js";

const hours = Number(process.argv[2]) || 6;
const STEP = 1000;
const T0 = Date.UTC(2026, 0, 1);

// The moment of the first fork: just enough investors for the bill.
const before = freshState(T0);
before.investors = forkCost(0);
const { next: state } = applyFork(before, T0);
enterWorld(state, "space", T0);

const perSec = (i) => {
  const cfg = SPACE_BUSINESSES[i];
  return (cfg.revenue * 1000) / effectiveCycleMs(cfg, state);
};

function buyBest(now) {
  let bought = false;
  for (let guard = 0; guard < 200; guard++) {
    let best = null;
    SPACE_BUSINESSES.forEach((cfg, i) => {
      const st = state.biz[i];
      if (st.owned > 0 && !st.manager && st.owned >= managerNeed(i) && state.cash >= managerPrice(state, i)) {
        best = best && best.kind === "hire" ? best : { kind: "hire", i, score: -1 };
      }
      const cost = costOf(cfg, st.owned, 1, state);
      if (!(state.cash >= cost)) return;
      if (i > 0 && !(state.biz[i - 1].owned >= 1) && st.owned === 0) return;
      const score = cost / perSec(i);
      if (!best || (best.kind !== "hire" && score < best.score)) best = { kind: "buy", i, score };
    });
    if (!best) break;
    const ok = best.kind === "hire" ? hireManager(state, best.i, now) : buyBusiness(state, best.i, "x1", now).ok;
    if (!ok) break;
    bought = true;
  }
  return bought;
}

const marks = [1, 5, 25];
const seen = {};
let lifeAtHour = 0;
for (let t = 0; t <= hours * 3600e3; t += STEP) {
  const now = T0 + t;
  state.biz.forEach((st, i) => {
    if (!(st.owned > 0)) return;
    // An active player keeps every unmanaged row running.
    st.progress = (st.progress || 0) + STEP;
    const cycle = effectiveCycleMs(SPACE_BUSINESSES[i], state);
    const cycles = Math.floor(st.progress / cycle);
    if (cycles > 0) {
      st.progress -= cycles * cycle;
      creditCycles(state, i, cycles, now);
    }
  });
  settleMoonRocks(state);
  buyBest(now);
  if (t === 3600e3) lifeAtHour = state.lifetime;
  for (const m of marks) if (seen[m] == null && moonOf(state).earned >= m) seen[m] = t;
}

const fmt = (ms) => (ms == null ? `not within ${hours} h` : `${Math.floor(ms / 3600e3)}h ${Math.round((ms % 3600e3) / 60e3)}m`);
console.log(`Space run after the first fork, active play, ${hours} h`);
console.log(`MOON_UNIT ${MOON_UNIT.toExponential(2)}`);
for (const m of marks) console.log(`  rock ${m}: ${fmt(seen[m])}`);
console.log(`  Space earnings at 1 h: ${lifeAtHour.toExponential(3)} (MOON_UNIT for rock 1 at 1 h)`);
console.log(`  rocks at the end: ${moonRocksFor(state.lifetime)}, rows owned: ${state.biz.map((b) => b.owned).join(" ")}`);
