// GD-45 (tester feedback, Dec 3, 2026): MAXED at a part's cap, a SWAP button
// that holds still when the target bins sit at the cap, and a storage sheet
// whose height rule survives an old Android WebView.
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { PARTS, fitPart, partMax, partMaxed } from "../../src/lib/facilities.js";
import { MARKET_LOT, resetFullShown, supplyCap, swapMaterial, swapOffer } from "../../src/lib/empire.js";

const part = (id) => PARTS.find((p) => p.id === id);

test("every capped part reads MAXED exactly when fitPart refuses it for the cap", () => {
  for (const facilityId of ["servers", "mine", "cluster"]) {
    for (const p of PARTS.filter((x) => x.fits.includes(facilityId))) {
      const max = partMax(p, facilityId);
      if (!Number.isFinite(max)) continue;
      assert.equal(partMaxed(p, max - 1, facilityId), false, `${facilityId} ${p.id} below the cap`);
      const atCap = fitPart({ [p.id]: max }, facilityId, p.id).reason?.startsWith("At the most you can own") || false;
      assert.equal(partMaxed(p, max, facilityId), atCap, `${facilityId} ${p.id} at the cap`);
    }
  }
  // The tester's two: 60 Chilled-water loops and 60 motor-generator sets.
  assert.equal(partMaxed(part("chiller"), 60, "servers"), true);
  assert.equal(partMaxed(part("mgset"), 60, "servers"), true);
  assert.equal(partMaxed(part("chiller"), 59, "servers"), false);
});

const wood = (have, extra = {}) => ({ supply: { copper: 5000, wood: have }, storage: {}, ...extra });

test("SWAP holds one state while the target bins hover at the cap", () => {
  resetFullShown();
  const s = wood(0);
  const cap = supplyCap(s, "wood");
  // Rows take wood out and put it back: 100% -> 99.4% -> 100% -> 98.6% ...
  const levels = [1, 0.994, 1, 0.986, 0.999, 0.9905, 1];
  const seen = levels.map((f) => {
    s.supply.wood = Math.floor(cap * f);
    return swapOffer(s, "copper", "wood", MARKET_LOT).status;
  });
  assert.deepEqual([...new Set(seen)], ["full"], `always FULL while the bins stay above 98%: ${seen}`);
  // Below 98% it opens, and stays open until 99% again.
  s.supply.wood = Math.floor(cap * 0.97);
  const open = swapOffer(s, "copper", "wood", MARKET_LOT);
  assert.equal(open.status, "ok");
  assert.ok(open.give > 0 && open.get > 0);
  s.supply.wood = Math.floor(cap * 0.985);
  assert.equal(swapOffer(s, "copper", "wood", MARKET_LOT).status, "ok");
  // An enabled button always does something.
  assert.equal(swapMaterial(s, "copper", "wood", MARKET_LOT), true);
  resetFullShown();
});

test("SWAP says why it can't: nothing to give, too little, or full bins", () => {
  resetFullShown();
  assert.equal(swapOffer({ supply: { copper: 0, wood: 0 } }, "copper", "wood", MARKET_LOT).status, "none");
  assert.equal(swapOffer({ supply: { copper: 1, wood: 0 } }, "copper", "hpge", MARKET_LOT).status, "small");
  const s = wood(0);
  s.supply.wood = supplyCap(s, "wood");
  assert.equal(swapOffer(s, "copper", "wood", MARKET_LOT).status, "full");
  resetFullShown();
});

test("sheets keep a vh height cap ahead of dvh for WebViews without dvh", () => {
  const css = readFileSync(new URL("../../src/index.css", import.meta.url), "utf8");
  const block = css.slice(css.indexOf(".hint-sheet {"), css.indexOf("}", css.indexOf(".hint-sheet {")));
  const vh = block.indexOf("max-height: calc(100vh");
  const dvh = block.indexOf("max-height: calc(100dvh");
  assert.ok(vh >= 0 && dvh > vh, "100vh fallback first, then 100dvh");
});
