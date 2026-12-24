import test from "node:test";
import assert from "node:assert/strict";
import { existsSync, readFileSync } from "node:fs";
import { resolve } from "node:path";
import {
  ALL_HOLIDAYS,
  START_SCREEN_DIR,
  activeHoliday,
  activeSeason,
  christmasOn,
  currentHoliday,
  springOn,
  startScreenOverlaySrc,
  summerOn,
} from "../../src/lib/seasonal.js";

const at = (y, m, d, h = 12) => new Date(y, m - 1, d, h, 0, 0, 0);

function pngSize(filePath) {
  const buf = readFileSync(filePath);
  assert.equal(buf.subarray(0, 8).toString("hex"), "89504e470d0a1a0a", "valid PNG header: " + filePath);
  return { w: buf.readUInt32BE(16), h: buf.readUInt32BE(20) };
}

test("currentHoliday covers all 8 holidays on their exact local calendar windows with zero stacking across 2026-2027", () => {
  const seen = new Set();
  for (const year of [2026, 2027]) {
    const start = new Date(year, 0, 1, 12, 0, 0, 0);
    const end = new Date(year + 1, 0, 1, 12, 0, 0, 0);
    for (let d = new Date(start); d < end; d.setDate(d.getDate() + 1)) {
      const m = d.getMonth() + 1;
      const day = d.getDate();
      const got = currentHoliday(d, "auto", "");
      // Also verify the underlying 4 subsystems never stack on any day
      const activeSubsystems = [
        christmasOn(d, "auto", "") ? "christmas" : null,
        activeSeason(d, "auto", ""),
        springOn(d, "auto", "") ? "easter" : null,
        summerOn(d, "auto", "") ? "july4" : null,
        (() => {
          const q4 = activeHoliday(d, "auto", "");
          return q4 && q4 !== "christmas" ? q4 : null;
        })(),
      ].filter(Boolean);
      assert.ok(activeSubsystems.length <= 1, `stacked on ${year}-${m}-${day}: ${activeSubsystems.join(",")}`);

      let expected = null;
      if (m === 1 && day >= 1 && day <= 7) expected = "newyear";
      else if (m === 2 && day >= 8 && day <= 14) expected = "valentine";
      else if (m === 3 && day >= 11 && day <= 17) expected = "stpatrick";
      else if ((m === 3 && day >= 20) || m === 4) expected = "easter";
      else if (m === 7) expected = "july4";
      else if (m === 10) expected = "halloween";
      else if (m === 11) expected = "thanksgiving";
      else if (m === 12) expected = "christmas";

      assert.equal(got, expected, `${year}-${m}-${day}`);
      if (got) seen.add(got);

      // Settings On pins Christmas year-round; Off hides all holidays
      assert.equal(currentHoliday(d, "on", ""), "christmas", `on ${year}-${m}-${day}`);
      assert.equal(currentHoliday(d, "off", ""), null, `off ${year}-${m}-${day}`);
    }
  }
  assert.deepEqual([...seen].sort(), [...ALL_HOLIDAYS].sort());
});

test("currentHoliday honors URL query overrides and ?xmas=on always wins", () => {
  const quietDay = at(2026, 6, 15);
  assert.equal(currentHoliday(quietDay, "auto", ""), null);
  assert.equal(currentHoliday(quietDay, "auto", "?xmas=on"), "christmas");
  assert.equal(currentHoliday(quietDay, "off", "?xmas=on"), "christmas");
  assert.equal(currentHoliday(quietDay, "auto", "?season=newyear"), "newyear");
  assert.equal(currentHoliday(quietDay, "auto", "?season=valentine"), "valentine");
  assert.equal(currentHoliday(quietDay, "auto", "?season=patrick"), "stpatrick");
  assert.equal(currentHoliday(quietDay, "auto", "?season=stpatrick"), "stpatrick");
  assert.equal(currentHoliday(quietDay, "auto", "?spring=on"), "easter");
  assert.equal(currentHoliday(quietDay, "auto", "?summer=on"), "july4");
  assert.equal(currentHoliday(quietDay, "auto", "?holiday=halloween"), "halloween");
  assert.equal(currentHoliday(quietDay, "auto", "?holiday=thanksgiving"), "thanksgiving");
  assert.equal(currentHoliday(at(2026, 12, 25), "auto", "?holiday=off"), null);
  assert.equal(currentHoliday(at(2026, 12, 25), "auto", "?xmas=off"), null);

  // ?xmas=on always wins over every other preview flag
  for (const q of [
    "?season=newyear&xmas=on",
    "?season=valentine&xmas=on",
    "?season=patrick&xmas=on",
    "?spring=on&xmas=on",
    "?summer=on&xmas=on",
    "?holiday=halloween&xmas=on",
    "?holiday=thanksgiving&xmas=on",
    "?holiday=off&xmas=on",
  ]) {
    assert.equal(currentHoliday(quietDay, "auto", q), "christmas", q);
  }
});

test("startScreenOverlaySrc and all 14 Start Screen PNG assets exist with exact dimensions", () => {
  assert.equal(startScreenOverlaySrc(null), null);
  assert.equal(startScreenOverlaySrc("bogus"), null);

  const pub = resolve("public");
  const expectedDims = [
    ["base.png", 320, 200],
    ["logo.png", 320, 64],
    ["sky-strip.png", 128 * 24, 64],
    ["leds-strip.png", 320 * 20, 80],
    ["crt-strip.png", 36 * 12, 24],
    ["cat-strip.png", 24 * 15, 28],
  ];
  for (const [name, w, h] of expectedDims) {
    const file = resolve(pub, START_SCREEN_DIR.replace(/^\//, ""), name);
    assert.ok(existsSync(file), "missing " + file);
    assert.deepEqual(pngSize(file), { w, h }, name);
  }

  for (const hol of ALL_HOLIDAYS) {
    const src = startScreenOverlaySrc(hol);
    assert.equal(src, `${START_SCREEN_DIR}/seasonal/${hol}.png`);
    const file = resolve(pub, src.replace(/^\//, ""));
    assert.ok(existsSync(file), "missing " + file);
    assert.deepEqual(pngSize(file), { w: 320, h: 200 }, hol);
  }
});
