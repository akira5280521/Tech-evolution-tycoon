// 4F AI WING, the cluster's room (owner, Dec 18, 2026).
import { test } from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import {
  AI_TIER_EDGES,
  HQ_ROOM_LAYERS,
  LAYERED_ROOMS,
  MIN_STAY_MS,
  SHORT_CLEAR,
  aiCluster,
  aiDensity,
  aiFamily,
  aiLamps,
  layerFrame,
  nextRoomView,
  roomLayers,
  roomLoop,
  roomSelection,
} from "../../src/lib/hqFill.js";
import { AI_WING_LAYERS } from "../../src/lib/aiWingLayers.js";
import { ROOMS } from "../../src/lib/rooms/index.js";

const st = (cluster) => ({ facilities: { servers: {}, bench: {}, mine: {}, cluster }, techDone: [] });
// Powered and cooled: plenty of 1600 W supplies and 360 mm loops.
const FED = { psu1600: 24, liquid: 24 };
const names = (sel) => roomLayers("ai", sel).map((l) => l.src.split("/").pop().replace(".png", ""));
const pub = (src) => new URL(`../../public${src}`, import.meta.url);

test("the cluster room is ready and drawn as the layered room 'ai'; no HQ floor changes", () => {
  assert.equal(ROOMS.cluster.ready, true);
  assert.equal(HQ_ROOM_LAYERS.ai, AI_WING_LAYERS);
  assert.equal(AI_WING_LAYERS.shell, "/rooms/hq/v5/ai/shell.png");
  assert.ok(!Object.values(LAYERED_ROOMS).includes("ai"), "not an HQ floor card");
  assert.equal(LAYERED_ROOMS.plants, "4f");
});

test("every layer file exists, fits the room and sits inside the phone crop (rows 76-167)", () => {
  assert.ok(fs.existsSync(pub(AI_WING_LAYERS.shell)));
  for (const l of AI_WING_LAYERS.layers) {
    assert.ok(fs.existsSync(pub(l.src)), l.src);
    const b = fs.readFileSync(pub(l.src));
    assert.equal(b.readUInt32BE(16), l.w * (l.frames || 1), `${l.src} width`);
    assert.equal(b.readUInt32BE(20), l.h, `${l.src} height`);
    assert.ok(l.x >= 0 && l.x + l.w <= 360, l.src);
    assert.ok(l.y >= 76 && l.y + l.h <= 168, `${l.src} rows ${l.y}-${l.y + l.h - 1}`);
    if (l.family) assert.ok(["pcie", "sxm", "nvl"].includes(l.family), l.src);
  }
});

test("strips: frame 0 is the still, sequences start on 0 and fit one room loop", () => {
  const loop = roomLoop("ai");
  for (const l of AI_WING_LAYERS.layers.filter((x) => x.frames)) {
    assert.equal(l.seq[0], 0, l.src);
    assert.ok(l.seq.every((f) => Number.isInteger(f) && f >= 0 && f < l.frames), l.src);
    assert.equal(loop % l.seq.length, 0, l.src);
    for (let f = 0; f < 30; f++) assert.equal(layerFrame(l, f, true), 0, "reduced motion holds frame 0");
  }
});

test("family: the newest data-centre card; consumer cards alone are the PCIe boxes", () => {
  assert.equal(aiFamily(0), "pcie");
  assert.equal(aiFamily(2016), "sxm");
  assert.equal(aiFamily(2022), "sxm");
  assert.equal(aiFamily(2024), "nvl");
  assert.equal(roomSelection("ai", st({ raster1080: 2, raster4090: 3 })).family, "pcie");
  assert.equal(roomSelection("ai", st({ raster4090: 10, tensorP100: 1 })).family, "sxm", "mixed: the data-centre card wins");
  assert.equal(roomSelection("ai", st({ tensorH100: 4, tensorB200: 1 })).family, "nvl");
  assert.deepEqual(aiCluster(st({ raster3090: 2, tensorA100: 3, ddr4_32: 4 })), { n: 5, newestDc: 2020 });
});

test("density: 1-3, 4-7, 8-15, 16+ cards", () => {
  assert.deepEqual(AI_TIER_EDGES, [1, 4, 8, 16]);
  const want = { 0: 0, 1: 1, 3: 1, 4: 2, 7: 2, 8: 3, 15: 3, 16: 4, 48: 4 };
  for (const [n, tier] of Object.entries(want)) assert.equal(aiDensity(Number(n)), tier, `${n} cards`);
});

test("lamps: dark with no cards, amber while power or cooling is short, green while computing", () => {
  assert.equal(roomSelection("ai", st({})).led, "off");
  assert.equal(roomSelection("ai", st({ tensorH100: 4 })).led, "amber", "no power, no cooling");
  assert.equal(roomSelection("ai", st({ tensorH100: 4, ...FED })).led, "green");
});

test("amber holds until power and heat bars are SHORT_CLEAR over their need", () => {
  const bars = (power, cool) => ({ bars: [{ id: "compute", made: 1, need: 1 }, { id: "power", made: power, need: 100 }, { id: "heat", made: cool, need: 100 }] });
  assert.equal(aiLamps({}, 4, null, bars(99, 200)), "amber");
  assert.equal(aiLamps({}, 4, null, bars(100, 100)), "green");
  assert.equal(aiLamps({}, 4, "amber", bars(100, 100)), "amber", "held");
  assert.equal(aiLamps({}, 4, "amber", bars(100 * SHORT_CLEAR, 100 * SHORT_CLEAR)), "green");
  assert.equal(aiLamps({}, 0, "amber", bars(0, 0)), "off");
});

test("what shows: desk first, then mid bays, then every bay; dashboard only with cards", () => {
  assert.deepEqual(names({ family: "sxm", tier: 0, led: "off" }), ["researcher"]);
  assert.deepEqual(names({ family: "sxm", tier: 1, led: "off" }), ["sxm-desk1", "researcher"]);
  const t1 = names({ family: "pcie", tier: 1, led: "green" });
  assert.ok(t1.includes("pcie-desk1-green") && t1.includes("dash-green") && !t1.some((n) => n.startsWith("sxm")));
  const t4 = names({ family: "nvl", tier: 4, led: "amber" });
  for (const n of ["cables-high", "cables-mid", "nvl-desk1", "nvl-desk2", "nvl-b1", "nvl-b2", "nvl-b3", "nvl-b4", "nvl-b5", "nvl-b6", "nvl-b6-amber", "dash-amber"]) {
    assert.ok(t4.includes(n), n);
  }
  assert.ok(!t4.some((n) => n.endsWith("-green")), "no green while amber");
  const t3 = names({ family: "sxm", tier: 3, led: "green" });
  assert.ok(t3.includes("sxm-b2") && t3.includes("sxm-b5") && !t3.includes("sxm-b1"), "mid bays only");
  assert.ok(!roomLayers("ai", { family: "sxm", tier: 4, led: "off" }).some((l) => l.frames > 1), "idle: nothing moves");
});

test("the AI wing holds each look 2 s", () => {
  let v = nextRoomView("ai", st({}), null, 0);
  assert.equal(v.sel.tier, 0);
  const busy = st({ tensorH100: 9, ...FED });
  v = nextRoomView("ai", busy, v, MIN_STAY_MS - 1);
  assert.equal(v.sel.tier, 0);
  v = nextRoomView("ai", busy, v, MIN_STAY_MS);
  assert.deepEqual(v.sel, { family: "sxm", tier: 3, led: "green" });
});

test("display only: reading the room never changes the save", () => {
  const s = st({ tensorH100: 2, raster3090: 1 });
  const before = JSON.stringify(s);
  roomSelection("ai", s, null, 0);
  nextRoomView("ai", s, null, 0);
  assert.equal(JSON.stringify(s), before);
  assert.deepEqual(roomSelection("ai", null), { family: "pcie", tier: 0, led: "off" });
});
