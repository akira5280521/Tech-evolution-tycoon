// Mine riser LEDs follow the mine's shortage sign (owner, Dec 20, 2026; 0.0.40
// quick wins): running normally keeps the green blink, SHORT turns them into a
// dimmed amber pulse, stopped / NO POWER keeps them steady dim green.
import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import {
  roomAlert, mineLedMode, mineLedLook, amberLit,
  MINE_LED_ON, MINE_LED_DIM, MINE_LED_SHORT_DIM, MINE_LED_AMBER_ON, MINE_LED_AMBER_OFF,
} from "../../src/lib/roomMotion.js";
import { mineRun, liveCounts, readFacilities } from "../../src/lib/facilities.js";

const mk = (mine) => ({ biz: [], facilities: { mine }, techDone: [] });
const running = (s) => mineRun(liveCounts({ ...s, facilities: readFacilities(s.facilities) }, "mine")).speed > 0;
const modeOf = (s) => mineLedMode(running(s), roomAlert(s, "mine"));

const NORMAL = mk({ "rack-t12": 1, raster3060: 2, ddr3_2: 4, fans: 2, psu750: 1 });
const HEAT_SHORT = mk({ "rack-t12": 1, raster3060: 2, ddr3_2: 4, fans: 1, psu750: 1 });
const POWER_SHORT = mk({ "rack-t12": 1, raster4090: 4, ddr4_16: 4, immersion: 4, psu550: 1 });
const NO_POWER = mk({ "rack-t6": 1, raster3060: 2 });

test("colours: normal green pair unchanged; shortage amber is the 4F amber dimmed to 28%", () => {
  assert.equal(MINE_LED_ON, "#62ff8a");
  assert.equal(MINE_LED_DIM, "#1f6a34");
  assert.equal(MINE_LED_SHORT_DIM, 0.28);
  assert.equal(MINE_LED_AMBER_ON, "#46381b"); // #fac860 * 0.28
  assert.equal(MINE_LED_AMBER_OFF, "#2d1606"); // #a05014 * 0.28
});

test("real saves: normal running, heat-short, power-short (throttled) and no power", () => {
  assert.equal(roomAlert(NORMAL, "mine"), null);
  assert.equal(running(NORMAL), true);
  assert.equal(modeOf(NORMAL), "run");
  for (const s of [HEAT_SHORT, POWER_SHORT]) {
    assert.equal(roomAlert(s, "mine"), "short");
    assert.equal(running(s), true, "throttled but still running");
    assert.equal(modeOf(s), "short");
  }
  assert.equal(roomAlert(NO_POWER, "mine"), "nopower");
  assert.equal(running(NO_POWER), false);
  assert.equal(modeOf(NO_POWER), "off");
});

test("modes: SHORT wins even while the cards still run; NO POWER and stopped are off", () => {
  assert.equal(mineLedMode(true, null), "run");
  assert.equal(mineLedMode(true, "short"), "short");
  assert.equal(mineLedMode(false, "short"), "short");
  assert.equal(mineLedMode(false, "nopower"), "off");
  assert.equal(mineLedMode(true, "nopower"), "off");
  assert.equal(mineLedMode(false, null), "off");
});

test("running normally: the green blink, neighbours out of step, as before", () => {
  for (let step = 0; step < 8; step++) {
    for (let i = 0; i < 6; i++) {
      const on = (step + i) % 2 === 0;
      assert.deepEqual(mineLedLook("run", step, i, step * 6), { state: on ? "on" : "dim", color: on ? MINE_LED_ON : MINE_LED_DIM });
    }
  }
});

test("SHORT: every riser LED pulses dimmed amber together, never bright green", () => {
  let bright = 0, dim = 0;
  for (let f = 0; f < 120; f++) {
    const looks = [0, 1, 2, 3].map((i) => mineLedLook("short", Math.floor(f / 6), i, f));
    for (const l of looks) {
      assert.deepEqual(l, looks[0], "all LEDs pulse together");
      assert.notEqual(l.color, MINE_LED_ON);
      assert.deepEqual(l, amberLit(f) ? { state: "short", color: MINE_LED_AMBER_ON } : { state: "short-dim", color: MINE_LED_AMBER_OFF });
    }
    if (amberLit(f)) bright++; else dim++;
  }
  assert.ok(bright > 0 && dim > 0);
});

test("stopped / NO POWER: steady dim green on every step", () => {
  for (let step = 0; step < 8; step++) {
    for (let i = 0; i < 6; i++) assert.deepEqual(mineLedLook("off", step, i, step * 6), { state: "dim", color: MINE_LED_DIM });
  }
});

test("wiring: MineRoom reads the frame's shortage sign with its hold and draws mineLedLook", () => {
  const jsx = readFileSync(new URL("../../src/components/game/MineRoom.jsx", import.meta.url), "utf8");
  assert.match(jsx, /roomAlert\(state, "mine", alertRef\.current\)/);
  assert.match(jsx, /mineLedMode\(running, alert\)/);
  assert.match(jsx, /data-mine-led=\{ledLook\(i\)\.state\}/);
  assert.match(jsx, /backgroundColor: ledLook\(i\)\.color/);
  assert.ok(!/LED_ON|LED_DIM/.test(jsx.replace(/mineLed\w+/g, "")), "old inline colours moved to roomMotion.js");
});
