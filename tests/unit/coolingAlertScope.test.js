// Tester clip, Dec 5, 2026 (0.0.33, Dec 2022 save, 81 loops short of 128):
// the alert read 4 MW for 6.33 MW while the HEAT bar read 8.96 / 10.9 MW, and
// the loop's shop card said "There are no more parts to power or cool it"
// although the alert asked for one more.
import { test } from "node:test";
import assert from "node:assert/strict";
import { BUSINESSES } from "../../src/lib/gameConfig.js";
import { ERA_YEAR } from "../../src/lib/eraYear.js";
import { PARTS, coolPick, lockedBetterCool, partCost, plantShort, roomSupplyShortfall, supportPlan, unitPlan } from "../../src/lib/facilities.js";
import { RESEARCH } from "../../src/lib/research.js";
import { partValue } from "../../src/lib/plantValue.js";
import { roomStatus } from "../../src/lib/roomStatus.js";
import { fmtKw } from "../../src/lib/machineSpecs.js";

const part = (id) => PARTS.find((p) => p.id === id);
const bar = (s, id) => s.bars.find((b) => b.id === id);

// A save at a real year, with every project done except the ones named.
function save(year, servers, { without = [], extra = {} } = {}) {
  const biz = BUSINESSES.map((b) => ({ owned: ERA_YEAR[b.id] && ERA_YEAR[b.id] <= year ? 1 : 0 }));
  const techDone = RESEARCH.filter((r) => !without.includes(r.id)).map((r) => r.id);
  return { biz, techDone, cash: 1e30, supply: { copper: 1e6 }, facilities: { servers }, ...extra };
}

// 16 Chippewa EX + 16 T3E: 128 units of chilled water; plenty of power and disk.
const ROOM = { crayex: 16, t3e: 16, mgset: 200, flasharray: 3 };
const water = (loops) => ({ ...ROOM, chiller: loops });

test("fix 1: a loop that still helps is valued on its own, never 'no more parts', past 16 buys", () => {
  const s = save(2022, water(81), { without: ["cool-cdu"] });
  assert.equal(supportPlan(s, "servers", "chiller"), null, "47 units short: no 16-buy plan exists (the old dead end)");
  assert.ok(unitPlan(s, "servers", "chiller"), "one unit can still go in");
  const v = partValue(s, "servers", "chiller", 0);
  assert.equal(v.why, null, "no false 'nothing left' line");
  assert.equal(v.alone, true);
  assert.ok(v.added > 0, "one more loop makes the chilled-water machines run faster");
  assert.equal(v.cost, partCost(part("chiller"), 81), "priced as the single loop");
  assert.deepEqual(v.extras, []);
  assert.equal(v.more, 46, "the room still lacks 46 units after this one");
});

// Tester, Dec 6, 2026: while the room is short, a card is valued as one more
// unit, never the whole room's fix (every card showed the same $118M bundle).
test("fix 1: a short room values one more unit even when a plan fits in 16 buys", () => {
  const s = save(2022, water(112), { without: ["cool-cdu"] });
  const v = partValue(s, "servers", "chiller", 0);
  assert.equal(v.alone, true);
  assert.equal(v.why, null);
  assert.ok(v.added > 0);
  assert.deepEqual(v.extras, [], "no bundle of other parts");
  assert.equal(v.cost, partCost(part("chiller"), 112), "priced as the single loop");
});

test("fix 1: power and cooling past the plan limit are valued the same way", () => {
  // 16 EX need 80 power units; 20 sets is 60 short.
  const s = save(2022, { crayex: 16, chiller: 200, flasharray: 3, mgset: 20 }, { without: ["cool-cdu"] });
  const v = partValue(s, "servers", "mgset", 0);
  assert.equal(v.why === null || /^One more adds nothing/.test(v.why), true, v.why);
  assert.notEqual(v.why, "There are no more parts to power or cool it.");
});

test("fix 1: one unit that adds nothing yet says what comes first", () => {
  // Power is the first shortage, so one more loop does nothing alone.
  const s = save(2022, { crayex: 16, t3e: 16, chiller: 81, mgset: 20, flasharray: 3 }, { without: ["cool-cdu"] });
  assert.equal(plantShort(s, "servers").kind, "power");
  const v = partValue(s, "servers", "chiller", 0);
  assert.equal(v.alone, true);
  assert.equal(v.added, 0);
  assert.match(v.why, /^One more adds nothing yet: the room is short of power first\.$/);
});

test("fix 1: the shortfall helper counts what the part's own pool lacks", () => {
  assert.equal(roomSupplyShortfall(water(81), part("chiller")), 47);
  assert.equal(roomSupplyShortfall(water(81), part("cdu")), 10, "five units each: ceil(47/5)");
  assert.equal(roomSupplyShortfall(water(128), part("chiller")), 0);
  assert.equal(roomSupplyShortfall(water(81), part("mgset")), 0, "power is covered here");
  assert.equal(roomSupplyShortfall(water(81), part("towerT4")), 0, "not a room supply part");
});

test("fix 2: while chilled water is short, the COOLING bar is that pool, the same numbers as the alert", () => {
  // Air racks with a lot of spare cooling and a room air unit sit beside it.
  const servers = { ...water(81), z16: 2, roomac: 4, r710: 3, dlc: 20 };
  const s = roomStatus(save(2022, servers, { without: ["cool-cdu"] }), "servers");
  const heat = bar(s, "cooling");
  assert.equal(heat.bad, true);
  const pair = heat.alert.match(/\(([^)]*) for ([^)]*) of heat\)/);
  assert.ok(pair, heat.alert);
  assert.equal(heat.text, `${pair[1]} / ${pair[2]} chilled-water`, "bar text = the alert's made / needed, naming the pool");
  assert.equal(heat.text, `${fmtKw(heat.made)} / ${fmtKw(heat.need)} chilled-water`);
  // 16 EX at 390 kW + 16 T3E at 4.75 kW: 6.316 MW of chilled-water heat only.
  assert.equal(heat.need, 16 * 390 + 16 * 4.75);
  assert.ok(heat.made < heat.need && heat.fill < heat.mark, "red, and the fill ends left of the marker");
  const total = bar(roomStatus(save(2022, { ...servers, chiller: 200 }, { without: ["cool-cdu"] }), "servers"), "cooling");
  assert.ok(total.need > heat.need, "once covered, the bar is the whole room again (it includes the air machines)");
  assert.equal(total.bad, false);
});

test("fix 3: no CHx650 research and loops dearer than a unit: the alert points at the TECH row", () => {
  const s = save(2022, water(81), { without: ["cool-cdu"] });
  const heat = bar(roomStatus(s, "servers"), "cooling");
  assert.match(heat.alert, /^Chilled-water cooling short in the machine room \(4 MW for 6\.32 MW of heat\): research Coolant distribution unit in TECH for the Glacier Works CHx650 coolant unit, which cools as much as 5 chilled-water loops$/);
  assert.deepEqual(heat.fix, { facilityId: "servers", partId: "cdu", kind: "cool", techId: "cool-cdu" });
  assert.doesNotMatch(heat.alert, /add a Chilled-water loop/);
});

test("fix 3: once researched, the alert names the CHx650 itself and opens its shop row", () => {
  const s = save(2022, water(81));
  const heat = bar(roomStatus(s, "servers"), "cooling");
  assert.match(heat.alert, /: add a Glacier Works CHx650 coolant unit$/);
  assert.equal(heat.fix.partId, "cdu");
  assert.equal(heat.fix.techId, undefined);
});

test("fix 3: while it is being researched the alert says so", () => {
  const s = save(2022, water(81), { without: ["cool-cdu"], extra: { techJob: { id: "cool-cdu" } } });
  const heat = bar(roomStatus(s, "servers"), "cooling");
  assert.match(heat.alert, /Coolant distribution unit is on its way in TECH for the Glacier Works CHx650/);
  assert.equal(heat.fix.techId, "cool-cdu");
});

test("fix 3: cheap loops, an earlier year or a locked prerequisite keep the plain 'add a loop'", () => {
  // 20 loops cost far less than a $50B unit.
  const cheap = bar(roomStatus(save(2022, { crayex: 1, mgset: 20, chiller: 2, flasharray: 1 }, { without: ["cool-cdu"] }), "servers"), "cooling");
  assert.match(cheap.alert, /: add a Chilled-water loop$/);
  assert.equal(cheap.fix.techId, undefined);
  // The CHx650 is a 2015 part: a 2012 company has no TECH row for it yet.
  const early = save(2012, { xc30: 16, mgset: 200, chiller: 30, flasharray: 3 }, { without: ["cool-cdu"] });
  assert.equal(lockedBetterCool(early, { kind: "cool", group: "room", coolant: "water" }, coolPick(early, "room", "water"), () => true), null);
  assert.doesNotMatch(bar(roomStatus(early, "servers"), "cooling").alert, /TECH/);
  // Without the chilled-water project done the TECH row can't start yet.
  const noChiller = save(2022, { crayex: 4, mgset: 60, flasharray: 1 }, { without: ["cool-cdu", "cool-chiller"] });
  assert.doesNotMatch(bar(roomStatus(noChiller, "servers"), "cooling").alert || "", /Coolant distribution unit/);
});

test("fix 4: How to Play and the tutorial describe the pool-scoped HEAT bar, the TECH pointer and the shop card", async () => {
  const { HOWTO_GUIDES } = await import("../../src/lib/howto.js");
  const { TUTORIAL_STEPS, tourSteps } = await import("../../src/lib/tutorial.js");
  const guide = HOWTO_GUIDES.flatMap((g) => g.lines).find((line) => line.startsWith("ROOM STATUS, under the room"));
  assert.match(guide, /while one coolant is short/);
  assert.match(guide, /the same two numbers as the red box/);
  assert.match(guide, /which TECH project to research/);
  assert.match(guide, /never that there is nothing left to buy/);
  const step = [...TUTORIAL_STEPS, ...tourSteps()].find((x) => x.id === "servers-status");
  assert.match(step.text, /While one coolant is short, HEAT shows just that coolant/);
  assert.match(step.text, /points you to its TECH project/);
});
