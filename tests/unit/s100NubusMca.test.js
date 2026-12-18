// 8086 S-100 board and NuBus/MCA cards (approved Dec 17, 2026): the 1978
// Chipwright 8086 gets a 1979 S-100 board instead of waiting for 1982, and
// the Mac II's NuBus slots and the PS/2 Model 50's Micro Channel slots get
// real cards.
import { test } from "node:test";
import assert from "node:assert/strict";
import { existsSync } from "node:fs";
import { BENCH_PARTS } from "../../src/lib/benchParts.js";
import { PARTS, cpuFitsBoard, fitPart } from "../../src/lib/facilities.js";
import { RESEARCH, researchPrereqs } from "../../src/lib/research.js";
import { RELEASE_MONTH } from "../../src/lib/releaseMonths.js";

const part = (id) => PARTS.find((p) => p.id === id);
const fit = (counts, id) => fitPart(counts, "bench", id);
const NEW = ["b-scp200b", "v-mac2video", "n-ethertalknb", "v-8514a", "n-tradapter"];
const key = (e) => e.year * 12 + e.month - 1;

test("the 1978 8086 fits the 1979 S-100 board, which takes S-100 memory and cards", () => {
  const board = part("b-scp200b");
  const cpu = part("c-8086");
  assert.equal(board.kind, "board");
  assert.equal(board.year, 1979);
  assert.equal(board.socket, "8086");
  assert.ok(board.buses.includes("s100"));
  assert.equal(cpu.year, 1978);
  assert.equal(cpuFitsBoard(cpu, board), null);
  assert.equal(fit({ "b-scp200b": 1 }, "c-8086").reason, undefined);
  assert.ok(fit({ "b-scp200b": 1 }, "c-8080").reason, "an 8080 does not fit the 8086 board");
  for (const id of ["m-4116", "m-4mcd", "m-16mcs", "v-vdm1", "v-dazzler", "n-80103a", "x-88sio"]) {
    assert.equal(fit({ "b-scp200b": 1, "c-8086": 1 }, id).reason, undefined, id);
  }
  assert.match(fit({ "b-scp200b": 1, "c-8086": 1 }, "v-cga").reason, /ISA/);
  // The 8086 now has a board within two years of its launch, before the 1982 PC-9801.
  const boards = BENCH_PARTS.filter((b) => b.kind === "board" && cpuFitsBoard(cpu, b) === null).sort((a, b) => a.year - b.year);
  assert.equal(boards[0].id, "b-scp200b");
  assert.equal(boards[1].id, "b-pc9801");
});

test("the NuBus cards fit the Mac II only, and the MCA cards fit the PS/2 Model 50 only", () => {
  const mac2 = { "b-mac2": 1, "c-68020": 1 };
  const ps2 = { "b-ps2m50": 1, "c-286": 1 };
  const macplus = { "b-macplus": 1, "c-68000": 1 };
  const altair = { "b-altair": 1, "c-8080": 1 };
  assert.ok(part("b-mac2").buses.includes("nubus"));
  assert.ok(part("b-mac2").buses.includes("mac"), "LocalTalk still fits the Mac II");
  assert.deepEqual(part("b-ps2m50").buses, ["mca"]);
  for (const id of ["v-mac2video", "n-ethertalknb"]) {
    assert.equal(part(id).bus, "nubus", id);
    assert.equal(fit(mac2, id).reason, undefined, id + " in the Mac II");
    for (const [name, c] of [["PS/2", ps2], ["Mac Plus", macplus], ["Altair", altair]]) assert.match(fit(c, id).reason, /NuBus/, id + " in the " + name);
  }
  for (const id of ["v-8514a", "n-tradapter"]) {
    assert.equal(part(id).bus, "mca", id);
    assert.equal(fit(ps2, id).reason, undefined, id + " in the PS/2 Model 50");
    for (const [name, c] of [["Mac II", mac2], ["Mac Plus", macplus], ["Altair", altair]]) assert.match(fit(c, id).reason, /Micro Channel/, id + " in the " + name);
  }
  assert.equal(fit(mac2, "n-localtalk").reason, undefined);
  assert.equal(fit({ ...mac2, "v-mac2video": 1 }, "y-8513").reason, undefined, "a VGA monitor plugs into the NuBus video card");
});

test("every new part has its R&D row in its real month, a picture on disk, and parody names", () => {
  const months = { "b-scp200b": [1979, 11], "v-mac2video": [1987, 3], "n-ethertalknb": [1987, 8], "v-8514a": [1987, 4], "n-tradapter": [1987, 4] };
  for (const id of NEW) {
    const p = part(id);
    const e = RESEARCH.find((x) => x.id === p.research);
    assert.ok(e, id + " has an R&D row");
    assert.equal(p.year, months[id][0], id);
    assert.equal(e.year, p.year, id + ": research year matches the part");
    assert.equal(RELEASE_MONTH[p.research], months[id][1], id);
    assert.equal(e.month, months[id][1], id);
    assert.ok(existsSync(new URL("../../public" + p.icon, import.meta.url)), id + ": picture file");
    assert.doesNotMatch(p.name + " " + p.spec, /Seattle|Apple|IBM|3Com/, id + ": real company name");
    for (const pid of researchPrereqs(e)) {
      const pre = RESEARCH.find((x) => x.id === pid);
      assert.ok(pre && key(pre) <= key(e), e.id + " needs a later " + pid);
    }
  }
});

test("no orphan rows: every new R&D row unlocks its part, and every card fits a board of its bus", () => {
  for (const id of NEW) {
    const p = part(id);
    assert.ok(BENCH_PARTS.some((x) => x.research === p.research), p.research + " unlocks nothing");
  }
  for (const card of BENCH_PARTS.filter((p) => ["nubus", "mca"].includes(p.bus))) {
    assert.ok(BENCH_PARTS.some((b) => b.kind === "board" && (b.buses || []).includes(card.bus)), card.id + " has no board");
  }
});
