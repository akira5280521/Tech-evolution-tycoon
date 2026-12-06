// Bench tabs read oldest to newest, parts that fit first, and a part that
// won't fit says so on its button instead of showing a price.
import { test } from "node:test";
import assert from "node:assert/strict";
import { PARTS, BENCH_SHOWN, benchListOrder, fitPart, misfitLabel } from "../../src/lib/facilities.js";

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

test("only the newest few stay on screen until SHOW OLDER; what is on the bench always shows", () => {
  const list = Array.from({ length: BENCH_SHOWN + 3 }, (_, i) => fake(`p${i}`, 1980 + i, 1));
  const short = benchListOrder(list, { counts: { p0: 1 } });
  assert.equal(short.hiddenOld, 2);
  assert.equal(short.parts[0].id, "p0", "the old part on the bench stays, listed first by year");
  assert.ok(!short.parts.some((p) => p.id === "p1" || p.id === "p2"));
  assert.equal(benchListOrder(list, { showAll: true }).hiddenOld, 0);
});

test("a part that doesn't fit says why on the button, not a price", () => {
  const reason = fitPart({ "b-orchard2": 1 }, "bench", "c-8080").reason;
  assert.ok(reason);
  assert.equal(misfitLabel(part("c-8080"), reason), "NEEDS 8080 SOCKET");
  assert.equal(misfitLabel(part("v-ega"), fitPart({ "b-orchard2": 1 }, "bench", "v-ega").reason), "DOESN'T FIT");
  assert.equal(misfitLabel(part("c-6502"), null), null);
});
