// Space Age Stage 2 (Andrew, Dec 19, 2026): two worlds in the save, hidden
// behind the first fork. Per-world: cash, lifetime, biz, upgrades, upgradeJob.
import { test } from "node:test";
import assert from "node:assert/strict";
import { BUSINESSES, investorsFor, OFFLINE_CAP_MS } from "../../src/lib/gameConfig.js";
import { SPACE_BUSINESSES } from "../../src/lib/worldSpace.js";
import {
  WORLD_FIELDS,
  activeWorldOf,
  earthLifetime,
  earthView,
  ensureSpace,
  freshSpaceWorld,
  ladderOf,
  payWorldAway,
  readActiveWorld,
  readWorld,
  readWorlds,
  resetWorlds,
  spaceOpen,
  switchWorld,
  writeWorlds,
} from "../../src/lib/world.js";
import { applyFork, applyPrestige, freshState, prestigeGain } from "../../src/lib/playState.js";
import { migrateSave } from "../../src/lib/gameSave.js";
import { offlineCapMs, snapshotMeta } from "../../src/lib/empire.js";

const forked = (extra = {}) => Object.assign(freshState(0), { singularities: 1 }, extra);

test("the per-world fields are cash, lifetime, biz, upgrades and upgradeJob", () => {
  assert.deepEqual(WORLD_FIELDS, ["cash", "lifetime", "biz", "upgrades", "upgradeJob"]);
});

test("a fresh run is on Earth with no parked world; Space opens at the first fork", () => {
  const s = freshState(0);
  assert.equal(s.activeWorld, "earth");
  assert.deepEqual(s.worlds, {});
  assert.equal(spaceOpen(s), false);
  assert.equal(ensureSpace(s), false);
  assert.deepEqual(s.worlds, {});
  const f = forked();
  assert.equal(spaceOpen(f), true);
  assert.equal(ensureSpace(f), true);
  assert.deepEqual(f.worlds.space, freshSpaceWorld());
  assert.equal(ensureSpace(f), false, "only once");
});

test("Space starts with one Sounding Rocket and nothing else", () => {
  const w = freshSpaceWorld();
  assert.equal(w.biz.length, SPACE_BUSINESSES.length);
  assert.equal(w.biz[0].id, "rockets");
  assert.deepEqual(w.biz.map((b) => b.owned), SPACE_BUSINESSES.map((_, i) => (i === 0 ? 1 : 0)));
  assert.deepEqual({ cash: w.cash, lifetime: w.lifetime, upgrades: w.upgrades, upgradeJob: w.upgradeJob }, { cash: 0, lifetime: 0, upgrades: {}, upgradeJob: null });
});

test("ladderOf follows the active world", () => {
  assert.equal(ladderOf(freshState(0)), BUSINESSES);
  assert.equal(ladderOf({ activeWorld: "space" }), SPACE_BUSINESSES);
  assert.equal(ladderOf({ activeWorld: "mars" }), BUSINESSES);
  assert.equal(ladderOf(undefined), BUSINESSES);
});

test("switchWorld swaps the five fields both ways and back to the same state", () => {
  const s = forked({ cash: 123, lifetime: 456, upgrades: { tubes: { rev: true, spd: false } }, upgradeJob: null });
  ensureSpace(s);
  s.worlds.space.cash = 7;
  const earthBiz = s.biz;
  const before = JSON.stringify(s);
  assert.equal(switchWorld(s, "space"), true);
  assert.equal(activeWorldOf(s), "space");
  assert.equal(s.cash, 7);
  assert.equal(s.biz[0].id, "rockets");
  assert.equal(s.worlds.space, undefined);
  assert.equal(s.worlds.earth.cash, 123);
  assert.equal(s.worlds.earth.biz, earthBiz);
  assert.equal(earthLifetime(s), 456);
  assert.equal(switchWorld(s, "space"), false, "already there");
  assert.equal(switchWorld(s, "earth"), true);
  assert.equal(JSON.stringify(s), before);
  assert.equal(switchWorld(freshState(0), "space"), false, "Space not open");
});

test("earthView: the same object on Earth, an Earth-side-up copy on Space", () => {
  const s = forked({ cash: 5 });
  ensureSpace(s);
  assert.equal(earthView(s), s);
  switchWorld(s, "space");
  const v = earthView(s);
  assert.notEqual(v, s);
  assert.equal(v.cash, 5);
  assert.equal(v.activeWorld, "earth");
  assert.equal(v.worlds.space.biz[0].id, "rockets");
  assert.equal(s.activeWorld, "space", "the original is untouched");
});

test("reader: undefined and bad values read as Earth only; rows match by id", () => {
  for (const raw of [undefined, null, 3, "x", [], {}, { space: null }, { space: "bad" }, { space: [] }]) assert.deepEqual(readWorlds(raw), {});
  for (const raw of [undefined, null, "earth", "mars", 2]) assert.equal(readActiveWorld(raw), "earth");
  assert.equal(readActiveWorld("space"), "space");
  const w = readWorld(
    {
      cash: -5,
      lifetime: NaN,
      biz: [{ id: "satellites", owned: 3.7, manager: true, progress: 9e9 }, { id: "nope", owned: 99 }, null],
      upgrades: { rockets: { rev: 1 }, tubes: { rev: true } },
      upgradeJob: { id: "rockets", startedAt: 5, readyAt: 1 },
    },
    "space",
  );
  assert.equal(w.cash, 0);
  assert.equal(w.lifetime, 0);
  assert.equal(w.biz[1].owned, 3);
  assert.equal(w.biz[1].manager, true);
  assert.equal(w.biz[1].progress, SPACE_BUSINESSES[1].cycleMs);
  assert.equal(w.biz[0].owned, 1, "missing rows start fresh");
  assert.deepEqual(w.upgrades, { rockets: { rev: true, spd: false } }, "Earth ids dropped");
  assert.equal(w.upgradeJob, null);
});

test("old saves load as Earth only, and a save round-trips its Space world", () => {
  const old = migrateSave({ version: 20, cash: 10, lifetime: 20, biz: [] });
  assert.deepEqual(old.worlds, {});
  assert.equal(old.activeWorld, "earth");
  const s = forked();
  ensureSpace(s);
  s.worlds.space.biz[0].owned = 12;
  s.worlds.space.biz[0].manager = true;
  s.worlds.space.cash = 99;
  const back = migrateSave({ version: 20, cash: 1, lifetime: 1, biz: [], worlds: JSON.parse(JSON.stringify(writeWorlds(s.worlds))), activeWorld: "space" });
  assert.equal(back.activeWorld, "space");
  assert.equal(back.worlds.space.cash, 99);
  assert.equal(back.worlds.space.biz[0].owned, 12);
  assert.equal(back.worlds.space.biz[0].manager, true);
});

test("away pay: a parked world's managers earn, up to the away cap, on their own", () => {
  const s = forked();
  ensureSpace(s);
  const rocket = s.worlds.space.biz[0];
  rocket.owned = 10;
  assert.equal(payWorldAway(s, "space", 3600e3, offlineCapMs(s)), 0, "no manager, no pay");
  rocket.manager = true;
  const hour = payWorldAway(s, "space", 3600e3, offlineCapMs(s));
  assert.ok(hour > 0);
  assert.equal(s.worlds.space.cash, hour);
  assert.equal(s.worlds.space.lifetime, hour);
  assert.equal(s.cash, 0, "Earth's cash untouched");
  const a = forked();
  ensureSpace(a);
  Object.assign(a.worlds.space.biz[0], { owned: 10, manager: true });
  const b = JSON.parse(JSON.stringify(a));
  const capped = payWorldAway(a, "space", 10 * 24 * 3600e3, offlineCapMs(a));
  const day = payWorldAway(b, "space", offlineCapMs(b), offlineCapMs(b));
  assert.equal(capped, day, "capped at the player's own away cap");
  assert.equal(offlineCapMs(a), OFFLINE_CAP_MS);
  const c = JSON.parse(JSON.stringify(b));
  c.worlds.space.cash = 0;
  c.worlds.space.biz[0].progress = 0;
  const half = payWorldAway(c, "space", 3600e3, offlineCapMs(c), 0.5);
  assert.ok(Math.abs(half - hour / 2) < 1e-9 * hour, "rate scales the pay");
  assert.equal(payWorldAway(a, "earth", 3600e3, offlineCapMs(a)), 0, "no parked Earth while Earth is on screen");
});

test("prestige: both worlds start over and investors come from Earth's run only", () => {
  const s = forked({ lifetime: 1e15 });
  ensureSpace(s);
  s.worlds.space.lifetime = 1e30;
  s.worlds.space.biz[0].owned = 50;
  const want = investorsFor(1e15);
  assert.equal(prestigeGain(s), want);
  switchWorld(s, "space");
  assert.equal(prestigeGain(s), want, "same with Space on screen");
  const { next, gained } = applyPrestige(s, 0);
  assert.equal(gained, want);
  assert.equal(next.activeWorld, "earth");
  assert.equal(next.biz[0].id ?? BUSINESSES[0].id, BUSINESSES[0].id);
  assert.equal(next.biz.length, BUSINESSES.length);
  assert.deepEqual(next.worlds.space, freshSpaceWorld());
});

test("fork: both worlds start over; the first fork opens Space", () => {
  const s = Object.assign(freshState(0), { investors: 1e9 });
  const r = applyFork(s, 0);
  assert.ok(r, "fork allowed");
  assert.equal(r.next.singularities, 1);
  assert.equal(r.next.activeWorld, "earth");
  assert.deepEqual(r.next.worlds.space, freshSpaceWorld());
  const t = forked({ investors: 1e12 });
  ensureSpace(t);
  t.worlds.space.cash = 77;
  switchWorld(t, "space");
  const r2 = applyFork(t, 0);
  assert.ok(r2);
  assert.equal(r2.next.activeWorld, "earth");
  assert.equal(r2.next.biz.length, BUSINESSES.length);
  assert.deepEqual(r2.next.worlds.space, freshSpaceWorld());
});

test("before the first fork there is never a Space world, even after a prestige", () => {
  const s = Object.assign(freshState(0), { lifetime: 1e15 });
  const { next } = applyPrestige(s, 0);
  assert.deepEqual(next.worlds, {});
  assert.deepEqual(resetWorlds(freshState(0)).worlds, {});
});

test("a challenge keeps the parked Space world as it is", () => {
  const s = forked();
  ensureSpace(s);
  s.worlds.space.cash = 42;
  const meta = snapshotMeta(s, { resetRunUpgrades: true });
  assert.equal(meta.worlds.space.cash, 42);
  assert.notEqual(meta.worlds.space, s.worlds.space, "a copy");
  assert.equal(meta.activeWorld, "earth");
});
