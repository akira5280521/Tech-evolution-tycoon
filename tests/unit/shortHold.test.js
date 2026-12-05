import { test, beforeEach } from "node:test";
import assert from "node:assert/strict";
import { heldShort, resetShortHold } from "../../src/lib/shortHold.js";

beforeEach(() => resetShortHold());

// Feed a row a pattern of short (1) / fed (0) frames every 250 ms and record
// whether the warning shows on each frame.
function run(id, pattern, frames, cycleMs = 2600) {
  const shown = [];
  for (let i = 0; i < frames; i++) {
    const short = pattern[i % pattern.length] === "1";
    shown.push(heldShort(id, short ? ["paper"] : [], short ? 0 : 1, cycleMs, i * 250).list.length > 0);
  }
  return shown;
}

test("a row short most of the time shows a steady warning through brief deliveries", () => {
  const shown = run("loom", "1111111110", 80);
  assert.ok(shown.every(Boolean), "never blinks off");
});

test("a row fed most of the time never shows the warning for a brief dip", () => {
  const shown = run("radios", "0000000001", 80);
  assert.ok(!shown.some(Boolean), "never blinks on");
});

test("a row that runs dry shows the warning within a few seconds, and clears once fed", () => {
  const dry = run("tubes", "0", 4).concat(run("tubes-x", "1", 1));
  assert.equal(dry.at(-1), true, "starved from the start shows at once");
  resetShortHold();
  const t = [];
  for (let i = 0; i < 80; i++) t.push(heldShort("cpu", i >= 4 ? ["silicon"] : [], i >= 4 ? 0 : 1, 2600, i * 250).list.length > 0);
  const on = t.indexOf(true);
  assert.ok(on > 4 && on * 250 < 5000, `on after ${on * 250} ms`);
  const back = [];
  for (let i = 80; i < 200; i++) back.push(heldShort("cpu", [], 1, 2600, i * 250).list.length > 0);
  assert.equal(back.at(-1), false);
  // Once it goes off it stays off.
  const off = back.indexOf(false);
  assert.ok(back.slice(off).every((x) => !x));
});

test("while held, the text keeps the short state, not 'running at 100%'", () => {
  heldShort("loom", ["paper"], 0, 2600, 0);
  const r = heldShort("loom", [], 1, 2600, 250);
  assert.deepEqual(r.list, ["paper"]);
  assert.equal(r.fed, 0);
});

test("while shown, the list keeps every material it has named", () => {
  heldShort("radios", ["glass", "filament"], 0, 3000, 0);
  assert.deepEqual(heldShort("radios", ["filament"], 0, 3000, 250).list, ["glass", "filament"]);
});

test("while shown, the percentage climbs as a shortage eases", () => {
  resetShortHold();
  heldShort("relay", ["copper"], 0, 2600, 0);
  assert.equal(heldShort("relay", ["copper"], 0.2, 2600, 250).fed, 0.2);
  assert.equal(heldShort("relay", ["copper"], 0.6, 2600, 500).fed, 0.6);
  // A moment fully fed keeps the last short value, not 100%.
  assert.equal(heldShort("relay", [], 1, 2600, 750).fed, 0.6);
});

// BusinessRow's memo redraws a row every tick while its warning is up, so the
// smoothed level can take it down (Dec 5, 2026).
test("shortShown reports whether a row's warning is up", async () => {
  const { heldShort, resetShortHold, shortShown } = await import("../../src/lib/shortHold.js");
  resetShortHold();
  assert.equal(shortShown("loom"), false, "never looked at");
  heldShort("loom", ["paper"], 0.2, 3000, 1000);
  assert.equal(shortShown("loom"), true);
  // Fed again for a long while: the level falls and the warning goes.
  heldShort("loom", [], 1, 3000, 60000);
  assert.equal(shortShown("loom"), false);
  resetShortHold();
  assert.equal(shortShown("loom"), false);
});
