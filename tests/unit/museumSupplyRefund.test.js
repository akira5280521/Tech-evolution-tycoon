// Andrew, Dec 16, 2026, 1:25 PM CT: old saves that researched the three 1970s
// supplies (now Museum-only) get that R&D back, once. Fixtures are read only.
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { MUSEUM_SUPPLY_RESEARCH, refundMuseumSupplyResearch, researchCost } from "../../src/lib/research.js";
import { loadLikeGame } from "./oldSaveLoad.js";

const TESTER = JSON.parse(readFileSync(new URL("../fixtures/tester-1977.json", import.meta.url), "utf8"));
const OLD = JSON.parse(readFileSync(new URL("../fixtures/old-saves.json", import.meta.url), "utf8"));
const clone = (x) => JSON.parse(JSON.stringify(x));
const IDS = ["pwr-altair", "pwr-holt", "pwr-trs80"];

test("the refund is the R&D each supply research charged: 30, 44, 44", () => {
  assert.equal(researchCost(MUSEUM_SUPPLY_RESEARCH["pwr-altair"]), 30);
  assert.equal(researchCost(MUSEUM_SUPPLY_RESEARCH["pwr-holt"]), 44);
  assert.equal(researchCost(MUSEUM_SUPPLY_RESEARCH["pwr-trs80"]), 44);
});

test("1, 2 or 3 researched supplies refund exactly their cost", () => {
  const base = clone(TESTER);
  base.techDone = base.techDone.filter((id) => !IDS.includes(id));
  const plain = loadLikeGame(base).state;
  const want = { 1: 30, 2: 74, 3: 118 };
  for (const n of [1, 2, 3]) {
    const save = clone(base);
    save.techDone = [...save.techDone, ...IDS.slice(0, n)];
    const { state } = loadLikeGame(save);
    assert.equal(state.data - plain.data, want[n], n + " researched");
    for (const id of IDS) assert.ok(!state.techDone.includes(id), id + " dropped");
    const line = state.news.find((e) => e.id === "museum-supply-refund");
    assert.ok(line && line.text.includes(want[n] + " R&D REFUNDED"), JSON.stringify(line));
  }
});

test("the tester 1977 fixture researched pwr-altair: 30 R&D back, and no second refund on reload", () => {
  assert.ok(TESTER.techDone.includes("pwr-altair"));
  const first = loadLikeGame(TESTER).state;
  const base = clone(TESTER);
  base.techDone = base.techDone.filter((id) => id !== "pwr-altair");
  assert.equal(first.data - loadLikeGame(base).state.data, 30);
  // Save what the game would write, then load it again.
  const saved = { ...clone(TESTER), data: first.data, techDone: first.techDone, news: first.news, techJob: first.techJob, techJob2: first.techJob2 };
  const again = loadLikeGame(saved).state;
  assert.equal(again.data, first.data, "no double refund");
});

test("a supply being researched when the save was written was paid at its start: refunded too", () => {
  const base = clone(TESTER);
  base.techDone = base.techDone.filter((id) => !IDS.includes(id));
  const plain = loadLikeGame(base).state;
  const save = clone(base);
  save.techJob = { id: "pwr-holt", progressMs: 5000, durationMs: 20000 };
  const { state } = loadLikeGame(save);
  assert.equal(state.data - plain.data, 44);
  assert.equal(state.techJob, null);
});

test("saves without the three supplies load unchanged", () => {
  for (const [name, save] of Object.entries(OLD)) {
    const raw = [...(save.techDone || []), save.techJob?.id, save.techJob2?.id];
    if (raw.some((id) => IDS.includes(id))) continue;
    const state = { data: 500, techDone: ["pwr-switch"], techQueue: [], news: [] };
    const before = JSON.stringify(state);
    assert.equal(refundMuseumSupplyResearch(state, save), 0, name);
    assert.equal(JSON.stringify(state), before, name);
  }
  const s = { data: 10, techDone: [], news: [] };
  assert.equal(refundMuseumSupplyResearch(s, null), 0);
  assert.equal(s.data, 10);
});

test("a queued supply was not paid yet, so it is dropped without a refund", () => {
  const state = { data: 10, techDone: [], techQueue: ["pwr-trs80", "pwr-at"], news: [] };
  assert.equal(refundMuseumSupplyResearch(state, { techDone: [], techQueue: ["pwr-trs80", "pwr-at"] }), 0);
  assert.deepEqual(state.techQueue, ["pwr-at"]);
  assert.equal(state.data, 10);
});
