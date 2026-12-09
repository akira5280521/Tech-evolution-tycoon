// HQ building directory and progressive single-floor expansion
// (docs/game-rules.md, Blueprint; owner, Dec 6, 2026).
import { test } from "node:test";
import assert from "node:assert/strict";
import { BUSINESSES } from "../../src/lib/gameConfig.js";
import { FACILITY_UNLOCK } from "../../src/lib/facilities.js";
import { HQ_DIRECTORY, HQ_EXPANSIONS, expansionStatus, hqExpansions, nextExpansion, renovationFlavor, RENOVATION_FLAVOR, FLOOR_FLAVOR, floorFlavor } from "../../src/lib/hqFloors.js";

const upTo = (id) => {
  const last = BUSINESSES.findIndex((b) => b.id === id);
  return BUSINESSES.map((b, i) => ({ id: b.id, owned: i <= last ? 5 : 0 }));
};
const mineDone = ["mine-opencl"];

test("the directory runs 5F to B2, top floor first", () => {
  assert.deepEqual(HQ_DIRECTORY.map((f) => f.floor), ["5F", "4F", "3F", "2F", "1F", "G", "B1", "B2"]);
  assert.deepEqual(HQ_DIRECTORY.map((f) => f.id), ["boost", "plants", "bench", "rd", "game", "lobby", "progress", "storage"]);
});

test("expansions open in history's order: workbench, Crypto wing, AI wing", () => {
  assert.deepEqual(HQ_EXPANSIONS.map((e) => e.facilityId), ["bench", "mine", "cluster"]);
  const year = (e) => BUSINESSES.findIndex((b) => b.id === FACILITY_UNLOCK[e.facilityId]);
  assert.ok(year(HQ_EXPANSIONS[0]) < year(HQ_EXPANSIONS[2]));
});

test("before Home Computers: the workbench is the one next expansion; the wings are hidden", () => {
  const s = { biz: upTo("cpu"), roomsBuilt: ["servers"], stages: [] };
  const list = hqExpansions(s);
  assert.deepEqual(list.map((e) => [e.id, e.status, e.show, e.next]), [
    ["bench", "locked", true, true],
    ["mine", "locked", false, false],
    ["cluster", "locked", false, false],
  ]);
  assert.equal(nextExpansion(s).id, "bench");
});

test("while the workbench renovates it is the only expansion shown", () => {
  const now = Date.now();
  const s = { biz: upTo("homepc"), roomsBuilt: ["servers"], stages: [{ id: "r", kind: "room", facilityId: "bench", partId: null, set: "room", startedAt: now, readyAt: now + 60e3 }] };
  assert.equal(expansionStatus(s, HQ_EXPANSIONS[0]), "renovating");
  assert.deepEqual(hqExpansions(s).filter((e) => e.show).map((e) => e.id), ["bench"]);
});

test("once built, the next one along becomes the expansion, shown from the era before it", () => {
  const s = { biz: upTo("phones"), roomsBuilt: ["servers", "bench"], stages: [] };
  assert.equal(nextExpansion(s).id, "mine");
  assert.deepEqual(hqExpansions(s).filter((e) => e.show).map((e) => [e.id, e.status]), [["bench", "built"], ["mine", "locked"]]);
});

test("a far-future wing stays hidden: no 4F CRYPTO WING in 1977 (tester, Dec 9, 2026)", () => {
  const s = { biz: upTo("homepc"), roomsBuilt: ["servers", "bench"], stages: [] };
  assert.equal(nextExpansion(s).id, "mine");
  assert.deepEqual(hqExpansions(s).filter((e) => e.show).map((e) => e.id), ["bench"]);
  // one era short of Tablets (Smartphones not owned yet): still hidden
  assert.deepEqual(hqExpansions({ ...s, biz: upTo("cloud") }).filter((e) => e.show).map((e) => e.id), ["bench"]);
});

test("an open room is never hidden, even out of order (AI wing before the mine's research)", () => {
  const s = { biz: upTo("ai"), techDone: [], roomsBuilt: ["servers", "bench"], stages: [] };
  const list = hqExpansions(s);
  assert.equal(list.find((e) => e.id === "mine").status, "locked");
  const ai = list.find((e) => e.id === "cluster");
  assert.equal(ai.status, "renovating");
  assert.equal(ai.show, true);
});

test("old saves without roomsBuilt count every open room as built: no renovation reappears", () => {
  const s = { biz: upTo("ai"), techDone: mineDone, stages: [] };
  const list = hqExpansions(s);
  assert.equal(list.find((e) => e.id === "bench").status, "built");
  assert.equal(list.find((e) => e.id === "cluster").status, "built");
});

test("construction news follows the company's decade", () => {
  assert.equal(Object.keys(RENOVATION_FLAVOR).length, 10);
  assert.equal(renovationFlavor(1977), RENOVATION_FLAVOR[1970]);
  assert.equal(renovationFlavor(1890), RENOVATION_FLAVOR[1930]);
  assert.equal(renovationFlavor(2031), RENOVATION_FLAVOR[2020]);
  for (const line of Object.values(RENOVATION_FLAVOR)) assert.ok(line.length > 20 && line.length < 120, line);
});

test("4F and 3F each have a line for every decade they can be seen in", () => {
  for (let d = 1930; d <= 2020; d += 10) assert.ok(FLOOR_FLAVOR.plants[d], `4F ${d}`);
  for (let d = 1970; d <= 2020; d += 10) assert.ok(FLOOR_FLAVOR.bench[d], `3F ${d}`);
});

test("floor lines follow the decade and clamp at both ends", () => {
  assert.equal(floorFlavor("plants", 1957), FLOOR_FLAVOR.plants[1950]);
  assert.equal(floorFlavor("plants", 1901), FLOOR_FLAVOR.plants[1930]);
  assert.equal(floorFlavor("plants", 2041), FLOOR_FLAVOR.plants[2020]);
  assert.equal(floorFlavor("bench", 1965), FLOOR_FLAVOR.bench[1970]);
  assert.equal(floorFlavor("lobby", 1990), null);
});

test("floor lines are short enough for a phone card", () => {
  for (const lines of Object.values(FLOOR_FLAVOR)) for (const l of Object.values(lines)) assert.ok(l.length <= 100, l);
});
