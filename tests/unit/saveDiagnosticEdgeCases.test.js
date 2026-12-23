// Save and diagnostic edge cases (post-0.0.40 polish, Dec 23, 2026):
// zero or negative (clock moved back) time away pays nothing and changes
// nothing, saves missing optional fields load with safe defaults and no NaN,
// and save codes / crash reports / "Copy my stats" format cleanly with empty
// logs or missing fields. Every save and diagnostic payload here is built
// inline; nothing under tests/fixtures is read or changed.
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { BUSINESSES } from "../../src/lib/gameConfig.js";
import { replayAway, rewindBoostClock, offlineCapMs } from "../../src/lib/empire.js";
import { SAVE_KEY, SAVE_VERSION, migrateSave, readSaveSlot } from "../../src/lib/gameSave.js";
import { decodeSave, encodeSave, summarize } from "../../src/lib/saveCode.js";
import { payParked, parkedOwed, spaceAwayBlock } from "../../src/lib/world.js";
import { awayCap, awayLabel, binsLine, heldLine, shiftBriefing } from "../../src/lib/awayReport.js";
import { CRASH_KEY, formatCrashReport, latestCrash, readCrashes, recordCrash } from "../../src/lib/crashReport.js";
import { readMilestones, readRuns } from "../../src/lib/records.js";
import { statsText } from "../../src/lib/statsText.js";
import { loadLikeGame } from "./oldSaveLoad.js";

const NOW = 1_800_000_000_000;
const H = 3600e3;

function memory(seed = {}) {
  const data = { ...seed };
  return {
    data,
    getItem: (k) => (k in data ? data[k] : null),
    setItem: (k, v) => {
      data[k] = String(v);
    },
    removeItem: (k) => {
      delete data[k];
    },
  };
}

// Every non-finite number anywhere in a value, as "path: value".
function badNumbers(value, path = "", out = []) {
  if (typeof value === "number" && !Number.isFinite(value)) out.push(`${path}: ${value}`);
  else if (value && typeof value === "object") {
    for (const [k, v] of Object.entries(value)) badNumbers(v, `${path}.${k}`, out);
  }
  return out;
}

const clone = (v) => JSON.parse(JSON.stringify(v));

// A small running Earth save, built inline.
function earthSave(extra = {}) {
  return {
    version: SAVE_VERSION,
    cash: 1000,
    lifetime: 5000,
    lastSeen: NOW - 2 * H,
    biz: [
      { id: "timber", owned: 10, manager: true },
      { id: "paper", owned: 4, manager: true },
    ],
    supply: { wood: 20 },
    ...extra,
  };
}

// ---------------------------------------------------------------------------
// Zero-elapsed (and clock-moved-back) offline time
// ---------------------------------------------------------------------------

test("zero time away pays nothing and leaves the state exactly as it was", () => {
  const { state } = loadLikeGame(earthSave());
  const before = clone(state);
  const r = replayAway(state, 0, NOW, 0.5);
  assert.deepEqual(r, { gain: 0, rows: [], data: 0 });
  assert.deepEqual(clone(state), before);
});

test("negative, NaN, -Infinity and missing time away (clock moved back or broken) pay nothing and change nothing", () => {
  for (const elapsed of [-1, -1000, -3 * H, -365 * 24 * H, NaN, -Infinity, undefined, null, "0"]) {
    const { state } = loadLikeGame(earthSave());
    const before = clone(state);
    const r = replayAway(state, elapsed, NOW, 0.5);
    assert.deepEqual(r, { gain: 0, rows: [], data: 0 }, `elapsed ${String(elapsed)}`);
    assert.deepEqual(clone(state), before, `elapsed ${String(elapsed)} changed the state`);
    assert.deepEqual(badNumbers(state), []);
  }
});

test("a real absence still pays, so the zero guard isn't swallowing normal catch-up", () => {
  const { state } = loadLikeGame(earthSave());
  const r = replayAway(state, 2 * H, NOW, 0.5);
  assert.ok(r.gain > 0, `gain ${r.gain}`);
  assert.ok(state.cash > 1000);
});

test("the loader turns a missing or future lastSeen into zero time away", () => {
  // Mirrors useGame loadSave: earthFrom = lastSeen || now; rawAway = max(now - earthFrom, 0).
  const away = (lastSeen, now) => {
    const earthFrom = lastSeen || now;
    return Math.max(now - earthFrom, 0);
  };
  assert.equal(migrateSave({ version: SAVE_VERSION, cash: 1 }).lastSeen, undefined, "missing lastSeen stays missing");
  assert.equal(away(migrateSave({ version: SAVE_VERSION, cash: 1 }).lastSeen, NOW), 0);
  const future = migrateSave(earthSave({ lastSeen: NOW + 5 * H })).lastSeen;
  assert.equal(future, NOW + 5 * H);
  assert.equal(away(future, NOW), 0);
  assert.equal(away(migrateSave(earthSave({ lastSeen: NOW })).lastSeen, NOW), 0);
  assert.equal(away(migrateSave(earthSave({ lastSeen: NOW - H })).lastSeen, NOW), H);
  // The source still clamps the same way (the hook can't be imported from node tests).
  const hook = readFileSync(new URL("../../src/hooks/useGame.js", import.meta.url), "utf8");
  assert.match(hook, /const rawAway = Math\.max\(Date\.now\(\) - earthFrom, 0\);/);
  assert.match(hook, /data\.lastSeen \|\| Date\.now\(\)/);
  assert.match(hook, /if \(elapsed > 0\) \{/);
});

test("a lastSeen that isn't a finite number is dropped on load", () => {
  for (const bad of ["now", null, NaN, Infinity, {}, []]) {
    assert.equal(migrateSave(earthSave({ lastSeen: bad })).lastSeen, undefined, String(bad));
  }
});

test("a clock moved back rewinds a running boost by exactly the skew, and zero skew does nothing", () => {
  const s = { boostUntil: NOW + 10 * 60e3 };
  rewindBoostClock(s, 0);
  assert.equal(s.boostUntil, NOW + 10 * 60e3);
  rewindBoostClock(s, -5);
  assert.equal(s.boostUntil, NOW + 10 * 60e3);
  rewindBoostClock(s, 2 * 60e3);
  assert.equal(s.boostUntil, NOW + 8 * 60e3);
});

test("a parked Space world paid at the same moment, or stamped in the future, earns nothing", () => {
  const mk = (paidTo) => {
    const { state } = loadLikeGame(earthSave({ worlds: { space: { cash: 50, lifetime: 50, biz: [], paidTo } } }));
    return state;
  };
  for (const [label, paidTo] of [["same moment", NOW], ["future", NOW + 3 * H], ["zero", 0]]) {
    const s = mk(paidTo);
    assert.ok(s.worlds.space, "space world loaded");
    s.worlds.space.paidTo = paidTo;
    const cashBefore = s.worlds.space.cash;
    const report = {};
    const total = payParked(s, NOW, report);
    assert.equal(total, 0, label);
    assert.equal(report.space?.paid ?? 0, 0, label);
    assert.equal(s.worlds.space.cash, cashBefore, label);
    assert.equal(s.worlds.space.paidTo, NOW, `${label}: stamped now`);
    assert.deepEqual(badNumbers(s), [], label);
  }
  const future = mk(NOW + 3 * H);
  future.worlds.space.paidTo = NOW + 3 * H;
  const owed = parkedOwed(future, NOW);
  if (owed) assert.equal(owed.amount, 0);
});

test("welcome-back helpers read zero, negative or missing away time as nothing", () => {
  for (const ms of [0, -1, -H, NaN, undefined, null]) {
    assert.equal(awayLabel(ms), "a moment", String(ms));
    assert.equal(shiftBriefing({}, ms), "", String(ms));
  }
  assert.equal(awayCap({}, -H).capped, false);
  assert.equal(awayCap({}, 0).capped, false);
  assert.ok(awayCap({}, 0).capMs === offlineCapMs({}));
  assert.equal(binsLine(undefined), "");
  assert.equal(binsLine([]), "");
  assert.equal(heldLine(null), "");
  assert.equal(heldLine({ amount: NaN, era: "ics" }), "");
  assert.equal(heldLine({ amount: 0, era: "ics" }), "");
  assert.equal(spaceAwayBlock(0, 0, 0), null);
  assert.equal(spaceAwayBlock(NaN, 0, NaN), null);
});

// ---------------------------------------------------------------------------
// Missing optional fields on loaded / migrated saves
// ---------------------------------------------------------------------------

const SPARSE = {
  "empty object": {},
  "version only": { version: SAVE_VERSION },
  "no biz list": { version: SAVE_VERSION, cash: 10 },
  "empty biz list": { version: SAVE_VERSION, biz: [] },
  "junk in optional fields": {
    version: SAVE_VERSION,
    cash: "abc",
    lifetime: null,
    investors: "x",
    streak: -5,
    biz: [null, 5, { id: "timber", owned: "NaN", progress: "q" }, { id: "paper" }],
    supply: "no",
    lastSeen: "now",
    materialsMade: 7,
    storage: [],
    erasOpened: "x",
    shortage: { key: 5 },
    recall: {},
    orientation: 3,
    buyMode: {},
    rigs: "x",
    worlds: "x",
    moonRocks: "x",
    facilities: "x",
    techDone: "x",
    tutorial: 4,
    lab: [],
  },
  "negative numbers": { version: SAVE_VERSION, cash: -5, lifetime: -1, investors: -3, biz: [{ id: "timber", owned: -4 }] },
  "numbers stored as strings": { version: SAVE_VERSION, cash: "100", biz: [{ id: "timber", owned: "3" }] },
  "space parked but empty": { version: SAVE_VERSION, worlds: { space: {} }, activeWorld: "space" },
  "space with junk fields": { version: SAVE_VERSION, worlds: { space: { biz: "x", cash: "y" } }, moonRocks: { levels: 3 } },
  "older v12 save without later fields": { version: 12, cash: 50, biz: [{ id: "sand", owned: 3 }] },
  "v1 save without a version": { cash: 5, investors: 2000, biz: [{ owned: 2 }] },
};

test("saves missing optional fields migrate without throwing, with one clean row per business", () => {
  for (const [label, raw] of Object.entries(SPARSE)) {
    let m;
    assert.doesNotThrow(() => {
      m = migrateSave(clone(raw));
    }, label);
    assert.ok(m && typeof m === "object", label);
    assert.equal(m.version, SAVE_VERSION, label);
    assert.equal(m.biz.length, BUSINESSES.length, label);
    assert.deepEqual(m.biz.map((b) => b.id), BUSINESSES.map((b) => b.id), label);
    for (const row of m.biz) {
      assert.ok(Number.isInteger(row.owned) && row.owned >= 0, `${label}: ${row.id} owned ${row.owned}`);
      assert.ok(row.progress >= 0, `${label}: ${row.id} progress`);
    }
    assert.ok(m.cash >= 0 && m.lifetime >= 0 && m.investors >= 0, `${label}: negative money kept`);
    assert.ok(m.streak >= 1, label);
    assert.ok(["earth", "space"].includes(m.activeWorld), label);
    assert.deepEqual(badNumbers(m), [], label);
  }
});

test("saves missing optional fields load the way the game loads them, with no NaN", () => {
  for (const [label, raw] of Object.entries(SPARSE)) {
    let state;
    assert.doesNotThrow(() => {
      ({ state } = loadLikeGame(raw));
    }, label);
    assert.deepEqual(badNumbers(state), [], label);
    assert.ok(Array.isArray(state.techDone), label);
    assert.ok(state.facilities && typeof state.facilities === "object", label);
    assert.ok(state.data >= 0, label);
    // A replay of a normal absence afterwards still works and stays finite.
    const r = replayAway(state, H, NOW, 0.5);
    assert.ok(Number.isFinite(r.gain) && r.gain >= 0, `${label}: replay gain ${r.gain}`);
    assert.deepEqual(badNumbers(state), [], `${label}: after replay`);
  }
});

test("missing optional fields get their documented defaults", () => {
  const m = migrateSave({ version: SAVE_VERSION, cash: 7 });
  assert.equal(m.cash, 7);
  assert.equal(m.lifetime, 0);
  assert.equal(m.investors, 0);
  assert.equal(m.lastSeen, undefined);
  assert.equal(m.briefingDay, null);
  assert.deepEqual(m.worlds, {});
  assert.equal(m.activeWorld, "earth");
  assert.equal(m.earthPaidTo, null);
  assert.deepEqual(m.moonRocks.levels && Object.values(m.moonRocks.levels), [0, 0, 0]);
  assert.equal(m.moonRocks.have, 0);
  assert.deepEqual(m.materialsMade, {});
  assert.deepEqual(m.storage, {});
  assert.equal(m.eraBuild, null);
  assert.equal(m.gateHold, null);
  assert.equal(m.researchJob, null);
  assert.equal(m.orientation, "auto");
  assert.deepEqual(m.rigs, []);
  for (const n of Object.values(m.supply)) assert.equal(n, 0);
  // A current-version save with no rows starts every row at zero.
  assert.ok(m.biz.every((b) => b.owned === 0));
});

test("payloads that aren't save objects are refused, not migrated", () => {
  for (const bad of [null, undefined, 5, "save", true]) assert.equal(migrateSave(bad), null, String(bad));
});

test("the save slot reads inline sparse and broken saves without throwing", () => {
  assert.deepEqual(readSaveSlot(memory()), { status: "empty" });
  const ok = readSaveSlot(memory({ [SAVE_KEY]: JSON.stringify({ version: SAVE_VERSION, cash: 3 }) }));
  assert.equal(ok.status, "ok");
  assert.equal(ok.data.cash, 3);
  assert.deepEqual(badNumbers(ok.data), []);
  for (const raw of ["{", "null", "42", '"text"', "not json"]) {
    const slot = readSaveSlot(memory({ [SAVE_KEY]: raw }));
    assert.equal(slot.status, "corrupt", raw);
    assert.equal(slot.raw, raw);
  }
});

// ---------------------------------------------------------------------------
// Export formatting: save codes, crash reports, Copy my stats
// ---------------------------------------------------------------------------

test("a save code round-trips an inline save, and encoding the same save twice gives the same code", async () => {
  const save = earthSave();
  const a = await encodeSave(save);
  const b = await encodeSave(clone(save));
  assert.equal(a, b, "deterministic");
  assert.match(a, /^TET1Z?-[0-9a-f]{8}-[A-Za-z0-9_-]+$/);
  assert.ok(!/\s/.test(a), "one line, no spaces");
  const back = await decodeSave(a);
  assert.equal(back.ok, true);
  assert.deepEqual(back.data, save);
  assert.equal(back.summary.savedAt, save.lastSeen);
  // Pasted with stray spaces and line breaks still reads.
  const spaced = await decodeSave(`  \n${a.slice(0, 10)} \n ${a.slice(10)}\t`);
  assert.equal(spaced.ok, true);
  assert.deepEqual(spaced.data, save);
});

test("a save code of a sparse save decodes, and its summary has no NaN", async () => {
  const code = await encodeSave({ version: SAVE_VERSION, biz: [{ id: "timber", owned: 1 }] });
  const back = await decodeSave(code);
  assert.equal(back.ok, true);
  assert.deepEqual(badNumbers(back.summary), []);
  assert.equal(back.summary.savedAt, null);
  assert.equal(back.summary.career, 0);
  assert.equal(back.summary.investors, 0);
  assert.equal(back.summary.forks, 0);
  // A code with no business list isn't a save.
  const noBiz = await decodeSave(await encodeSave({ version: SAVE_VERSION, cash: 1 }));
  assert.equal(noBiz.ok, false);
  assert.equal(typeof noBiz.error, "string");
});

test("bad save codes fail with a plain message, never a throw", async () => {
  const good = await encodeSave(earthSave());
  const flipped = good.slice(0, -2) + (good.endsWith("A") ? "B" : "A") + good.slice(-1);
  const cases = [undefined, null, 5, "", "   ", "hello", good.slice(0, -5), flipped, "TET1-zzzzzzzz-abc"];
  for (const c of cases) {
    let r;
    await assert.doesNotReject(async () => {
      r = await decodeSave(c);
    }, String(c));
    assert.equal(r.ok, false, String(c));
    assert.equal(typeof r.error, "string");
    assert.ok(r.error.length > 0 && !/undefined|NaN/.test(r.error), `${String(c)}: ${r.error}`);
  }
});

test("summarize fills missing optional fields with zeros and nulls", () => {
  for (const s of [undefined, null, {}, { biz: "x" }, { biz: [null, {}], meta: "x", lastSeen: "x" }, migrateSave({})]) {
    const out = summarize(s);
    assert.deepEqual(badNumbers(out), [], JSON.stringify(s));
    assert.ok(out.career >= 0 && out.investors >= 0 && out.forks >= 0 && out.eras >= 0);
    assert.ok(out.savedAt === null || Number.isFinite(out.savedAt));
  }
});

test("crash reports with missing optional fields say unknown, never undefined or NaN", () => {
  const text = formatCrashReport({ message: "m" });
  assert.equal(
    text,
    [
      "**Tech Evolution Tycoon crash report**",
      "- Version: unknown",
      "- When: unknown",
      "- Screen: unknown",
      "- World: unknown",
      "- Size: unknown",
      "- Times: 1",
      "- Error: m",
    ].join("\n"),
  );
  const junk = formatCrashReport({ message: "   ", at: -5, count: "x", screen: "huge", world: "mars", version: null, route: 0, stack: 42 });
  assert.ok(junk.includes("- Error: Unknown error"));
  assert.ok(junk.includes("- Times: 1"));
  assert.ok(!junk.includes("```"), "no stack block without a stack");
  for (const t of [text, junk]) assert.ok(!/undefined|NaN|null|\[object/.test(t), t);
  for (const none of [null, undefined, {}, "text", 5, { stack: "x" }]) assert.equal(formatCrashReport(none), "");
});

test("an empty crash log reads as empty and has nothing to format", () => {
  const store = memory();
  assert.deepEqual(readCrashes(store), []);
  assert.equal(latestCrash(store), null);
  assert.equal(formatCrashReport(latestCrash(store)), "");
  for (const raw of ["[]", "{}", "not json", "null", "[null, 3, {}]"]) {
    assert.deepEqual(readCrashes(memory({ [CRASH_KEY]: raw })), [], raw);
  }
});

test("crash report formatting is deterministic and keeps the save's contents out", () => {
  const save = JSON.stringify(earthSave({ companyName: "Secret Widgets Ltd", cash: 987654321 }));
  const store = memory({ [SAVE_KEY]: save.replace(/}$/, ',"activeWorld":"space"}') });
  const err = new Error("kaboom");
  err.stack = "Error: kaboom\n    at tick (https://localhost/assets/index-abc.js:10:2)";
  const entry = recordCrash(err, { version: "0.0.40", route: "/game", screen: "360x800", now: Date.UTC(2026, 11, 23, 17, 0, 0), source: "error" }, store);
  assert.equal(entry.world, "space", "only the world is read from the save");
  const a = formatCrashReport(entry);
  const b = formatCrashReport(clone(entry));
  assert.equal(a, b);
  assert.ok(a.includes("- When: 2026-12-23T17:00:00Z"));
  assert.ok(a.includes("at tick (index-abc.js:10:2)"), "long paths shrink to file names");
  for (const leak of ["Secret Widgets", "987654321", "lastSeen", "companyName", "\"biz\""]) assert.ok(!a.includes(leak), `leaked ${leak}`);
  assert.ok(!/undefined|NaN/.test(a));
  assert.deepEqual(Object.keys(entry).sort(), ["at", "count", "message", "route", "screen", "source", "stack", "version", "world"]);
});

test("Copy my stats on an empty or missing state has no undefined, null or NaN", () => {
  for (const s of [null, undefined, {}, { milestones: {}, runs: [] }]) {
    const t = statsText(s, { version: "0.0.40", now: NOW });
    assert.ok(t.startsWith("Tech Evolution Tycoon 0.0.40 stats"), t);
    assert.ok(t.endsWith("Recent errors: none"), t);
    assert.ok(!/undefined|NaN|null|\[object/.test(t), t);
    assert.equal(statsText(s, { version: "0.0.40", now: NOW }), t, "deterministic for a fixed now");
  }
  const bare = statsText({}, { now: NOW });
  assert.ok(bare.startsWith("Tech Evolution Tycoon  stats"), "no version given leaves no stray text");
});

test("Copy my stats after the game's own readers clean junk milestones and runs", () => {
  const s = {
    trackedSince: NOW - 3 * H,
    milestones: readMilestones({ "era:timber": { at: "x", play: null }, "era:paper": null, "fork:1": { before: true } }),
    runs: readRuns([{}, null, { eraName: 5, lengthMs: -3 }]),
  };
  const t = statsText(s, { version: "0.0.40", code: "40", now: NOW });
  assert.ok(t.includes("Tech Evolution Tycoon 0.0.40 (40) stats"));
  assert.ok(!/undefined|NaN|null|\[object/.test(t), t);
});

test("the recorded error log shown in Copy my stats handles junk rows", async () => {
  const store = memory({ "pc-tycoon-errors-v1": JSON.stringify([{ msg: "oops" }, null, { msg: 5 }, { msg: "again", n: "x", at: "y" }]) });
  const hadWindow = "window" in globalThis;
  const prev = globalThis.window;
  globalThis.window = { localStorage: store, location: { pathname: "/", hash: "" } };
  try {
    const t = statsText({}, { version: "0.0.40", now: NOW });
    assert.ok(t.includes("Recent errors (newest last):"));
    assert.ok(t.includes("oops"));
    assert.ok(t.includes("again"));
    assert.ok(!/undefined|NaN|null|\[object/.test(t), t);
  } finally {
    if (hadWindow) globalThis.window = prev;
    else delete globalThis.window;
  }
});
