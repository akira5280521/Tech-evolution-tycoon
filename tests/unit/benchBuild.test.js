// The bench room's build board (owner, Dec 17, 2026): silhouettes for the
// missing build parts, the test lamp, the snap cue and its holds.
import { test } from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import { BENCH_ROOM, BENCH_BUILD_BOARD } from "../../src/lib/rooms/benchSlots.js";
import { BOARD_STAY_MS, BUILD_KINDS, SNAP_MS, boardMoving, buildGaps, buildLamp, lampFrame, nextBuildBoard, snapFrame } from "../../src/lib/rooms/benchBuild.js";
import { PARTS } from "../../src/lib/facilities.js";
import { BUSINESSES } from "../../src/lib/gameConfig.js";
import { ERA_YEAR } from "../../src/lib/eraYear.js";

const B = BENCH_BUILD_BOARD;
const through = (year) => {
  let r = 0;
  for (let i = 0; i < BUSINESSES.length; i++) {
    r = Math.max(r, ERA_YEAR[BUSINESSES[i].id] || 0);
    if (r >= year) return i;
  }
  return BUSINESSES.length - 1;
};
const at = (year, bench, extra = {}) => ({
  facilities: { bench, servers: {}, mine: {}, cluster: {} },
  techDone: PARTS.map((p) => p.research).filter(Boolean),
  biz: BUSINESSES.map((_, i) => ({ owned: i <= through(year) ? 8 : 0 })),
  ...extra,
});
const START = { "k-atdesk": 1, "y-5151": 1, "c-286": 1, "b-at": 1, "p-at150": 1 };
const MID = { "k-attower": 1, "y-8513": 1, "b-vlb": 1, "c-486": 1, "h-586fan": 1, "p-at230": 1, "m-simm1": 2, "v-vga": 1 };
const FULL = { "k-meshifyc": 1, "b-b350": 1, "c-2700x": 1, "h-wraith": 1, "m-ddr4-3000": 2, "v-1080": 1, "p-sf750": 1, "d-mx500": 1, "y-pg27uq": 1 };

test("the sample builds use real part ids", () => {
  for (const id of Object.keys({ ...START, ...MID, ...FULL, "b-altair": 1, "b-pm6100": 1 })) assert.ok(PARTS.find((p) => p.id === id), id);
});

test("silhouettes follow the rules for era and board type", () => {
  assert.deepEqual(buildGaps(at(1977, {})), ["cpu", "ram", "gpu"], "1977 empty: no drives or supplies open yet, no board for a PSU");
  assert.deepEqual(buildGaps(at(1977, { "b-altair": 1 })), ["cpu"], "a whole computer: own video, own supply, no memory to add before its CPU");
  assert.deepEqual(buildGaps(at(1984, { "b-at": 1 })), ["cpu", "ram", "gpu", "storage", "psu"]);
  assert.deepEqual(buildGaps(at(1984, START)), ["ram", "gpu", "storage"], "a 286 needs no cooler");
  assert.deepEqual(buildGaps(at(1990, MID)), ["storage"]);
  assert.deepEqual(buildGaps(at(1994, { "b-pm6100": 1 })), ["cpu", "storage"], "the Power Mac has its own video and supply");
  const noCooler = { ...FULL };
  delete noCooler["h-wraith"];
  assert.deepEqual(buildGaps(at(2018, noCooler)), ["cooler"], "a hot CPU wants its cooler");
  assert.deepEqual(buildGaps(at(2018, FULL)), []);
  for (const year of [1977, 1984, 1994]) assert.ok(!buildGaps(at(year, {})).includes("cooler"), "never a cooler spot before a hot CPU");
});

test("the lamp: off with no board, red when it makes nothing, amber held back, green running full", () => {
  assert.equal(buildLamp(at(1984, {})), "off");
  assert.equal(buildLamp(at(1984, { "b-at": 1 })), "red");
  assert.equal(buildLamp(at(1990, MID)), "amber");
  const noCooler = { ...FULL };
  delete noCooler["h-wraith"];
  assert.equal(buildLamp(at(2018, noCooler)), "amber");
  assert.equal(buildLamp(at(2018, FULL)), "green");
});

test("each look stands 2 s; a fitted part snaps once, then the board is still", () => {
  let v = nextBuildBoard(at(1984, { "b-at": 1 }), null, 0);
  assert.ok(v.gaps.includes("cpu"));
  v = nextBuildBoard(at(1984, { "b-at": 1, "c-286": 1 }), v, BOARD_STAY_MS - 1);
  assert.ok(v.gaps.includes("cpu"), "too soon: held");
  v = nextBuildBoard(at(1984, { "b-at": 1, "c-286": 1 }), v, BOARD_STAY_MS);
  assert.ok(!v.gaps.includes("cpu"));
  assert.equal(v.snaps.cpu, BOARD_STAY_MS);
  assert.equal(snapFrame(v, "cpu", BOARD_STAY_MS), 0);
  assert.equal(snapFrame(v, "cpu", BOARD_STAY_MS + SNAP_MS - 1), 2);
  assert.equal(snapFrame(v, "cpu", BOARD_STAY_MS, true), -1, "reduced motion: no snap");
  assert.equal(boardMoving(v, BOARD_STAY_MS + 10), true);
  const later = nextBuildBoard(at(1984, { "b-at": 1, "c-286": 1 }), v, BOARD_STAY_MS + SNAP_MS);
  assert.deepEqual(later.snaps, {}, "snap over");
  assert.equal(snapFrame(later, "cpu", BOARD_STAY_MS + SNAP_MS), -1);
  assert.equal(nextBuildBoard(at(1984, { "b-at": 1, "c-286": 1 }), later, BOARD_STAY_MS + SNAP_MS + 5), later, "nothing changed: same object");
});

test("motion: blink while building, heartbeat on green, still otherwise; frame 0 is the still", () => {
  const red = { gaps: ["cpu"], lamp: "red", building: false, at: 0, snaps: {} };
  const amber = { ...red, lamp: "amber" };
  const green = { ...red, gaps: [], lamp: "green" };
  const testing = { ...amber, building: true };
  for (const v of [red, amber, { ...red, lamp: "off" }]) {
    assert.equal(boardMoving(v, 0), false, `${v.lamp} is static: no timer`);
    for (let f = 0; f < 120; f++) assert.equal(lampFrame(v, f), 0);
  }
  assert.equal(boardMoving(green, 0), true);
  assert.equal(boardMoving(testing, 0), true);
  const frames = (v) => new Set(Array.from({ length: 120 }, (_, f) => lampFrame(v, f)));
  assert.deepEqual([...frames(green)].sort(), [0, 1]);
  assert.deepEqual([...frames(testing)].sort(), [0, 1]);
  assert.equal(lampFrame(green, 0), 0);
  assert.equal(lampFrame(testing, 0), 0);
  for (let f = 0; f < 120; f++) assert.equal(lampFrame(green, f, true), 0, "reduced motion holds frame 0");
  // 24- and 120-frame room clocks wrap without a jump
  assert.equal(lampFrame(testing, 24), lampFrame(testing, 0));
  assert.equal(lampFrame(green, 120), lampFrame(green, 0));
});

const png = (src) => {
  const buf = fs.readFileSync(new URL(`../../public${src}`, import.meta.url));
  return [buf.readUInt32BE(16), buf.readUInt32BE(20)];
};

test("every board sprite exists at its size, inside the phone crop, the board, and clear of the room's other sprites", () => {
  const box = (r) => ({ x0: r[0], y0: r[1], x1: r[0] + r[2], y1: r[1] + r[3] });
  const bd = box(B.board);
  assert.deepEqual(png(`${B.dir}/board.png`), [B.board[2], B.board[3]]);
  assert.ok(bd.y0 >= 76 && bd.y1 <= 168 && bd.x0 >= 0 && bd.x1 <= 360, "phone crop rows 76-167");
  for (const k of BUILD_KINDS) {
    const { sil, snap } = B.kinds[k];
    assert.deepEqual(png(`${B.dir}/sil-${k}.png`), [sil[2], sil[3]], k);
    assert.deepEqual(png(`${B.dir}/snap-${k}-strip.png`), [snap[2] * B.snapFrames, snap[3]], `${k} snap strip`);
    for (const r of [sil, snap]) {
      const b = box(r);
      assert.ok(b.x0 >= bd.x0 && b.y0 >= bd.y0 && b.x1 <= bd.x1 && b.y1 <= bd.y1, `${k} inside the board`);
    }
  }
  for (const [lamp, n] of Object.entries(B.lampFrames)) {
    assert.deepEqual(png(`${B.dir}/lamp-${lamp}${n > 1 ? "-strip" : ""}.png`), [B.lamp[2] * n, B.lamp[3]], lamp);
  }
  for (const slot of BENCH_ROOM.slots) {
    for (const v of slot.variants || []) {
      if (!v.w) continue;
      const hit = v.x < bd.x1 && v.x + v.w > bd.x0 && v.y < bd.y1 && v.y + v.h > bd.y0;
      assert.ok(!hit, `${slot.id} ${v.sprite} would cover the board`);
    }
  }
});
