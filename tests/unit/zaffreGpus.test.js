// Zaffre GPUs (Dec 10, 2026): Zaffre 280X Noxic (Oct 2013) and Zaffre
// 6900 XT Noxic (Feb 2021), two bench graphics cards (Graphics v5 SotN art since Dec 11, 2026).
import { test } from "node:test";
import assert from "node:assert/strict";
import { existsSync } from "node:fs";
import { BENCH_CARDS, ZAFFRE_ICON_QUEUE, price } from "../../src/lib/benchParts.js";
import { PARTS } from "../../src/lib/facilities.js";
import { RESEARCH } from "../../src/lib/research.js";
import { RELEASE_MONTH } from "../../src/lib/releaseMonths.js";
import { itemInfo } from "../../src/lib/itemInfo.js";

const card = (id) => BENCH_CARDS.find((c) => c.id === id);
const rd = (id) => RESEARCH.find((r) => r.id === id);

test("the two Zaffre cards are bench graphics cards with the approved names", () => {
  const a = card("v-zaffre280x");
  const b = card("v-zaffre6900xt");
  assert.equal(a.name, "Zaffre 280X Noxic");
  assert.equal(b.name, "Zaffre 6900 XT Noxic");
  for (const c of [a, b]) {
    assert.equal(c.kind, "video");
    assert.deepEqual(c.fits, ["bench"]);
    assert.equal(c.bus, "pcie");
  }
  assert.equal(PARTS.filter((p) => /zaffre/i.test(p.id)).length, 2, "no duplicate Zaffre parts");
});

test("Zaffre 280X Noxic: Oct 2013, PCIe 3.0, 250 W, 8-pin, 308 mm, CrossFlame with a bridge", () => {
  const c = card("v-zaffre280x");
  assert.equal(c.year, 2013);
  assert.equal(RELEASE_MONTH[c.research], 10);
  assert.equal(c.pcie, 3);
  assert.equal(c.watts, 250);
  assert.equal(c.plug, "8pin");
  assert.equal(c.length, 308);
  assert.equal(c.multi, "cf");
  assert.equal(c.cost, price(2013, 0.35));
  assert.equal(c.cost, card("v-290x").cost, "same year price as the Alder 290X");
});

test("Zaffre 6900 XT Noxic: Feb 2021, PCIe 4.0, 360 W, 8-pin, 270 mm, no two-card link", () => {
  const c = card("v-zaffre6900xt");
  assert.equal(c.year, 2021);
  assert.equal(RELEASE_MONTH[c.research], 2);
  assert.equal(c.pcie, 4);
  assert.equal(c.watts, 360);
  assert.equal(c.plug, "8pin");
  assert.equal(c.length, 270);
  assert.equal(c.multi, null);
  assert.equal(c.cost, price(2021, 0.35));
});

test("each Zaffre card has its own TECH row; the 6900 XT follows the 280X", () => {
  assert.equal(rd("vid-zaffre280x").name, "Zaffre 280X Noxic");
  assert.equal(rd("vid-zaffre280x").tab, "gpu");
  assert.equal(rd("vid-zaffre280x").month, 10);
  assert.equal(rd("vid-zaffre6900xt").name, "Zaffre 6900 XT Noxic");
  assert.equal(rd("vid-zaffre6900xt").month, 2);
  assert.equal(rd("vid-zaffre6900xt").prereq, "vid-zaffre280x");
});

test("Zaffre cards show their drawn Graphics v5 icons, not ICON SOON (art landed Dec 11, 2026)", () => {
  assert.equal(ZAFFRE_ICON_QUEUE.size, 0);
  for (const id of ["v-zaffre280x", "v-zaffre6900xt"]) {
    const c = card(id);
    assert.equal(c.icon, `/icons/bench/${id}.png`);
    assert.ok(!c.iconSoon, `${id} no longer shows ICON SOON`);
    assert.ok(existsSync(new URL(`../../public${c.icon}`, import.meta.url)), `${id}: icon file present`);
  }
});

test("the ? boxes describe the Zaffre cards", () => {
  const a = itemInfo("part", "bench:v-zaffre280x", {});
  const b = itemInfo("part", "bench:v-zaffre6900xt", {});
  assert.match(a.text, /3 GB of GDDR5 on a 384-bit bus/);
  assert.match(a.text, /PCI Express 3\.0 card, 308 mm, 250 W/);
  assert.match(b.text, /16 GB of GDDR6 and a 360 mm all-in-one liquid cooler/);
  assert.match(b.text, /PCI Express 4\.0 card, 270 mm, 360 W/);
});

// In this file, not parodyNames.test.js, so it doesn't clash with the
// chipset backfill draft (#236), which adds its own test at that file's end.
test("Zaffre and Noxic are the Sapphire and Toxic parodies on the two Zaffre GPUs", async () => {
  const by = Object.fromEntries(BENCH_CARDS.map((c) => [c.id, c]));
  assert.equal(by["v-zaffre280x"].name, "Zaffre 280X Noxic");
  assert.equal(by["v-zaffre6900xt"].name, "Zaffre 6900 XT Noxic");
  const { readFileSync } = await import("node:fs");
  const guard = readFileSync(new URL("./parodyNames.test.js", import.meta.url), "utf8");
  for (const w of ['"Sapphire"', '"ATI"', '"Toxic"']) assert.ok(guard.includes(w), `${w} in the parody guard`);
});
