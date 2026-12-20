// Space Age Stage 3 C1 (Andrew, Dec 20, 2026): switching worlds. The world you
// go back to is paid for its time parked, from its paidTo stamp, at
// OFFLINE_RATE, up to the away cap; the same time is never paid twice.
import { test } from "node:test";
import assert from "node:assert/strict";
import { BUSINESSES, OFFLINE_RATE } from "../../src/lib/gameConfig.js";
import { freshState } from "../../src/lib/playState.js";
import { offlineCapMs } from "../../src/lib/empire.js";
import {
  activeWorldOf,
  enterWorld,
  ensureSpace,
  payParked,
  paySpaceOnScreen,
  payWorldAway,
  readEarthPaidTo,
  readWorld,
  saveWorlds,
  spaceOnScreen,
} from "../../src/lib/world.js";

const HOUR = 3600e3;
const T0 = Date.UTC(2026, 11, 20);

function forked() {
  const s = freshState(T0);
  s.singularities = 1;
  Object.assign(s.biz[0], { owned: 25, manager: true });
  ensureSpace(s);
  Object.assign(s.worlds.space.biz[0], { owned: 30, manager: true });
  s.worlds.space.paidTo = T0;
  return s;
}

// What `ms` of Space time pays a copy of the same world at `rate`.
function spacePay(ms, rate = OFFLINE_RATE) {
  const s = forked();
  return payWorldAway(s, "space", ms, offlineCapMs(s), rate, T0);
}

test("entering Space pays it for its time parked, at OFFLINE_RATE", () => {
  const s = forked();
  const r = enterWorld(s, "space", T0 + 2 * HOUR);
  assert.ok(r);
  assert.equal(r.ms, 2 * HOUR);
  assert.ok(r.paid > 0);
  assert.equal(r.paid, spacePay(2 * HOUR));
  assert.ok(Math.abs(r.paid - spacePay(2 * HOUR, 1) * OFFLINE_RATE) < 1e-6 * r.paid);
  assert.equal(activeWorldOf(s), "space");
  assert.equal(s.cash, r.paid);
  assert.equal(s.biz[0].id, "rockets");
  assert.equal(s.worlds.earth.paidTo, T0 + 2 * HOUR, "Earth stamped as it's parked");
  assert.ok(s.biz.every((row) => !row.cycleStart && !row.paidLaps), "row clocks restart");
});

test("entering Earth replays it for its time parked; Space is stamped", () => {
  const s = forked();
  enterWorld(s, "space", T0);
  const earthCash = s.worlds.earth.cash;
  const r = enterWorld(s, "earth", T0 + 3 * HOUR);
  assert.ok(r);
  assert.equal(r.ms, 3 * HOUR);
  assert.ok(r.paid > 0, "Earth's managers earned while parked");
  assert.equal(activeWorldOf(s), "earth");
  assert.equal(s.biz.length, BUSINESSES.length);
  assert.ok(s.cash > earthCash);
  assert.equal(s.worlds.space.paidTo, T0 + 3 * HOUR);
});

test("parked for days: capped at the player's own away cap", () => {
  const s = forked();
  const cap = offlineCapMs(s);
  const r = enterWorld(s, "space", T0 + 10 * 24 * HOUR);
  assert.equal(r.ms, cap);
  assert.equal(r.paid, spacePay(cap));
});

test("no double pay: coming back to the app, then switching, pays each moment once", () => {
  const s = forked();
  const first = payParked(s, T0 + HOUR);
  assert.equal(first, spacePay(HOUR));
  assert.equal(s.worlds.space.paidTo, T0 + HOUR);
  assert.equal(payParked(s, T0 + HOUR), 0, "nothing owed twice");
  const r = enterWorld(s, "space", T0 + 3 * HOUR);
  assert.equal(r.ms, 2 * HOUR, "only the time since the last payment");
  const once = forked();
  const whole = enterWorld(once, "space", T0 + 3 * HOUR);
  assert.ok(Math.abs(first + r.paid - whole.paid) <= 1e-6 * whole.paid, "split the same as whole");
});

test("with Space on screen, coming back pays parked Earth (full replay) and Space's managers", () => {
  const s = forked();
  enterWorld(s, "space", T0);
  const spaceCash = s.cash;
  const earthCash = s.worlds.earth.cash;
  payParked(s, T0 + 2 * HOUR);
  assert.equal(activeWorldOf(s), "space", "still on Space after the Earth replay");
  assert.ok(s.worlds.earth.cash > earthCash);
  assert.equal(s.worlds.earth.paidTo, T0 + 2 * HOUR);
  assert.equal(s.cash, spaceCash, "payParked leaves the world on screen alone");
  const paid = paySpaceOnScreen(s, HOUR, offlineCapMs(s), OFFLINE_RATE, T0 + 3 * HOUR);
  assert.ok(paid > 0);
  assert.equal(s.cash, spaceCash + paid);
  assert.equal(paySpaceOnScreen(forked(), HOUR, offlineCapMs(s)), 0, "only with Space on screen");
});

test("can't switch to the world already on screen, or to Space before it opens", () => {
  const s = forked();
  assert.equal(enterWorld(s, "earth", T0), null);
  assert.equal(enterWorld(freshState(T0), "space", T0), null);
  assert.equal(enterWorld(s, "mars", T0), null);
  assert.equal(spaceOnScreen(s), false);
});

test("saves: the world on screen is stamped at the save, the parked one keeps its stamp", () => {
  const s = forked();
  let out = saveWorlds(s, T0 + 5);
  assert.equal(out.worlds.space.paidTo, T0);
  assert.equal(out.worlds.earthPaidTo, undefined);
  assert.equal(out.view, s);
  enterWorld(s, "space", T0 + 10);
  out = saveWorlds(s, T0 + 20);
  assert.equal(out.view.activeWorld, "earth", "written Earth-side up");
  assert.equal(out.worlds.space.paidTo, T0 + 20);
  assert.equal(out.worlds.earthPaidTo, T0 + 10);
  assert.equal(readEarthPaidTo(out.worlds), T0 + 10);
  assert.equal(readWorld(JSON.parse(JSON.stringify(out.worlds.space)), "space").paidTo, T0 + 20);
  for (const bad of [undefined, null, {}, { earthPaidTo: -1 }, { earthPaidTo: "x" }]) assert.equal(readEarthPaidTo(bad), null);
  assert.equal(activeWorldOf(s), "space", "saving doesn't switch");
});
