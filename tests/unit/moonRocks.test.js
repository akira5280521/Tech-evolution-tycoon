// Moon Rocks (Space Age Stage 4; Andrew, Dec 20, 2026).
import { test } from "node:test";
import assert from "node:assert/strict";
import { BUSINESSES } from "../../src/lib/gameConfig.js";
import {
  MOON_BOOSTS,
  MOON_UNIT,
  buyMoonBoost,
  moonIncomeMult,
  moonNext,
  moonOf,
  moonResearchMult,
  moonRocksFor,
  moonSpeedMult,
  nextMoonRockAt,
  readMoonRocks,
  settleMoonRocks,
} from "../../src/lib/moonRocks.js";
import { applyFork, applyPrestige, freshState, prestigeGain } from "../../src/lib/playState.js";
import { creditAmount, effectiveCycleMs, empireFactors, offlineCapMs, snapshotMeta } from "../../src/lib/empire.js";
import { RESEARCH, researchCost, researchPrice, canStartResearch, startResearch } from "../../src/lib/research.js";
import { enterWorld, ensureSpace, payWorldAway, switchWorld } from "../../src/lib/world.js";

const T0 = Date.UTC(2026, 11, 20);
function forked() {
  const s = freshState(T0);
  s.singularities = 1;
  Object.assign(s.biz[0], { owned: 25, manager: true });
  ensureSpace(s);
  Object.assign(s.worlds.space.biz[0], { owned: 50, manager: true });
  s.worlds.space.paidTo = T0;
  return s;
}

test("the formula: floor(sqrt(Space lifetime / MOON_UNIT)), like investors", () => {
  assert.equal(moonRocksFor(0), 0);
  assert.equal(moonRocksFor(-5), 0);
  assert.equal(moonRocksFor(NaN), 0);
  assert.equal(moonRocksFor(MOON_UNIT - 1), 0);
  assert.equal(moonRocksFor(MOON_UNIT), 1);
  assert.equal(moonRocksFor(4 * MOON_UNIT - 1), 1);
  assert.equal(moonRocksFor(4 * MOON_UNIT), 2);
  assert.equal(moonRocksFor(100 * MOON_UNIT), 10);
  assert.equal(nextMoonRockAt(0), MOON_UNIT);
  assert.equal(nextMoonRockAt(2), 9 * MOON_UNIT);
});

test("reader: undefined and bad values read as none; levels are capped", () => {
  for (const raw of [undefined, null, 3, "x", [], {}]) {
    assert.deepEqual(readMoonRocks(raw), { have: 0, earned: 0, spent: 0, run: 0, levels: { income: 0, cycles: 0, research: 0 } });
  }
  const r = readMoonRocks({ have: 4.7, earned: -2, spent: "9", run: 3, levels: { income: 999, cycles: 2, research: NaN, bogus: 5 } });
  assert.deepEqual(r, { have: 4, earned: 0, spent: 0, run: 3, levels: { income: 50, cycles: 2, research: 0 } });
});

test("earned live as Space earns, paid once per rock, topped up as the run grows", () => {
  const s = forked();
  switchWorld(s, "space");
  creditAmount(s, MOON_UNIT - 1, T0);
  assert.equal(moonOf(s).have, 0);
  creditAmount(s, 1, T0);
  assert.deepEqual([moonOf(s).have, moonOf(s).earned, moonOf(s).run], [1, 1, 1]);
  assert.equal(settleMoonRocks(s), 0, "nothing paid twice");
  creditAmount(s, 8 * MOON_UNIT, T0);
  assert.deepEqual([moonOf(s).have, moonOf(s).run], [3, 3]);
});

test("Earth earnings never pay Moon Rocks", () => {
  const s = forked();
  creditAmount(s, 1e30, T0);
  assert.equal(moonOf(s).earned, 0);
});

test("a parked Space world's away pay earns rocks too", () => {
  const s = forked();
  s.worlds.space.biz[0].owned = 3000;
  const paid = payWorldAway(s, "space", offlineCapMs(s), offlineCapMs(s), 0.5, T0);
  assert.ok(paid > 0);
  assert.equal(moonOf(s).earned, moonRocksFor(s.worlds.space.lifetime));
  assert.ok(moonOf(s).earned > 0, `${s.worlds.space.lifetime}`);
});

test("kept through prestige and fork; only the run count starts over", () => {
  const s = forked();
  s.lifetime = 1e15;
  s.moonRocks = { have: 7, earned: 12, spent: 5, run: 4, levels: { income: 2, cycles: 1, research: 0 } };
  const { next } = applyPrestige(s, T0);
  assert.deepEqual(next.moonRocks, { have: 7, earned: 12, spent: 5, run: 0, levels: { income: 2, cycles: 1, research: 0 } });
  next.investors = 1e12;
  const r = applyFork(next, T0);
  assert.deepEqual(r.next.moonRocks.levels, { income: 2, cycles: 1, research: 0 });
  assert.equal(r.next.moonRocks.have, 7);
  assert.equal(r.next.moonRocks.run, 0);
  // A challenge keeps the Space run (and its count) as it is.
  const c = forked();
  c.moonRocks = { have: 1, earned: 1, spent: 0, run: 1, levels: {} };
  assert.equal(snapshotMeta(c, { resetRunUpgrades: true }).moonRocks.run, 1);
});

test("investors still come from Earth only", () => {
  const s = forked();
  s.lifetime = 1e15;
  const want = prestigeGain(s);
  s.moonRocks = { have: 99, earned: 99, spent: 0, run: 99, levels: { income: 50 } };
  assert.equal(prestigeGain(s), want);
});

test("buying: rocks only, level n costs n, capped per track", () => {
  const s = forked();
  assert.equal(buyMoonBoost(s, "income"), false, "no rocks");
  s.cash = 1e40;
  assert.equal(buyMoonBoost(s, "income"), false, "cash can't buy");
  s.moonRocks = { have: 6, earned: 6, spent: 0, run: 0, levels: {} };
  assert.deepEqual(moonNext(s, "income"), { level: 1, cost: 1 });
  assert.equal(buyMoonBoost(s, "income"), true);
  assert.equal(buyMoonBoost(s, "income"), true);
  assert.equal(buyMoonBoost(s, "income"), true);
  assert.deepEqual([moonOf(s).have, moonOf(s).spent, moonOf(s).levels.income], [0, 6, 3]);
  assert.equal(buyMoonBoost(s, "income"), false);
  assert.equal(s.cash, 1e40);
  assert.equal(buyMoonBoost(s, "bogus"), false);
  for (const b of MOON_BOOSTS) {
    s.moonRocks.levels[b.id] = b.cap;
    s.moonRocks.have = 1e6;
    assert.equal(moonNext(s, b.id), null);
    assert.equal(buyMoonBoost(s, b.id), false, `${b.id} capped at ${b.cap}`);
  }
  assert.deepEqual(MOON_BOOSTS.map((b) => [b.id, b.per, b.cap]), [["income", 0.02, 50], ["cycles", 0.01, 25], ["research", 0.02, 20]]);
});

test("the boosts: add within a track, Earth only, multiply across tracks", () => {
  const s = forked();
  const base = empireFactors(s, T0).total;
  const cycle = effectiveCycleMs(BUSINESSES[0], s);
  s.moonRocks = { have: 0, earned: 0, spent: 0, run: 0, levels: { income: 50, cycles: 25, research: 20 } };
  assert.equal(moonIncomeMult(s), 2);
  assert.equal(moonSpeedMult(s), 1.25);
  assert.ok(Math.abs(moonResearchMult(s) - 0.6) < 1e-12);
  assert.ok(Math.abs(empireFactors(s, T0).total - base * 2) < 1e-9 * base);
  assert.ok(Math.abs(effectiveCycleMs(BUSINESSES[0], s) - cycle / 1.25) < 1e-9);
  // Space gets none of it.
  const spaceBase = forked();
  enterWorld(spaceBase, "space", T0);
  const sp = forked();
  sp.moonRocks = s.moonRocks;
  enterWorld(sp, "space", T0);
  assert.equal(moonIncomeMult(sp), 1);
  assert.equal(moonSpeedMult(sp), 1);
  assert.equal(empireFactors(sp, T0).total, empireFactors(spaceBase, T0).total);
  assert.equal(effectiveCycleMs(sp.biz[0] && { ...sp.biz[0], id: "rockets", cycleMs: 1800 }, sp), effectiveCycleMs({ id: "rockets", cycleMs: 1800 }, spaceBase));
  const parked = forked();
  parked.moonRocks = s.moonRocks;
  assert.equal(empireFactors(parked, T0, { space: true }).total, empireFactors(forked(), T0, { space: true }).total);
});

test("research: the price is the cost less 2% a level; refunds keep the old cost", () => {
  const entry = RESEARCH.find((r) => !r.soon && !r.fixedCost && r.rd > 0);
  const s = forked();
  assert.equal(researchPrice(s, entry), researchCost(entry));
  s.moonRocks = { have: 0, earned: 0, spent: 0, run: 0, levels: { research: 20 } };
  assert.equal(researchPrice(s, entry), Math.round(researchCost(entry) * 0.6));
  s.data = researchPrice(s, entry);
  s.techDone = RESEARCH.filter((r) => r.year < entry.year).map((r) => r.id);
  if (canStartResearch(s, entry.id)) {
    startResearch(s, entry.id);
    assert.equal(s.data, 0, "charged the discounted price");
  }
});
