// Priority batch 2 (Dec 3, 2026): era-true memory advice, maker-line research
// chains, the fitting board on CPU cards, HQ floor art, and the year-based
// price of the permanent perks.
import { test } from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import { BUSINESSES } from "../../src/lib/gameConfig.js";
import { PARTS, benchHint, benchMemoryFix, benchStock, cpuBoardNote, cpuFitsBoard, fitPart } from "../../src/lib/facilities.js";
import { RESEARCH, researchItem } from "../../src/lib/research.js";
import { roomStatus } from "../../src/lib/roomStatus.js";
import { SAVE_VERSION, migrateSave } from "../../src/lib/gameSave.js";
import { HQ_FLOOR_ART, hqFloorArt } from "../../src/lib/hqArt.js";
import { SPECIALTIES, SPECIALTY_COST, beginResearch, blankMeta, canCommit, commitSpecialty, finishTimedWork, specialtyBlock, specialtyCost } from "../../src/lib/empire.js";

const upTo = (id, done = RESEARCH.map((e) => e.id), bench = {}) => ({
  biz: BUSINESSES.map((b, i) => ({ id: b.id, owned: i <= BUSINESSES.findIndex((x) => x.id === id) ? 1 : 0 })),
  techDone: done,
  facilities: { bench },
});
const memAlert = (s) => roomStatus(s, "bench").bars.find((b) => b.id === "memory").alert;
const part = (id) => PARTS.find((p) => p.id === id);

test("a full 1977 board never asks to 'add memory sticks': it says swap, in chips, or what's locked", () => {
  // TRS-80 Model I: two banks, both 4 KB, and the Z80 wants 16 KB.
  const full = upTo("homepc", undefined, { "b-trs80": 1, "c-z80": 1, "m-4027": 2 });
  const alert = memAlert(full);
  assert.match(alert, /^Memory short: all 2 slots are full; swap the 4 KB of 4027 chips for /);
  assert.doesNotMatch(alert, /stick/i);
  assert.match(benchHint(full), /^Next: swap the 4 KB of 4027 chips for /);
  // A slot free: add one, named.
  const open = upTo("homepc", undefined, { "b-altair": 1, "c-8080": 1, "m-4027": 1 });
  assert.match(memAlert(open), /^Memory short: add (a |an )?.*(16K board|16 KB)/);
  // The bigger bank isn't researched yet: say what to research, don't ask for it.
  const locked = upTo("homepc", [], { "b-trs80": 1, "c-z80": 1, "m-4027": 2 });
  assert.match(memAlert(locked), /nothing bigger is open yet; the .* needs research in TECH/);
  assert.doesNotMatch(memAlert(locked), /swap|add /);
  // Enough memory: no alert at all.
  assert.equal(memAlert(upTo("homepc", undefined, { "b-orchard2": 1, "c-6502": 1, "m-4116": 1 })), null);
});

test("every board and CPU that fit together can reach the CPU's memory, and the advice says how", () => {
  const boards = PARTS.filter((p) => p.kind === "board" && p.fits.includes("bench"));
  const chips = PARTS.filter((p) => p.kind === "cpu" && p.fits.includes("bench"));
  const sticks = PARTS.filter((p) => p.kind === "stick" && p.fits.includes("bench"));
  let checked = 0;
  for (const board of boards) {
    for (const chip of chips) {
      if (cpuFitsBoard(chip, board)) continue;
      const mine = sticks.filter((m) => m.mem === board.mem && (!m.only || m.only.includes(board.id)));
      assert.ok(mine.length, `${board.id} has memory`);
      // Every slot full of the smallest memory: the worst start.
      const small = mine.slice().sort((a, b) => a.mb - b.mb)[0];
      let counts = { [board.id]: 1, [chip.id]: 1, [small.id]: Math.min(board.slots, small.maxOwn || board.slots) };
      const s = () => upTo("supercluster", undefined, counts);
      let b = benchStock(counts);
      if (b.ramMb >= b.needMb) continue;
      checked++;
      // Follow the advice (buying the biggest memory that fits) until the CPU has its memory.
      for (let i = 0; i < board.slots + 3 && b.ramMb < b.needMb - 1e-9; i++) {
        const fix = benchMemoryFix(s(), counts, b);
        assert.ok(fix, `${board.id}+${chip.id} has no advice`);
        assert.equal(fix.hard, false, `${board.id}+${chip.id} is stuck: ${fix.alert}`);
        assert.match(fix.alert, /^Memory short: (all \d+ slots are full; swap|add)/);
        const step = mine.map((m) => ({ m, fit: fitPart(counts, "bench", m.id) })).filter((x) => !x.fit.reason && benchStock(x.fit.counts).ramMb > b.ramMb + 1e-9)
          .sort((x, y) => benchStock(y.fit.counts).ramMb - benchStock(x.fit.counts).ramMb)[0];
        assert.ok(step, `${board.id}+${chip.id}: no part can be added`);
        counts = step.fit.counts;
        b = benchStock(counts);
      }
      assert.ok(b.ramMb >= b.needMb - 1e-9, `${board.id}+${chip.id}: ${b.ramMb} MB of ${b.needMb} MB`);
    }
  }
  assert.ok(checked > 50, `${checked} checked`);
});

test("the Deskpro 386, the A310 and the A1200 hold what their CPUs want, with their real limits", () => {
  const cap = (id) => part(id).memCap;
  assert.equal(cap("b-deskpro"), 10); // 2 MB system board + 8 MB 32-bit expansion board
  assert.equal(cap("b-a310"), 4); // the third-party upgrades' limit
  assert.equal(cap("b-a1200"), 10); // 2 MB Chip RAM + 8 MB of 24-bit Fast RAM
  const fill = (counts, ids) => ids.reduce((c, id) => fitPart(c, "bench", id).counts || c, counts);
  const check = (boardId, chipId, ids, mb) => {
    const counts = fill({ [boardId]: 1, [chipId]: 1 }, ids);
    assert.ok(benchStock(counts).ramMb >= mb - 1e-9, `${boardId}+${chipId}`);
    assert.equal(benchStock(counts).memory, 1, `${boardId}+${chipId} has all its memory`);
  };
  check("b-deskpro", "c-386", ["m-cpq2"], 2);
  check("b-deskpro", "c-386", ["m-cpq2", "m-cpq8"], 10);
  check("b-a310", "c-arm2", ["m-a310-1"], 1);
  check("b-a1200", "c-68020", ["m-a1200-chip"], 1);
  check("b-a1200", "c-68030", ["m-a1200-chip", "m-a1200-fast4"], 4);
  check("b-a1200", "c-68040", ["m-a1200-chip", "m-a1200-fast8"], 8);
  // Past the real limit, the bench refuses.
  const full = fill({ "b-deskpro": 1, "c-386": 1 }, ["m-cpq2", "m-cpq8"]);
  assert.match(fitPart(full, "bench", "m-cpq4").reason, /10 MB at most|takes one|slots are full/);
  const a1200 = fill({ "b-a1200": 1, "c-68020": 1 }, ["m-a1200-chip", "m-a1200-fast8"]);
  assert.match(fitPart(a1200, "bench", "m-a1200-fast4").reason, /10 MB at most|slots are full/);
  // The A310's 4 MB board replaces the stock 1 MB; an A310 can't take more than 4 MB.
  const up = fitPart(fill({ "b-a310": 1, "c-arm2": 1 }, ["m-a310-1"]), "bench", "m-a310-4");
  assert.ok(!up.reason && benchStock(up.counts).ramMb === 4);
  // Their memory fits no other board.
  assert.match(fitPart({ "b-5150": 1, "c-8088": 1 }, "bench", "m-cpq8").reason, /only/);
  assert.match(fitPart({ "b-a1200": 1, "c-68020": 1 }, "bench", "m-a310-4").reason, /only/);
  // The advice for the Deskpro's old 256 KB banks now says what to buy, not that it's stuck.
  const stale = { "b-deskpro": 1, "c-386": 1, "m-41256": 4 };
  assert.match(memAlert(upTo("laptops", undefined, stale)), /^Memory short: all 4 slots are full; swap the 256 KB of 41256 chips for a Compass 2 MB 32-bit memory board/);
});

test("research chains by maker line: no CGA after the Videoterm, the IMSANE after the Altair 8800", () => {
  const prereq = (id) => researchItem(id).prereq;
  assert.notEqual(prereq("vid-cga"), "vid-videoterm");
  assert.equal(prereq("vid-cga"), "cpu-8088");
  assert.equal(prereq("vid-mda"), "vid-cga");
  assert.equal(prereq("board-imsai"), "board-altair");
  assert.equal(prereq("board-altair680"), "board-altair");
  // Every Inland board follows an Inland board; a maker's first part never follows a rival's.
  const maker = (p) => p.name.split(" ")[0];
  for (const kind of ["board", "video"]) {
    for (const p of PARTS.filter((x) => x.kind === kind && x.fits.includes("bench") && x.research)) {
      const pre = PARTS.find((q) => q.research === researchItem(p.research).prereq && q.kind === kind);
      if (!pre) continue;
      const clone = ["board-imsai", "board-portable", "board-deskpro86", "board-turbopc", "vid-herc", "vid-colorplus"].includes(p.research);
      if (!clone) assert.equal(maker(pre), maker(p), `${p.id} follows ${pre.id}`);
    }
  }
  // Drives keep their technology chain.
  const chain = (id) => { const out = []; for (let x = researchItem(id); x; x = researchItem(x.prereq)) out.push(x.id); return out; };
  assert.ok(chain("med-sa400").includes("store-floppy"));
});

test("CPU cards name the board they fit", () => {
  const s = upTo("homepc");
  assert.equal(cpuBoardNote(s, part("c-8080"), {}), "Fits the IMSANE 8080 or Mighty Systems Altair 8800 board");
  assert.equal(cpuBoardNote(s, part("c-z80"), {}), "Fits the Radio Shed Model I board");
  assert.equal(cpuBoardNote(s, part("c-8080"), { "b-imsai": 1 }), "Fits your IMSANE 8080");
  assert.equal(cpuBoardNote(s, part("c-8088"), {}), null, "no 8088 board yet in 1977");
  assert.equal(cpuBoardNote(s, part("m-4116"), {}), null);
  assert.match(cpuBoardNote(upTo("laptops"), part("c-z80"), {}), /^Fits the .* and 4 more$/);
});

test("every HQ floor has its approved 1970s room picture on disk", () => {
  for (const floor of ["boost", "rd", "plants", "progress", "game"]) {
    const src = hqFloorArt(floor, 2024);
    assert.equal(src, HQ_FLOOR_ART[floor][1970], floor);
    assert.ok(fs.existsSync(new URL(`../../public${src}`, import.meta.url)), src);
  }
  assert.equal(hqFloorArt("nowhere"), null);
});

test("permanent perks cost 500 x 2^((year - 1970) / 15), rounded to two figures", () => {
  const at = (id) => specialtyCost(upTo(id));
  assert.equal(at("cpu"), 520);
  assert.equal(at("homepc"), 690);
  assert.equal(at("dialup"), 1300);
  assert.equal(at("supercluster"), 6100);
  assert.equal(at("timber"), SPECIALTY_COST, "never under the old 10");
  assert.equal(specialtyCost({}), SPECIALTY_COST);
  // Never falls as the company moves on.
  let last = 0;
  for (const b of BUSINESSES) {
    const c = at(b.id);
    assert.ok(c >= last, b.id);
    last = c;
  }
});

function perkState(era, data) {
  return { ...blankMeta(), ...upTo(era), data, specialties: [], singularities: 0, researchJob: null };
}

test("a perk's R&D points leave when the research starts, at the year's price, and finishing charges nothing more", () => {
  const s = perkState("homepc", 689);
  assert.equal(canCommit(s, "scale"), false);
  assert.match(specialtyBlock(s, "scale"), /^Needs 690 R&D points; you have 689\.$/);
  assert.equal(beginResearch(s, "scale", 1.8e12), false, "can't start without the points");
  assert.equal(s.researchJob, null);
  assert.equal(s.data, 689, "nothing was spent");
  s.data = 700;
  assert.equal(canCommit(s, "scale"), true);
  assert.equal(specialtyBlock(s, "scale"), null);
  const now = 1.8e12;
  assert.equal(beginResearch(s, "scale", now), true);
  // Spent at the start, with the price and the paid mark kept on the job.
  assert.equal(s.data, 10);
  assert.equal(s.researchJob.cost, 690);
  assert.equal(s.researchJob.paid, true);
  assert.deepEqual(s.specialties, []);
  // While it runs, nothing else can start and no second charge appears.
  assert.match(specialtyBlock(s, "signal"), /busy/);
  assert.equal(beginResearch(s, "signal", now + 1000), false);
  assert.equal(s.data, 10);
  // A new era opens while it researches: the price paid holds, and finishing charges nothing.
  s.biz = upTo("supercluster").biz;
  assert.ok(specialtyCost(s) > 690);
  finishTimedWork(s, s.researchJob.readyAt + 1);
  assert.deepEqual(s.specialties, ["scale"]);
  assert.equal(s.data, 10);
});

test("a save with a perk job already running (from the old charge-at-finish rule) finishes free, never charged again", () => {
  // No `paid` mark: started under the old rule, at the old price of 10.
  const s = perkState("supercluster", 12);
  s.researchJob = { id: "signal", startedAt: 1.8e12, readyAt: 1.8e12 + 20000 };
  assert.match(specialtyBlock(s, "scale"), /busy/);
  finishTimedWork(s, 1.8e12 + 30000);
  assert.deepEqual(s.specialties, ["signal"]);
  assert.equal(s.data, 12, "no charge at the new price, none at the old either");
  // Same for a job that carries a price but no paid mark (the build between).
  const mid = perkState("supercluster", 50);
  mid.researchJob = { id: "scale", startedAt: 1.8e12, readyAt: 1.8e12 + 20000, cost: 6100 };
  finishTimedWork(mid, 1.8e12 + 30000);
  assert.deepEqual(mid.specialties, ["scale"]);
  assert.equal(mid.data, 50);
  // The reason also says when the points are short.
  const poor = perkState("supercluster", 12);
  assert.equal(canCommit(poor, "scale"), false);
  assert.match(specialtyBlock(poor, "scale"), /^Needs 6,100 R&D points; you have 12\.$/);
  assert.equal(commitSpecialty(poor, "scale"), false);
  assert.equal(poor.data, 12);
  assert.ok(SPECIALTIES.every((p) => p.cost === SPECIALTY_COST));
});

test("a paid perk job that can't be granted at the end gives its points back", () => {
  const s = perkState("homepc", 700);
  assert.equal(beginResearch(s, "scale", 1.8e12), true);
  s.specialties = ["scale"]; // somehow already owned
  finishTimedWork(s, s.researchJob.readyAt + 1);
  assert.equal(s.data, 700);
  assert.deepEqual(s.specialties, ["scale"]);
});

test("the research job, with its paid mark, survives a save and load", () => {
  const job = { id: "scale", startedAt: 1.8e12, readyAt: 1.8e12 + 20000, cost: 690, paid: true };
  const loaded = migrateSave({ version: SAVE_VERSION, researchJob: job });
  assert.deepEqual(loaded.researchJob, job);
  const s = perkState("homepc", 10);
  s.researchJob = loaded.researchJob;
  finishTimedWork(s, job.readyAt + 1);
  assert.deepEqual(s.specialties, ["scale"]);
  assert.equal(s.data, 10, "a reloaded paid job isn't charged again");
});
