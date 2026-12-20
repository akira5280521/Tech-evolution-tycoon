// Cray-1 plinth panel lamps, isolated dimming (owner, Dec 20, 2026):
// active unchanged, idle 40% steady of each lamp's lit colour, shortage the
// 4F amber pulse dimmed to 28%. Cray-1 only.
import test from "node:test";
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { readFileSync } from "node:fs";
import {
  serversMotion, amberLit, AMBER_ON, AMBER_OFF,
  cray1LampMode, dimChannel, CRAY1_SPRITE, CRAY1_IDLE_DIM, CRAY1_SHORT_DIM,
} from "../../src/lib/roomMotion.js";
import { ledsFor, ledOn } from "../../src/lib/rooms/roomAnim.js";

const st = (servers) => ({ facilities: { servers, bench: {}, mine: {}, cluster: {} }, techDone: [] });
const hex = (c) => [parseInt(c.slice(1, 3), 16), parseInt(c.slice(3, 5), 16), parseInt(c.slice(5, 7), 16)];
const LEDS = ledsFor(CRAY1_SPRITE, "servers:116,97");

// Mirror of LedLayer's colour choice for one lamp (RoomStrip.jsx), so the
// numbers can be checked without a canvas.
function ledColor({ l, frame, amber, sprite, motion, reduce = false }) {
  const f = reduce ? 0 : frame;
  const mode = cray1LampMode(sprite, motion);
  const idleDim = mode === "idle";
  const on = idleDim ? true : amber ? amberLit(f) : ledOn(l.kind, l.seed, f);
  const color = idleDim ? l.on : amber ? (on ? AMBER_ON : AMBER_OFF) : on ? l.on : l.off;
  let [r, g, b] = hex(color);
  if (mode) {
    const level = idleDim ? CRAY1_IDLE_DIM : CRAY1_SHORT_DIM;
    [r, g, b] = [dimChannel(r, level), dimChannel(g, level), dimChannel(b, level)];
  }
  return [r, g, b];
}

const ACTIVE = { running: true, short: false };
const IDLE = { running: false, short: false };
const SHORT = { running: false, short: true };
const SHORT_RUNNING = { running: true, short: true };

test("the Cray-1 has its 14 plinth lamps", () => {
  assert.equal(LEDS.length, 14);
});

test("mode: Cray-1 only; active unchanged, idle dim, shortage dim (short wins over running)", () => {
  assert.equal(cray1LampMode(CRAY1_SPRITE, ACTIVE), null);
  assert.equal(cray1LampMode(CRAY1_SPRITE, IDLE), "idle");
  assert.equal(cray1LampMode(CRAY1_SPRITE, SHORT), "short");
  assert.equal(cray1LampMode(CRAY1_SPRITE, SHORT_RUNNING), "short");
  assert.equal(cray1LampMode(CRAY1_SPRITE, null), null);
  for (const s of ["/rooms/servers/sprites/xmp.png", "/rooms/servers/sprites/cray2.png", "/rooms/servers/sprites/ymp.png", "/rooms/servers/sprites/crayex.png", "/rooms/servers/sprites/rack4.png", null]) {
    for (const m of [ACTIVE, IDLE, SHORT]) assert.equal(cray1LampMode(s, m), null, String(s));
  }
});

test("real saves: serversMotion feeds the Cray-1 mode", () => {
  const noPower = serversMotion(st({ cray1: 1 }));
  assert.deepEqual(noPower, { running: false, short: true });
  assert.equal(cray1LampMode(CRAY1_SPRITE, noPower), "short");
  const lowCool = serversMotion(st({ cray1: 1, ups: 1, freon: 1 }));
  assert.deepEqual(lowCool, { running: true, short: true });
  assert.equal(cray1LampMode(CRAY1_SPRITE, lowCool), "short");
  const ok = serversMotion(st({ cray1: 1, ups: 1, freon: 2, disk3380: 2 }));
  assert.deepEqual(ok, { running: true, short: false });
  assert.equal(cray1LampMode(CRAY1_SPRITE, ok), null);
  // Idle = not running and not short (lib/roomMotion.js serversMotion).
  assert.equal(cray1LampMode(CRAY1_SPRITE, { running: false, short: false }), "idle");
});

test("active: every Cray-1 lamp keeps its own pattern and colours on every frame", () => {
  for (let f = 0; f < 120; f++) {
    for (const l of LEDS) {
      const want = hex(ledOn(l.kind, l.seed, f) ? l.on : l.off);
      assert.deepEqual(ledColor({ l, frame: f, amber: false, sprite: CRAY1_SPRITE, motion: ACTIVE }), want);
    }
  }
});

test("idle: all 14 lamps steady at 40% of their own lit colour", () => {
  assert.equal(CRAY1_IDLE_DIM, 0.4);
  for (let f = 0; f < 120; f++) {
    for (const l of LEDS) {
      const want = hex(l.on).map((v) => Math.round(v * 0.4));
      assert.deepEqual(ledColor({ l, frame: f, amber: false, sprite: CRAY1_SPRITE, motion: IDLE }), want);
    }
  }
  const greens = LEDS.filter((l) => l.on === "#6ed67a");
  const ambers = LEDS.filter((l) => l.on === "#eeb03e");
  assert.equal(greens.length + ambers.length, 14);
  assert.deepEqual(hex("#6ed67a").map((v) => dimChannel(v, 0.4)), [44, 86, 49]);
  assert.deepEqual(hex("#eeb03e").map((v) => dimChannel(v, 0.4)), [95, 70, 25]);
});

test("shortage: the amber pulse is kept, dimmed to 28%, bright then dim every 12 frames", () => {
  assert.equal(CRAY1_SHORT_DIM, 0.28);
  const bright = hex(AMBER_ON).map((v) => Math.round(v * 0.28));
  const dim = hex(AMBER_OFF).map((v) => Math.round(v * 0.28));
  assert.deepEqual(bright, [70, 56, 27]);
  assert.deepEqual(dim, [45, 22, 6]);
  let sawBright = false, sawDim = false;
  for (let f = 0; f < 120; f++) {
    for (const m of [SHORT, SHORT_RUNNING]) {
      for (const l of LEDS) {
        const got = ledColor({ l, frame: f, amber: true, sprite: CRAY1_SPRITE, motion: m });
        assert.deepEqual(got, amberLit(f) ? bright : dim, `frame ${f}`);
      }
    }
    if (amberLit(f)) sawBright = true; else sawDim = true;
    // still a pulse: flips between the two halves of each 24-frame pulse
    assert.equal(amberLit(f), f % 24 < 12);
  }
  assert.ok(sawBright && sawDim);
});

test("reduced motion: shortage holds the dimmed bright amber (frame 0), idle stays 40% steady", () => {
  const bright = hex(AMBER_ON).map((v) => Math.round(v * 0.28));
  for (const l of LEDS) {
    assert.deepEqual(ledColor({ l, frame: 37, amber: true, sprite: CRAY1_SPRITE, motion: SHORT, reduce: true }), bright);
    assert.deepEqual(ledColor({ l, frame: 37, amber: false, sprite: CRAY1_SPRITE, motion: IDLE, reduce: true }), hex(l.on).map((v) => Math.round(v * 0.4)));
  }
});

test("non-Cray-1 machines keep their colours in every state", () => {
  for (const s of ["/rooms/servers/sprites/xmp.png", "/rooms/servers/sprites/ymp.png", "/rooms/servers/sprites/rack4.png"]) {
    const leds = ledsFor(s, "servers:0,0");
    if (!leds) continue;
    for (let f = 0; f < 48; f++) {
      for (const l of leds) {
        for (const m of [ACTIVE, IDLE]) {
          assert.deepEqual(ledColor({ l, frame: f, amber: false, sprite: s, motion: m }), hex(ledOn(l.kind, l.seed, f) ? l.on : l.off));
        }
        assert.deepEqual(ledColor({ l, frame: f, amber: true, sprite: s, motion: SHORT }), hex(amberLit(f) ? AMBER_ON : AMBER_OFF));
      }
    }
  }
});

test("wiring: only the servers-room LedLayer gets sprite/motion; storage, RoomAmbient and moths untouched", () => {
  const fr = readFileSync(new URL("../../src/components/game/FacilityRoom.jsx", import.meta.url), "utf8");
  assert.equal((fr.match(/sprite=\{variant\.sprite\}\s*\n\s*motion=\{motion\}/g) || []).length, 1);
  const storage = fr.slice(fr.indexOf("export function StorageRoom"));
  assert.ok(!/motion=\{motion\}/.test(storage));
  const rs = readFileSync(new URL("../../src/components/game/RoomStrip.jsx", import.meta.url), "utf8");
  const moth = rs.slice(rs.indexOf("function MothLayerBase"), rs.indexOf("export const MothLayer"));
  assert.ok(!/cray|dimChannel/i.test(moth));
  let base = null;
  try { execFileSync("git", ["rev-parse", "--verify", "origin/main"], { stdio: "ignore" }); base = "origin/main"; } catch { base = null; }
  if (base) {
    for (const f of ["src/components/game/RoomAmbient.jsx", "src/lib/rooms/roomShade.js", "src/lib/rooms/moths.js", "src/lib/rooms/roomLeds.js"]) {
      const d = execFileSync("git", ["diff", "--name-only", base, "--", f]).toString().trim();
      assert.equal(d, "", `${f} changed`);
    }
  }
});
