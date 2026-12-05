// Dec 4, 2026 audit: places where the game said you need something you
// already have (or can never get), checked over the real data.
import { test } from "node:test";
import assert from "node:assert/strict";
import { BUSINESSES } from "../../src/lib/gameConfig.js";
import { PARTS, benchStock, cpuFitsBoard, partMax, partMaxed } from "../../src/lib/facilities.js";
import { itemInfo } from "../../src/lib/itemInfo.js";
import { roomStatus } from "../../src/lib/roomStatus.js";
import { refineAmount, refineBlock, supplyCap } from "../../src/lib/empire.js";
import { TUTORIAL_STEPS, FACILITY_TOURS } from "../../src/lib/tutorial.js";
import { HOWTO_GUIDES as HOWTO } from "../../src/lib/howto.js";
import { RESEARCH } from "../../src/lib/research.js";

const ALL_DONE = RESEARCH.map((r) => r.id);

const part = (id) => PARTS.find((p) => p.id === id);
const nowRow = (info) => info?.rows?.find((r) => r.label === "NOW")?.text || "";
const ownAll = (last = BUSINESSES.length - 1) => BUSINESSES.map((_, i) => ({ owned: i <= last ? 30 : 0 }));

test("a part at its cap: the ? box says MAXED, never 'the next costs'", () => {
  let checked = 0;
  for (const facilityId of ["servers", "mine", "cluster"]) {
    for (const p of PARTS.filter((x) => x.fits.includes(facilityId) && !x.soon)) {
      const max = partMax(p, facilityId, {});
      if (!Number.isFinite(max) || max > 1000) continue;
      const counts = { [p.id]: max };
      if (!partMaxed(p, max, facilityId, counts)) continue;
      const text = nowRow(itemInfo("part", `${facilityId}:${p.id}`, { biz: ownAll(), techDone: ALL_DONE, bestEra: BUSINESSES.length - 1, supply: {}, facilities: { [facilityId]: counts } }));
      assert.doesNotMatch(text, /next costs/, `${facilityId}:${p.id}`);
      assert.match(text, /^MAXED/, `${facilityId}:${p.id}`);
      checked++;
    }
  }
  assert.ok(checked > 10);
  // Below the cap it still quotes the price.
  assert.match(nowRow(itemInfo("part", "servers:tab601", { biz: ownAll(0), techDone: [], facilities: { servers: { tab601: 1 } } })), /next costs/);
});

test("room power and cooling say how many units each part really gives", () => {
  const text = (id) => itemInfo("part", `servers:${id}`, { biz: ownAll(), techDone: [], facilities: { servers: {} } }).text;
  for (const p of PARTS.filter((x) => x.group === "room" && (x.kind === "power" || x.kind === "cool") && !x.soon)) {
    const n = p.kind === "power" ? p.power : p.cool;
    assert.match(text(p.id), new RegExp(`Each gives ${n} units? of`), p.id);
  }
  assert.match(text("cray1"), /2 units of power and 2 units of Freon cooling/);
});

test("every hot bench CPU can be cooled on a board it fits (Power Mac 6100, iMac)", () => {
  const bench = PARTS.filter((p) => p.fits.includes("bench"));
  const coolers = bench.filter((p) => p.kind === "cooler");
  for (const chip of bench.filter((p) => p.kind === "cpu" && p.watts > 5)) {
    for (const board of bench.filter((p) => p.kind === "board" && !cpuFitsBoard(chip, p))) {
      const cooler = coolers.find((k) => k.sockets.includes(board.socket) && k.cap >= chip.watts);
      const counts = { [board.id]: 1, [chip.id]: 1, ...(cooler ? { [cooler.id]: 1 } : {}) };
      const b = benchStock(counts);
      assert.equal(b.thermal, 1, `${chip.id} on ${board.id} stays below full speed from heat`);
      const heat = roomStatus({ facilities: { bench: counts } }, "bench").bars.find((x) => x.id === "heat");
      assert.equal(heat.bad, false, `${chip.id} on ${board.id}: ${heat.alert}`);
    }
  }
  assert.equal(benchStock({ "b-imac": 1, "c-ppc750": 1 }).thermal, 1);
  assert.equal(benchStock({ "b-pm6100": 1, "c-ppc601": 1 }).thermal, 1);
});

test("REFINE says the real reason it can't run", () => {
  const icsAt = BUSINESSES.findIndex((b) => b.id === "ics");
  const base = (supply, extra = {}) => ({ biz: ownAll(icsAt), bestEra: icsAt, supply, storage: {}, ...extra });
  // Plenty of copper but the OF copper bins are full: not "NEED 10 COPPER".
  const full = base({ copper: 50_000 });
  full.supply.ofcopper = supplyCap(full, "ofcopper");
  assert.equal(refineAmount(full, "ofcopper"), 0);
  assert.equal(refineBlock(full, "ofcopper"), "OF COPPER BINS FULL");
  assert.equal(refineBlock(base({ copper: 5, ofcopper: 0 }), "ofcopper"), "NEED 10 COPPER PER UNIT");
  assert.equal(refineBlock(base({ copper: 50_000, ofcopper: 0 }, { refineJob: { id: "polysilicon", amount: 10, startedAt: 0, readyAt: Date.now() + 60_000 } }), "ofcopper"), "THE REFINERY IS BUSY");
  assert.equal(refineBlock({ biz: ownAll(2), bestEra: 0, supply: { copper: 50_000 } }, "ofcopper"), "OPENS WITH INTEGRATED CIRCUITS");
  const ok = base({ copper: 50_000, ofcopper: 0 });
  assert.equal(refineBlock(ok, "ofcopper"), null);
  assert.ok(refineAmount(ok, "ofcopper") > 0);
});

test("NEXT CHIP says when its research opens, so 'own 25' isn't the whole story", () => {
  const cpu = BUSINESSES.findIndex((b) => b.id === "cpu");
  const chip = itemInfo("era", "cpu", { biz: ownAll(cpu), techDone: [] }).rows.find((r) => r.label === "NEXT CHIP");
  assert.match(chip.text, /once your newest era reaches 1974/);
});

test("tutorial and How to Play describe room power and cooling in units, with the coolants", () => {
  const kit = FACILITY_TOURS.flatMap((t) => t.steps).find((s) => s.id === "servers-kit");
  assert.doesNotMatch(kit.text, /its own motor-generator and air conditioner/);
  assert.match(kit.text, /1 to 5 units/);
  assert.match(kit.text, /Freon/);
  const servers = HOWTO.find((h) => h.id === "howto-servers");
  assert.ok(servers.lines.some((l) => /UPS 3/.test(l) && /standby generator 6/.test(l)));
  assert.ok(TUTORIAL_STEPS.length > 0);
});
