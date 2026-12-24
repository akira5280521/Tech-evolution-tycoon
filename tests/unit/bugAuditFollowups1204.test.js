// Dec 4, 2026 audit follow-ups: lock text, placeholder racks, the built case in
// the bench room, the upgrade install countdown and the named storage disk.
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync, existsSync } from "node:fs";
import { BUSINESSES } from "../../src/lib/gameConfig.js";
import { PARTS, diskToAdd } from "../../src/lib/facilities.js";
import { RESEARCH } from "../../src/lib/research.js";
import { roomStatus } from "../../src/lib/roomStatus.js";
import { BENCH_ROOM, SERVERS_ROOM, pickVariant, placeholdersFor, roomUnlockIds } from "../../src/lib/rooms/index.js";
import { CASE_FRONTS, BUILT_CASE_SLOT } from "../../src/lib/rooms/benchCases.js";
import { PLACEHOLDER_RACK_SPOTS, STAND_IN_SPRITE_IDS, standInSprite, unsprited } from "../../src/lib/rooms/placeholderRacks.js";
import { yearReachedAt } from "../../src/lib/techFog.js";
import { HOWTO_GUIDES } from "../../src/lib/howto.js";
import { TIPS } from "../../src/lib/tips.js";
import { installSecondsLeft } from "../../src/lib/empire.js";

const pub = (p) => new URL(`../../public${p}`, import.meta.url);
const pngSize = (p) => { const b = readFileSync(pub(p)); return [b.readUInt32BE(16), b.readUInt32BE(20)]; };
const ALL_DONE = RESEARCH.map((r) => r.id);
const atYear = (year, facilities = {}) => {
  let idx = 0;
  while (idx < BUSINESSES.length - 1 && yearReachedAt(idx) < year) idx++;
  const y = yearReachedAt(idx);
  return { biz: BUSINESSES.map((_, i) => ({ owned: i <= idx ? 30 : 0 })), techDone: RESEARCH.filter((r) => r.year <= y && !r.soon).map((r) => r.id), bestEra: idx, supply: {}, cash: 1e30, facilities };
};

test("the room draws the case the bench PC was built with, flat from the front", () => {
  const cases = PARTS.filter((p) => p.kind === "case");
  const handledByPrimary = new Set(["k-atdesk"]);
  for (const c of cases) {
    if (handledByPrimary.has(c.id)) continue;
    assert.ok(CASE_FRONTS[c.id], `${c.id} has a front view`);
  }
  for (const [id, [w, h]] of Object.entries(CASE_FRONTS)) {
    const file = `/rooms/bench/sprites/cases/${id.slice(2)}.png`;
    assert.ok(existsSync(pub(file)), file);
    assert.deepEqual(pngSize(file), [w, h], `${id} size matches its table entry`);
    const v = BUILT_CASE_SLOT.variants.find((x) => x.unlockId === id);
    assert.ok(v.x >= 60 && v.x + v.w <= 190 && v.y + v.h === 112 && v.y >= 40, `${id} stands on the desk where the old case did`);
  }
  // Built with a mid-tower: it shows, with no Home Computer count needed.
  const slot = BENCH_ROOM.slots.find((s) => s.id === "built-case");
  const pick = (parts, homepc = 1) => {
    const s = atYear(2018, { bench: parts });
    s.biz[BUSINESSES.findIndex((b) => b.id === "homepc")].owned = homepc;
    return pickVariant(s, slot, "bench")?.unlockId || null;
  };
  assert.equal(pick({ "k-o11": 1 }), "k-o11");
  assert.equal(pick({ "k-xt": 1 }), "k-xt");
  assert.equal(pick({}), null);
  // The AT desktop belongs to "case-primary"; the tower and Baby AT are not drawn twice.
  assert.equal(pick({ "k-atdesk": 1 }), null);
  assert.equal(pick({ "k-attower": 1 }, 10), "k-attower");
  assert.equal(pick({ "k-attower": 1 }, 60), null);
  assert.equal(pick({ "k-babyat": 1 }, 50), "k-babyat");
  assert.equal(pick({ "k-babyat": 1 }, 120), null);
  // Whole computers with a built-in case show their own front.
  assert.equal(pick({ "b-imac": 1 }), "b-imac");
  assert.equal(pick({ "b-pm6100": 1 }), "b-pm6100");
});

test("owned machines with no room picture stand in the back row with their own sprite", () => {
  const ids = roomUnlockIds(SERVERS_ROOM);
  const missing = unsprited(ids).map((p) => p.id);
  assert.ok(missing.length >= 30, `${missing.length} machines still have no picture`);
  assert.ok(missing.includes("cdc6600") && missing.includes("fugaku"));
  assert.ok(!missing.includes("cray1"));
  const owned = Object.fromEntries(missing.slice(0, 8).map((id) => [id, 1]));
  const racks = placeholdersFor(SERVERS_ROOM, { facilities: { servers: { ...owned, cray1: 1, tab601: 1 } } });
  assert.equal(racks.length, PLACEHOLDER_RACK_SPOTS.length);
  assert.ok(racks.every((r) => missing.includes(r.partId)));
  assert.deepEqual(placeholdersFor(SERVERS_ROOM, { facilities: { servers: { cray1: 1 } } }), []);
  assert.deepEqual(placeholdersFor(BENCH_ROOM, { facilities: { servers: owned } }), []);
  assert.ok(existsSync(pub("/rooms/servers/sprites/placeholder-rack.png")));
  // Dec 23, 2026 (Draft PR #298): every one of the 35 has its own 48 x 97 sprite.
  assert.deepEqual([...STAND_IN_SPRITE_IDS].sort(), [...missing].sort());
  for (const id of missing) {
    const sprite = standInSprite(id);
    assert.equal(sprite, `/rooms/servers/sprites/${id}.png`);
    assert.ok(existsSync(pub(sprite)), `${id} sprite missing`);
    const png = readFileSync(pub(sprite));
    assert.equal(png.readUInt32BE(16), 48, `${id} width`);
    assert.equal(png.readUInt32BE(20), 97, `${id} height`);
  }
  assert.ok(racks.every((r) => r.sprite === standInSprite(r.partId)));
  assert.equal(standInSprite("some-future-machine"), "/rooms/servers/sprites/placeholder-rack.png");
});

test("a locked room says LOCKED with what opens it, never COMING SOON; only unfinished rooms say coming soon", () => {
  const locked = HOWTO_GUIDES.filter((g) => g.unlocks);
  assert.ok(locked.length >= 3);
  const text = HOWTO_GUIDES.flatMap((g) => g.lines).join(" ") + TIPS.map((t) => t.text).join(" ");
  assert.doesNotMatch(text, /grey rooms say Coming soon|grey rooms aren't open yet/);
});

test("an upgrade waiting on another install says how many seconds are left", () => {
  assert.equal(installSecondsLeft({ readyAt: 10_500 }, 10_000), 1);
  assert.equal(installSecondsLeft({ readyAt: 22_000 }, 10_000), 12);
  assert.equal(installSecondsLeft({ readyAt: 9_000 }, 10_000), 0);
  assert.equal(installSecondsLeft(null, 10_000), 0);
});

test("a storage alert names the one disk to add and points at it, even with power short too", () => {
  const short = atYear(1985, { servers: { cray1: 1 } }); // no power, no cooling, no disk
  const bar = roomStatus(short, "servers").bars.find((b) => b.id === "storage");
  assert.ok(bar.bad);
  assert.doesNotMatch(bar.alert, /add a disk$/);
  const disk = diskToAdd(short, "servers", short.facilities.servers).part;
  assert.equal(bar.fix.partId, disk.id);
  assert.equal(bar.fix.kind, "disk");
  assert.ok(bar.alert.includes(disk.name));
  // Every machine on its own, in its own year: a short disk bar always names a part.
  for (const p of PARTS.filter((x) => x.fits.includes("servers") && x.kind === "server")) {
    const s = atYear(p.year, { servers: { [p.id]: 1 } });
    const b = roomStatus(s, "servers").bars.find((x) => x.id === "storage");
    if (b.bad) assert.ok(b.fix?.partId, `${p.id}: ${b.alert}`);
  }
  // The power and cooling alerts name their part the same way.
  const power = roomStatus(short, "servers").bars.find((b) => b.id === "power");
  assert.ok(power.bad && power.fix?.kind === "power");
});

test("the ten shrunk icons and the K8T800 board are all 128 px", () => {
  for (const id of ["cpu", "gpu", "homepc", "ics", "punchcards", "quantum", "rgb", "transistors", "tubes", "parts/tab601", "bench/b-k8t800"]) {
    const [w, h] = pngSize(`/icons/${id}.png`);
    assert.deepEqual([w, h], [128, 128], `${id} is ${w}x${h}`);
  }
});
