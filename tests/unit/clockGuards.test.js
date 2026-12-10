// Clock moved back, badge cadence and the away budget (Dec 9, 2026).
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { settleStageClock } from "../../src/lib/facilities.js";
import { LAB_CLEAN, LAB_OVERCLOCK, rewindBoostClock, settleLabClock } from "../../src/lib/empire.js";
import { OFFLINE_CAP_MS, cappedTick, visibleCatchup } from "../../src/lib/gameConfig.js";

const now = 1_800_000_000_000;

test("a stage that started after now restarts from now with its own length", () => {
  const job = { id: "room-servers-1", kind: "room", startedAt: now + 3 * 86400e3, readyAt: now + 3 * 86400e3 + 60e3 };
  const fixed = settleStageClock(job, now);
  assert.equal(fixed.startedAt, now);
  assert.equal(fixed.readyAt, now + 60e3);
  assert.equal(fixed.id, job.id);
});

test("a stage on a clock running forward is left exactly as it is", () => {
  const job = { id: "x", kind: "install", startedAt: now - 5e3, readyAt: now + 55e3 };
  assert.equal(settleStageClock(job, now), job);
  assert.equal(settleStageClock(null, now), null);
});

test("lab timers never run longer than one real timer after the clock moves back", () => {
  const state = { lab: { overclockUntil: now + 9e9, coolUntil: now + 9e9, cleanUntil: now + 9e9 } };
  settleLabClock(state, now);
  assert.equal(state.lab.overclockUntil, now + LAB_OVERCLOCK.ms);
  assert.equal(state.lab.coolUntil, now + LAB_OVERCLOCK.ms + LAB_OVERCLOCK.coolMs);
  assert.equal(state.lab.cleanUntil, now + LAB_CLEAN.ms);
});

test("running lab timers are untouched while the clock runs forward", () => {
  const lab = { overclockUntil: now + 1000, coolUntil: now + 2000, cleanUntil: 0 };
  const state = { lab: { ...lab } };
  settleLabClock(state, now);
  assert.deepEqual(state.lab, lab);
});

test("a boost keeps exactly the time it had left when the clock moves back", () => {
  const state = { boostUntil: now + 10 * 60e3 };
  rewindBoostClock(state, 2 * 3600e3);
  assert.equal(state.boostUntil, now + 10 * 60e3 - 2 * 3600e3);
  const none = { boostUntil: 0 };
  rewindBoostClock(none, 5000);
  assert.equal(none.boostUntil, 0);
  const s = { boostUntil: now };
  rewindBoostClock(s, -5);
  assert.equal(s.boostUntil, now);
});

test("the away budget: a full refill on return, spent by catch-up, earned back in play (pinned)", () => {
  // Unchanged on purpose (owner, Dec 9, 2026): this decides what short
  // background trips pay.
  const jump = visibleCatchup(10 * 60e3, OFFLINE_CAP_MS);
  assert.equal(jump.away, 10 * 60e3);
  assert.equal(jump.budget, OFFLINE_CAP_MS - 10 * 60e3);
  assert.equal(visibleCatchup(250, OFFLINE_CAP_MS), null);
  const live = cappedTick(250, false, 1000);
  assert.deepEqual(live, { dt: 250, budget: 1250 });
  const src = readFileSync(new URL("../../src/hooks/useGame.js", import.meta.url), "utf8");
  const onVisibility = src.slice(src.indexOf("payAway(s, rawAway"), src.indexOf("payAway(s, rawAway") + 200);
  assert.match(onVisibility, /awayBudget = OFFLINE_CAP_MS;/, "returning to the screen refills the whole away budget");
});

test("badges are checked on a 5 s cadence while time passes, not every 250 ms tick", () => {
  const src = readFileSync(new URL("../../src/hooks/useGame.js", import.meta.url), "utf8");
  assert.match(src, /const BADGE_EVERY_MS = 5000;/);
  const tick = src.slice(src.indexOf("const tick = () => {"), src.indexOf("const tick = () => {") + 600);
  assert.match(tick, /wall - lastBadges >= BADGE_EVERY_MS/);
  assert.doesNotMatch(tick, /\n {6}collectBadges\(stateRef\.current\);\n/);
});
