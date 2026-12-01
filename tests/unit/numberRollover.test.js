// Numbers round first, then pick their unit, so a value that rounds up to
// 1000 moves to the next unit instead of reading "1000.00M".
import { test, after } from "node:test";
import assert from "node:assert/strict";
import { fmt, money, setNumberFormat } from "../../src/lib/gameConfig.js";
import { flopsLabel } from "../../src/lib/compute.js";
import { fmtBytes, fmtFlops, fmtKw } from "../../src/lib/machineSpecs.js";

after(() => setNumberFormat("short"));

test("short numbers roll over to the next unit when they round to 1000", () => {
  setNumberFormat("short");
  assert.equal(fmt(999.99), "999.99");
  assert.equal(fmt(999.996), "1.00K");
  assert.equal(fmt(1000), "1.00K");
  assert.equal(fmt(999_994), "999.99K");
  assert.equal(fmt(999_999.9), "1.00M");
  assert.equal(fmt(999_999_900), "1.00B");
  assert.equal(fmt(999_999_999_999), "1.00T");
  assert.equal(fmt(1.2e9), "1.20B");
  assert.equal(fmt(0.5057), "0.51");
  assert.equal(fmt(-999_999_900), "-1.00B");
  assert.equal(money(999_999_900), "$1.00B");
  // Past the last unit it switches to an exponent, as before.
  assert.equal(fmt(999.999e33), "1.00e36");
});

test("words mode rolls over too, and three-digit numbers keep no decimal", () => {
  setNumberFormat("words");
  try {
    assert.equal(fmt(999_999_900), "1.0 billion");
    assert.equal(fmt(999_600), "1.0 million");
    assert.equal(fmt(999.996), "1.0 thousand");
    assert.equal(fmt(99_960_000), "100 million");
    assert.equal(fmt(99_940_000), "99.9 million");
    assert.equal(fmt(250_000_000), "250 million");
  } finally {
    setNumberFormat("short");
  }
});

test("scientific mode already rounds across powers", () => {
  setNumberFormat("scientific");
  try {
    assert.equal(fmt(999_999_900), "1.0e9");
  } finally {
    setNumberFormat("short");
  }
});

test("FLOPS labels roll over to the next unit", () => {
  assert.equal(flopsLabel(999.7e15), "1 EFLOPS");
  assert.equal(flopsLabel(999.4e15), "999 PFLOPS");
  assert.equal(flopsLabel(999.7), "1 KFLOPS");
  assert.equal(flopsLabel(1.5e9), "1.5 GFLOPS");
  assert.equal(fmtFlops(999.9e12), "1 PFLOPS");
  assert.equal(fmtFlops(999.7), "1 kFLOPS");
  assert.equal(fmtFlops(1.5e9), "1.5 GFLOPS");
});

test("power and byte sizes roll over to the next unit", () => {
  assert.equal(fmtKw(999.96), "1 MW");
  assert.equal(fmtKw(999.4), "999 kW");
  assert.equal(fmtKw(0.9996), "1 kW");
  assert.equal(fmtKw(0.5), "500 W");
  assert.equal(fmtKw(1500), "1.5 MW");
  assert.equal(fmtBytes(999.9e6), "1 GB");
  assert.equal(fmtBytes(999.6), "1 KB");
  assert.equal(fmtBytes(999.96e9), "1 TB");
  assert.equal(fmtBytes(1.44e6), "1.44 MB");
  assert.equal(fmtBytes(512), "512 B");
});
