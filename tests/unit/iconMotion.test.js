import { test } from "node:test";
import { spawnSync } from "node:child_process";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { ICON_GRID, ICON_MOTION, hasIconMotion, motionLaps, motionMarks, motionStep, motionStrip } from "../../src/lib/iconMotion.js";
import { PNG } from "./pngSize.mjs";
import { BUSINESSES } from "../../src/lib/gameConfig.js";
import { SPACE_BUSINESSES } from "../../src/lib/worldSpace.js";

const MOVING = [
  "loom", "punchcards", "radios", "relay", "tubes", "mainframes", "minis",
  "homepc", "consoles",
  "supercomputers", "workstations", "laptops",
  "dialup", "multimedia", "accel3d", "gpu",
  "cloud", "phones",
  "tablets", "rgb", "ai", "quantum",
  "vr", "chatbots", "supercluster",
  "rockets", "satellites", "landers", "shuttles", "stations",
  "boosters", "orbitaldc", "asteroids", "dyson",
];
const SPACE = ["rockets", "satellites", "landers", "shuttles", "stations", "boosters", "orbitaldc", "asteroids", "dyson"];
const STRIPS = {
  homepc: 8, consoles: 20,
  supercomputers: 16, workstations: 12, laptops: 8,
  dialup: 12, multimedia: 12, accel3d: 12, gpu: 8,
  cloud: 12, phones: 12,
  tablets: 12, rgb: 12, ai: 16, quantum: 12,
  vr: 12, chatbots: 12, supercluster: 12,
  rockets: 12, satellites: 12, landers: 12, shuttles: 12, stations: 12,
  boosters: 12, orbitaldc: 12, asteroids: 12, dyson: 16,
};

test("only rows with real moving parts have icon motion", () => {
  assert.deepEqual(Object.keys(ICON_MOTION).sort(), [...MOVING].sort());
  for (const id of MOVING) {
    const rows = SPACE.includes(id) ? SPACE_BUSINESSES : BUSINESSES;
    assert.ok(rows.some((cfg) => cfg.id === id), `${id} is a row id`);
  }
  // Every Space world row has a strip.
  assert.deepEqual(SPACE_BUSINESSES.map((cfg) => cfg.id).sort(), [...SPACE].sort());
  // Static chips and materials stay still (Chipwright 4004 is the cpu row).
  for (const id of ["cpu", "ics", "transistors", "sand", "silicon", "wafers", "timber", "paper"]) {
    assert.equal(hasIconMotion(id), false, id);
    assert.deepEqual(motionMarks(id, 0), []);
    assert.equal(motionStep(id, { cycleStart: 1000, cycleMs: 5000, now: 3000, loop: true }), -1);
  }
});

test("every mark of every step stays on the 128 grid in whole pixels", () => {
  for (const [id, spec] of Object.entries(ICON_MOTION)) {
    if (spec.strip) continue; // strip rows draw full frames, checked below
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

test("1970s rows animate from vertical frame strips of the still icon's size", () => {
  for (const [id, frames] of Object.entries(STRIPS)) {
    const spec = ICON_MOTION[id];
    assert.equal(spec.steps, frames, id + " steps match its frames");
    assert.equal(motionStrip(id), "/icons/motion/" + id + "-strip.png");
    assert.equal(spec.marks, undefined, id + " draws frames, not marks");
    for (let step = 0; step < frames; step++) assert.deepEqual(motionMarks(id, step), []);
    const file = new URL("../../public" + spec.strip, import.meta.url);
    assert.deepEqual(PNG(file), [ICON_GRID, ICON_GRID * frames], id + " strip is stacked 128px frames");
    // Opaque RGB, like the still era icons (no alpha channel).
    assert.equal(readFileSync(file)[25], 2, id + " strip is RGB");
  }
  for (const id of MOVING.filter((m) => !STRIPS[m])) assert.equal(motionStrip(id), null, id + " uses marks");
  assert.equal(motionStrip("cpu"), null);
});

test("1970s strips rebuild byte-identically and pass the pixel invariants", () => {
  const r = spawnSync("python3", ["scripts/art/era_1970s_icon_motion.py", "--check"], { encoding: "utf8", cwd: new URL("../..", import.meta.url) });
  assert.equal(r.status, 0, r.stdout + r.stderr);
  assert.match(r.stdout, /byte-identical/);
});

test("1980s strips rebuild byte-identically and pass the pixel invariants", () => {
  const r = spawnSync("python3", ["scripts/art/era_1980s_icon_motion.py", "--check"], { encoding: "utf8", cwd: new URL("../..", import.meta.url) });
  assert.equal(r.status, 0, r.stdout + r.stderr);
  assert.match(r.stdout, /byte-identical/);
});

test("1990s-2020s strips rebuild byte-identically and pass the pixel invariants", () => {
  const r = spawnSync("python3", ["scripts/art/era_remaining_icon_motion.py", "--check"], { encoding: "utf8", cwd: new URL("../..", import.meta.url) });
  assert.equal(r.status, 0, r.stdout + r.stderr);
  assert.match(r.stdout, /byte-identical/);
});

test("Space world strips rebuild byte-identically and pass the pixel invariants", () => {
  const r = spawnSync("python3", ["scripts/art/space_world_icon_motion.py", "--check"], { encoding: "utf8", cwd: new URL("../..", import.meta.url) });
  assert.equal(r.status, 0, r.stdout + r.stderr);
  assert.match(r.stdout, /byte-identical/);
});

test("Space world rows animate from strips and idle Space rows draw nothing", () => {
  for (const id of SPACE) {
    assert.equal(motionStrip(id), "/icons/motion/" + id + "-strip.png");
    assert.equal(motionStep(id, { cycleStart: 0, cycleMs: 3000, now: 5000, loop: true }), -1, id + " idle");
    const cfg = SPACE_BUSINESSES.find((b) => b.id === id);
    const step = motionStep(id, { cycleStart: 1000, cycleMs: cfg.cycleMs, now: 1000 + cfg.cycleMs / 2 + 7, loop: true });
    assert.ok(step >= 0 && step < ICON_MOTION[id].steps, id + " working step " + step);
  }
});
