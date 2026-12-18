import { test } from "node:test";
import assert from "node:assert/strict";
import { ICON_GRID, ICON_MOTION, hasIconMotion, motionLaps, motionMarks, motionStep } from "../../src/lib/iconMotion.js";
import { BUSINESSES } from "../../src/lib/gameConfig.js";

const MOVING = ["loom", "punchcards", "radios", "relay", "tubes", "mainframes", "minis"];

test("only rows with real moving parts have icon motion", () => {
  assert.deepEqual(Object.keys(ICON_MOTION).sort(), [...MOVING].sort());
  for (const id of MOVING) assert.ok(BUSINESSES.some((cfg) => cfg.id === id), `${id} is a row id`);
  // Static chips and materials stay still (Chipwright 4004 is the cpu row).
  for (const id of ["cpu", "gpu", "sand", "silicon", "wafers", "timber", "paper"]) {
    assert.equal(hasIconMotion(id), false, id);
    assert.deepEqual(motionMarks(id, 0), []);
    assert.equal(motionStep(id, { cycleStart: 1000, cycleMs: 5000, now: 3000, loop: true }), -1);
  }
});

test("every mark of every step stays on the 128 grid in whole pixels", () => {
  for (const [id, spec] of Object.entries(ICON_MOTION)) {
    for (let step = 0; step < spec.steps; step++) {
      const marks = motionMarks(id, step);
      assert.ok(marks.length > 0, `${id} step ${step} draws something`);
      for (const m of marks) {
        for (const k of ["x", "y", "w", "h"]) assert.ok(Number.isInteger(m[k]), `${id} ${k} integer`);
        assert.ok(m.x >= 0 && m.y >= 0 && m.x + m.w <= ICON_GRID && m.y + m.h <= ICON_GRID, `${id} step ${step} inside`);
        assert.match(m.c, /^rgba\(/, "low-contrast tint, not a solid fill");
      }
    }
  }
});

test("idle rows and missing clocks draw nothing", () => {
  assert.equal(motionStep("loom", { cycleStart: 0, cycleMs: 4000, now: 5000, loop: true }), -1);
  assert.equal(motionStep("loom", { cycleStart: 1000, cycleMs: 0, now: 5000, loop: true }), -1);
  assert.deepEqual(motionMarks("loom", -1), []);
});

test("the step follows the cycle and starts at 0 with it", () => {
  const spec = ICON_MOTION.punchcards;
  const cycleMs = spec.periodMs * 3; // three laps per cycle
  assert.equal(motionLaps(spec, cycleMs), 3);
  const start = 10_000;
  assert.equal(motionStep("punchcards", { cycleStart: start, cycleMs, now: start, loop: true }), 0);
  // One third of the way: one whole lap done, back at step 0.
  assert.equal(motionStep("punchcards", { cycleStart: start, cycleMs, now: start + cycleMs / 3, loop: true }), 0);
  // Half a lap in: half the steps.
  assert.equal(motionStep("punchcards", { cycleStart: start, cycleMs, now: start + spec.periodMs / 2, loop: true }), spec.steps / 2);
  // A managed row loops: the next cycle starts over.
  assert.equal(motionStep("punchcards", { cycleStart: start, cycleMs, now: start + cycleMs, loop: true }), 0);
});

test("a finished manual run holds its last step instead of looping", () => {
  const spec = ICON_MOTION.relay;
  const cycleMs = spec.periodMs;
  const last = motionStep("relay", { cycleStart: 1, cycleMs, now: 1 + cycleMs * 5, loop: false });
  assert.equal(last, spec.steps - 1);
});

test("very short cycles run at the calm period, not cycle speed", () => {
  const spec = ICON_MOTION.mainframes;
  const a = motionStep("mainframes", { cycleStart: 1, cycleMs: 100, now: 1, loop: true });
  const b = motionStep("mainframes", { cycleStart: 1, cycleMs: 100, now: 1 + spec.periodMs / spec.steps - 1, loop: true });
  assert.equal(a, b, "no step change inside one period step");
});

test("motionLaps is at least 1", () => {
  assert.equal(motionLaps(ICON_MOTION.loom, 10), 1);
  assert.equal(motionLaps(null, 1000), 1);
  assert.equal(motionLaps(ICON_MOTION.loom, ICON_MOTION.loom.periodMs * 10), 10);
});
