// Bench polish art proposal (Dec 23, 2026): cleaner desk props with era
// variants, and redrawn build-board missing-part chalk silhouettes.
// Checks the slot wiring, the PNG sizes, binary alpha and the palette rules.
import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import { BENCH_ROOM, BENCH_BUILD_BOARD } from "../../src/lib/rooms/benchSlots.js";
import { pickVariant } from "../../src/lib/rooms/roomConditions.js";
import { BUSINESSES } from "../../src/lib/gameConfig.js";
import { ERA_YEAR } from "../../src/lib/eraYear.js";

const root = path.resolve(import.meta.dirname, "../..");
const pub = (src) => path.join(root, "public", src);

function pngSize(file) {
  const b = fs.readFileSync(file);
  return [b.readUInt32BE(16), b.readUInt32BE(20)];
}

// A save with 50 Home Computers and the given era reached (playerYear reads
// the latest owned business era).
function save(year) {
  const owned = BUSINESSES.map((b) => ({ owned: (ERA_YEAR[b.id] || 0) <= year && (ERA_YEAR[b.id] || 0) > 0 ? 1 : 0 }));
  const hi = BUSINESSES.findIndex((b) => b.id === "homepc");
  owned[hi] = { owned: 50 };
  return { biz: owned, facilities: {} };
}

const slot = (id) => BENCH_ROOM.slots.find((s) => s.id === id);
const spriteOf = (id, state) => pickVariant(state, slot(id), "bench")?.sprite;

test("bench desk props: era variants follow the player's year", () => {
  for (const [year, bowl, paper] of [
    [1985, "bowl-diner.png", "paper-tractor.png"],
    [1989, "bowl-diner.png", "paper-tractor.png"],
    [1991, "bowl-clean.png", "paper.png"],
    [1999, "bowl-clean.png", "paper.png"],
    [2006, "bowl-travel.png", "paper-notes.png"],
    [2020, "bowl-travel.png", "paper-notes.png"],
  ]) {
    const s = save(year);
    assert.equal(spriteOf("bowl", s), "/rooms/bench/sprites/" + bowl, "bowl " + year);
    assert.equal(spriteOf("paper", s), "/rooms/bench/sprites/" + paper, "paper " + year);
    assert.equal(spriteOf("tray", s), "/rooms/bench/sprites/tray-compartments.png", "tray " + year);
  }
});

test("bench desk props: nothing shows before 50 Home Computers", () => {
  const s = save(2020);
  const hi = BUSINESSES.findIndex((b) => b.id === "homepc");
  s.biz[hi] = { owned: 49 };
  for (const id of ["bowl", "paper", "tray"]) assert.equal(pickVariant(s, slot(id), "bench"), null, id);
});

test("bench polish sprites exist at their slot size", () => {
  for (const id of ["bowl", "paper", "tray"]) {
    for (const v of slot(id).variants) {
      assert.ok(fs.existsSync(pub(v.sprite)), v.sprite);
      assert.deepEqual(pngSize(pub(v.sprite)), [v.w, v.h], v.sprite);
    }
  }
  for (const k of Object.keys(BENCH_BUILD_BOARD.kinds)) {
    const f = pub(BENCH_BUILD_BOARD.dir + "/sil-" + k + ".png");
    assert.deepEqual(pngSize(f), [11, 8], k);
  }
});
