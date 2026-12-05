// The mine rig room (Andrew, Dec 4, 2026): frames as a research line, card
// capacity, oldest-first fill, the room layout and +N, the rack sheet's
// numbers, the 2010 unlock through GPU miner research, old-save migration,
// DDR3 on the mining board, and the tutorial copy.
import { test } from "node:test";
import assert from "node:assert/strict";
import { BUSINESSES } from "../../src/lib/gameConfig.js";
import {
  PARTS, MINE_CRATE_SLOTS, MINE_FULL_REASON, facilityUnlocked, facilityNeed, fitPart, mineCapacity, mineCards,
  mineRamNeed, migrateMineRigs, nextPurchase, facilityEverUnlocked,
} from "../../src/lib/facilities.js";
import { RESEARCH } from "../../src/lib/research.js";
import { mineLayout, mineSequence, mineFrames, mineBase, rackInfo, MINE_FRAMES } from "../../src/lib/rooms/mineRoom.js";
import { ROOMS } from "../../src/lib/rooms/index.js";
import { FACILITY_TOURS } from "../../src/lib/tutorial.js";
import { HOWTO_GUIDES } from "../../src/lib/howto.js";
import { TIPS } from "../../src/lib/tips.js";
import { existsSync } from "node:fs";
import { PNG } from "./pngSize.mjs";

const part = (id) => PARTS.find((p) => p.id === id);
const upTo = (bizId) => {
  const idx = BUSINESSES.findIndex((b) => b.id === bizId);
  return BUSINESSES.map((b, i) => ({ id: b.id, owned: i <= idx ? 1 : 0 }));
};
const at = (bizId, mine, techDone = ["vid-5870", "mine-opencl"]) => ({ biz: upTo(bizId), techDone, facilities: { mine } });

test("the 2009-2012 cards carry their real specs and reuse the bench research", () => {
  const c5870 = part("artix5870");
  assert.deepEqual([c5870.research, c5870.year, c5870.watts, c5870.vram, c5870.work], ["vid-5870", 2009, 188, 1, 3]);
  assert.deepEqual([part("artix5970").research, part("artix5970").watts, part("artix5970").work], ["vid-5970", 294, 5]);
  assert.deepEqual([part("alder6990").research, part("alder6990").year, part("alder6990").watts, part("alder6990").vram], ["vid-6990", 2011, 375, 4]);
  assert.deepEqual([part("alder7970").research, part("alder7970").year, part("alder7970").watts], ["vid-7970", 2012, 250]);
  assert.equal(c5870.cost, 600_000_000);
  assert.equal(part("artix5970").cost, 800_000_000);
  assert.equal(part("alder6990").cost, 800_000_000);
  assert.equal(part("alder7970").cost, 700_000_000);
  for (const id of ["artix5870", "artix5970", "alder6990", "alder7970"]) assert.deepEqual(part(id).fits, ["mine"], id);
  const r = Object.fromEntries(RESEARCH.map((e) => [e.id, e]));
  assert.equal(r["mine-opencl"].prereq, "vid-5870");
  assert.equal(r["mine-opencl"].year, 2010);
  assert.equal(r["vid-6990"].prereq, "vid-5970");
});

test("the frames are a research line with parody makers on real model numbers", () => {
  const frames = Object.fromEntries(PARTS.filter((p) => p.kind === "frame").map((p) => [p.id, p]));
  assert.deepEqual(Object.keys(frames).sort(), ["rack-4u8", "rack-t12", "rack-t6", "rack-t8"]);
  assert.deepEqual([frames["rack-4u8"].name, frames["rack-4u8"].year, frames["rack-4u8"].slots], ["Gridbay SYS-4027GR-TR", 2013, 8]);
  assert.deepEqual([frames["rack-t6"].year, frames["rack-t6"].slots], [2014, 6]);
  assert.deepEqual([frames["rack-t8"].name, frames["rack-t8"].year, frames["rack-t8"].slots], ["Rosewon't R2030002-0118", 2018, 8]);
  assert.deepEqual([frames["rack-t12"].name, frames["rack-t12"].year, frames["rack-t12"].slots], ["Alphawarm Mining Rig 12", 2018, 12]);
  const r = Object.fromEntries(RESEARCH.map((e) => [e.id, e]));
  assert.equal(r["rack-t8"].prereq, "rack-t6");
  assert.equal(r["rack-t12"].prereq, "rack-t8");
  assert.equal(r["rack-4u8"].prereq, "mine-opencl");
  for (const f of Object.values(frames)) assert.equal(MINE_FRAMES[f.id].slots.length, f.slots, f.id);
  assert.equal(MINE_FRAMES.crates.slots.length, MINE_CRATE_SLOTS);
});

test("capacity is the crates plus every frame; a full mine refuses another card", () => {
  assert.equal(MINE_CRATE_SLOTS, 4);
  assert.equal(mineCapacity({}), 4);
  assert.equal(mineCapacity({ "rack-t6": 1, "rack-t12": 2 }), 34);
  const full = { artix5870: 4 };
  assert.equal(mineCards(full), 4);
  assert.equal(fitPart(full, "mine", "artix5870").reason, MINE_FULL_REASON);
  assert.equal(fitPart({ ...full, "rack-t6": 1 }, "mine", "artix5870").reason, undefined);
  assert.equal(fitPart(full, "mine", "rack-t6").reason, undefined);
});

test("the best next part for a full mine is a frame, not a card it cannot take", () => {
  const state = { ...at("ai", { artix5870: 4, psu1600: 2, liquid: 3, ddr3_2: 2 }, RESEARCH.map((e) => e.id)), cash: 1e15 };
  const next = nextPurchase(state, 1e6);
  if (next?.facilityId === "mine" && part(next.partId)?.kind === "gpu") assert.fail(`offered ${next.partId} with no slot`);
});

test("the mine opens in 2010 with Tablets only after the 5870 and the GPU miner", () => {
  assert.equal(facilityUnlocked(at("phones", {}), "mine"), false);
  assert.equal(facilityUnlocked(at("tablets", {}, []), "mine"), false);
  assert.equal(facilityUnlocked(at("tablets", {}, ["vid-5870"]), "mine"), false);
  assert.equal(facilityUnlocked(at("tablets", {}), "mine"), true);
  assert.equal(facilityNeed("mine"), "Needs Tablets this run");
  assert.equal(facilityNeed("mine", at("tablets", {}, [])), "Research the Artix 5870 first");
  assert.equal(facilityNeed("mine", at("tablets", {}, ["vid-5870"])), "Research the GPU miner");
  assert.equal(facilityEverUnlocked({ biz: upTo("tablets"), techDone: [] }, "mine"), false);
});

test("cards fill oldest type first; frames draw largest first, two at most, with +N for the rest", () => {
  assert.deepEqual(mineSequence({ raster1080: 1, artix5970: 1, artix5870: 2 }), ["artix5870", "artix5870", "artix5970", "raster1080"]);
  assert.deepEqual(mineFrames({ "rack-t6": 1, "rack-t12": 1 }).map((f) => f.id), ["rack-t12", "rack-t6", "crates"]);
  const state = at("ai", { "rack-t6": 1, "rack-t12": 1, artix5870: 3, raster1080: 20 });
  const L = mineLayout(state);
  assert.equal(L.frames.length, 2);
  assert.deepEqual(L.frames.map((f) => f.id), ["rack-t12", "rack-t6"]);
  assert.deepEqual(L.frames[0].cards.slice(0, 3).map((c) => c.cardId), ["artix5870", "artix5870", "artix5870"]);
  assert.equal(L.frames[0].cards.length, 12);
  assert.equal(L.frames[1].cards.length, 6);
  assert.equal(L.total, 23);
  assert.equal(L.capacity, 22);
  assert.equal(L.plusN, 5);
  // The 12-card frame fills its bottom tray first.
  assert.ok(L.frames[0].cards[0].y > L.frames[0].cards[6].y);
  // Every sprite the layout names is on disk.
  for (const f of L.frames) {
    assert.ok(existsSync(`public${f.sprite}`), f.sprite);
    for (const c of f.cards) assert.ok(existsSync(`public${c.sprite}`), c.sprite);
  }
  const empty = mineLayout(at("tablets", {}));
  assert.deepEqual(empty.frames.map((f) => [f.id, f.cards.length]), [["crates", 0]]);
  assert.equal(empty.plusN, 0);
});

test("the room picks its era backdrop and the mine room is ready", () => {
  assert.equal(mineBase(2010), "/rooms/mine/base-2011.png");
  assert.equal(mineBase(2016), "/rooms/mine/base-2017.png");
  assert.equal(mineBase(2022), "/rooms/mine/base-2021.png");
  assert.equal(ROOMS.mine.ready, true);
  for (const y of [2011, 2017, 2021]) assert.ok(existsSync(`public/rooms/mine/base-${y}.png`));
});

test("the rack sheet adds up its own cards and reads the mine's run speed", () => {
  const counts = { artix5870: 2, alder7970: 1, psu1600: 1, liquid: 2, ddr3_2: 2 };
  const info = rackInfo(at("tablets", counts), 0);
  assert.equal(info.label, "A");
  assert.equal(info.name, "Milk crates");
  assert.equal(info.capacity, 4);
  assert.equal(info.work, 3 + 3 + 4);
  assert.equal(info.watts, 188 * 2 + 250);
  assert.equal(info.status, "RUNNING FULL");
  assert.equal(info.hash, 10);
  assert.ok(Math.abs(info.efficiency - 10 / 0.626) < 1e-9);
  assert.deepEqual(info.byType.map((t) => [t.id, t.n]), [["artix5870", 2], ["alder7970", 1]]);
  const hot = rackInfo(at("tablets", { artix5870: 2, psu750: 1, fans: 1, ddr3_2: 2 }), 0);
  assert.equal(hot.status, `THROTTLED · ${Math.round((250 / 376) * 100)}% SPEED`);
  assert.equal(rackInfo(at("tablets", {}), 0).status, "EMPTY");
  assert.equal(rackInfo(at("tablets", {}), 1), null);
});

test("the mining board takes DDR3 until a DDR4 stick goes in", () => {
  assert.equal(mineRamNeed({ ddr3_2: 1 }), 4);
  assert.equal(mineRamNeed({ ddr4_16: 1 }), 16);
  const swap = fitPart({ ddr3_2: 2 }, "mine", "ddr4_16");
  assert.equal(swap.reason, undefined);
  assert.equal(swap.counts.ddr3_2 || 0, 0);
  assert.match(swap.note, /DDR4/);
  assert.match(fitPart({ ddr4_16: 1 }, "mine", "ddr3_2").reason, /DDR4/);
});

test("old saves with the mine get its research and a frame for cards past the crates", () => {
  const state = { biz: upTo("ai"), techDone: ["card-1080"], facilities: { mine: { raster1080: 10 } }, lastPlants: { mine: { raster1080: 3 } } };
  assert.equal(migrateMineRigs(state), true);
  assert.ok(state.techDone.includes("vid-5870") && state.techDone.includes("mine-opencl"));
  assert.ok(mineCapacity(state.facilities.mine) >= 10);
  assert.ok(state.techDone.some((id) => id.startsWith("rack-")));
  const fresh = { biz: upTo("tablets"), techDone: [] };
  assert.equal(migrateMineRigs(fresh), false);
  assert.deepEqual(fresh.techDone, []);
});

test("tour-mine has its five steps and the rack step points at rack A", () => {
  const tour = FACILITY_TOURS.find((t) => t.id === "tour-mine");
  assert.deepEqual(tour.steps.map((s) => s.id), ["mine-intro", "mine-buy", "mine-run", "mine-frames", "mine-tap"]);
  assert.equal(tour.steps[4].target, "[data-mine-rack='A']");
  assert.equal(tour.steps[4].button, "DONE");
});

test("how-to and tips name the new unlock, and no mine copy still says AI Accelerators", () => {
  const guide = HOWTO_GUIDES.find((g) => g.id === "howto-mine");
  assert.match(guide.unlocks, /Tablets/);
  assert.match(guide.unlocks, /Artix 5870/);
  assert.ok(guide.lines.some((l) => /Gridbay SYS-4027GR-TR/.test(l)));
  assert.ok(guide.lines.some((l) => /DDR3/.test(l)));
  const ids = TIPS.map((t) => t.id);
  assert.ok(ids.includes("mine-open") && ids.includes("cluster-open") && !ids.includes("facilities"));
  const mineText = [guide.unlocks, ...guide.lines, ...FACILITY_TOURS.find((t) => t.id === "tour-mine").steps.map((s) => s.text), TIPS.find((t) => t.id === "mine-open").text];
  for (const t of mineText) assert.doesNotMatch(t, /AI Accelerators/);
});

test("new card icons are 128 px and the face tiles have both fan frames", () => {
  for (const id of ["artix5870", "artix5970", "alder6990", "alder7970"]) {
    assert.deepEqual(PNG(`public/icons/parts/${id}.png`), [128, 128], id);
    assert.ok(existsSync(`public/rooms/mine/tail-${id}.png`), id);
  }
  for (const p of PARTS.filter((x) => x.kind === "gpu" && x.fits.includes("mine"))) {
    for (const f of [0, 1]) assert.ok(existsSync(`public/rooms/mine/face-${p.id}-f${f}.png`), `${p.id} f${f}`);
  }
});

test("a saved tour state keeps toursReady, so a half-done tour isn't marked done on reload", async () => {
  const { readTutorial } = await import("../../src/lib/tutorial.js");
  assert.equal(readTutorial({ done: true, toursReady: true, toursDone: [] }, true).toursReady, true);
  assert.equal(readTutorial({ done: true }, true).toursReady, false);
});
