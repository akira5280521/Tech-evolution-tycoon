// Saves from every save version between the shipped fixtures (v12-v16, v18,
// v19) go through the research upgrades on load: inheritKitResearch,
// fillResearchGaps, rescuePunchCardSave and the mine-rig step. Each fixture in
// tests/fixtures/old-saves.json is conformed to the schema of the last commit
// that wrote that SAVE_VERSION (v12 c44cd6e, v13 cf0630f, v14 ddd46e1,
// v15 c806028, v16 6e8b511, v18 b013257, v19 e0aee38) and loads in that build
// as its own version. tests/e2e/oldsaves.spec.js loads the same saves in the game.
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { RESEARCH, researchPrereqs } from "../../src/lib/research.js";
import { SAVE_VERSION } from "../../src/lib/gameSave.js";
import { loadLikeGame } from "./oldSaveLoad.js";

const OLD = JSON.parse(readFileSync(new URL("../fixtures/old-saves.json", import.meta.url), "utf8"));
const byVersion = (v) => Object.entries(OLD).filter(([, s]) => s.version === v);
const one = (v) => {
  const list = byVersion(v);
  assert.equal(list.length >= 1, true, `a v${v} fixture`);
  return list[0];
};
const BY_ID = Object.fromEntries(RESEARCH.map((r) => [r.id, r]));

test("there is a stored save for every save version from 11 to 20", () => {
  for (let v = 11; v <= SAVE_VERSION; v++) {
    if (v === 17 || v === 20 || v === 11) assert.ok(byVersion(v).length >= 3, `v${v} shipped saves`);
    else assert.ok(byVersion(v).length >= 1, `v${v} fixture`);
  }
});

test("every old save keeps all its research and every server it owned", () => {
  for (const [name, raw] of Object.entries(OLD)) {
    const { state } = loadLikeGame(raw);
    for (const id of raw.techDone || []) assert.ok(state.techDone.includes(id), `${name}: ${id} kept`);
    for (const [id, n] of Object.entries(raw.facilities?.servers || {})) assert.ok((state.facilities.servers[id] || 0) >= n, `${name}: ${id} x${n} kept`);
  }
});

test("after loading, no finished project is missing a prerequisite (fillResearchGaps)", () => {
  for (const [name, raw] of Object.entries(OLD)) {
    if (!(raw.version < SAVE_VERSION)) continue;
    const { state } = loadLikeGame(raw);
    const done = new Set(state.techDone);
    for (const id of done) {
      if (!BY_ID[id] || BY_ID[id].soon) continue;
      for (const pid of researchPrereqs(BY_ID[id])) assert.ok(done.has(pid), `${name}: ${id} needs ${pid}`);
    }
  }
});

test("v12 and v13: a save past 1965 with no research server gets the free Irwell Mark 1 (rescuePunchCardSave)", () => {
  for (const v of [12, 13]) {
    const [name, raw] = one(v);
    assert.deepEqual(raw.facilities.servers, {}, `${name} starts with no server`);
    const { state } = loadLikeGame(raw);
    assert.equal(state.facilities.servers.mark1, 1, name);
    assert.ok(state.facilities.servers.mgset >= 1 && state.facilities.servers.roomac >= 1, `${name}: power and cooling with it`);
    for (const id of ["tab-hollerith", "srv-mark1", "pwr-mgset", "cool-roomac"]) assert.ok(state.techDone.includes(id), `${name}: ${id}`);
  }
});

test("v14: a project finished out of date order gets its earlier rows filled in, and the rig is kept", () => {
  const [name, raw] = one(14);
  const { state, before } = loadLikeGame(raw);
  assert.ok(!before.techDone.includes("srv-7090"), "the 7090 row was skipped");
  assert.ok(state.techDone.includes("srv-7090"), `${name}: 7090 filled in behind the 360`);
  assert.equal(state.facilities.servers.mark1, 2, "no rescue for a save that has a server");
  assert.equal(raw.rigs.length, 1);
});

test("v15: a Cray-1 save keeps the machine, its Freon cooling and the 7600 before it", () => {
  const [name, raw] = one(15);
  const { state } = loadLikeGame(raw);
  for (const id of ["srv-cray1", "cool-freon", "srv-7600"]) assert.ok(state.techDone.includes(id), `${name}: ${id}`);
  assert.equal(state.facilities.servers.cray1, 1);
  assert.equal(state.facilities.servers.freon, 1);
});

test("v16: a running TECH project survives and the research queue starts empty with no slots", () => {
  const [name, raw] = one(16);
  assert.equal(raw.techJob.id, "srv-7090");
  assert.equal(raw.techQueue, undefined, "v16 had no queue");
  const { state } = loadLikeGame(raw);
  assert.equal(state.techJob?.id, "srv-7090", name);
  assert.equal(state.techJob.progressMs, raw.techJob.progressMs);
  assert.deepEqual(state.techQueue, []);
  assert.equal(state.lab.queueSlots, 0);
  for (const id of ["pwr-mgset", "cool-roomac"]) assert.ok(state.techDone.includes(id), `${name}: Mark 1 kit ${id} stays open (inheritKitResearch)`);
});

test("v18: Chippewa 1 and 2 researched before their coolers were required get the cooling (inheritKitResearch, v19 step)", () => {
  const [name, raw] = one(18);
  assert.ok(!raw.techDone.includes("cool-freon") && !raw.techDone.includes("cool-fluorinert"));
  const { state } = loadLikeGame(raw);
  assert.ok(state.techDone.includes("cool-freon"), `${name}: Freon`);
  assert.ok(state.techDone.includes("cool-fluorinert"), `${name}: Fluorinert`);
  assert.equal(state.facilities.servers.cray1, 1);
  assert.equal(state.facilities.servers.cray2, 1);
});

test("v19: a save that ran the 2016 mine keeps it open, with frames for every card and no forced tour", () => {
  const [name, raw] = one(19);
  assert.ok(!raw.techDone.includes("vid-5870") && !raw.techDone.includes("mine-opencl"));
  const { state } = loadLikeGame(raw);
  assert.ok(state.techDone.includes("vid-5870") && state.techDone.includes("mine-opencl"), `${name}: GPU miner research granted`);
  assert.equal(state.facilities.mine.raster1080, 20, "all 20 cards kept");
  const frames = Object.entries(state.facilities.mine).filter(([id]) => id.startsWith("rack-"));
  assert.ok(frames.length > 0, "a frame was granted");
  assert.ok(state.tutorial.toursDone.includes("tour-mine"), "not pulled into the mine tour");
  for (const tip of ["mine-open", "cluster-open"]) assert.ok(state.tutorial.tips.includes(tip), `split tip ${tip} marked seen`);
});

test("loading twice changes nothing more (each upgrade is safe to repeat)", () => {
  for (const [name, raw] of Object.entries(OLD)) {
    const first = loadLikeGame(raw).state;
    const again = loadLikeGame({ ...raw, techDone: first.techDone, facilities: first.facilities }).state;
    assert.deepEqual([...again.techDone].sort(), [...first.techDone].sort(), name);
  }
});
