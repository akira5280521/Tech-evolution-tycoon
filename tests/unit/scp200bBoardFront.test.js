// b-scp200b bench-room board front (owner, Dec 20, 2026; 0.0.40 quick wins):
// the 1979 8086 S-100 board stands on the desk with its own front, cut from
// its v5 icon like every other board front, instead of boards/generic.png.
import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync, existsSync } from "node:fs";
import { BENCH_ROOM, pickVariant } from "../../src/lib/rooms/index.js";
import { BOARD_FRONTS } from "../../src/lib/rooms/benchBoards.js";

const pub = (p) => new URL("../../public" + p, import.meta.url);
const png = (p) => readFileSync(pub(p));

test("b-scp200b has its own board front entry matching the sprite size", () => {
  assert.deepEqual(BOARD_FRONTS["b-scp200b"], [47, 28]);
  const b = png("/rooms/bench/sprites/boards/scp200b.png");
  assert.deepEqual([b.readUInt32BE(16), b.readUInt32BE(20)], [47, 28]);
  assert.equal(b[25], 6, "RGBA like the sibling board fronts");
  assert.ok(!png("/rooms/bench/sprites/boards/scp200b.png").equals(png("/rooms/bench/sprites/boards/generic.png")));
});

test("every BOARD_FRONTS entry has its sprite at the listed size", () => {
  for (const [id, size] of Object.entries(BOARD_FRONTS)) {
    const f = "/rooms/bench/sprites/boards/" + id.slice(2) + ".png";
    assert.ok(existsSync(pub(f)), f);
    const b = png(f);
    assert.deepEqual([b.readUInt32BE(16), b.readUInt32BE(20)], size, id);
  }
});

test("the built-board slot draws scp200b.png for a caseless b-scp200b build", () => {
  const slot = BENCH_ROOM.slots.find((s) => s.id === "built-board");
  assert.ok(slot);
  const v = slot.variants.find((x) => x.unlockId === "b-scp200b");
  assert.ok(v, "b-scp200b variant");
  assert.equal(v.sprite, "/rooms/bench/sprites/boards/scp200b.png");
  assert.deepEqual([v.w, v.h], [47, 28]);
  assert.equal(v.y + v.h, slot.variants.find((x) => x.unlockId === "b-altair").y + slot.variants.find((x) => x.unlockId === "b-altair").h, "stands on the same desk line");
  const state = { biz: [], techDone: [], facilities: { bench: { "b-scp200b": 1, "c-8086": 1 } } };
  const picked = pickVariant(state, slot, "bench");
  assert.equal(picked?.sprite, "/rooms/bench/sprites/boards/scp200b.png");
});
