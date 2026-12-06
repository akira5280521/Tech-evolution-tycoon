// Machine room fixes from the Dec 6, 2026 tester screenshots (Dec 1977 save):
// bar order with MEMORY and COOLING, HEAT as a by-product, markers that move,
// a reason on COMPUTE, power and cooling readouts, "YYYY:" on every card, and
// cards judged on their own instead of the whole room's bundle.
import { test } from "node:test";
import assert from "node:assert/strict";
import { BUSINESSES } from "../../src/lib/gameConfig.js";
import { ERA_YEAR } from "../../src/lib/eraYear.js";
import { PARTS, openParts } from "../../src/lib/facilities.js";
import { RESEARCH, playerYear } from "../../src/lib/research.js";
import { partValue } from "../../src/lib/plantValue.js";
import { SERVER_BAR_ORDER, barTop, roomStatus, supplyReadout } from "../../src/lib/roomStatus.js";

const part = (id) => PARTS.find((p) => p.id === id);
const bar = (s, id) => s.bars.find((b) => b.id === id);
const ids = (s) => s.bars.map((b) => b.id);

function save(year, servers) {
  const biz = BUSINESSES.map((b) => ({ owned: ERA_YEAR[b.id] && ERA_YEAR[b.id] <= year ? 1 : 0 }));
  const techDone = RESEARCH.map((r) => r.id);
  return { biz, techDone, cash: 1e30, supply: { copper: 1e6 }, facilities: { servers } };
}

// The tester's machine room (save of Dec 6, 2026, 9:30).
const TESTER = { tab601: 6, mark1: 4, ibm7090: 1, s360: 1, pdp1120: 1, vax780: 1, cray1: 1, mgset: 6, roomac: 1, crac: 1, tape: 5, ramac: 5, pack2311: 5, pack3330: 6, "sm-core": 1 };

test("the machine room's bars: COMPUTE, MEMORY, STORAGE, POWER, COOLING, HEAT", () => {
  const s = roomStatus(save(1977, TESTER), "servers");
  assert.deepEqual(ids(s), ["compute", "memory", "storage", "power", "cooling", "heat"]);
  assert.deepEqual(SERVER_BAR_ORDER.slice(0, 6), ids(s));
  assert.equal(bar(s, "cooling").label, "COOLING");
  assert.equal(bar(s, "heat").label, "HEAT");
});

test("the tester's room adds up: power and compute are not 0", () => {
  const s = roomStatus(save(1977, TESTER), "servers");
  assert.equal(bar(s, "power").text, "172 kW / 286 kW");
  assert.ok(bar(s, "compute").made > 0);
  assert.equal(bar(s, "compute").text, "50.5 MFLOPS / 162 MFLOPS");
  assert.match(bar(s, "compute").hint, /^Running at 31%: power, air cooling|^Running at 31%: power and cooling short/);
});

test("MEMORY is the running machines' memory against what's installed", () => {
  const s = roomStatus(save(1977, TESTER), "servers");
  const mem = bar(s, "memory");
  assert.ok(mem.need > 0 && mem.made > 0 && mem.made < mem.need);
  assert.equal(mem.bad, true, "short like compute while the room is short");
  const full = roomStatus(save(1977, { cray1: 1, mgset: 6, freon: 6, pack3330: 1 }), "servers");
  assert.equal(bar(full, "memory").made, bar(full, "memory").need);
  assert.equal(bar(full, "memory").bad, false);
});

test("COOLING is cooling made against heat; HEAT is the by-product, with no marker and never red", () => {
  const s = roomStatus(save(1977, TESTER), "servers");
  const cooling = bar(s, "cooling");
  const heat = bar(s, "heat");
  assert.equal(cooling.bad, true);
  assert.ok(cooling.made < cooling.need, "red only when cooling is below the heat");
  assert.match(cooling.text, / air$/, "names the short pool");
  assert.match(cooling.alert, /^Air cooling short/);
  assert.equal(heat.need, 0);
  assert.equal(heat.mark, 0);
  assert.equal(heat.bad, false);
  assert.equal(heat.alert, null);
  assert.ok(heat.made > 0 && heat.made < 286, "the heat the running machines give off now");
  const covered = roomStatus(save(1977, { cray1: 1, mgset: 6, freon: 6, pack3330: 1 }), "servers");
  assert.equal(bar(covered, "cooling").bad, false);
  assert.equal(bar(covered, "heat").made, 115, "all running: the full 115 kW");
});

test("idle machines: COMPUTE says why, HEAT is 0", () => {
  const s = roomStatus(save(1977, { mark1: 4, ibm7090: 1 }), "servers");
  assert.equal(bar(s, "compute").made, 0);
  assert.match(bar(s, "compute").hint, /^Machines idle: power, cooling and storage short \(see below\)$/);
  assert.equal(bar(s, "heat").made, 0);
});

test("markers sit on a round-number scale and move with demand", () => {
  assert.equal(barTop(286), 500);
  assert.equal(barTop(171), 200);
  assert.equal(barTop(100), 200);
  assert.equal(barTop(0), 1);
  const s = roomStatus(save(1977, TESTER), "servers");
  const marks = s.bars.filter((b) => b.need > 0).map((b) => b.mark.toFixed(3));
  assert.ok(new Set(marks).size >= 4, `markers in different places: ${marks.join(" ")}`);
  const few = bar(roomStatus(save(1977, { mark1: 1, mgset: 6, roomac: 6 }), "servers"), "power");
  const more = bar(roomStatus(save(1977, { mark1: 3, mgset: 6, roomac: 6 }), "servers"), "power");
  assert.ok(more.mark > few.mark, "more machines move the power marker right");
});

test("power and cooling cards say what one gives", () => {
  const s = save(1977, TESTER);
  assert.match(supplyReadout(s, part("mgset")), /^Powers 1 machine-room computer, about [\d.]+ kW for your machines\.$/);
  assert.match(supplyReadout(s, part("ups")), /^Powers 3 machine-room computers/);
  assert.match(supplyReadout(s, part("crac")), /^Cools 3 machine-room computers, about/);
  assert.match(supplyReadout(s, part("freon")), /^Cools 1 Freon-cooled machine-room computer, about 57\.5 kW/);
  assert.equal(supplyReadout(s, part("psuAT")), "+192 W of power for the racks");
  assert.equal(supplyReadout(save(1977, {}), part("mgset")), "Powers 1 machine-room computer.");
  assert.equal(supplyReadout(s, part("mark1")), null);
});

test("every machine-room card starts with its own year", () => {
  for (const p of PARTS.filter((x) => x.fits.includes("servers"))) {
    assert.match(p.spec, new RegExp(`^${p.year}: `), `${p.id}: ${p.spec.slice(0, 40)}`);
  }
});

test("a short room: cards are judged on their own, not the whole room's bundle", () => {
  const s = save(1977, TESTER);
  const roomac = partValue(s, "servers", "roomac", 0);
  assert.equal(roomac.why, null);
  assert.ok(roomac.added > 0);
  assert.deepEqual(roomac.extras, []);
  assert.ok(roomac.cost < 20_000, "the $13.5K unit is priced alone, not a $118M bundle");
  assert.ok(roomac.more > 0);
  for (const id of ["tape", "mark1", "pack3330"]) {
    const v = partValue(s, "servers", id, 0);
    assert.equal(v.added, 0);
    assert.match(v.why, /^Adds nothing yet: the room is short of power, air cooling and Freon cooling first\.$/, id);
  }
  // The Chippewa 1 is Freon-cooled: Freon cooling is a real need in this room.
  assert.ok(partValue(s, "servers", "freon", 0).added > 0);
});

test("suggested parts are never from a year not reached yet", () => {
  const s = save(1977, { mark1: 4, ibm7090: 1 });
  assert.equal(playerYear(s) <= 1977, true);
  const open = openParts(s);
  for (const id of open) assert.ok((part(id).year || 0) <= playerYear(s), id);
  for (const p of PARTS.filter((x) => x.fits.includes("servers") && x.kind === "server" && x.year <= 1977)) {
    const v = partValue(s, "servers", p.id, 0);
    for (const name of v?.extras || []) {
      const extra = PARTS.find((x) => x.name === name && x.fits.includes("servers"));
      assert.ok(extra && extra.year <= 1977, `${p.id} suggests ${name}`);
    }
  }
});
