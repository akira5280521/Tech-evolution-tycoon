// T5 item 53: room status bars, each against its limit, red with an alert
// when the room is short.
import { test } from "node:test";
import assert from "node:assert/strict";
import { roomStatus } from "../../src/lib/roomStatus.js";
import { MACHINE_SPECS, fmtBytes, fmtFlops, fmtKw } from "../../src/lib/machineSpecs.js";
import { PARTS } from "../../src/lib/facilities.js";

const ids = (s) => s.bars.map((b) => b.id);
const byId = (s, id) => s.bars.find((b) => b.id === id);

test("every research machine has a real spec with power, compute and memory", () => {
  for (const part of PARTS.filter((p) => p.kind === "server")) {
    const spec = MACHINE_SPECS[part.id];
    assert.ok(spec, part.id);
    assert.ok(spec.kw > 0 && spec.flops > 0 && spec.memBytes > 0 && spec.real, part.id);
  }
  // Rack parts keep the watts already on the part.
  for (const part of PARTS.filter((p) => p.kind === "server" && p.group === "rack")) assert.equal(MACHINE_SPECS[part.id].kw, part.watts / 1000, part.id);
});

test("server room: compute, memory, storage, power, cooling and heat; a network bar only with racks", () => {
  const s = roomStatus({ facilities: { servers: { cray1: 1, mgset: 2, freon: 2, pack3330: 1 } } }, "servers");
  assert.deepEqual(ids(s), ["compute", "memory", "storage", "power", "cooling", "heat"]);
  assert.equal(s.online, 1);
  assert.equal(byId(s, "power").need, 115);
  assert.equal(byId(s, "cooling").need, 115, "the heat to remove is the real draw");
  assert.ok(s.bars.every((b) => !b.bad && !b.alert));
  assert.equal(byId(s, "compute").text, "160 MFLOPS / 160 MFLOPS");
  const racks = roomStatus({ facilities: { servers: { rack1: 2, psu400: 2, labfan: 3, hdd1t: 1 } } }, "servers");
  assert.ok(ids(racks).includes("network"));
  assert.equal(byId(racks, "network").bad, true);
  assert.match(byId(racks, "network").alert, /^Network short/);
});

test("server room short of cooling and power: those bars go red with an alert", () => {
  const s = roomStatus({ facilities: { servers: { cray1: 2, mgset: 3, roomac: 0, freon: 1 } } }, "servers");
  const heat = byId(s, "cooling");
  const power = byId(s, "power");
  assert.equal(heat.bad, true);
  assert.match(heat.alert, /^Freon cooling short in the machine room \(57\.5 kW for 230 kW of heat\): add /);
  assert.ok(heat.made < heat.need && heat.fill < heat.mark, "short: the fill stops left of the marker");
  assert.equal(power.bad, true);
  assert.match(power.alert, /^Power short in the machine room \(.+ for 230 kW\): add /);
  assert.equal(byId(s, "storage").bad, true, "no disk for a 1976 machine");
  assert.ok(byId(s, "compute").made < byId(s, "compute").need, "a short room runs below its installed compute");
});

test("mine, cluster and bench have their own bars", () => {
  const mine = roomStatus({ facilities: { mine: { raster1080: 2, psu750: 1, fans: 1, ddr4_16: 1 } } }, "mine");
  assert.deepEqual(ids(mine), ["hash", "power", "heat", "memory"]);
  assert.equal(byId(mine, "heat").bad, true);
  assert.equal(byId(mine, "memory").bad, false);
  const cluster = roomStatus({ facilities: { cluster: { tensorA100: 2, psu1600: 1, liquid: 2, ddr4_32: 1 } } }, "cluster");
  assert.deepEqual(ids(cluster), ["compute", "power", "heat", "memory", "network"]);
  const bench = roomStatus({ facilities: { bench: {} } }, "bench");
  assert.deepEqual(ids(bench), ["compute", "memory", "heat"]);
  assert.equal(roomStatus({}, "nowhere").bars.length, 0);
});

test("bars keep the fill and the limit marker on screen", () => {
  const s = roomStatus({ facilities: { servers: { cray1: 2, mgset: 3, freon: 1 } } }, "servers");
  for (const b of s.bars) {
    assert.ok(b.fill >= 0 && b.fill <= 1, b.id);
    assert.ok(b.mark >= 0 && b.mark <= 1, b.id);
  }
});

test("unit formatting", () => {
  assert.equal(fmtFlops(160e6), "160 MFLOPS");
  assert.equal(fmtFlops(830), "830 FLOPS");
  assert.equal(fmtKw(0.3), "300 W");
  assert.equal(fmtKw(115), "115 kW");
  assert.equal(fmtKw(1560), "1.56 MW");
  assert.equal(fmtBytes(256e3), "256 KB");
  assert.equal(fmtBytes(7.25e6), "7.25 MB");
});

test("machine spec bars: five log-scale bars from the real model, newer machines longer", async () => {
  const { specBars } = await import("../../src/lib/machineSpecs.js");
  const part = (id) => PARTS.find((p) => p.id === id);
  const s360 = specBars(part("s360"));
  assert.deepEqual(s360.map((b) => b.id), ["speed", "memory", "storage", "power", "heat"]);
  assert.equal(s360[0].text, "133kFLOPS");
  assert.equal(s360[1].text, "256KB");
  assert.equal(s360[2].text, "7.25MB");
  assert.equal(s360[3].text, "6.5kW");
  assert.equal(s360[4].text, s360[3].text, "heat is the power draw");
  const ex = specBars(part("crayex"));
  assert.ok(ex[0].frac > specBars(part("cray1"))[0].frac && specBars(part("cray1"))[0].frac > s360[0].frac);
  for (const p of PARTS.filter((x) => x.kind === "server")) for (const b of specBars(p)) assert.ok(b.frac > 0 && b.frac <= 1, `${p.id} ${b.id}`);
  assert.equal(specBars(part("tab601")), null);
});

test("X-MP/48 draws more room power than the Cray-1 and Cray-2 (345 kW real)", () => {
  const w = (id) => PARTS.find((p) => p.id === id).watts;
  assert.ok(w("xmp") > w("cray1") && w("xmp") > w("cray2"));
});

// Tester, Dec 3, 2026 (HQ, Dec 2022): HEAT read 6.12 MW / 15.3 MW, well under
// capacity, yet "Cooling short: add chilled-water cooling for the machine
// room" showed. The bar added every coolant's capacity together (spare air
// cooling in the racks) while the alert looked at chilled water alone, which
// only cools its own machines. The 60 Chilled-water loops were also at their
// cap, so nothing could be bought.
test("a short coolant shows on the bar, not hidden by spare cooling of another kind", () => {
  // 13 Chippewa EX need 65 units of chilled water; 60 loops give 60.
  // The air-cooled rack has far more cooling than it needs.
  const s = roomStatus({ facilities: { servers: { crayex: 13, chiller: 60, generator: 60, r710: 2, dlc: 10, smartups: 4 } } }, "servers");
  const heat = byId(s, "cooling");
  assert.equal(heat.bad, true);
  assert.ok(heat.made < heat.need, `cooling that reaches machines ${heat.made} < heat ${heat.need}`);
  assert.ok(heat.fill < heat.mark, "the fill ends left of the marker, matching the alert");
  assert.match(heat.alert, /^Chilled-water cooling short in the machine room/);
  // The loop cap grows with the room (65 here), so more can be bought: the alert asks for it.
  assert.match(heat.alert, /: add (a|an|more) /, "asks for more cooling, not a cap");
  assert.doesNotMatch(heat.alert, /most you can own/);
  // With every coolant covered the bar shows full capacity, spare included.
  const ok = roomStatus({ facilities: { servers: { crayex: 10, chiller: 60, generator: 60, r710: 2, dlc: 10, smartups: 4 } } }, "servers");
  const okHeat = byId(ok, "cooling");
  assert.equal(okHeat.bad, false);
  assert.ok(okHeat.made > okHeat.need && okHeat.fill > okHeat.mark);
});

// Andrew, Dec 3, 2026: the fill is production, the white marker is demand and
// moves with it; the scale leaves room so the marker shows past the fill.
test("status bars: fill is what's made, marker is what's needed and moves with it", () => {
  const few = roomStatus({ facilities: { servers: { cray1: 1, mgset: 6, freon: 6, pack3330: 1 } } }, "servers");
  const more = roomStatus({ facilities: { servers: { cray1: 2, mgset: 6, freon: 6, pack3330: 1 } } }, "servers");
  for (const id of ["cooling", "power"]) {
    const a = byId(few, id);
    const b = byId(more, id);
    assert.equal(a.made, b.made, `${id}: same supply`);
    assert.ok(b.need > a.need && b.mark > a.mark, `${id}: more machines move the marker right`);
    assert.ok(a.fill > a.mark && !a.bad, `${id}: spare capacity fills past the marker`);
  }
  const over = roomStatus({ facilities: { servers: { cray1: 5, mgset: 2, freon: 2 } } }, "servers");
  for (const b of over.bars) {
    assert.ok(b.mark <= 1 && b.fill <= 1, b.id);
    if (b.need > b.made) assert.ok(b.mark < 1 && b.mark > b.fill, `${b.id}: marker on screen past the fill`);
    assert.equal(b.bad, b.made < b.need * 0.999, `${b.id}: red exactly when short`);
  }
  assert.match(byId(few, "storage").text, /^.+ \/ .+$/);
  assert.ok(byId(few, "storage").made >= byId(few, "storage").need, "storage reads disk space / data needed");
});

// Andrew, Dec 4, 2026: an empty mine (0 cards) with a PSU and fans must not
// read "750 W / 0 W" on a packed bar. Draw is 0, unused supply stays in the
// text, the bar stays empty, and no short warning fires.
test("an empty mine with a supply and no cards shows 0 draw and does not fill the bars or warn", () => {
  const s = roomStatus({ facilities: { mine: { psu750: 1, fans: 1, ddr3_2: 2 } } }, "mine");
  assert.equal(s.online, 0);
  const power = byId(s, "power");
  const heat = byId(s, "heat");
  const mem = byId(s, "memory");
  const hash = byId(s, "hash");
  assert.equal(power.need, 0);
  assert.equal(heat.need, 0);
  assert.equal(power.made, 750);
  assert.equal(heat.made, 250);
  assert.equal(power.fill, 0);
  assert.equal(heat.fill, 0);
  assert.equal(mem.fill, 0);
  assert.equal(hash.fill, 0);
  assert.equal(power.bad, false);
  assert.equal(heat.bad, false);
  assert.equal(mem.bad, false);
  assert.equal(power.alert, null);
  assert.equal(heat.alert, null);
  assert.match(power.text, /750 W · no cards/);
  assert.match(heat.text, /250 W · no cards/);
  assert.match(mem.text, /4 GB · no cards/);
  assert.match(hash.text, /no cards/);
  assert.doesNotMatch(power.text, /\/ 0 W/);
  assert.doesNotMatch(heat.text, /\/ 0 W/);
});
