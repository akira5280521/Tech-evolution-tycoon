// PR 1 (Safety & Save Fixes, after 0.0.36): a clock that moves backward can't
// lock OPEN ERA, a save from a newer build isn't silently downgraded, and the
// Welcome Back R&D line reports what the research servers really banked.
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { BUSINESSES, ERA_BUILD, ERA_MATERIAL, eraBuildMs, eraOpen, finishEraBuild, openEra, readEraBuild, settleEraBuildClock } from "../../src/lib/gameConfig.js";
import { NEWER_KEY, SAVE_VERSION, keepNewerSave, migrateSave, newerSaveVersion, readSaveSlot, SAVE_KEY, stampNewerSave } from "../../src/lib/gameSave.js";
import { replayAway } from "../../src/lib/empire.js";
import { advanceResearch } from "../../src/lib/research.js";
import { upgradeSaveResearch } from "../../src/lib/saveUpgrades.js";
import { loadLikeGame } from "./oldSaveLoad.js";

const OLD = JSON.parse(readFileSync(new URL("../fixtures/old-saves.json", import.meta.url), "utf8"));
const H = 3600e3;
const DAY = 24 * H;

function memoryStorage(seed = {}) {
  const items = { ...seed };
  return {
    getItem: (k) => (k in items ? items[k] : null),
    setItem: (k, v) => {
      items[k] = String(v);
    },
    removeItem: (k) => {
      delete items[k];
    },
    items,
  };
}

// --- OPEN ERA and a clock that moves backward ---------------------------------

test("a saved set-up bar that starts in the future (clock moved back) restarts from now", () => {
  const now = 1_800_000_000_000;
  const ms = 24e3;
  // Tapped OPEN ERA with the clock 3 days ahead, then the clock was fixed.
  const raw = { id: "ics", startedAt: now + 3 * DAY, readyAt: now + 3 * DAY + ms };
  const b = readEraBuild(raw, now);
  assert.deepEqual(b, { id: "ics", startedAt: now, readyAt: now + ms });
  // A sane bar is untouched.
  assert.deepEqual(readEraBuild({ id: "ics", startedAt: now - 5e3, readyAt: now + 19e3 }, now), { id: "ics", startedAt: now - 5e3, readyAt: now + 19e3 });
  // An over-long future bar is still capped at one real set-up.
  assert.equal(readEraBuild({ id: "ics", startedAt: now + DAY, readyAt: now + 9 * DAY }, now).readyAt, now + ERA_BUILD.maxMs);
});

test("no saved start time, however far ahead, leaves OPEN ERA waiting longer than one set-up", () => {
  const now = 1_800_000_000_000;
  for (const ahead of [1, 1000, 60e3, H, DAY, 30 * DAY, 365 * DAY, 50 * 365 * DAY]) {
    for (const len of [0, 20e3, ERA_BUILD.maxMs, 10 * ERA_BUILD.maxMs]) {
      const b = readEraBuild({ id: "cpu", startedAt: now + ahead, readyAt: now + ahead + len }, now);
      assert.ok(b.startedAt <= now, `start ${ahead}`);
      assert.ok(b.readyAt - now <= ERA_BUILD.maxMs, `ready ${ahead}/${len}`);
    }
  }
});

test("the clock moving back mid-session restarts the bar, then the era opens", () => {
  const index = BUSINESSES.findIndex((b) => b.id === "cpu");
  const supply = Object.fromEntries(ERA_MATERIAL.cpu.map((m) => [m.key, m.amount + 5]));
  const s = { lifetime: 1e300, techDone: [], supply, biz: BUSINESSES.map((_, i) => ({ owned: i < index ? 25 : 0 })) };
  const ahead = 1_800_000_000_000 + 2 * DAY;
  assert.ok(openEra(s, index, ahead), "OPEN ERA with the clock 2 days ahead");
  const ms = eraBuildMs(index);
  // The clock is corrected 2 days back. The old code waited ~2 days here,
  // with every later era's OPEN ERA blocked (eraCanOpen needs no eraBuild).
  const now = ahead - 2 * DAY;
  assert.equal(finishEraBuild(s, now), null);
  assert.deepEqual(s.eraBuild, { id: "cpu", startedAt: now, readyAt: now + ms });
  assert.equal(finishEraBuild(s, now + ms - 1), null);
  assert.equal(finishEraBuild(s, now + ms), "cpu");
  assert.equal(s.eraBuild, null);
  assert.ok(eraOpen(s, index));
});

test("settleEraBuildClock leaves bad input and normal bars alone", () => {
  assert.equal(settleEraBuildClock(null, 5), null);
  const b = { id: "cpu", startedAt: 10, readyAt: 30 };
  assert.equal(settleEraBuildClock(b, 10), b);
  assert.equal(settleEraBuildClock(b, NaN), b);
  assert.deepEqual(settleEraBuildClock(b, 4), { id: "cpu", startedAt: 4, readyAt: 24 });
});

// --- A save from a newer build (version > SAVE_VERSION) -----------------------

function v21Save() {
  const base = JSON.parse(JSON.stringify(OLD["v0.0.35-late"]));
  return {
    ...base,
    version: SAVE_VERSION + 1,
    // Fields only a later build knows: top-level, inside a known object, and a new era-ish id.
    futureField: { stockrooms: { raw: 3, processed: 1 } },
    rdDisk: { capKb: 1200, used: 640 },
    techDone: [...base.techDone, "future-tech-2027"],
  };
}

test("SAVE_VERSION is still 20 (PR 1 changes no save fields)", () => {
  assert.equal(SAVE_VERSION, 20);
});

test("a v21 save loads as-is: flagged newer, its known fields read normally", () => {
  const raw = v21Save();
  assert.equal(newerSaveVersion(raw), 21);
  assert.equal(newerSaveVersion(OLD["v0.0.35-late"]), null);
  const m = migrateSave(JSON.parse(JSON.stringify(raw)));
  assert.equal(m.newerVersion, 21);
  assert.equal(m.cash, raw.cash);
  assert.equal(m.investors, raw.investors);
  assert.equal(m.meta.version, 21, "the original version is still there for the loader");
  assert.deepEqual(m.meta.futureField, raw.futureField);
  // Rows by id, nothing seeded or reset.
  for (const row of raw.biz) assert.equal(m.biz.find((b) => b.id === row.id)?.owned, row.owned, row.id);
  assert.equal(migrateSave(OLD["v0.0.35-late"]).newerVersion, null);
});

test("a v21 save runs none of this build's upgrade steps", () => {
  // A v18-style hole (Chippewa researched, its cooling not) that the v19 step
  // would fill on an older save. On a newer save it is the newer build's call.
  const state = { techDone: ["tab-hollerith", "srv-mark1", "srv-cray1"], facilities: { servers: { mark1: 1 } }, tutorial: { tips: ["facilities"], toursDone: [] }, lab: { queueSlots: 2 }, techQueue: ["srv-xmp"], biz: [] };
  const before = JSON.parse(JSON.stringify(state));
  upgradeSaveResearch(state, 21);
  assert.deepEqual(state, before);
  upgradeSaveResearch(state, 20);
  assert.deepEqual(state, before, "a current save gets none either");
  upgradeSaveResearch(state, 18);
  assert.ok(state.techDone.includes("cool-freon"), "an older save still does");
});

test("writing a newer save keeps its version and the fields this build doesn't know", () => {
  const raw = v21Save();
  const packed = { version: SAVE_VERSION, cash: 5, techDone: ["tab-hollerith"], lastSeen: 1 };
  const out = stampNewerSave(packed, { version: 21, extra: raw });
  assert.equal(out.version, 21, "never written back down to v20");
  assert.deepEqual(out.futureField, raw.futureField);
  assert.deepEqual(out.rdDisk, raw.rdDisk);
  assert.equal(out.cash, 5, "this build's values win for fields it writes");
  assert.deepEqual(out.techDone, ["tab-hollerith"]);
  // A current save is written exactly as packed.
  assert.equal(stampNewerSave(packed, null), packed);
  assert.equal(stampNewerSave(packed, { version: 20, extra: raw }), packed);
});

test("the untouched newer save is kept once, and the slot still loads", () => {
  const raw = JSON.stringify(v21Save());
  const storage = memoryStorage({ [SAVE_KEY]: raw });
  const slot = readSaveSlot(storage);
  assert.equal(slot.status, "ok");
  assert.equal(slot.data.newerVersion, 21);
  assert.equal(keepNewerSave(raw, 21, storage), true);
  assert.equal(JSON.parse(storage.items[NEWER_KEY]).raw, raw);
  // The same version again doesn't replace the first copy; a newer one does.
  assert.equal(keepNewerSave("{}", 21, storage), false);
  assert.equal(JSON.parse(storage.items[NEWER_KEY]).raw, raw);
  assert.equal(keepNewerSave("{\"version\":22}", 22, storage), true);
  assert.equal(keepNewerSave(raw, 20, storage), false, "never for a current save");
});

// --- Welcome Back R&D line ----------------------------------------------------

test("time away reports the R&D points the research servers banked", () => {
  const { state } = loadLikeGame(OLD["v0.0.35-late"]);
  assert.ok((state.facilities.servers.mark1 || 0) > 0, "fixture runs a Mark 1");
  const before = state.data || 0;
  const now = Date.now();
  const r = replayAway(state, 3 * H, now, 0.5);
  assert.ok(r.data > 0, `banked ${r.data}`);
  assert.ok(Math.abs(state.data - before - r.data) < 1e-6, "report equals what was added");
  // No servers, no R&D line.
  const bare = loadLikeGame(OLD["v0.0.35-early"]).state;
  bare.facilities = { ...bare.facilities, servers: {} };
  assert.equal(replayAway(bare, 3 * H, now, 0.5).data, 0);
  assert.equal(replayAway(bare, 0, now, 0.5).data, 0);
});

test("advanceResearch reports only what it really added (away cap and R&D cap)", () => {
  const { state } = loadLikeGame(OLD["v0.0.35-late"]);
  const out = {};
  state.data = 0;
  advanceResearch(state, H, 0.5, 1, out);
  assert.ok(out.banked > 0 && out.banked <= 1);
  state.data = 1e9;
  advanceResearch(state, H, 0.5, Infinity, out);
  assert.equal(out.banked, 0, "already at the R&D cap");
  advanceResearch(state, 0, 0.5, Infinity, out);
  assert.equal(out.banked, 0);
});
