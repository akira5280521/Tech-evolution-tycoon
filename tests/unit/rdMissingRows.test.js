// Five server-room cooling and power parts that used to hide under a
// computer project now have their own TECH rows.
import { test } from "node:test";
import assert from "node:assert/strict";
import { PARTS, partLock, partOpen, purchasePart } from "../../src/lib/facilities.js";
import { RESEARCH, canStartResearch, fillResearchGaps, inheritKitResearch, readTechDone, researchCost, researchItem, researchLock, researchPrereqs, researchSection, researchUnlocks, rescuePunchCardSave } from "../../src/lib/research.js";
import { BUSINESSES } from "../../src/lib/gameConfig.js";

const byPart = (id) => PARTS.find((p) => p.id === id);
const at = (eraId, techDone = []) => ({
  biz: BUSINESSES.map((b, i) => ({ id: b.id, owned: i <= BUSINESSES.findIndex((x) => x.id === eraId) ? 1 : 0 })),
  techDone,
  data: 1e9,
  cash: 1e12,
  facilities: { servers: { tab601: 1 }, bench: {}, mine: {}, cluster: {} },
});

const ROWS = [
  { id: "pwr-mgset", partId: "mgset", tab: "power", year: 1951, month: 2, prereq: null, maxCost: 2, durationMs: 25_000, was: "srv-mark1" },
  { id: "cool-roomac", partId: "roomac", tab: "cooling", year: 1951, month: 2, prereq: null, maxCost: 2, durationMs: 25_000, was: "srv-mark1" },
  { id: "cool-freon", partId: "freon", tab: "cooling", year: 1976, month: 3, prereq: "cool-crac", durationMs: 40_000, was: "srv-cray1" },
  { id: "cool-fluorinert", partId: "fluorinert", tab: "cooling", year: 1985, month: 5, prereq: "cool-freon", durationMs: 45_000, was: "srv-cray2" },
  { id: "cool-chiller", partId: "chiller", tab: "cooling", year: 1988, month: 2, prereq: "cool-fluorinert", durationMs: 50_000, was: "srv-ymp" },
];

test("each of the five kit parts has its own TECH row and stays a single existing part", () => {
  for (const row of ROWS) {
    const entry = researchItem(row.id);
    const part = byPart(row.partId);
    assert.ok(entry, row.id);
    assert.ok(part, row.partId);
    assert.equal(entry.tab, row.tab);
    assert.equal(entry.year, row.year);
    assert.equal(entry.month, row.month);
    assert.equal(entry.prereq, row.prereq);
    assert.equal(entry.durationMs, row.durationMs);
    assert.equal(researchSection(entry, "room"), true, `${row.id} is a server-room project`);
    assert.equal(researchSection(entry, "home"), false, `${row.id} stays out of Home PC`);
    if (row.maxCost != null) assert.ok(researchCost(entry) <= row.maxCost, row.id);
    assert.equal(part.research, row.id);
    const unlocked = researchUnlocks(row.id).map((p) => p.id);
    assert.deepEqual(unlocked, [row.partId], `${row.id} unlocks only ${row.partId}`);
    assert.ok(!researchUnlocks(row.was).some((p) => p.id === row.partId), `${row.was} no longer unlocks ${row.partId}`);
  }
});

test("no TECH row among these five, or the computers they used to hide under, unlocks nothing", () => {
  const ids = [...ROWS.map((r) => r.id), "srv-mark1", "srv-cray1", "srv-cray2", "srv-ymp"];
  for (const id of ids) {
    assert.ok(researchUnlocks(id).length > 0, `${id} would be a dead row`);
  }
});

test("the kit stays locked until its own project is done; the old computer project is not enough", () => {
  const s = at("mainframes");
  for (const row of ROWS.filter((r) => r.year === 1951)) {
    const part = byPart(row.partId);
    assert.match(partLock(s, part) || "", /Research .+ in TECH/);
    assert.equal(partOpen({ ...s, techDone: [row.was] }, part), false);
    assert.equal(purchasePart({ ...s, techDone: [row.was] }, "servers", row.partId).ok, false);
    assert.equal(partOpen({ ...s, techDone: [row.id] }, part), true);
  }
  const later = at(BUSINESSES.at(-1).id);
  for (const row of ROWS.filter((r) => r.year >= 1976)) {
    const part = byPart(row.partId);
    assert.equal(partOpen({ ...later, techDone: [row.was] }, part), false);
    assert.equal(partOpen({ ...later, techDone: [row.id] }, part), true);
  }
});

test("loading a pre-v18 save that already researched the computer keeps the kit open", () => {
  const s = at(BUSINESSES.at(-1).id, ["srv-mark1", "srv-cray1", "srv-cray2", "srv-ymp"]);
  assert.equal(readTechDone(s.techDone).includes("pwr-mgset"), false, "raw techDone does not invent the new ids");
  assert.equal(inheritKitResearch(s), true);
  for (const row of ROWS) assert.ok(s.techDone.includes(row.id), row.id);
  assert.equal(inheritKitResearch(s), false, "idempotent");
  assert.equal(partOpen(s, byPart("mgset")), true);
  assert.equal(partOpen(s, byPart("freon")), true);
  assert.equal(partOpen(s, byPart("fluorinert")), true);
  assert.equal(partOpen(s, byPart("chiller")), true);
});

test("a save that already finished the later power or cooling project gets the new prerequisite", () => {
  const s = at("homepc", ["pwr-ups", "cool-crac"]);
  fillResearchGaps(s);
  assert.ok(s.techDone.includes("pwr-mgset"));
  assert.ok(s.techDone.includes("cool-roomac"));
});

test("rescuing a late punch-card save also researches the Mark 1 kit", () => {
  const s = at("minis");
  s.facilities = { servers: { tab601: 6 }, bench: {}, mine: {}, cluster: {} };
  assert.ok(rescuePunchCardSave(s));
  assert.ok(s.techDone.includes("pwr-mgset") && s.techDone.includes("cool-roomac"));
});

const CHIPPEWA = [
  { id: "srv-cray1", cooling: "cool-freon", previous: "srv-7600", era: "supercomputers" },
  { id: "srv-cray2", cooling: "cool-fluorinert", previous: "srv-xmp", era: "workstations" },
  { id: "srv-ymp", cooling: "cool-chiller", previous: "srv-cray2", era: "laptops" },
];

test("each Chippewa machine requires its matching cooling, after that cooling's date, and the previous computer", () => {
  for (const row of CHIPPEWA) {
    const entry = researchItem(row.id);
    const cooling = researchItem(row.cooling);
    const previous = researchItem(row.previous);
    const prereqs = researchPrereqs(entry);
    assert.ok(prereqs.includes(row.cooling), `${row.id} needs ${row.cooling}`);
    assert.ok(prereqs.includes(row.previous), `${row.id} still needs ${row.previous}`);
    const eKey = entry.year * 12 + entry.month - 1;
    const cKey = cooling.year * 12 + cooling.month - 1;
    assert.ok(cKey <= eKey, `${row.cooling} (${cooling.year}-${cooling.month}) is after ${row.id} (${entry.year}-${entry.month})`);
    const pKey = previous.year * 12 + previous.month - 1;
    assert.ok(pKey <= eKey, `${row.previous} is after ${row.id}`);
  }
});

test("a Chippewa machine stays locked until its cooling is done, even if the previous computer is done", () => {
  for (const row of CHIPPEWA) {
    const s = at(BUSINESSES.at(-1).id, [row.previous]);
    assert.match(researchLock(s, researchItem(row.id)), /first/);
    assert.equal(canStartResearch(s, row.id), false);
    const ready = at(BUSINESSES.at(-1).id, [row.previous, row.cooling]);
    ready.data = 1e9;
    assert.equal(researchLock(ready, researchItem(row.id)), null);
  }
});

test("a save that already finished a Chippewa machine is granted its cooling", () => {
  for (const row of CHIPPEWA) {
    const s = at(BUSINESSES.at(-1).id, [row.id]);
    assert.equal(inheritKitResearch(s), true);
    assert.ok(s.techDone.includes(row.cooling), row.cooling);
    fillResearchGaps(s);
    assert.ok(s.techDone.includes(row.previous), row.previous);
  }
});
