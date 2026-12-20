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
