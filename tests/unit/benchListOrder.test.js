// Bench tabs read oldest to newest, parts that fit first, and a part that
// won't fit says so on its button instead of showing a price.
import { test } from "node:test";
import assert from "node:assert/strict";
import { PARTS, benchListOrder, fitPart, misfitLabel } from "../../src/lib/facilities.js";

const part = (id) => PARTS.find((p) => p.id === id);
const fake = (id, year, cost) => ({ id, year, cost, name: id });

test("a tab lists oldest to newest, then cheapest first", () => {
  const list = [fake("a", 1976, 5), fake("b", 1974, 9), fake("c", 1975, 3), fake("d", 1974, 2)];
  assert.deepEqual(benchListOrder(list).parts.map((p) => p.id), ["d", "b", "c", "a"]);
});

// Owner, Dec 6, 2026: strict year order everywhere; a part that fits the PC
// gets a FITS CURRENT BUILD badge instead of moving to the top.
test("the Orchard II CPU tab: 8080, then 6502, then Z80 by year, even though the 6502 fits", () => {
  const counts = { "b-orchard2": 1 };
  const cpus = ["c-8080", "c-6502", "c-z80"].map(part).filter(Boolean);
  assert.equal(cpus.length, 3);
  const byYear = benchListOrder(cpus).parts.map((p) => p.id);
  assert.deepEqual(byYear, ["c-8080", "c-6502", "c-z80"]);
  const fits = (p) => !fitPart(counts, "bench", p.id).reason;
  assert.ok(fits(part("c-6502")) && !fits(part("c-8080")), "the 6502 is the one that fits the Orchard II");
  assert.deepEqual(benchListOrder(cpus, { counts, fits }).parts.map((p) => p.id), ["c-8080", "c-6502", "c-z80"]);
});

// Dec 16, 2026 fix: every reached part is listed, oldest first, so the 1970s
// parts sit at the top instead of behind SHOW OLDER (Andrew, Dec 6, 2026).
test("every reached part is listed, oldest first, with nothing hidden behind SHOW OLDER", () => {
  const list = Array.from({ length: 9 }, (_, i) => fake(`p${i}`, 1980 + i, 1)).reverse();
  const order = benchListOrder(list, { counts: { p8: 1 } });
  assert.deepEqual(order.parts.map((p) => p.id), ["p0", "p1", "p2", "p3", "p4", "p5", "p6", "p7", "p8"]);
  assert.equal(order.hiddenOld, 0);
  const cpus = PARTS.filter((p) => p.fits.includes("bench") && p.kind === "cpu" && p.year <= 1999);
  const shown = benchListOrder(cpus).parts;
  assert.equal(shown.length, cpus.length, "a late-1990s CPU tab lists every reached CPU");
  assert.ok(shown.length > 6);
  assert.ok(shown[0].year <= 1975, "the oldest 1970s CPU is first");
});

test("a part that doesn't fit says why on the button, not a price", () => {
  const reason = fitPart({ "b-orchard2": 1 }, "bench", "c-8080").reason;
  assert.ok(reason);
  assert.equal(misfitLabel(part("c-8080"), reason), "NEEDS 8080 SOCKET");
  assert.equal(misfitLabel(part("v-ega"), fitPart({ "b-orchard2": 1 }, "bench", "v-ega").reason), "DOESN'T FIT");
  assert.equal(misfitLabel(part("c-6502"), null), null);
});
