// Critical fixes from the 0.0.33 audit (Dec 5, 2026): the catch-up budget,
// the unreadable-save slot, failed writes, and memory left over a board swap.
import { test } from "node:test";
import assert from "node:assert/strict";
import { NORMAL_TICK_MS, OFFLINE_CAP_MS, cappedTick, visibleCatchup } from "../../src/lib/gameConfig.js";
import { CORRUPT_KEY, SAVE_KEY, keepCorruptSave, readSaveSlot, writeSaveData } from "../../src/lib/gameSave.js";
import { PARTS, fitPart } from "../../src/lib/facilities.js";

const H = 3600e3;

function fakeStorage(init = {}, { failWrites = false, failReads = false } = {}) {
  const map = new Map(Object.entries(init));
  return {
    getItem(k) {
      if (failReads) throw new Error("blocked");
      return map.has(k) ? map.get(k) : null;
    },
    setItem(k, v) {
      if (failWrites) throw new Error("QuotaExceededError");
      map.set(k, String(v));
    },
    removeItem(k) {
      map.delete(k);
    },
    map,
  };
}

// --- Fix 2: a clock moved forward on screen is time away, from a budget ---

test("an ordinary visible tick is not a catch-up", () => {
  assert.equal(visibleCatchup(250, OFFLINE_CAP_MS), null);
  assert.equal(visibleCatchup(NORMAL_TICK_MS, OFFLINE_CAP_MS), null);
  assert.equal(visibleCatchup(NaN, OFFLINE_CAP_MS), null);
  assert.equal(visibleCatchup(-5 * H, OFFLINE_CAP_MS), null);
});

test("a visible clock jump is paid out of the budget, never past it", () => {
  const first = visibleCatchup(24 * H, OFFLINE_CAP_MS);
  assert.equal(first.away, 24 * H);
  assert.equal(first.budget, 0);
  // Jumping again straight away pays nothing: the budget is spent.
  const again = visibleCatchup(24 * H, first.budget);
  assert.equal(again.away, 0);
  assert.equal(again.budget, 0);
  // A jump bigger than the cap pays the cap at most.
  assert.equal(visibleCatchup(100 * H, OFFLINE_CAP_MS).away, OFFLINE_CAP_MS);
});

test("ordinary ticks earn the budget back one ms per ms played, up to the cap", () => {
  // Before Dec 5 one normal tick refilled the whole 24 hours.
  assert.equal(cappedTick(250, false, 0).budget, 250);
  assert.equal(cappedTick(250, false, 1000).budget, 1250);
  assert.equal(cappedTick(250, false, OFFLINE_CAP_MS).budget, OFFLINE_CAP_MS);
  // So jump, play ten minutes, jump: the second jump pays ten minutes.
  let budget = visibleCatchup(24 * H, OFFLINE_CAP_MS).budget;
  for (let i = 0; i < (10 * 60e3) / 250; i++) budget = cappedTick(250, false, budget).budget;
  assert.equal(visibleCatchup(24 * H, budget).away, 10 * 60e3);
});

test("a catch-up tick never refills the budget, hidden or visible", () => {
  assert.deepEqual(cappedTick(5000, false, 3000), { dt: 3000, budget: 0 });
  assert.deepEqual(cappedTick(5000, true, 8000), { dt: 5000, budget: 3000 });
  assert.deepEqual(cappedTick(250, true, 0), { dt: 0, budget: 0 });
});

// --- Fix 3: an unreadable save is reported, kept, and never read as "none" ---

test("the save slot tells empty, readable and unreadable apart", () => {
  assert.deepEqual(readSaveSlot(fakeStorage()), { status: "empty" });
  assert.deepEqual(readSaveSlot(null), { status: "empty" });
  assert.deepEqual(readSaveSlot(fakeStorage({}, { failReads: true })), { status: "empty" });
  const good = JSON.stringify({ version: 20, cash: 5, biz: [] });
  const ok = readSaveSlot(fakeStorage({ [SAVE_KEY]: good }));
  assert.equal(ok.status, "ok");
  assert.equal(ok.data.cash, 5);
  assert.equal(ok.raw, good);
  // Cut short mid-write, or not a save at all.
  const cut = good.slice(0, 20);
  assert.deepEqual(readSaveSlot(fakeStorage({ [SAVE_KEY]: cut })), { status: "corrupt", raw: cut });
  assert.deepEqual(readSaveSlot(fakeStorage({ [SAVE_KEY]: "42" })), { status: "corrupt", raw: "42" });
  assert.deepEqual(readSaveSlot(fakeStorage({ [SAVE_KEY]: "null" })), { status: "corrupt", raw: "null" });
});

test("the unreadable text is copied aside before it is replaced", () => {
  const store = fakeStorage();
  assert.equal(keepCorruptSave('{"cash":1', store), true);
  assert.equal(store.map.get(CORRUPT_KEY), '{"cash":1');
  assert.equal(keepCorruptSave("", store), false);
  assert.equal(keepCorruptSave("x", fakeStorage({}, { failWrites: true })), false);
});

test("writeSaveData reports a refused write instead of hiding it", () => {
  const prev = globalThis.window;
  try {
    globalThis.window = { localStorage: fakeStorage() };
    assert.equal(writeSaveData({ cash: 1 }, { backup: "none" }), true);
    assert.equal(globalThis.window.localStorage.map.get(SAVE_KEY), JSON.stringify({ cash: 1 }));
    globalThis.window = { localStorage: fakeStorage({}, { failWrites: true }) };
    assert.equal(writeSaveData({ cash: 1 }, { backup: "none" }), false);
  } finally {
    if (prev === undefined) delete globalThis.window;
    else globalThis.window = prev;
  }
});

// --- Fix 4: a board swap keeps only the memory the new board can hold ---

const stickIn = (counts) => PARTS.filter((p) => p.kind === "stick" && (counts[p.id] || 0) > 0);
const sticksOn = (counts) => stickIn(counts).reduce((n, p) => n + counts[p.id], 0);
const mbOn = (counts) => stickIn(counts).reduce((n, p) => n + p.mb * counts[p.id], 0);
const byId = (id) => PARTS.find((p) => p.id === id);

function fill(boardId, stickId, n) {
  let counts = { [boardId]: 1 };
  for (let i = 0; i < n; i++) {
    const r = fitPart(counts, "bench", stickId);
    assert.ok(r.counts, `${stickId} fits ${boardId}: ${r.reason}`);
    counts = r.counts;
  }
  return counts;
}

test("a smaller board sells back the sticks over its slots, smallest first", () => {
  // 8 sticks on the 8-slot 486 VL-Bus board, 4 of them small.
  let counts = fill("b-vlb", "m-simm4", 4);
  for (let i = 0; i < 4; i++) counts = fitPart(counts, "bench", "m-simm1").counts;
  assert.equal(sticksOn(counts), 8);
  const mac = byId("b-macplus");
  assert.equal(mac.mem, byId("b-vlb").mem);
  const r = fitPart(counts, "bench", "b-macplus");
  assert.ok(r.counts);
  assert.equal(sticksOn(r.counts), mac.slots, "only as many sticks as the Mac Plus has slots");
  assert.equal(r.counts["m-simm1"] || 0, 0, "the small sticks went first");
  assert.equal(r.counts["m-simm4"], 4);
  assert.ok(r.refund > 0, "the extra sticks are sold back");
  assert.match(r.note, /sells back 4 memory sticks/);
});

test("no board swap leaves more memory than the new board's slots or cap", () => {
  // Every bench board filled with its biggest stick, swapped to every other
  // board of the same memory kind. (Today's capped boards take only their own
  // sticks, so the cap trim is a guard for parts added later.)
  const boards = PARTS.filter((p) => p.kind === "board" && p.fits.includes("bench"));
  const sticks = PARTS.filter((p) => p.kind === "stick" && p.fits.includes("bench"));
  let swaps = 0;
  let trimmed = 0;
  for (const from of boards) {
    const stick = sticks.filter((m) => m.mem === from.mem && (!m.only || m.only.includes(from.id)) && (m.bus !== "s100" || (from.buses || []).includes("s100"))).sort((a, b) => b.mb - a.mb)[0];
    if (!stick) continue;
    let counts = { [from.id]: 1 };
    for (let i = 0; i < from.slots; i++) {
      const r = fitPart(counts, "bench", stick.id);
      if (r.counts) counts = r.counts;
    }
    for (const to of boards) {
      if (to === from || to.mem !== from.mem) continue;
      const r = fitPart(counts, "bench", to.id);
      if (!r.counts) continue;
      swaps += 1;
      assert.ok(sticksOn(r.counts) <= to.slots, `${from.name} -> ${to.name}: ${sticksOn(r.counts)} sticks in ${to.slots} slots`);
      if (to.memCap) assert.ok(mbOn(r.counts) <= to.memCap + 1e-9, `${from.name} -> ${to.name}: ${mbOn(r.counts)} MB over ${to.memCap}`);
      if (sticksOn(r.counts) < sticksOn(counts)) trimmed += 1;
    }
  }
  assert.ok(swaps > 100, `enough swaps checked (${swaps})`);
  assert.ok(trimmed > 0, "some swaps had to sell sticks back");
});

test("S-100 memory cards come out when the new board has no S-100 slots", () => {
  const card = PARTS.find((p) => p.kind === "stick" && p.bus === "s100");
  const counts = fill("b-altair", card.id, 1);
  const r = fitPart(counts, "bench", "b-orchard2");
  assert.equal(byId("b-orchard2").mem, card.mem, "same memory kind, so only the S-100 rule removes it");
  assert.ok(r.counts);
  assert.equal(r.counts[card.id] || 0, 0);
  assert.ok(r.refund > 0);
  assert.match(r.note, /don't fit/);
});

test("a board swap that fits everything sells nothing back", () => {
  const counts = fill("b-macplus", "m-simm4", 4);
  const r = fitPart(counts, "bench", "b-vlb");
  assert.equal(sticksOn(r.counts), 4);
  assert.doesNotMatch(r.note || "", /sells back/);
});
