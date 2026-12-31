// Museum era gating (Dec 30, 2026): on a fresh 1800s save the counts cover
// only decades reached, later decades read LATER, and nothing from them is
// counted.
import { test } from "node:test";
import assert from "node:assert/strict";
import { WINGS, decadeOf, decadeReached, museumDecades, roomExhibits, wingCounts } from "../../src/lib/museum.js";
import { playerYear } from "../../src/lib/eraYear.js";
import { freshState } from "../../src/lib/playState.js";

test("a fresh save has reached only its own decade and earlier", () => {
  const s = freshState(0);
  const now = decadeOf(playerYear(s));
  assert.ok(now < 1900, `fresh save in the ${now}s`);
  for (const d of museumDecades()) assert.equal(decadeReached(s, d), d <= now, `${d}s`);
});

test("reached counts leave out later decades; the plain counts keep them", () => {
  const s = freshState(0);
  const now = decadeOf(playerYear(s));
  for (const wing of WINGS.filter((w) => w.rooms.length)) {
    const all = wingCounts(s, wing);
    const reached = wingCounts(s, wing, { reached: true });
    assert.ok(reached.total <= all.total, wing.id);
    for (const room of wing.rooms) {
      for (const e of roomExhibits(s, room.id, { reached: true })) assert.ok(e.decade <= now, `${e.item.id} (${e.decade}s) counted in the ${now}s`);
    }
  }
  const total = WINGS.filter((w) => w.rooms.length).reduce((sum, w) => sum + wingCounts(s, w, { reached: true }).total, 0);
  const everything = WINGS.filter((w) => w.rooms.length).reduce((sum, w) => sum + wingCounts(s, w).total, 0);
  assert.ok(total < everything, "a fresh save does not count the later decades");
});
