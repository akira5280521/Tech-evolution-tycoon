import { test } from "node:test";
import assert from "node:assert/strict";
import { BENCH_BOARDS, NO_NAMED_CHIPSET, price } from "../../src/lib/benchParts.js";
import { MUSEUM_BOARDS } from "../../src/lib/museum.js";

// Chipset backfill (Dec 8 job, done Dec 10, 2026). docs/hardware/chipset-backfill-2026-12-08.md
const standalone = BENCH_BOARDS.filter((b) => !b.builtin);
const whole = BENCH_BOARDS.filter((b) => b.builtin);

test("every standalone motherboard has a chipset, except the flagged boards with no named chipset", () => {
  assert.equal(BENCH_BOARDS.length, 139);
  assert.equal(standalone.length, 89);
  const missing = standalone.filter((b) => typeof b.chipset !== "string" || !b.chipset).map((b) => b.id).sort();
  assert.deepEqual(missing, [...NO_NAMED_CHIPSET].sort());
  assert.equal(standalone.length - missing.length, 82);
});

test("whole computers are excluded from the chipset field", () => {
  assert.equal(whole.length, 50);
  assert.deepEqual(whole.filter((b) => b.chipset).map((b) => b.id), []);
  assert.deepEqual(MUSEUM_BOARDS.filter((b) => b.chipset).map((b) => b.id), []);
  for (const id of NO_NAMED_CHIPSET) assert.ok(!BENCH_BOARDS.find((b) => b.id === id).builtin, `${id} is standalone`);
});

test("every board still costs price(year, 0.3)", () => {
  for (const b of BENCH_BOARDS) assert.equal(b.cost, price(b.year, 0.3), b.id);
});
