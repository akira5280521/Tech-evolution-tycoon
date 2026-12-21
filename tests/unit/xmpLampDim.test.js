// X-MP plinth panel lamps, isolated dimming (owner, Dec 20, 2026; 0.0.40 quick
// wins): the same pass as the Cray-1 (#277). Active unchanged, idle 40% steady
// of each lamp's lit colour, shortage the 4F amber pulse dimmed to 28%.
// X-MP only: every other servers-room and Storage machine stays as it was.
import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import {
  serversMotion, amberLit, AMBER_ON, AMBER_OFF, dimChannel,
  cray1LampMode, xmpLampMode, plinthLampDim,
  CRAY1_SPRITE, CRAY1_IDLE_DIM, CRAY1_SHORT_DIM,
  XMP_SPRITE, XMP_IDLE_DIM, XMP_SHORT_DIM,
} from "../../src/lib/roomMotion.js";
import { ledsFor, ledOn } from "../../src/lib/rooms/roomAnim.js";

const st = (servers) => ({ facilities: { servers, bench: {}, mine: {}, cluster: {} }, techDone: [] });
const hex = (c) => [parseInt(c.slice(1, 3), 16), parseInt(c.slice(3, 5), 16), parseInt(c.slice(5, 7), 16)];
const LEDS = ledsFor(XMP_SPRITE, "servers:116,101");

// Mirror of LedLayer's colour choice for one lamp (RoomStrip.jsx) after the
// X-MP pass, so the numbers can be checked without a canvas.
function ledColor({ l, frame, amber, sprite, motion, reduce = false }) {
  const f = reduce ? 0 : frame;
  const dim = plinthLampDim(sprite, motion);
  const mode = dim?.mode || null;
  const idleDim = mode === "idle";
  const on = idleDim ? true : amber ? amberLit(f) : ledOn(l.kind, l.seed, f);
  const color = idleDim ? l.on : amber ? (on ? AMBER_ON : AMBER_OFF) : on ? l.on : l.off;
  let [r, g, b] = hex(color);
  if (mode) {
    const level = dim.level;
    [r, g, b] = [dimChannel(r, level), dimChannel(g, level), dimChannel(b, level)];
  }
  return [r, g, b];
}

const ACTIVE = { running: true, short: false };
const IDLE = { running: false, short: false };
const SHORT = { running: false, short: true };
const SHORT_RUNNING = { running: true, short: true };

const OTHERS = [
  "/rooms/servers/sprites/cray2.png", "/rooms/servers/sprites/ymp.png", "/rooms/servers/sprites/crayex.png",
  "/rooms/servers/sprites/rack1.png", "/rooms/servers/sprites/rack4.png", "/rooms/servers/sprites/cm5.png",
  "/rooms/servers/sprites/t3e.png", "/rooms/servers/sprites/xt3.png", "/rooms/servers/sprites/xt5.png",
  "/rooms/servers/sprites/towerT4.png", null,
];

test("the X-MP has its 7 plinth lamps, all kind P", () => {
  assert.equal(XMP_SPRITE, "/rooms/servers/sprites/xmp.png");
  assert.equal(LEDS.length, 7);
  assert.ok(LEDS.every((l) => l.kind === "P" && l.w === 2 && l.h === 2));
  assert.equal(LEDS.filter((l) => l.on === "#6ed67a").length, 4);
  assert.equal(LEDS.filter((l) => l.on === "#eeb03e").length, 3);
});

test("mode: X-MP only; active unchanged, idle dim, shortage dim (short wins over running)", () => {
  assert.equal(xmpLampMode(XMP_SPRITE, ACTIVE), null);
  assert.equal(xmpLampMode(XMP_SPRITE, IDLE), "idle");
  assert.equal(xmpLampMode(XMP_SPRITE, SHORT), "short");
  assert.equal(xmpLampMode(XMP_SPRITE, SHORT_RUNNING), "short");
  assert.equal(xmpLampMode(XMP_SPRITE, null), null);
  for (const s of [CRAY1_SPRITE, ...OTHERS]) {
    for (const m of [ACTIVE, IDLE, SHORT]) assert.equal(xmpLampMode(s, m), null, String(s));
  }
  // the Cray-1 keeps its own mode function, which still ignores the X-MP
  for (const m of [ACTIVE, IDLE, SHORT]) assert.equal(cray1LampMode(XMP_SPRITE, m), null);
});

test("plinthLampDim: Cray-1 and X-MP get the same levels; every other machine gets none", () => {
  assert.equal(XMP_IDLE_DIM, CRAY1_IDLE_DIM);
  assert.equal(XMP_SHORT_DIM, CRAY1_SHORT_DIM);
  assert.deepEqual(plinthLampDim(CRAY1_SPRITE, IDLE), { mode: "idle", level: 0.4 });
  assert.deepEqual(plinthLampDim(CRAY1_SPRITE, SHORT), { mode: "short", level: 0.28 });
  assert.equal(plinthLampDim(CRAY1_SPRITE, ACTIVE), null);
  assert.deepEqual(plinthLampDim(XMP_SPRITE, IDLE), { mode: "idle", level: 0.4 });
  assert.deepEqual(plinthLampDim(XMP_SPRITE, SHORT), { mode: "short", level: 0.28 });
  assert.deepEqual(plinthLampDim(XMP_SPRITE, SHORT_RUNNING), { mode: "short", level: 0.28 });
  assert.equal(plinthLampDim(XMP_SPRITE, ACTIVE), null);
  for (const s of OTHERS) for (const m of [ACTIVE, IDLE, SHORT, SHORT_RUNNING]) assert.equal(plinthLampDim(s, m), null, String(s));
});

test("real saves: serversMotion feeds the X-MP mode", () => {
  const noPower = serversMotion(st({ xmp: 1 }));
  assert.equal(noPower.short, true);
  assert.equal(xmpLampMode(XMP_SPRITE, noPower), "short");
  const ok = serversMotion(st({ xmp: 1, ups: 2, freon: 4, disk3380: 4 }));
  assert.deepEqual(ok, { running: true, short: false });
  assert.equal(xmpLampMode(XMP_SPRITE, ok), null);
  assert.equal(xmpLampMode(XMP_SPRITE, { running: false, short: false }), "idle");
});

test("active: every X-MP lamp keeps its own pattern and colours on every frame", () => {
  for (let f = 0; f < 120; f++) {
    for (const l of LEDS) {
      const want = hex(ledOn(l.kind, l.seed, f) ? l.on : l.off);
      assert.deepEqual(ledColor({ l, frame: f, amber: false, sprite: XMP_SPRITE, motion: ACTIVE }), want);
    }
  }
});

test("idle: all 7 X-MP lamps steady at 40% of their own lit colour", () => {
  assert.equal(XMP_IDLE_DIM, 0.4);
  for (let f = 0; f < 120; f++) {
    for (const l of LEDS) {
      const want = hex(l.on).map((v) => Math.round(v * 0.4));
      assert.deepEqual(ledColor({ l, frame: f, amber: false, sprite: XMP_SPRITE, motion: IDLE }), want);
    }
  }
  assert.deepEqual(hex("#6ed67a").map((v) => dimChannel(v, 0.4)), [44, 86, 49]);
  assert.deepEqual(hex("#eeb03e").map((v) => dimChannel(v, 0.4)), [95, 70, 25]);
});

test("shortage: the amber pulse is kept, dimmed to 28%, bright then dim every 12 frames", () => {
  assert.equal(XMP_SHORT_DIM, 0.28);
  const bright = hex(AMBER_ON).map((v) => Math.round(v * 0.28));
  const dim = hex(AMBER_OFF).map((v) => Math.round(v * 0.28));
  assert.deepEqual(bright, [70, 56, 27]);
  assert.deepEqual(dim, [45, 22, 6]);
  let sawBright = false, sawDim = false;
  for (let f = 0; f < 120; f++) {
    for (const m of [SHORT, SHORT_RUNNING]) {
      for (const l of LEDS) {
        assert.deepEqual(ledColor({ l, frame: f, amber: true, sprite: XMP_SPRITE, motion: m }), amberLit(f) ? bright : dim, "frame " + f);
      }
    }
    if (amberLit(f)) sawBright = true; else sawDim = true;
  }
  assert.ok(sawBright && sawDim);
});

test("reduced motion: shortage holds the dimmed bright amber (frame 0), idle stays 40% steady", () => {
  const bright = hex(AMBER_ON).map((v) => Math.round(v * 0.28));
  for (const l of LEDS) {
    assert.deepEqual(ledColor({ l, frame: 37, amber: true, sprite: XMP_SPRITE, motion: SHORT, reduce: true }), bright);
    assert.deepEqual(ledColor({ l, frame: 37, amber: false, sprite: XMP_SPRITE, motion: IDLE, reduce: true }), hex(l.on).map((v) => Math.round(v * 0.4)));
  }
});

test("the Cray-1 result is unchanged by the X-MP pass", () => {
  const leds = ledsFor(CRAY1_SPRITE, "servers:116,97");
  assert.equal(leds.length, 14);
  for (let f = 0; f < 48; f++) {
    for (const l of leds) {
      assert.deepEqual(ledColor({ l, frame: f, amber: false, sprite: CRAY1_SPRITE, motion: IDLE }), hex(l.on).map((v) => Math.round(v * 0.4)));
      assert.deepEqual(ledColor({ l, frame: f, amber: false, sprite: CRAY1_SPRITE, motion: ACTIVE }), hex(ledOn(l.kind, l.seed, f) ? l.on : l.off));
    }
  }
});

test("other servers-room machines keep their colours in every state", () => {
  for (const s of OTHERS) {
    if (!s) continue;
    const leds = ledsFor(s, "servers:0,0");
    if (!leds) continue;
    for (let f = 0; f < 48; f++) {
      for (const l of leds) {
        for (const m of [ACTIVE, IDLE]) {
          assert.deepEqual(ledColor({ l, frame: f, amber: false, sprite: s, motion: m }), hex(ledOn(l.kind, l.seed, f) ? l.on : l.off), s);
        }
        assert.deepEqual(ledColor({ l, frame: f, amber: true, sprite: s, motion: SHORT }), hex(amberLit(f) ? AMBER_ON : AMBER_OFF), s);
      }
    }
  }
});

test("wiring: LedLayer dims only through plinthLampDim; Storage LedLayer still gets no sprite/motion", () => {
  const rs = readFileSync(new URL("../../src/components/game/RoomStrip.jsx", import.meta.url), "utf8");
  assert.match(rs, /const dim = plinthLampDim\(sprite, motion\);/);
  assert.match(rs, /data-led-cray-dim=\{crayMode \|\| undefined\}/);
  assert.match(rs, /data-led-xmp-dim=\{xmpMode \|\| undefined\}/);
  const fr = readFileSync(new URL("../../src/components/game/FacilityRoom.jsx", import.meta.url), "utf8");
  assert.equal((fr.match(/sprite=\{variant\.sprite\}\s*\n\s*motion=\{motion\}/g) || []).length, 1);
  const storage = fr.slice(fr.indexOf("export function StorageRoom"));
  assert.ok(!/motion=\{motion\}/.test(storage));
});
