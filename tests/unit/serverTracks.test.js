// Server-room memory, CPU and accelerator tracks, the new machines and the
// research fixes from the 2026 hardware audit.
import { test } from "node:test";
import assert from "node:assert/strict";
import { BUSINESSES } from "../../src/lib/gameConfig.js";
import { PARTS, SERVER_UPGRADE_KINDS, fitPart, partMax } from "../../src/lib/facilities.js";
import { RESEARCH, researchItem, researchPrereqs, serverOutput } from "../../src/lib/research.js";
import { machineSpec } from "../../src/lib/machineSpecs.js";
import { RESEARCH_NOTES, itemInfo } from "../../src/lib/itemInfo.js";
import { partValue } from "../../src/lib/plantValue.js";

const late = (servers) => ({
  biz: BUSINESSES.map((b) => ({ id: b.id, owned: 1 })),
  techDone: RESEARCH.map((e) => e.id),
  facilities: { mine: {}, cluster: {}, servers },
  cash: 1e30,
  supply: { wafers: 1e8, glass: 1e8, copper: 1e8, polysilicon: 1e8, ofcopper: 1e8 },
});
const room = { mark1: 2, mgset: 2, roomac: 2, tape: 1 };
const part = (id) => PARTS.find((p) => p.id === id);

test("upgrade tracks: memory, CPU and accelerator kinds for the room and the racks", () => {
  assert.deepEqual([...SERVER_UPGRADE_KINDS].sort(), ["saccel", "scpu", "smem"]);
  for (const kind of SERVER_UPGRADE_KINDS) {
    const list = PARTS.filter((p) => p.kind === kind);
    assert.ok(list.length >= 3, kind);
    for (const p of list) {
      assert.ok(p.boost > 0 && p.boost <= 0.5, p.id);
      assert.ok(["room", "rack"].includes(p.group), p.id);
      assert.equal(partMax(p, "servers"), 1, p.id);
      assert.equal(researchItem(p.research)?.year, p.year, p.id);
    }
    // Within a group, later upgrades never do less.
    for (const g of ["room", "rack"]) {
      const row = list.filter((p) => p.group === g).sort((a, b) => a.year - b.year);
      for (let i = 1; i < row.length; i++) assert.ok(row[i].boost >= row[i - 1].boost, `${row[i].id} after ${row[i - 1].id}`);
    }
  }
});

test("a core plane lifts the machine room by its boost", () => {
  const base = serverOutput(late(room)).perSecond;
  const up = serverOutput(late({ ...room, "sm-core": 1 })).perSecond;
  assert.ok(base > 0);
  assert.ok(Math.abs(up / base - 1.05) < 0.02, `ratio ${up / base}`);
});

test("a room upgrade does nothing for racks alone, and says why", () => {
  const racks = { rack1: 1, psu400: 1, labfan: 2, hdd1t: 1, "l-cat5000": 1 };
  const s = late(racks);
  assert.equal(serverOutput({ ...s, facilities: { ...s.facilities, servers: { ...racks, "sm-core": 1 } } }).perSecond, serverOutput(s).perSecond);
  const v = partValue(s, "servers", "sm-core", 0);
  assert.ok(v && v.why && /machine-room/.test(v.why), JSON.stringify(v));
});

test("a newer upgrade replaces the old one; an older one is refused", () => {
  const fit = fitPart({ ...room, "sm-core": 1 }, "servers", "sm-2361");
  assert.equal(fit.reason, undefined);
  assert.equal(fit.counts["sm-core"], undefined);
  assert.equal(fit.counts["sm-2361"], 1);
  assert.match(fit.note, /replaces the Core memory plane/);
  assert.match(fitPart({ ...room, "sm-2361": 1 }, "servers", "sm-core").reason, /already does as much/);
  // A room memory upgrade and a rack one sit side by side.
  assert.equal(fitPart({ "sm-2361": 1 }, "servers", "sm-rdimm").counts["sm-2361"], 1);
});

test("the new machines have real specs, a tier and research of their year", () => {
  for (const id of ["ibm701", "ibm650", "ibm704", "ibm1401", "pdp1", "cdc6600", "pdp8", "cdc7600", "ibm3081", "ibm3090", "z16", "systempro", "bladecenter", "ocp1"]) {
    const p = part(id);
    assert.ok(p, id);
    assert.ok(machineSpec(id)?.real, id);
    assert.equal(researchItem(p.research)?.year, p.year, id);
  }
});

test("audit date fixes: the 7600 leads to the Chippewa 1, the PDP-8 to the 11/20, the clip-on heatsink is 1989", () => {
  assert.ok(researchPrereqs(researchItem("srv-cray1")).includes("srv-7600"));
  assert.ok(researchPrereqs(researchItem("srv-cray1")).includes("cool-freon"));
  assert.equal(researchItem("srv-1120").prereq, "srv-pdp8");
  assert.equal(researchItem("cool-sink").year, 1989);
  assert.equal(researchItem("cool-clip"), null);
  assert.equal(part("h-clip").research, "cool-sink");
  assert.equal(part("s-covox").year, 1987);
  assert.equal(part("p-at150").supply, 192);
  assert.equal(part("psuAT").power, 192);
  assert.equal(part("k-attower").year, 1988);
  assert.match(researchItem("srv-mark1").spec, /4,000 valves/);
});

test("every research item that opens no part says why", () => {
  for (const [id, note] of Object.entries(RESEARCH_NOTES)) {
    assert.ok(researchItem(id), id);
    assert.ok(itemInfo("research", id, late({})).text.includes(note), id);
  }
});
