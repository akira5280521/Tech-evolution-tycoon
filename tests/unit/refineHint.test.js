// GD-15 item 13: a locked era or a short TECH row that needs a refined
// material (OF copper, polysilicon) points the player at REFINE.
import { test } from "node:test";
import assert from "node:assert/strict";
import { BUSINESSES, eraNeeds } from "../../src/lib/gameConfig.js";
import { isRefined, materialName, needsRefineLabel, parseStorageHash, storageHash } from "../../src/lib/refineHint.js";
import { researchMaterials } from "../../src/lib/research.js";

test("OF copper and the other refined grades have a tap-to-refine label", () => {
  assert.equal(isRefined("ofcopper"), true);
  assert.equal(isRefined("polysilicon"), true);
  assert.equal(isRefined("hpge"), true);
  assert.equal(isRefined("copper"), false);
  assert.equal(materialName("ofcopper"), "OF copper");
  assert.equal(needsRefineLabel("ofcopper"), "Needs OF copper: tap to refine");
  assert.equal(needsRefineLabel("polysilicon"), "Needs polysilicon: tap to refine");
  assert.equal(storageHash("ofcopper"), "storage-ofcopper");
  assert.equal(parseStorageHash("#storage-ofcopper"), "ofcopper");
  assert.equal(parseStorageHash("storage-polysilicon"), "polysilicon");
  assert.equal(parseStorageHash("#storage-plutonium"), null);
  assert.equal(parseStorageHash(""), null);
});

function atEra(id, supply = {}) {
  const at = BUSINESSES.findIndex((b) => b.id === id);
  return {
    lifetime: 1e300,
    techDone: [],
    erasPaid: [],
    supply,
    biz: BUSINESSES.map((_, i) => ({ owned: i < at ? 25 : 0 })),
  };
}

test("a short OF copper bill says to tap to refine; raw materials keep their amount", () => {
  const s = atEra("supercomputers", { wafers: 500, copper: 200, ofcopper: 0 });
  const materials = eraNeeds(s, BUSINESSES.findIndex((b) => b.id === "supercomputers")).filter((n) => n.kind === "material");
  const ofc = materials.find((n) => n.key === "ofcopper");
  assert.equal(ofc.met, false);
  assert.equal(ofc.label, "Needs OF copper: tap to refine");
  const copper = materials.find((n) => n.key === "copper");
  assert.equal(copper.met, true);
  assert.match(copper.label, /^Use 200 copper to open it$/);
});

test("once the OF copper is on hand, the bill goes back to the amount, not the refine hint", () => {
  const s = atEra("supercomputers", { wafers: 500, copper: 200, ofcopper: 40 });
  const ofc = eraNeeds(s, BUSINESSES.findIndex((b) => b.id === "supercomputers")).find((n) => n.key === "ofcopper");
  assert.equal(ofc.met, true);
  assert.match(ofc.label, /^Use 40 OF copper to open it$/);
});

test("Microprocessors short of polysilicon uses the same wording", () => {
  const s = atEra("cpu", { wafers: 200, polysilicon: 0 });
  const poly = eraNeeds(s, BUSINESSES.findIndex((b) => b.id === "cpu")).find((n) => n.key === "polysilicon");
  assert.equal(poly.label, "Needs polysilicon: tap to refine");
});

test("late TECH projects that take OF copper are the ones the tap-through covers", () => {
  assert.deepEqual(researchMaterials({ id: "net-ibhdr" }), { ofcopper: 100 });
  assert.deepEqual(researchMaterials({ id: "srv-crayex" }), { ofcopper: 300 });
});
