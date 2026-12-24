// The shared top bar, stats bar and status line read their figures from
// src/lib/hudFigures.js (UI redesign R1, Andrew Dec 22, 2026).
import { test } from "node:test";
import assert from "node:assert/strict";
import { freshState } from "../../src/lib/playState.js";
import { BUSINESSES, OFFLINE_RATE } from "../../src/lib/gameConfig.js";
import { businessIncomePerSecond, incomePerSecond } from "../../src/lib/empire.js";
import { alertCountLabel, alertItems, eraHud, offlinePerHour } from "../../src/lib/hudFigures.js";
import { ensureSpace, switchWorld } from "../../src/lib/world.js";

function run(owned = 8, managed = 8) {
  const s = freshState(0);
  s.cash = 5e9;
  BUSINESSES.forEach((cfg, i) => {
    if (i < owned) Object.assign(s.biz[i], { owned: 40 - i * 3, manager: i < managed });
  });
  return s;
}

test("eraHud: the decade and name of Earth's furthest business, as the game names them", () => {
  const s = run(8);
  assert.deepEqual(eraHud(s), { index: 7, decade: "1920s", name: BUSINESSES[7].name });
  assert.deepEqual(eraHud(freshState(0)), { index: 0, decade: "1800s", name: BUSINESSES[0].name });
  // Space on screen: still Earth's era.
  s.singularities = 1;
  ensureSpace(s);
  s.worlds.space.biz.forEach((st) => Object.assign(st, { owned: 10 }));
  switchWorld(s, "space");
  assert.equal(eraHud(s).decade, "1920s");
});

test("offlinePerHour: managed rows only, at OFFLINE_RATE, per hour", () => {
  const now = 1e6;
  const all = run(8, 8);
  assert.ok(Math.abs(offlinePerHour(all, now) - incomePerSecond(all, now) * OFFLINE_RATE * 3600) <= 1e-6 * offlinePerHour(all, now));
  const some = run(8, 3);
  assert.ok(offlinePerHour(some, now) < offlinePerHour(all, now));
  assert.ok(offlinePerHour(some, now) > 0);
  assert.equal(offlinePerHour(run(8, 0), now), 0);
  assert.equal(offlinePerHour(null, now), 0);
  // Nothing changes on the state.
  const before = JSON.stringify(some.biz);
  offlinePerHour(some, now);
  assert.equal(JSON.stringify(some.biz), before);
  // Space on screen: Space's managed rows, no plants.
  const sp = run(8, 8);
  sp.singularities = 1;
  ensureSpace(sp);
  sp.worlds.space.biz[0] = { ...sp.worlds.space.biz[0], owned: 50, manager: true };
  switchWorld(sp, "space");
  assert.ok(Math.abs(offlinePerHour(sp, now) - businessIncomePerSecond(sp, now) * OFFLINE_RATE * 3600) < 1e-6 * Math.max(1, offlinePerHour(sp, now)));
});

test("alertItems: ready dots first, then short rooms; each says where to go", () => {
  const s = run(8, 8);
  const items = alertItems(s, 1e6);
  assert.ok(items.length > 0);
  assert.ok(items.every((it) => typeof it.id === "string" && typeof it.to === "string" && it.to.startsWith("/")));
  assert.equal(items[0].kind, "upgrade-ready");
  assert.equal(items[0].to, "/boost");
  // Research done comes first.
  s.techDone = [...(s.techDone || []), "x-test-tech"];
  assert.equal(alertItems(s, 1e6)[0].kind, "research-done");
  assert.equal(alertItems(s, 1e6)[0].to, "/research");
  // Viewed dots drop out.
  s.readySeen = { seeded: true, boost: items.filter((i) => i.kind === "upgrade-ready").map((i) => i.id.slice(6)), research: [], tech: ["x-test-tech", ...(s.techDone || [])], hq: [] };
  assert.equal(alertItems(s, 1e6).some((i) => i.kind === "upgrade-ready"), false);
  assert.deepEqual(alertItems(null), []);
});

test("alertCountLabel: blank, 1-9, then 9+", () => {
  assert.equal(alertCountLabel(0), "");
  assert.equal(alertCountLabel(1), "1");
  assert.equal(alertCountLabel(9), "9");
  assert.equal(alertCountLabel(10), "9+");
  assert.equal(alertCountLabel(-3), "");
  assert.equal(alertCountLabel("x"), "");
});
