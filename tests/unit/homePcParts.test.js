// The Home PC parts from the hardware audit: real machines, real fits, and
// no orphan chips or memory left without a board in their day.
import { test } from "node:test";
import assert from "node:assert/strict";
import { existsSync } from "node:fs";
import { PARTS, benchStock, cpuFitsBoard, fitPart } from "../../src/lib/facilities.js";
import { AUDIT_PARTS } from "../../src/lib/benchParts.js";
import { researchItem } from "../../src/lib/research.js";

const bench = PARTS.filter((p) => p.fits.includes("bench"));
const part = (id) => bench.find((p) => p.id === id);
const fit = (counts, id) => fitPart(counts, "bench", id);

test("the orphans are fixed: a 486 board in 1989, a 30-pin SIMM board by 1989, a Socket 7 CPU by 1995", () => {
  const boardsBy = (year, ok) => bench.filter((b) => b.kind === "board" && b.year <= year && ok(b));
  assert.ok(boardsBy(1989, (b) => !cpuFitsBoard(part("c-486"), b)).length, "486 board by 1989");
  assert.ok(boardsBy(1989, (b) => b.mem === "simm30").length, "30-pin SIMM board by 1989");
  const p54c = part("c-p54c");
  assert.equal(p54c.year, 1994);
  assert.equal(cpuFitsBoard(p54c, part("b-430fx")), null, "P54C runs in the 430FX");
  assert.equal(cpuFitsBoard(p54c, part("b-430nx")), null, "and the 430NX");
  assert.ok(researchItem("cpu-8086") && part("c-8086"), "the 8086 project opens a chip");
});

test("every new board has a CPU and memory that fit it", () => {
  for (const b of bench.filter((x) => x.kind === "board" && AUDIT_PARTS.has(x.id))) {
    assert.ok(bench.some((c) => c.kind === "cpu" && !cpuFitsBoard(c, b)), `${b.id} CPU`);
    assert.ok(bench.some((m) => m.kind === "stick" && m.mem === b.mem && m.year <= Math.max(b.year, 1977)), `${b.id} memory`);
  }
});

test("all-in-ones have their screen built in; the C64 and Atomari use a TV or a monitor", () => {
  assert.match(fit({ "b-pet": 1, "c-6502": 1 }, "y-mon3").reason, /screen built in/);
  assert.match(fit({ "b-mac128": 1, "c-68000": 1 }, "y-mon3").reason, /screen built in/);
  assert.equal(fit({ "b-c64": 1, "c-6510": 1 }, "y-1701").reason, undefined);
  const tv = benchStock({ "b-c64": 1, "c-6510": 1, "m-4164": 1 });
  const own = benchStock({ "b-c64": 1, "c-6510": 1, "m-4164": 1, "y-1701": 1 });
  assert.ok(tv.ownScreen && own.perf > tv.perf, "a display of its own adds a little");
});

test("a Model I takes a floppy drive only through its Expansion Interface", () => {
  assert.match(fit({ "b-trs80": 1 }, "r-sa400").reason, /Expansion Interface/);
  assert.equal(fit({ "b-trs80": 1, "x-trsei": 1 }, "r-sa400").reason, undefined);
  // Other early boards keep taking a floppy as before.
  assert.equal(fit({ "b-orchard2": 1 }, "r-sa400").reason, undefined);
  assert.equal(fit({ "b-altair": 1 }, "r-sa400").reason, undefined);
  // The Expansion Interface itself goes straight onto a bare Model I.
  assert.equal(fit({ "b-trs80": 1 }, "x-trsei").reason, undefined);
});

test("tape decks fit only the computers that took them", () => {
  assert.equal(fit({ "b-c64": 1 }, "r-datasette").reason, undefined);
  assert.match(fit({ "b-trs80": 1 }, "r-datasette").reason, /Commodious/);
  assert.equal(fit({ "b-atari800": 1 }, "r-atari410").reason, undefined);
  assert.match(fit({ "b-orchard2": 1 }, "r-atari410").reason, /SIO/);
  assert.equal(fit({ "b-orchard2": 1 }, "r-ctr41").reason, undefined);
  assert.match(fit({ "b-pet": 1 }, "r-ctr41").reason, /own maker/);
  assert.match(fit({ "b-z690": 1 }, "r-ctr41").reason, /no cassette port/);
});

test("the Orchard II and Altair take their own cards, not PC cards", () => {
  const apple = { "b-orchard2": 1, "c-6502": 1 };
  for (const id of ["v-videoterm", "x-langcard", "x-softcard", "s-mockingboard", "n-micromodem"]) assert.equal(fit(apple, id).reason, undefined, id);
  for (const id of ["v-vdm1", "x-88sio", "n-80103a"]) {
    assert.equal(fit({ "b-altair": 1, "c-8080": 1 }, id).reason, undefined, id);
    assert.match(fit(apple, id).reason, /S-100/, id);
  }
  assert.match(fit({ "b-5150": 1, "c-8088": 1 }, "v-videoterm").reason, /Orchard II slot/);
});

test("the IIe's 80-column card goes in its auxiliary slot only", () => {
  assert.equal(fit({ "b-orchard2e": 1, "c-6502": 1 }, "q-ext80").reason, undefined);
  assert.match(fit({ "b-orchard2": 1, "c-6502": 1 }, "q-ext80").reason, /auxiliary slot/);
  assert.equal(fit({ "b-430fx": 1 }, "q-coast256").reason, undefined);
});

test("a MIDI synthesizer needs a MIDI card first, and only plays with it", () => {
  const at = { "b-at": 1, "c-286": 1, "m-41256": 2, "p-at150": 1, "v-ega": 1 };
  assert.match(fit(at, "s-mt32").reason, /MIDI card/);
  const withCard = { ...at, "x-mpu401": 1 };
  assert.equal(fit(withCard, "s-mt32").reason, undefined);
  assert.ok(benchStock({ ...withCard, "s-mt32": 1 }).perf > benchStock({ ...at, "s-mt32": 1 }).perf);
});

test("the XT board takes the XT case and supply; AT supplies don't fit an XT case", () => {
  const xt = { "b-5160": 1, "c-8088": 1, "m-4164": 4 };
  assert.equal(fit(xt, "k-xt").reason, undefined);
  assert.equal(fit(xt, "p-xt130").reason, undefined);
  assert.match(fit({ ...xt, "k-xt": 1 }, "p-at150").reason, /XT/);
});

test("new parts cost what their neighbors of the same year cost", () => {
  for (const p of bench.filter((x) => AUDIT_PARTS.has(x.id))) {
    const peers = bench.filter((q) => q.kind === p.kind && !AUDIT_PARTS.has(q.id) && Math.abs(q.year - p.year) <= 3);
    if (!peers.length) continue;
    const near = peers.sort((a, b) => Math.abs(a.year - p.year) - Math.abs(b.year - p.year))[0];
    const ratio = p.cost / near.cost;
    assert.ok(ratio > 0.2 && ratio < 5, `${p.id} $${p.cost} vs ${near.id} $${near.cost}`);
  }
});

test("new parts have their own drawn icon, not the ICON SOON tile", () => {
  for (const p of PARTS.filter((x) => AUDIT_PARTS.has(x.id) || x.icon?.includes("icon-soon"))) {
    const dir = p.fits.includes("bench") ? "bench" : "parts";
    assert.equal(p.icon, `/icons/${dir}/${p.id}.png`, p.id);
    assert.ok(!p.iconSoon, p.id);
    assert.ok(existsSync(new URL(`../../public${p.icon}`, import.meta.url)), `${p.id} icon file`);
  }
});
