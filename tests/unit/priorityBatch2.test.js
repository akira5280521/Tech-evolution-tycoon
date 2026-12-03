// Priority batch 2 (Dec 3, 2026): era-true memory advice, maker-line research
// chains, the fitting board on CPU cards, HQ floor art, and the year-based
// price of the permanent perks.
import { test } from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import { BUSINESSES } from "../../src/lib/gameConfig.js";
import { PARTS, benchHint, benchMemoryFix, benchStock, cpuBoardNote, cpuFitsBoard } from "../../src/lib/facilities.js";
import { RESEARCH, researchItem } from "../../src/lib/research.js";
import { roomStatus } from "../../src/lib/roomStatus.js";
import { HQ_FLOOR_ART, hqFloorArt } from "../../src/lib/hqArt.js";
import { SPECIALTIES, SPECIALTY_COST, beginResearch, blankMeta, canCommit, commitSpecialty, finishTimedWork, specialtyCost } from "../../src/lib/empire.js";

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

test("memory advice is never impossible: following it always closes the gap, or the board is named as the limit", () => {
  const boards = PARTS.filter((p) => p.kind === "board" && p.fits.includes("bench"));
  const chips = PARTS.filter((p) => p.kind === "cpu" && p.fits.includes("bench"));
  const sticks = PARTS.filter((p) => p.kind === "stick" && p.fits.includes("bench"));
  let hard = 0;
  let checked = 0;
  for (const board of boards) {
    for (const chip of chips) {
      if (cpuFitsBoard(chip, board)) continue;
      const mine = sticks.filter((m) => m.mem === board.mem);
      if (!mine.length) continue;
      // Every slot full of the smallest memory: the worst start.
      const small = mine.slice().sort((a, b) => a.mb - b.mb)[0];
      const counts = { [board.id]: 1, [chip.id]: 1, [small.id]: board.slots };
      const s = upTo("supercluster", undefined, counts);
      const b = benchStock(counts);
      if (b.ramMb >= b.needMb) continue;
      checked++;
      const fix = benchMemoryFix(s, counts, b);
      assert.ok(fix, `${board.id}+${chip.id} has no advice`);
      const top = Math.max(...mine.map((m) => m.mb));
      if (board.slots * top < chip.ramMb - 1e-9) {
        hard++;
        assert.equal(fix.hard, true, `${board.id}+${chip.id}`);
        assert.match(fix.alert, /^Memory limited: .* holds .* at most/);
        assert.doesNotMatch(fix.alert, /swap|add /);
      } else {
        assert.equal(fix.hard, false, `${board.id}+${chip.id}`);
        assert.match(fix.alert, /^Memory short: (all \d+ slots are full; swap|add)/);
        // Do what it says: the biggest bank in every slot reaches the CPU's need.
        assert.ok(board.slots * top >= chip.ramMb - 1e-9);
      }
    }
  }
  assert.ok(checked > 50 && hard >= 3, `${checked} checked, ${hard} hard`);
});

test("a board that can't hold what the CPU wants says so", () => {
  const counts = { "b-deskpro": 1, "c-386": 1, "m-41256": 4 };
  const s = upTo("laptops", undefined, counts);
  const alert = memAlert(s);
  assert.match(alert, /^Memory limited: the Compass Deskpro 386 board holds 1 MB at most and the Chipwright 386 wants 2 MB/);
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

test("a perk needs the year's price in R&D points, and keeps the price it started at", () => {
  const s = perkState("homepc", 689);
  assert.equal(canCommit(s, "scale"), false);
  s.data = 700;
  assert.equal(canCommit(s, "scale"), true);
  const now = 1.8e12;
  assert.equal(beginResearch(s, "scale", now), true);
  assert.equal(s.researchJob.cost, 690);
  // A new era opens while it researches: the price started at holds.
  s.biz = upTo("supercluster").biz;
  assert.ok(specialtyCost(s) > 690);
  finishTimedWork(s, s.researchJob.readyAt + 1);
  assert.deepEqual(s.specialties, ["scale"]);
  assert.equal(s.data, 10);
});

test("a perk job from before the year-based price still costs the old 10", () => {
  const s = perkState("supercluster", 12);
  s.researchJob = { id: "signal", startedAt: 1.8e12, readyAt: 1.8e12 + 20000 };
  finishTimedWork(s, 1.8e12 + 30000);
  assert.deepEqual(s.specialties, ["signal"]);
  assert.equal(s.data, 2);
  const poor = perkState("supercluster", 12);
  assert.equal(canCommit(poor, "scale"), false);
  assert.equal(commitSpecialty(poor, "scale"), false);
  assert.equal(poor.data, 12);
  assert.ok(SPECIALTIES.every((p) => p.cost === SPECIALTY_COST));
});
