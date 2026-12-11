// RAM and chipset pass (Dec 8, 2026): every board's socket has a CPU and its
// memory slots a stick; the new sticks fill the board and CPU ratings that
// had none; the LGA1200 and Socket 370 paths work; the stick price
// multiplier stays light and capped; new parts open in their real month.
import { test } from "node:test";
import assert from "node:assert/strict";
import { existsSync } from "node:fs";
import { BENCH_BOARDS, BENCH_COOLERS, BENCH_CPUS, BENCH_STICKS, ICON_QUEUE, STICK_BASE, STICK_MULT, price, stickPriceMult } from "../../src/lib/benchParts.js";
import { PARTS, SOCKET_NAMES, cpuFitsBoard } from "../../src/lib/facilities.js";
import { researchItem } from "../../src/lib/research.js";
import { RELEASE_MONTH } from "../../src/lib/releaseMonths.js";

const part = (id) => PARTS.find((p) => p.id === id);
const when = (p) => p.year * 12 + (RELEASE_MONTH[p.research] || 6) - 1;
const sticksFor = (b) => BENCH_STICKS.filter((s) => s.mem === b.mem && (!s.only || s.only.includes(b.id)) && (!s.bus || s.bus === b.gpuSlot));
const cpusFor = (b) => BENCH_CPUS.filter((c) => cpuFitsBoard(c, b) === null);

const NEW_BOARDS = ["b-815e", "b-pro133a", "b-nf3gb", "b-p45", "b-790fx-am3", "b-h55", "b-b460", "b-z490", "b-b560", "b-z590", "b-x870e", "b-a2000", "b-a4000", "b-nextcube"];
// New boards whose art has landed (Part B mini-batch 1, Dec 8; mini-batches
// 3 to 5, Dec 9): out of ICON_QUEUE.
const DRAWN = new Set(["b-a2000", "b-a4000", "b-nextcube", "b-815e", "b-pro133a", "b-nf3gb", "b-p45", "b-790fx-am3", "c-ph2-955", "m-simm72-4", "b-h55"]);
const NEW_CPUS = ["c-10900k", "c-11900k", "c-ph2-955"];
const NEW_STICKS = ["m-simm72-4", "m-ddr333", "m-ddr2-533", "m-ddr3-1066", "m-ddr3-1866", "m-ddr3-2400", "m-ddr4-2400", "m-ddr4-3000", "m-ddr5-5200", "m-ddr5-5600", "m-ddr5-6400"];

test("every board's socket has a CPU that fits and its slots a stick, and every socket has a name", () => {
  for (const b of BENCH_BOARDS) {
    assert.ok(cpusFor(b).length > 0, `${b.id}: no CPU fits ${b.socket}`);
    assert.ok(sticksFor(b).length > 0, `${b.id}: no ${b.mem} stick`);
    assert.ok(SOCKET_NAMES[b.socket], `${b.id}: socket ${b.socket} has no name`);
  }
});

test("the new boards get a CPU and a stick within a year of their own month", () => {
  for (const id of NEW_BOARDS) {
    const b = part(id);
    const cpu = Math.min(...cpusFor(b).map(when));
    const stick = Math.min(...sticksFor(b).map(when));
    // The 790FX AM3 board (Apr 2009) gets the X4 955 in the same month
    // (Andrew, Dec 8, 2026), so no new board waits for its CPU any more.
    assert.ok(cpu - when(b) <= 0, `${id}: first CPU ${cpu - when(b)} months later`);
    assert.ok(stick - when(b) <= 0, `${id}: first stick ${(stick - when(b)) / 12} years later`);
  }
});

test("sticks fill the board and CPU ratings that had none", () => {
  const stickAt = (mem, speed, by) => BENCH_STICKS.some((s) => s.mem === mem && s.speed === speed && when(s) <= by);
  // Boards that opened before any stick of their type.
  for (const id of ["b-430lx", "b-915btx", "b-x48"]) {
    const b = part(id);
    assert.ok(sticksFor(b).some((s) => when(s) <= when(b) + 1), `${id} has a stick in its first months`);
  }
  // CPU memory ratings with a stick at that exact speed.
  for (const [id, mem, speed] of [["c-i7920", "ddr3", 1066], ["c-fx8150", "ddr3", 1866], ["c-7700k", "ddr4", 2400], ["c-7950x", "ddr5", 5200], ["c-13900k", "ddr5", 5600], ["c-9950x", "ddr5", 5600], ["c-285k", "ddr5", 6400]]) {
    assert.equal(part(id).memSpeed[mem], speed, id);
    assert.ok(stickAt(mem, speed, when(part(id)) + 12), `${id}: a ${mem.toUpperCase()}-${speed} stick`);
  }
  // Each memory type's sticks climb in speed or size over the years.
  for (const mem of Object.keys(STICK_BASE)) {
    // Sticks out in the same month (DDR3-1066 and DDR3-1333, June 2007) go slowest first.
    const list = BENCH_STICKS.filter((s) => s.mem === mem && !s.only).sort((a, b) => when(a) - when(b) || a.speed - b.speed || a.mb - b.mb);
    for (let i = 1; i < list.length; i++) {
      const [a, b] = [list[i - 1], list[i]];
      assert.ok(b.speed >= a.speed || b.mb >= a.mb, `${b.id} is no faster and no bigger than ${a.id}`);
    }
  }
});

test("the stick price multiplier is light, smooth and capped", () => {
  assert.ok(STICK_MULT.capacity > 0 && STICK_MULT.capacity <= 0.2);
  assert.ok(STICK_MULT.speed > 0 && STICK_MULT.speed <= 0.2);
  assert.ok(STICK_MULT.min >= 0.8 && STICK_MULT.max <= 1.3);
  for (const mem of Object.keys(STICK_BASE)) {
    const [mb, speed] = STICK_BASE[mem];
    assert.equal(stickPriceMult(mem, mb, speed), 1, `${mem} base stick`);
    assert.equal(stickPriceMult(mem, mb * 1e6, (speed || 1) * 1e6), STICK_MULT.max, `${mem} top is capped`);
    assert.equal(stickPriceMult(mem, mb / 1e6, speed / 1e6), STICK_MULT.min, `${mem} bottom is capped`);
    // Smooth: never goes down as speed or size goes up.
    let last = 0;
    for (let k = 0.5; k <= 8; k *= 1.25) {
      const m = stickPriceMult(mem, mb * k, speed * k);
      assert.ok(m >= last, `${mem} x${k}`);
      last = m;
    }
  }
  assert.equal(stickPriceMult("dip", 0.016, 0), 1, "chip banks keep the year price");
  assert.equal(stickPriceMult("dip", 4, 0, true), 1, "a board's own memory keeps the year price");
  for (const s of BENCH_STICKS) {
    const ratio = s.cost / price(s.year, 0.06);
    assert.ok(ratio >= STICK_MULT.min * 0.94 && ratio <= STICK_MULT.max * 1.06, `${s.id} costs ${ratio.toFixed(3)} x its year price`);
  }
  // Same year, faster or bigger costs at least as much.
  for (const a of BENCH_STICKS) for (const b of BENCH_STICKS) {
    if (a.year !== b.year || a.mem !== b.mem || a.only || b.only) continue;
    if (b.mb >= a.mb && b.speed >= a.speed) assert.ok(b.cost >= a.cost, `${b.id} vs ${a.id}`);
  }
});

test("new parts open in their real year and month", () => {
  const months = {
    "m-simm72-4": [1992, 6], "m-ddr333": [2002, 6], "m-ddr2-533": [2004, 6], "m-ddr3-1066": [2007, 6], "m-ddr3-1866": [2011, 6], "m-ddr3-2400": [2013, 12],
    "m-ddr4-2400": [2016, 1], "m-ddr4-3000": [2016, 10], "m-ddr5-5200": [2022, 1], "m-ddr5-5600": [2022, 3], "m-ddr5-6400": [2022, 9], "m-ddr5a": [2021, 11],
    "c-10900k": [2020, 5], "c-11900k": [2021, 3], "c-ph2-955": [2009, 4],
    "b-815e": [2000, 6], "b-pro133a": [2000, 6], "b-nf3gb": [2004, 3], "b-p45": [2008, 6], "b-790fx-am3": [2009, 4], "b-h55": [2010, 1],
    "b-b460": [2020, 5], "b-z490": [2020, 5], "b-b560": [2021, 3], "b-z590": [2021, 3], "b-x870e": [2024, 9],
    "b-a2000": [1987, 3], "b-a4000": [1992, 10], "b-nextcube": [1990, 9],
  };
  for (const [id, [year, month]] of Object.entries(months)) {
    const p = part(id);
    assert.ok(p, id);
    const r = researchItem(p.research);
    assert.equal(p.year, year, `${id} year`);
    assert.equal(r.year, p.year, `${id} research year`);
    assert.equal(r.month, month, `${id} month`);
  }
  // DDR5 research moves with the first DDR5 stick; what builds on it follows.
  assert.equal(researchItem("mem-ddr5").year, 2021);
  for (const id of ["mem-ddr5-64", "mem-ddr6"]) assert.ok(when({ year: researchItem(id).year, research: id }) >= when({ year: 2021, research: "mem-ddr5" }), id);
  // The first stick of a type follows its standard.
  assert.equal(researchItem("mem-simm72-4").prereq, "mem-simm");
  assert.equal(researchItem("mem-ddr2-533").prereq, "mem-ddr2");
  assert.equal(researchItem("mem-ddr3-1066").prereq, "mem-ddr3");
});

test("LGA1200: four boards, two CPUs, and the six coolers that mount on it", () => {
  const boards = BENCH_BOARDS.filter((b) => b.socket === "lga1200").map((b) => b.id);
  assert.deepEqual(boards, ["b-b460", "b-z490", "b-b560", "b-z590"]);
  for (const id of boards) assert.equal(cpuFitsBoard(part("c-10900k"), part(id)), null, `10900K on ${id}`);
  assert.equal(cpuFitsBoard(part("c-11900k"), part("b-b460")), "chipset", "B460 doesn't run the 11900K");
  for (const id of ["b-z490", "b-b560", "b-z590"]) assert.equal(cpuFitsBoard(part("c-11900k"), part(id)), null, `11900K on ${id}`);
  assert.ok(part("b-b460").memLock && !part("b-b460").oc);
  assert.ok(!part("b-b560").memLock && !part("b-b560").oc, "B560: memory past rated speed, CPU locked");
  const mounts = BENCH_COOLERS.filter((c) => c.sockets.includes("lga1200")).map((c) => c.id).sort();
  assert.deepEqual(mounts, ["a-h150", "a-lf420", "a-x73", "h-d14", "h-drp4", "h-pa120"]);
  assert.ok(!part("h-d15").sockets.includes("lga1200"), "the NH-D15 is not in this pass");
});

test("Socket 370: the P-III 1000 drops into the single-socket 815E and Pro133A boards", () => {
  const p3 = part("c-p3-1000");
  assert.deepEqual(p3.sockets, ["slot1", "s370"]);
  assert.equal(cpuFitsBoard(p3, part("b-815e")), null);
  assert.equal(cpuFitsBoard(p3, part("b-pro133a")), null);
  assert.equal(cpuFitsBoard(p3, part("b-440bx")), null, "still a Slot 1 chip");
  assert.equal(cpuFitsBoard(part("c-300a"), part("b-pro133a")), null);
  assert.equal(cpuFitsBoard(part("c-300a"), part("b-bp6")), null, "the BP6 stays");
  assert.equal(cpuFitsBoard(p3, part("b-bp6")), "chipset");
});

test("the 68k workstations: Amiga 2000 and 4000 and the Sequel Cube are whole computers", () => {
  const c68040 = part("c-68040");
  assert.deepEqual(c68040.sockets, ["68ec020", "68040"]);
  for (const id of ["b-a4000", "b-nextcube"]) assert.equal(cpuFitsBoard(c68040, part(id)), null, id);
  assert.equal(cpuFitsBoard(c68040, part("b-a1200")), null, "still the A1200 trapdoor card");
  assert.equal(cpuFitsBoard(part("c-68000"), part("b-a2000")), null);
  for (const id of ["b-a2000", "b-a4000", "b-nextcube"]) {
    const b = part(id);
    assert.ok(b.builtin, `${id} is a whole computer`);
    assert.ok(b.included?.case && b.included?.psu, `${id} lists what came in the box`);
  }
  assert.equal(part("b-a2000").memCap, 9);
  assert.equal(part("b-a4000").memCap, 16);
  assert.equal(part("b-nextcube").memCap, 64);
  assert.equal(part("b-nextcube").slots, 16);
  assert.ok(part("b-nextcube").name.startsWith("Sequel "));
});

test("boards carry a chipset code and an optional tier; Vendetta is the DDR4-3600 kit", () => {
  for (const id of [...NEW_BOARDS.filter((x) => !part(x).builtin), "b-be6", "b-bp6", "b-kt7", "b-915btx", "b-x58c", "b-zenith"]) {
    assert.equal(typeof part(id).chipset, "string", `${id} chipset`);
  }
  assert.equal(part("b-bp6").chipset, "440BX");
  assert.equal(part("b-kt7").chipset, "KT133");
  for (const b of BENCH_BOARDS) if (b.tier) assert.ok(["entry", "mainstream", "enthusiast", "hedt"].includes(b.tier), b.id);
  assert.equal(part("m-ddr4c").name, "Vendetta 16 GB DDR4-3600");
  assert.equal(part("m-ddr4c").speed, 3600);
  assert.equal(part("m-ddr4c").mb, 16384);
});

test("every new part keeps its icon hook and shows ICON SOON until it is drawn", () => {
  assert.deepEqual([...ICON_QUEUE].sort(), [...NEW_BOARDS, ...NEW_CPUS, ...NEW_STICKS].filter((id) => !DRAWN.has(id)).sort());
  for (const id of DRAWN) {
    const p = part(id);
    assert.ok(!p.iconSoon, `${id} drawn, no ICON SOON`);
    assert.ok(existsSync(new URL(`../../public${p.icon}`, import.meta.url)), `${id}: art file`);
  }
  for (const id of ICON_QUEUE) {
    const p = part(id);
    assert.equal(p.icon, `/icons/bench/${id}.png`, id);
    assert.ok(p.iconSoon, `${id} shows ICON SOON`);
    assert.ok(!existsSync(new URL(`../../public${p.icon}`, import.meta.url)), `${id}: art landed, take it out of ICON_QUEUE`);
  }
});

test("How to Play and the ? boxes describe the new parts and the stick price", async () => {
  const { HOWTO_GUIDES } = await import("../../src/lib/howto.js");
  const { itemInfo } = await import("../../src/lib/itemInfo.js");
  const text = (id) => HOWTO_GUIDES.find((g) => g.id === id).lines.join(" ");
  const bench = text("howto-bench");
  for (const words of ["AM3 board", "X4 955"]) assert.ok(bench.includes(words), words);
  for (const words of ["Socket 370", "LGA1200", "B460", "Amiga 4000", "Sequel Cube", "at most a quarter more"]) assert.ok(bench.includes(words), words);
  assert.ok(text("howto-museum").includes("SPARCstation 1"));
  assert.ok(itemInfo("part", "bench:b-z490", {}).text.includes("Z490 chipset"));
  assert.ok(itemInfo("part", "bench:m-ddr4c", {}).text.includes("a little more than its year"));
  assert.ok(!itemInfo("part", "bench:m-ddr4a", {}).text.includes("a little more"), "the first DDR4 stick is the base");
});

test("the Alder X4 955 (Apr 2009) fits the 790FX AM3 board from its own month", () => {
  const c = part("c-ph2-955");
  assert.equal(c.name, "Alder X4 955");
  assert.deepEqual(c.sockets, ["am3"]);
  assert.equal(c.gen, "ph2-am3");
  assert.equal(c.cores, 4);
  assert.equal(c.watts, 125);
  assert.ok(c.unlocked);
  assert.ok(c.perf > part("c-ph2").perf && c.perf < part("c-1100t").perf, "between the X4 940 and the X6 1100T");
  assert.equal(c.cost, part("c-ph2").cost, "the 2009 year price, like the X4 940");
  assert.equal(cpuFitsBoard(c, part("b-790fx-am3")), null);
  assert.equal(when(c), when(part("b-790fx-am3")), "same month as the board");
  const fits = cpusFor(part("b-790fx-am3")).filter((x) => when(x) <= when(part("b-790fx-am3")));
  assert.ok(fits.some((x) => x.id === "c-ph2-955"));
  assert.equal(researchItem("cpu-ph2-955").prereq, "cpu-ph2");
  assert.equal(researchItem("cpu-1100t").prereq, "cpu-ph2-955", "the Alder line now steps through the X4 955");
});
