// Space Age Stage 3 C1 (Andrew, Dec 20, 2026): Earth-only content reads
// Earth's rows and run wherever they sit. With Space on screen every guarded
// reader gives the same answer as with Earth on screen.
import { test } from "node:test";
import assert from "node:assert/strict";
import { BUSINESSES, eraNeeds, eraOpen, frontierEra, nextMove, reachedEraLabel, shortMaterial } from "../../src/lib/gameConfig.js";
import { playerYear } from "../../src/lib/eraYear.js";
import { currentGoal, settleGoals } from "../../src/lib/goals.js";
import { currentTip } from "../../src/lib/tips.js";
import { ownedAnniversaries } from "../../src/lib/anniversaries.js";
import { supplyAlerts, rowSection } from "../../src/lib/sections.js";
import { hqExpansions } from "../../src/lib/hqFloors.js";
import { facilityUnlocked } from "../../src/lib/facilities.js";
import { eraReachedIndex, settleCareerEarnings } from "../../src/lib/records.js";
import { screenHint } from "../../src/lib/screenHint.js";
import { nextGoal } from "../../src/lib/nextGoal.js";
import { readyKeys } from "../../src/lib/ready.js";
import { itemInfo } from "../../src/lib/itemInfo.js";
import { partOwned } from "../../src/lib/rooms/roomConditions.js";
import { noteContractProgress } from "../../src/lib/contracts.js";
import { freshState } from "../../src/lib/playState.js";
import { creditAmount } from "../../src/lib/empire.js";
import { earthBiz, earthLifetime, ensureSpace, spaceOnScreen, switchWorld } from "../../src/lib/world.js";

// An Earth run in the 1970s, with managers, cash and a fork behind it.
function earthRun() {
  const s = freshState(0);
  s.singularities = 1;
  s.cash = 5e9;
  s.lifetime = 8e12;
  s.careerEarnings = 9e12;
  BUSINESSES.forEach((cfg, i) => {
    if (i < 8) Object.assign(s.biz[i], { owned: 40 - i * 3, manager: true });
  });
  ensureSpace(s);
  Object.assign(s.worlds.space.biz[0], { owned: 300, manager: true });
  Object.assign(s.worlds.space.biz[1], { owned: 120, manager: true });
  s.worlds.space.cash = 1;
  s.worlds.space.lifetime = 2;
  return s;
}

function onSpace() {
  const s = earthRun();
  assert.equal(switchWorld(s, "space"), true);
  assert.equal(spaceOnScreen(s), true);
  return s;
}

const READERS = {
  playerYear: (s) => playerYear(s),
  reachedEraLabel: (s) => reachedEraLabel(s),
  eraOpen: (s) => BUSINESSES.map((_, i) => eraOpen(s, i)),
  frontierEra: (s) => frontierEra(s),
  eraNeeds: (s) => BUSINESSES.map((_, i) => (i > 0 ? eraNeeds(s, i) : null)),
  shortMaterial: (s) => shortMaterial(s),
  nextMove: (s) => nextMove(s),
  currentTip: (s) => currentTip(s)?.id ?? null,
  anniversaries: (s) => ownedAnniversaries(s, Date.UTC(2026, 5, 1)),
  sections: (s) => BUSINESSES.map((_, i) => rowSection(s, i)),
  supplyAlerts: (s) => supplyAlerts(s),
  hqExpansions: (s) => hqExpansions(s),
  facilityUnlocked: (s) => ["servers", "bench", "mine", "cluster"].map((id) => facilityUnlocked(s, id)),
  eraReachedIndex: (s) => eraReachedIndex(s),
  screenHint: (s) => ["game", "boost", "rigs", "tech", "hq"].map((p) => screenHint(s, p)),
  readyKeys: (s) => readyKeys(s),
  itemInfo: (s) => BUSINESSES.slice(0, 10).map((cfg) => JSON.stringify(itemInfo("business", cfg.id, s) || null)),
  partOwned: (s) => ["tubes", "transistors", "cpu"].map((id) => partOwned(s, id)),
};

for (const [name, read] of Object.entries(READERS)) {
  test(`${name}: the same with Space on screen as with Earth`, () => {
    const earth = earthRun();
    const space = onSpace();
    let a;
    let b;
    try {
      a = read(earth);
      b = read(space);
    } catch (err) {
      assert.fail(`${name} threw: ${err.message}`);
    }
    assert.deepEqual(b, a);
  });
}

// achievements.js (badges) imports through the "@/" alias, which node:test
// can't load; its three reads are the same earthBiz swap as the rest.

test("earthBiz and earthLifetime find Earth's run wherever it sits", () => {
  const earth = earthRun();
  const space = onSpace();
  assert.equal(earthBiz(earth), earth.biz);
  assert.deepEqual(earthBiz(space), earth.biz);
  assert.equal(earthBiz(space).length, BUSINESSES.length);
  assert.equal(earthLifetime(space), 8e12);
  assert.deepEqual(earthBiz({}), []);
  assert.deepEqual(earthBiz({ activeWorld: "space" }), []);
});

test("the company year doesn't move to Space's rows", () => {
  const space = onSpace();
  assert.ok(playerYear(space) < 1980, `${playerYear(space)}`);
  assert.equal(playerYear(space), playerYear(earthRun()));
});

test("Space earnings aren't career earnings and never count for an Earth challenge", () => {
  const space = onSpace();
  space.challenge = { id: "speed", startedAt: 0, earnings: 0, goal: 1e30 };
  const career = space.careerEarnings;
  creditAmount(space, 1000, 1);
  assert.equal(space.cash, 1001);
  assert.equal(space.lifetime, 1002);
  assert.equal(space.careerEarnings, career);
  assert.equal(space.challenge.earnings, 0);
  settleCareerEarnings(space);
  assert.equal(space.careerEarnings, career, "the career floor uses Earth's run");
  const earth = earthRun();
  creditAmount(earth, 1000, 1);
  assert.equal(earth.careerEarnings, 9e12 + 1000);
});

// C2 (Dec 20, 2026): Earth's goal chips hide on the Space screen, so the two
// goal readers no longer match Earth there; they answer null instead.
test("Earth's goal and next-goal lines hide while Space is on screen, and come back on Earth", () => {
  const earth = earthRun();
  const space = onSpace();
  assert.notEqual(currentGoal(earth), null);
  assert.equal(currentGoal(space), null);
  assert.equal(nextGoal(space), null);
  switchWorld(space, "earth");
  assert.deepEqual(currentGoal(space), currentGoal(earth));
  assert.deepEqual(nextGoal(space), nextGoal(earth));
});

test("goals and contracts wait while Space is on screen", () => {
  const space = onSpace();
  const before = JSON.stringify(space.goalsDone);
  assert.deepEqual(settleGoals(space, { pay: true }), { reward: 0 });
  assert.equal(JSON.stringify(space.goalsDone), before);
  space.contract = { id: "x", status: "active", progress: 0 };
  noteContractProgress(space, 0, 10, 300);
  assert.equal(space.contract.progress, 0);
});

// Space Age E1 (Andrew, Dec 20, 2026): the P0 fixes from the Space audit.

test("Space rows never earn Earth era or master badges, here or on an old save", async () => {
  const { collectBadges, legacyBadgeIds } = await import("../../src/lib/empire.js");
  const fresh = freshState(0);
  fresh.singularities = 1;
  ensureSpace(fresh);
  fresh.worlds.space.biz.forEach((st) => Object.assign(st, { owned: 5000, manager: true }));
  assert.equal(switchWorld(fresh, "space"), true);
  fresh.badgesEarned = [];
  collectBadges(fresh);
  const era = (fresh.badgesEarned || []).filter((id) => id.startsWith("era-") || id.startsWith("master-"));
  assert.deepEqual(era.filter((id) => id !== `era-${BUSINESSES[0].id}`), [], `Space rows earned ${era.join(", ")}`);
  assert.deepEqual(legacyBadgeIds(fresh).filter((id) => id.startsWith("era-") && id !== `era-${BUSINESSES[0].id}`), []);
  // The same Earth run earns the same badges with either world on screen.
  const earth = earthRun();
  const space = onSpace();
  earth.badgesEarned = [];
  space.badgesEarned = [];
  collectBadges(earth);
  collectBadges(space);
  assert.deepEqual([...space.badgesEarned].sort(), [...earth.badgesEarned].sort());
  assert.deepEqual(legacyBadgeIds(space), legacyBadgeIds(earth));
});

test("the news era is Earth's furthest era with Space on screen", async () => {
  const { currentEraIndex } = await import("../../src/lib/empire.js");
  assert.equal(currentEraIndex(onSpace()), currentEraIndex(earthRun()));
  const fresh = freshState(0);
  fresh.singularities = 1;
  ensureSpace(fresh);
  fresh.worlds.space.biz.forEach((st) => Object.assign(st, { owned: 10 }));
  switchWorld(fresh, "space");
  assert.equal(currentEraIndex(fresh), 0);
});

test("HQ and warehouse buys charge Earth cash, and sales pay it, whichever world is on screen", async () => {
  const { buyStorage, sellMaterial, storageCost } = await import("../../src/lib/empire.js");
  const { earthCash, canSpendEarthCash, spendEarthCash, addEarthCash } = await import("../../src/lib/world.js");
  const space = onSpace();
  space.cash = 1;
  assert.equal(earthCash(space), 5e9);
  assert.equal(canSpendEarthCash(space, 4e9), true);
  assert.equal(canSpendEarthCash(space, 6e9), false);
  assert.equal(spendEarthCash(space, 6e9), false);
  assert.equal(spendEarthCash(space, 1e9), true);
  assert.equal(space.worlds.earth.cash, 4e9);
  assert.equal(space.cash, 1, "Space cash is untouched");
  assert.equal(addEarthCash(space, 5e8), 5e8);
  assert.equal(space.worlds.earth.cash, 4.5e9);
  // Earth on screen: the same helpers act on the live wallet.
  const earth = earthRun();
  assert.equal(spendEarthCash(earth, 1e9), true);
  assert.equal(earth.cash, 4e9);
  // The warehouse: storage is paid from Earth, material sales pay Earth.
  const key = "wood";
  const s2 = onSpace();
  s2.cash = 1e30;
  const cost = storageCost(s2, key);
  assert.ok(cost > 0 && cost <= 5e9, `${cost}`);
  assert.equal(buyStorage(s2, key), true);
  assert.equal(s2.cash, 1e30, "Space cash never pays for storage");
  assert.equal(s2.worlds.earth.cash, 5e9 - cost);
  const s3 = onSpace();
  s3.supply = { ...(s3.supply || {}), [key]: 50 };
  s3.cash = 7;
  const got = sellMaterial(s3, key, 10, 0);
  assert.equal(s3.cash, 7, "sales don't land in Space cash");
  assert.ok(got > 0);
  assert.equal(s3.worlds.earth.cash, 5e9 + got);
});

test("a part bought from the Space screen is paid with Earth cash", async () => {
  const { purchasePart, STARTER_PART_ID } = await import("../../src/lib/facilities.js");
  const space = onSpace();
  space.cash = 0;
  space.supply = { ...(space.supply || {}), wood: 100, paper: 100 };
  const out = purchasePart(space, "servers", STARTER_PART_ID, 0);
  assert.equal(out.ok, true, JSON.stringify(out));
  assert.equal(space.cash, 0);
  assert.ok(space.worlds.earth.cash < 5e9);
  // Space rich, Earth broke: no buy.
  const broke = onSpace();
  broke.worlds.earth.cash = 0;
  broke.supply = { ...(broke.supply || {}), wood: 100, paper: 100 };
  broke.cash = 1e30;
  assert.equal(purchasePart(broke, "servers", STARTER_PART_ID, 0).ok, false);
  assert.equal(broke.cash, 1e30);
});

test("the welcome-back report gets the parked Space pay and its Moon Rocks", async () => {
  const { payParked, spaceAwayBlock } = await import("../../src/lib/world.js");
  const s = earthRun();
  s.worlds.space.paidTo = 1_000;
  const report = {};
  const now = 1_000 + 4 * 3600e3;
  const total = payParked(s, now, report);
  assert.ok(report.space, "space entry");
  assert.ok(report.space.paid > 0);
  assert.equal(report.space.ms, 4 * 3600e3);
  assert.ok(total >= report.space.paid);
  assert.equal(report.space.rocks, s.moonRocks?.earned || 0);
  assert.equal(s.worlds.space.paidTo, now);
  assert.equal(spaceAwayBlock(0, 1000, 0), null);
  assert.deepEqual(spaceAwayBlock(12, 1000, 2.7), { paid: 12, ms: 1000, rocks: 2 });
  assert.deepEqual(spaceAwayBlock(NaN, -5, 3), { paid: 0, ms: 0, rocks: 3 });
  // Earth parked: its replay comes back in report.earth.
  const sp = onSpace();
  sp.worlds.earth.paidTo = 1_000;
  const r2 = {};
  payParked(sp, 1_000 + 2 * 3600e3, r2);
  assert.equal(r2.earth.ms, 2 * 3600e3);
  assert.ok(Array.isArray(r2.earth.rows));
  assert.equal(spaceOnScreen(sp), true, "back on Space after the Earth replay");
});

// Space Age E2 (Andrew, Dec 21, 2026): UI quick wins.

test("parkedOwed: Space parked is exact and pays nothing; Earth parked is an estimate", async () => {
  const { parkedOwed, enterWorld } = await import("../../src/lib/world.js");
  const s = earthRun();
  s.worlds.space.paidTo = 1_000;
  const before = JSON.stringify(s.worlds.space);
  const owed = parkedOwed(s, 1_000 + 3600e3);
  assert.equal(owed.id, "space");
  assert.equal(owed.exact, true);
  assert.equal(owed.ms, 3600e3);
  assert.ok(owed.amount > 0);
  assert.equal(JSON.stringify(s.worlds.space), before, "nothing paid or moved");
  // The switch then pays exactly that.
  const cash = s.worlds.space.cash;
  const out = enterWorld(s, "space", 1_000 + 3600e3);
  assert.ok(Math.abs(out.paid - owed.amount) <= owed.amount * 1e-9);
  assert.ok(Math.abs(s.cash - cash - owed.amount) <= owed.amount * 1e-9);
  // Earth parked: an estimate, nothing paid.
  s.worlds.earth.paidTo = 1_000 + 3600e3;
  const earthBefore = JSON.stringify(s.worlds.earth);
  const e = parkedOwed(s, 1_000 + 2 * 3600e3);
  assert.equal(e.id, "earth");
  assert.equal(e.exact, false);
  assert.ok(e.amount > 0);
  assert.equal(JSON.stringify(s.worlds.earth), earthBefore);
  assert.equal(spaceOnScreen(s), true);
  // Nothing parked yet / no Space world.
  assert.equal(parkedOwed(freshState(0), 5), null);
  const just = earthRun();
  just.worlds.space.paidTo = 9_000;
  assert.deepEqual(parkedOwed(just, 9_000), { id: "space", amount: 0, ms: 0, exact: true });
});

test("coming back to Earth gives overdue dilemma, bubble and windfall a 60 s grace", async () => {
  const { enterWorld, graceEarthEvents, RETURN_GRACE_MS } = await import("../../src/lib/world.js");
  assert.equal(RETURN_GRACE_MS, 60_000);
  const s = onSpace();
  const now = 10 * 3600e3;
  s.worlds.earth.paidTo = now - 60_000;
  s.nextDilemmaAt = now - 5 * 60_000;
  s.nextBubbleAt = now + 20_000;
  s.nextWindfallAt = now + 10 * 60_000;
  enterWorld(s, "earth", now);
  assert.equal(spaceOnScreen(s), false);
  assert.equal(s.nextDilemmaAt, now + 60_000);
  assert.equal(s.nextBubbleAt, now + 60_000);
  assert.equal(s.nextWindfallAt, now + 10 * 60_000, "later ones keep their time");
  // Unset clocks (0) stay unset; going to Space adds no grace.
  const t = { nextDilemmaAt: 0, nextBubbleAt: undefined, nextWindfallAt: 5 };
  graceEarthEvents(t, 100);
  assert.deepEqual(t, { nextDilemmaAt: 0, nextBubbleAt: undefined, nextWindfallAt: 60_100 });
  const e = earthRun();
  e.worlds.space.paidTo = now;
  e.nextDilemmaAt = now - 1;
  enterWorld(e, "space", now);
  assert.equal(e.nextDilemmaAt, now - 1);
});

test("Space managers never count for Earth's manager stat", async () => {
  const { countManagers, ensureManagersHired } = await import("../../src/lib/empire.js");
  const earth = earthRun();
  const space = onSpace();
  assert.equal(countManagers(space), countManagers(earth));
  assert.equal(countManagers(earth), 8);
  const fresh = freshState(0);
  fresh.singularities = 1;
  ensureSpace(fresh);
  fresh.worlds.space.biz.forEach((st) => Object.assign(st, { owned: 1, manager: true }));
  switchWorld(fresh, "space");
  fresh.managersHired = 0;
  ensureManagersHired(fresh);
  assert.equal(fresh.managersHired, 0);
});
