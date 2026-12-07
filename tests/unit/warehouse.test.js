// B2 Warehouse & Supply Vault (HQ slice 2, owner, Dec 7, 2026): display only,
// over the same bins as the storage sheet (src/lib/empire.js).
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { BUSINESSES, SUPPLY_KEYS } from "../../src/lib/gameConfig.js";
import { STORAGE_MAX, buyStorage, resetFullShown, storageCost, storageLevel, supplyCap } from "../../src/lib/empire.js";
import { SHELF_FRAME, shelf, shelfFrame, shelfShown, warehouseShelves } from "../../src/lib/warehouse.js";

const upTo = (id) => {
  const last = BUSINESSES.findIndex((b) => b.id === id);
  return BUSINESSES.map((b, i) => ({ id: b.id, owned: i <= last ? 5 : 0 }));
};
const save = (era, over = {}) => ({ biz: upTo(era), supply: {}, storage: {}, cash: 0, erasPaid: [], ...over });

test("the shelf picture is the approved 4-frame strip at native size", () => {
  const png = readFileSync(new URL("../../public/rooms/hq/warehouse-shelf.png", import.meta.url));
  // PNG header: width and height at bytes 16-23.
  assert.equal(png.readUInt32BE(16), SHELF_FRAME.width * SHELF_FRAME.count);
  assert.equal(png.readUInt32BE(20), SHELF_FRAME.height);
});

test("the frame follows how full the bins are", () => {
  assert.equal(shelfFrame(0, 1000), 0);
  assert.equal(shelfFrame(10, 1000), 1);
  assert.equal(shelfFrame(499, 1000), 1);
  assert.equal(shelfFrame(500, 1000), 2);
  assert.equal(shelfFrame(999, 1000, true), 3);
  assert.equal(shelfFrame(5, 0), 0);
});

test("a shelf shows the same stock, cap, bins and price as the storage sheet", () => {
  resetFullShown();
  const s = save("tubes", { supply: { copper: 700 }, storage: { copper: 2 }, cash: 1e12 });
  const row = shelf(s, "copper");
  assert.equal(row.have, 700);
  assert.equal(row.cap, supplyCap(s, "copper"));
  assert.equal(row.level, storageLevel(s, "copper"));
  assert.equal(row.cost, storageCost(s, "copper"));
  assert.equal(row.nextCap, supplyCap(s, "copper", 3));
  assert.equal(row.afford, true);
  assert.equal(row.maxLevel, STORAGE_MAX);
});

test("the biggest bins have no price", () => {
  const row = shelf(save("tubes", { storage: { copper: STORAGE_MAX } }), "copper");
  assert.equal(row.cost, null);
  assert.equal(row.nextCap, null);
  assert.equal(row.afford, false);
});

test("buying from a shelf is the same buy: level up, cash down", () => {
  const s = save("tubes", { cash: 1e12 });
  const cost = shelf(s, "glass").cost;
  assert.ok(buyStorage(s, "glass"));
  assert.equal(storageLevel(s, "glass"), 1);
  assert.equal(s.cash, 1e12 - cost);
});

test("shelves appear as the eras that make them open; refined grades with the refinery", () => {
  const early = warehouseShelves(save("loom")).map((r) => r.key);
  assert.ok(early.includes("wood"));
  assert.ok(!early.includes("wafers"));
  assert.ok(!early.includes("polysilicon"));
  const late = warehouseShelves(save("cpu", { bestEra: 20 })).map((r) => r.key);
  for (const key of ["wood", "copper", "glass", "wafers", "polysilicon", "ofcopper", "hpge"]) assert.ok(late.includes(key), key);
  // Stock held always shows, even before its row opens (an old save, a swap).
  assert.ok(shelfShown(save("timber", { supply: { germanium: 3 } }), "germanium"));
  // Order: the game's own material order.
  assert.deepEqual(late, SUPPLY_KEYS.filter((k) => late.includes(k)));
});

test("bad saves don't break the shelves", () => {
  assert.doesNotThrow(() => warehouseShelves({ biz: [], supply: null, storage: "x", cash: NaN }));
  assert.equal(shelf({ biz: [] }, "copper").have, 0);
});
