// Bench swaps (tester, Dec 9, 2026, Dec 1977 save): what a purchase takes
// off the bench, the half-price money back, and the build summary's drive.
import { test } from "node:test";
import assert from "node:assert/strict";
import { PARTS, benchDriveText, benchStock, benchSwapOut, fitPart, partCost } from "../../src/lib/facilities.js";

const part = (id) => PARTS.find((p) => p.id === id);

test("swapping floppy drives: the old one comes out at half price, never kept as a spare", () => {
  const withEight = fitPart({ "b-altair": 1 }, "bench", "r-8inch").counts;
  assert.deepEqual(withEight, { "b-altair": 1, "r-8inch": 1 });
  const toSa = benchSwapOut(withEight, "r-sa400");
  assert.deepEqual(toSa.out.map((x) => [x.part.id, x.n]), [["r-8inch", 1]]);
  assert.equal(toSa.refund, partCost(part("r-8inch"), 0) / 2);
  assert.equal(toSa.refund, 140000);
  const withSa = fitPart(withEight, "bench", "r-sa400").counts;
  assert.deepEqual(withSa, { "b-altair": 1, "r-sa400": 1 });
  const back = benchSwapOut(withSa, "r-8inch");
  assert.deepEqual(back.out.map((x) => x.part.id), ["r-sa400"]);
  assert.equal(back.refund, 2000000);
  // Swapping back and forth never stacks counts: one drive at a time.
  const again = fitPart(withSa, "bench", "r-8inch").counts;
  assert.deepEqual(again, { "b-altair": 1, "r-8inch": 1 });
});

test("a part that only adds swaps nothing out, and a misfit returns nothing", () => {
  assert.deepEqual(benchSwapOut({ "b-altair": 1 }, "r-8inch"), { out: [], refund: 0 });
  assert.deepEqual(benchSwapOut({ "b-trs80": 1 }, "r-sa400"), { out: [], refund: 0 });
});

test("a new board names the board it replaces, not the one going in", () => {
  const swap = benchSwapOut({ "b-altair": 1 }, "b-orchard1");
  assert.ok(swap.out.some((x) => x.part.id === "b-altair"));
  assert.ok(!swap.out.some((x) => x.part.id === "b-orchard1"));
});

test("the build summary names a floppy drive: no more Drive: none with a drive on the bench", () => {
  assert.equal(benchDriveText(benchStock({ "b-altair": 1 })), "none");
  assert.equal(benchDriveText(benchStock({ "b-altair": 1, "r-sa400": 1 })), "Shoegart SA-400 (removable)");
  assert.equal(benchDriveText(benchStock({})), "");
});
