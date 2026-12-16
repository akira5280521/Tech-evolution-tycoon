// The top-priority (P1) parts from the second hardware audit: new home
// computers, ports that only fit the machines that had them, and the server
// room's new machines, upgrades, disks, links, power and cooling.
import { test } from "node:test";
import assert from "node:assert/strict";
import { PARTS, benchStock, cpuFitsBoard, fitPart } from "../../src/lib/facilities.js";
import { researchItem } from "../../src/lib/research.js";
import { machineSpec } from "../../src/lib/machineSpecs.js";
import { makerOf } from "../../src/lib/museum.js";

const bench = PARTS.filter((p) => p.fits.includes("bench"));
const part = (id) => PARTS.find((p) => p.id === id);
const fit = (counts, id) => fitPart(counts, "bench", id);

const NEW_BOARDS = ["b-imsai", "b-orchard2p", "b-coco", "b-zx80", "b-zx81", "b-ti994a", "b-bbcb", "b-osborne", "b-pc9801", "b-zxspectrum", "b-800xl", "b-lisa", "b-portable", "b-tandy1000", "b-pcjr", "b-cpc464", "b-c128", "b-turbopc", "b-iigs", "b-macplus", "b-1040st", "b-pc1512", "b-neat", "b-a500", "b-mac2", "b-ps2m50", "b-a310", "b-4dx2", "b-420tx", "b-a1200", "b-pm6100", "b-imac", "b-bp6", "b-850"];
const NEW_SERVERS = ["pdp10", "tandem", "microvax", "cm2", "as400", "asciRed", "deepblue", "z900", "earthsim", "bgl", "roadrunner", "kcomputer", "xk7", "fugaku", "beowulf", "dl380", "corkboard", "rlx", "t2000", "pe2950", "r710"];

test("every new board runs: a CPU that fits, memory for its slots, and a PC that makes R&D", () => {
  for (const id of NEW_BOARDS) {
    const b = part(id);
    assert.ok(b && researchItem(b.research), id);
    const cpu = bench.find((c) => c.kind === "cpu" && !cpuFitsBoard(c, b) && c.year <= b.year + 1);
    assert.ok(cpu, `${id} has a CPU of its day`);
    const stick = bench.find((m) => m.kind === "stick" && m.mem === b.mem && m.year <= Math.max(b.year, 1977));
    assert.ok(stick, `${id} memory`);
    if (b.builtin) assert.ok(benchStock({ [id]: 1, [cpu.id]: 1, [stick.id]: 1 }).perf > 0, `${id} perf`);
  }
});

test("Commodious, Atomari and USB ports: drives and modems fit only the machines that had them", () => {
  assert.equal(fit({ "b-c64": 1 }, "r-1541").reason, undefined);
  assert.equal(fit({ "b-c128": 1 }, "r-1541").reason, undefined);
  assert.match(fit({ "b-5150": 1 }, "r-1541").reason, /serial bus/);
  assert.equal(fit({ "b-800xl": 1 }, "r-810").reason, undefined);
  assert.match(fit({ "b-c64": 1 }, "r-810").reason, /SIO/);
  assert.equal(fit({ "b-imac": 1 }, "r-usbkey").reason, undefined);
  assert.equal(fit({ "b-z690": 1 }, "r-usbkey").reason, undefined);
  assert.match(fit({ "b-5150": 1 }, "r-usbkey").reason, /USB/);
  assert.equal(fit({ "b-c128": 1 }, "o-vicmodem").reason, undefined);
  assert.match(fit({ "b-5150": 1 }, "o-vicmodem").reason, /user port/);
});

test("the Amiga 1200 takes 68020 to 68040 trapdoor CPUs; a Sound Canvas needs a MIDI card", () => {
  for (const id of ["c-68020", "c-68030", "c-68040"]) assert.equal(cpuFitsBoard(part(id), part("b-a1200")), null, id);
  assert.ok(cpuFitsBoard(part("c-68030"), part("b-mac2")), "the 68030 is the A1200's only");
  const at = { "b-at": 1, "c-286": 1, "m-41256": 2, "p-at150": 1, "v-ega": 1 };
  assert.match(fit(at, "s-sc55").reason, /MIDI card/);
  assert.equal(fit({ ...at, "x-mpu401": 1 }, "s-sc55").reason, undefined);
});

test("new server machines have a real spec, a research item of their year and a tier", () => {
  for (const id of NEW_SERVERS) {
    const p = part(id);
    assert.ok(p && p.kind === "server", id);
    assert.ok(machineSpec(id)?.real, `${id} spec`);
    const r = researchItem(p.research);
    assert.ok(r && r.year === p.year, `${id} research ${p.research}`);
  }
});

test("new upgrades, disks, links, power and cooling each buy into a server room", () => {
  for (const id of ["sc-power4", "sc-5160", "sc-e52670", "sc-epyc7742", "sm-ddr3r", "sa-cs1", "sa-mi250x", "sa-mi300x", "sa-gb200", "nearline", "barracuda2", "faserver", "cheetah15", "iodrive", "he6", "l-ags", "l-etherswitch", "generator", "smartups", "hotaisle", "freeair", "dlc"]) {
    const p = part(id);
    assert.ok(p && p.fits.includes("servers"), id);
    assert.ok(researchItem(p.research), `${id} research`);
    assert.equal(p.icon, `/icons/parts/${id}.png`, id);
  }
});

test("parody makers: one name per company, no two companies on one name", () => {
  const names = PARTS.map((p) => p.name);
  for (const gone of ["Microsaft", "Astra ", "Sunsung", "Quantum Graphics", "Rasterline", "Foundry Tower", "Foundry Rack", "Epox ", "Quanta "]) {
    assert.ok(!names.some((n) => n.startsWith(gone)), gone);
  }
  assert.ok(!names.some((n) => /^Tensor (?!Foundry)/.test(n)), "Raster, not Tensor, for the data-center cards");
  assert.equal(makerOf(part("b-be6")), "Bitty");
  assert.equal(makerOf(part("tensorH100")), "Raster");
  assert.equal(makerOf(part("corkboard")), "Tensor Foundry");
  assert.equal(makerOf(part("towerT4")), "Rackhaus");
});

test("the memory tab has real chips from 1972 on, and S-100 memory cards fit only S-100 computers", async () => {
  const { RESEARCH } = await import("../../src/lib/research.js");
  const years = RESEARCH.filter((e) => e.tab === "memory" && researchItem(e.id) && PARTS.some((p) => p.research === e.id && p.fits.includes("bench"))).map((e) => e.year).sort((a, b) => a - b);
  for (let y = 1972; y <= 1984; y++) assert.ok(years.some((x) => x <= y && x > y - 4), `a memory project within 3 years before ${y}`);
  assert.equal(researchItem("add-langcard").tab, "memory");
  assert.equal(part("m-4164").year, 1980);
  assert.equal(fit({ "b-altair": 1, "c-8080": 1 }, "m-4mcd").reason, undefined);
  assert.equal(fit({ "b-imsai": 1, "c-8080": 1 }, "m-16mcs").reason, undefined);
  assert.match(fit({ "b-orchard2": 1, "c-6502": 1 }, "m-4mcd").reason, /S-100/);
  assert.equal(fit({ "b-orchard2": 1, "c-6502": 1 }, "m-4027").reason, undefined);
});

test("every PC has a supply: included with whole computers, period supplies for the rest, from the 1970s on", async () => {
  const { RESEARCH } = await import("../../src/lib/research.js");
  const { grantMissingPsu } = await import("../../src/lib/facilities.js");
  for (const b of bench.filter((x) => x.kind === "board")) {
    if (b.builtin) { assert.ok(b.included?.psu, `${b.id} included supply`); continue; }
    const psu = bench.find((p) => p.kind === "psu" && p.year <= b.year && !fit({ [b.id]: 1 }, p.id).reason);
    assert.ok(psu, `${b.id} (${b.year}) has a supply of its day`);
  }
  // Andrew, Nov 29, 2026: the 1970s supplies that came inside the first home
  // computers are museum entries only, not POWER research rows.
  const { MUSEUM_SUPPLIES } = await import("../../src/lib/museum.js");
  for (const id of ["pwr-altair", "pwr-holt", "pwr-trs80"]) {
    assert.equal(researchItem(id), null, `${id} is no longer a research row`);
    const m = MUSEUM_SUPPLIES.find((p) => p.id === id);
    assert.ok(m && m.museumOnly && m.year <= 1977, `${id} is a museum-only exhibit`);
  }
  assert.ok(RESEARCH.filter((e) => e.tab === "power" && e.year < 1980).length >= 3);
  // Old saves: a build with no supply gets a matching one, once.
  const fac = { bench: { "b-neat": 1, "c-286": 1, "m-41256": 4 } };
  assert.equal(grantMissingPsu(fac), "p-at150");
  assert.ok(benchStock(fac.bench).perf > 0);
  assert.equal(grantMissingPsu(fac), null, "not twice");
  assert.equal(grantMissingPsu({ bench: { "b-c64": 1, "c-6510": 1 } }), null, "whole computers keep their own");
});
