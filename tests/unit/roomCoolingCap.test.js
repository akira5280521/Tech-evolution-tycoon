// GD-45 follow-up (Andrew, Dec 3, 2026): the machine room's cooling cap grows
// with the machines installed, and a real coolant distribution unit gives
// chilled water a bigger part.
import { test } from "node:test";
import assert from "node:assert/strict";
import { PARTS, fitPart, partMax, partMaxed, readFacilities, roomCoolCap, roomCoolNeed, roomPowerCap, roomPowerNeed } from "../../src/lib/facilities.js";
import { researchItem } from "../../src/lib/research.js";
import { roomStatus } from "../../src/lib/roomStatus.js";

const part = (id) => PARTS.find((p) => p.id === id);
const byId = (s, id) => s.bars.find((b) => b.id === id);

test("the coolant distribution unit is a real 2015 part worth 5 loops, with its own R&D row", () => {
  const cdu = part("cdu");
  assert.equal(cdu.coolant, "water");
  assert.equal(cdu.group, "room");
  assert.ok(cdu.cool >= 4 && cdu.cool <= 6, `worth 4-6 loops, got ${cdu.cool}`);
  assert.ok(cdu.year >= 2015);
  assert.match(cdu.name, /CHx650/, "real model number");
  assert.match(cdu.name, /^Glacier Works /);
  assert.doesNotMatch(cdu.name, /CoolIT|Frostbyte/, "parody maker, not the rejected name");
  assert.match(cdu.spec, /650 kW/);
  const row = researchItem("cool-cdu");
  assert.equal(row.tab, "cooling");
  assert.equal(row.year, 2015);
  assert.equal(row.prereq, "cool-chiller");
  assert.equal(cdu.research, "cool-cdu");
  assert.ok(cdu.cool > part("chiller").cool, "bigger than a chilled-water loop");
});

test("cap formula: floor of 60, then enough of any one part to carry every machine of that coolant", () => {
  assert.equal(roomCoolCap(part("chiller"), {}), 60);
  assert.equal(roomCoolCap(part("chiller"), { crayex: 12 }), 60, "60 units of need still sits on the floor");
  assert.equal(roomCoolCap(part("chiller"), { crayex: 13 }), 65);
  assert.equal(roomCoolCap(part("chiller"), { crayex: 24 }), 120);
  assert.equal(roomCoolCap(part("cdu"), { crayex: 24 }), 60, "a 5-loop unit needs far fewer, so it keeps the floor");
  // Only machines of the same coolant count.
  assert.equal(roomCoolNeed({ crayex: 13, xmp: 5 }, "water"), 65);
  assert.equal(roomCoolNeed({ crayex: 13, xmp: 5 }, "freon"), 15);
  assert.equal(roomCoolCap(part("chiller"), { xmp: 24, cray1: 24 }), 60, "freon machines don't raise the water cap");
  assert.equal(roomCoolCap(part("freon"), { xmp: 24, cray1: 24 }), 120, "Freon: 24 X-MP + 24 Cray-1 need 120");
  assert.equal(roomCoolCap(part("fluorinert"), { cray2: 24 }), 60, "Fluorinert never needs more than the floor (24 x 2)");
  assert.equal(partMax(part("chiller"), "servers"), 60, "no counts given: the floor");
  assert.equal(partMax(part("chiller"), "servers", { crayex: 13 }), 65);
});

test("a full room can always be cooled: every room coolant's cap carries 24 of every machine", () => {
  const all = Object.fromEntries(PARTS.filter((p) => p.group === "room" && p.kind === "server").map((p) => [p.id, 24]));
  for (const coolant of ["air", "freon", "fluorinert", "water"]) {
    const need = roomCoolNeed(all, coolant);
    for (const p of PARTS.filter((x) => x.group === "room" && x.kind === "cool" && (x.coolant || "air") === coolant)) {
      assert.ok(partMax(p, "servers", all) * p.cool >= need, `${coolant}: ${p.id} up to ${partMax(p, "servers", all)} x ${p.cool} carries ${need}`);
    }
  }
});

test("buying and MAXED follow the live cap", () => {
  const counts = { crayex: 13, chiller: 60 };
  assert.equal(partMaxed(part("chiller"), 60, "servers", counts), false, "60 of 65 is not maxed");
  assert.equal(fitPart(counts, "servers", "chiller").reason, undefined);
  const full = { crayex: 13, chiller: 65 };
  assert.equal(partMaxed(part("chiller"), 65, "servers", full), true);
  const refused = fitPart(full, "servers", "chiller").reason;
  assert.match(refused, /^At the most you can own right now \(65\)/);
  // Adding machines raises it again.
  assert.equal(partMaxed(part("chiller"), 65, "servers", { crayex: 14, chiller: 65 }), false);
  // Power uses the same live cap: 24 EX need 120 units, so 120 motor-generator sets.
  assert.equal(partMax(part("mgset"), "servers", { crayex: 24 }), 120);
  assert.equal(partMax(part("generator"), "servers", { crayex: 24 }), 60, "a 6-unit generator still sits on the floor");
});

test("saves keep more than the old 60 loops or sets when loaded", () => {
  const out = readFacilities({ servers: { chiller: 120, crayex: 24, cdu: 7, mgset: 120, generator: 80 } });
  assert.equal(out.servers.chiller, 120);
  assert.equal(out.servers.cdu, 7);
  assert.equal(out.servers.mgset, 120);
  assert.equal(out.servers.generator, 80);
});

test("a room with 24 Chippewa EX is cooled by loops past 60, or by 24 coolant units", () => {
  const loops = roomStatus({ facilities: { servers: { crayex: 24, chiller: 120, generator: 60 } } }, "servers");
  assert.equal(byId(loops, "cooling").bad, false);
  const cdus = roomStatus({ facilities: { servers: { crayex: 24, cdu: 24, generator: 60 } } }, "servers");
  assert.equal(byId(cdus, "cooling").bad, false);
  const short = roomStatus({ facilities: { servers: { crayex: 24, chiller: 60, generator: 60 } } }, "servers");
  assert.equal(byId(short, "cooling").bad, true);
  assert.doesNotMatch(byId(short, "cooling").alert, /most you can own/, "more can still be bought");
});

test("room power cap: floor of 60, then enough of any one part to carry every machine in the room", () => {
  assert.equal(roomPowerCap(part("mgset"), {}), 60);
  assert.equal(roomPowerCap(part("mgset"), { crayex: 12 }), 60);
  assert.equal(roomPowerCap(part("mgset"), { crayex: 13 }), 65);
  assert.equal(roomPowerCap(part("mgset"), { crayex: 24 }), 120);
  assert.equal(roomPowerCap(part("generator"), { crayex: 24 }), 60, "24 EX need 120; a 6-unit generator stays on the floor");
  assert.equal(roomPowerNeed({ crayex: 13, xmp: 5 }), 65 + 15);
  // Cooling machines still count: power is shared across the room.
  assert.equal(roomPowerNeed({ cray1: 2, crayex: 2 }), 4 + 10);
  assert.equal(partMax(part("mgset"), "servers"), 60, "no counts given: the floor");
  assert.equal(partMax(part("mgset"), "servers", { crayex: 13 }), 65);
});

test("a full room can always be powered: every room power part's cap carries 24 of every machine", () => {
  const all = Object.fromEntries(PARTS.filter((p) => p.group === "room" && p.kind === "server").map((p) => [p.id, 24]));
  const need = roomPowerNeed(all);
  for (const p of PARTS.filter((x) => x.group === "room" && x.kind === "power")) {
    assert.ok(partMax(p, "servers", all) * p.power >= need, `${p.id}: up to ${partMax(p, "servers", all)} x ${p.power} carries ${need}`);
  }
});

test("buying and MAXED follow the live power cap", () => {
  const counts = { crayex: 13, mgset: 60 };
  assert.equal(partMaxed(part("mgset"), 60, "servers", counts), false, "60 of 65 is not maxed");
  assert.equal(fitPart(counts, "servers", "mgset").reason, undefined);
  const full = { crayex: 13, mgset: 65 };
  assert.equal(partMaxed(part("mgset"), 65, "servers", full), true);
  const refused = fitPart(full, "servers", "mgset").reason;
  assert.match(refused, /^At the most you can own right now \(65\)/);
  assert.match(refused, /need this power/);
  assert.equal(partMaxed(part("mgset"), 65, "servers", { crayex: 14, mgset: 65 }), false);
});

test("a room with 24 Chippewa EX is powered by sets past 60, or by 24 generators", () => {
  const sets = roomStatus({ facilities: { servers: { crayex: 24, chiller: 120, mgset: 120 } } }, "servers");
  assert.equal(byId(sets, "power").bad, false);
  const gens = roomStatus({ facilities: { servers: { crayex: 24, chiller: 120, generator: 24 } } }, "servers");
  assert.equal(byId(gens, "power").bad, false);
  const short = roomStatus({ facilities: { servers: { crayex: 24, chiller: 120, mgset: 60 } } }, "servers");
  assert.equal(byId(short, "power").bad, true);
  assert.doesNotMatch(byId(short, "power").alert, /most you can own/, "more can still be bought");
});
