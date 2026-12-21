// The in-game crash reporter (Andrew, Dec 21, 2026): the last 5 crashes on
// this phone, no personal data, a clean block to paste into Stoat.
import { test } from "node:test";
import assert from "node:assert/strict";
import { CRASH_KEY, CRASH_MAX, cleanStack, clearCrashes, describeError, formatCrashReport, latestCrash, readCrashes, recordCrash, worldFromSave } from "../../src/lib/crashReport.js";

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

const ctx = (n, extra = {}) => ({ version: "0.0.39", route: `/screen${n}`, screen: "412x915", world: "earth", now: 1_700_000_000_000 + n, ...extra });

test("keeps only the last 5 crashes, newest last", () => {
  const store = memory();
  for (let i = 0; i < 8; i++) recordCrash(new Error(`boom ${i}`), ctx(i), store);
  const list = readCrashes(store);
  assert.equal(CRASH_MAX, 5);
  assert.equal(list.length, 5);
  assert.deepEqual(list.map((e) => e.message), ["boom 3", "boom 4", "boom 5", "boom 6", "boom 7"]);
  assert.equal(latestCrash(store).message, "boom 7");
  assert.equal(JSON.parse(store.data[CRASH_KEY]).length, 5);
});

test("a crash loop counts once and doesn't wipe the other slots", () => {
  const store = memory();
  recordCrash(new Error("first"), ctx(1), store);
  for (let i = 0; i < 20; i++) recordCrash(new Error("loop"), ctx(2, { now: 1_700_000_000_100 + i }), store);
  const list = readCrashes(store);
  assert.equal(list.length, 2);
  assert.equal(list[0].message, "first");
  assert.equal(list[1].message, "loop");
  assert.equal(list[1].count, 20);
  assert.equal(list[1].at, 1_700_000_000_119);
  // The same message on another screen is its own crash.
  recordCrash(new Error("loop"), ctx(3), store);
  assert.equal(readCrashes(store).length, 3);
});

test("the ResizeObserver loop message is skipped", () => {
  const store = memory();
  assert.equal(recordCrash("ResizeObserver loop completed with undelivered notifications.", ctx(1), store), null);
  assert.equal(recordCrash(new Error("ResizeObserver loop limit exceeded"), ctx(1), store), null);
  assert.deepEqual(readCrashes(store), []);
});

test("an entry has only the listed fields: no save data, no company name", () => {
  const save = JSON.stringify({ companyName: "Secret Corp", cash: 123, activeWorld: "space", biz: [] });
  const store = memory({ "pc-tycoon-save-v1": save });
  const entry = recordCrash(new TypeError("x is undefined"), { version: "0.0.39", route: "/boost#bonuses", screen: "360x800", now: 5 }, store);
  assert.deepEqual(Object.keys(entry).sort(), ["at", "count", "message", "route", "screen", "source", "stack", "version", "world"].sort());
  assert.equal(entry.world, "space");
  assert.equal(entry.message, "TypeError: x is undefined");
  const raw = store.data[CRASH_KEY];
  assert.ok(!raw.includes("Secret Corp"));
  assert.ok(!raw.includes("companyName"));
  assert.equal(worldFromSave(memory({ "pc-tycoon-save-v1": JSON.stringify({ cash: 1 }) })), "earth");
  assert.equal(worldFromSave(memory()), "");
});

test("errors, rejection reasons, strings and odd values all become a message", () => {
  assert.equal(describeError(new Error("plain")).message, "plain");
  assert.equal(describeError({ reason: new RangeError("bad range") }).message, "RangeError: bad range");
  assert.equal(describeError("just text").message, "just text");
  assert.equal(describeError({ code: 7 }).message, '{"code":7}');
  assert.equal(describeError(undefined).message, "Unknown error");
  const loop = {};
  loop.self = loop;
  assert.equal(typeof describeError(loop).message, "string");
  assert.ok(describeError("x".repeat(2000)).message.length <= 300);
});

test("stacks are cut short and long paths shrink to file names", () => {
  const stack = ["Error: boom", ...Array.from({ length: 40 }, (_, i) => `    at fn${i} (capacitor://localhost/assets/index-abc123.js:1:${i})`)].join("\n");
  const out = cleanStack(stack);
  assert.equal(out.split("\n").length, 12);
  assert.ok(out.length <= 1500);
  assert.ok(!out.includes("capacitor://"));
  assert.ok(out.includes("index-abc123.js:1:0"));
  assert.equal(cleanStack(undefined), "");
});

test("formatCrashReport makes a clean block for Stoat", () => {
  const store = memory();
  const err = new Error("boom");
  err.stack = "Error: boom\n    at a (https://example.test/assets/app.js:1:2)\n    at b ```weird```";
  const entry = recordCrash(err, { version: "0.0.39", route: "/rigs", screen: "320x640", world: "space", now: Date.UTC(2026, 11, 21, 12, 0, 0) }, store);
  const text = formatCrashReport(entry);
  assert.equal(
    text,
    [
      "**Tech Evolution Tycoon crash report**",
      "- Version: 0.0.39",
      "- When: 2026-12-21T12:00:00Z",
      "- Screen: /rigs",
      "- World: SPACE",
      "- Size: 320x640",
      "- Times: 1",
      "- Error: boom",
      "```",
      "Error: boom\nat a (app.js:1:2)\nat b '''weird'''",
      "```",
    ].join("\n"),
  );
  assert.equal(formatCrashReport(null), "");
  assert.equal(formatCrashReport({}), "");
  assert.ok(formatCrashReport({ message: "m" }).includes("- Version: unknown"));
});

test("bad or missing localStorage never throws", () => {
  const broken = {
    getItem: () => {
      throw new Error("blocked");
    },
    setItem: () => {
      throw new Error("full");
    },
    removeItem: () => {
      throw new Error("blocked");
    },
  };
  assert.deepEqual(readCrashes(broken), []);
  assert.equal(recordCrash(new Error("x"), ctx(1), broken), null);
  assert.equal(clearCrashes(broken), false);
  assert.equal(worldFromSave(broken), "");
  assert.deepEqual(readCrashes(null), []);
  assert.equal(recordCrash(new Error("x"), ctx(1), null), null);
  // No window at all (node): the default storage is just missing.
  assert.deepEqual(readCrashes(), []);
  assert.equal(recordCrash(new Error("x")), null);
  // Junk in the slot.
  for (const junk of ["not json", "{}", "42", JSON.stringify([null, 5, { message: 3 }, { message: "ok", screen: "<b>", world: "mars", count: -4 }])]) {
    const store = memory({ [CRASH_KEY]: junk });
    const list = readCrashes(store);
    assert.ok(Array.isArray(list));
    if (list.length) assert.deepEqual(list, [{ at: 0, version: "", route: "", world: "", message: "ok", stack: "", screen: "", source: "", count: 1 }]);
    recordCrash(new Error("after junk"), ctx(1), store);
    assert.equal(latestCrash(store).message, "after junk");
  }
});

test("CLEAR empties the list", () => {
  const store = memory();
  recordCrash(new Error("a"), ctx(1), store);
  assert.equal(clearCrashes(store), true);
  assert.deepEqual(readCrashes(store), []);
  assert.equal(latestCrash(store), null);
});
