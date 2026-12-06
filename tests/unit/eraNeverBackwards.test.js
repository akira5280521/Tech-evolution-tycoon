// Opening an era never moves the player back in time (beta report, Dec 5, 2026:
// "in 2077, bought AI Accelerators, the years rolled back").
//
// Every year and era the game shows comes from the newest era owned, so
// buying anything can only keep it or move it forward. The 2077 was the run
// calendar: it kept counting past 2024 on a strong run and showed as
// "Calendar 2077" on the locked AI row, then as "Your calendar: 2077" in the
// toast when the first AI Accelerator opened the era, beside a header that
// said Dec 2016. The calendar now stops at the last era's year (2024).
import { test } from "node:test";
import assert from "node:assert/strict";
import { BUSINESSES, reachedEraLabel } from "../../src/lib/gameConfig.js";
import { currentEraIndex, headlinesFor } from "../../src/lib/empire.js";
import { calendarYear, noteCalendar } from "../../src/lib/calendar.js";
import { ERA_YEAR, playerYear } from "../../src/lib/eraYear.js";
import { inGameMonth, noteCompanyYear } from "../../src/lib/research.js";
import { HQ_FLOOR_ART, hqFloorArt } from "../../src/lib/hqArt.js";

const NOW = Date.UTC(2026, 11, 5, 12);
const AI = BUSINESSES.findIndex((cfg) => cfg.id === "ai");

const LAST = Math.max(...Object.values(ERA_YEAR));

// A strong run (2 million investors, 3 forks) 400 hours in: far past the
// last era's place on the calendar, like the tester's.
function strongRun(ownedThrough) {
  const state = {
    biz: BUSINESSES.map((cfg, i) => ({ owned: i <= ownedThrough ? 10 : 0 })),
    investors: 2e6,
    singularities: 3,
    runStartedAt: NOW - 400 * 3600e3,
  };
  noteCompanyYear(state, NOW - 60_000);
  noteCalendar(state, NOW - 60_000);
  return state;
}

function shown(state) {
  return {
    calendar: calendarYear(state, NOW),
    year: inGameMonth(state, NOW).year,
    player: playerYear(state),
    index: currentEraIndex(state),
    decade: parseInt(reachedEraLabel(state), 10),
    floors: Object.keys(HQ_FLOOR_ART).map((id) => hqFloorArt(id, playerYear(state) || undefined)),
  };
}

test("a strong run's calendar stops at the last era's year, never 2077", () => {
  const state = strongRun(AI - 1);
  assert.equal(calendarYear(state, NOW), LAST);
  assert.equal(calendarYear(state, NOW + 10_000 * 3600e3), LAST);
});

test("buying the first AI Accelerator late in a strong run: no year goes back or past 2024", () => {
  const state = strongRun(AI - 1);
  const before = shown(state);
  state.biz[AI].owned = 1;
  noteCompanyYear(state, NOW);
  const [note] = noteCalendar(state, NOW);
  const after = shown(state);
  assert.equal(after.calendar, before.calendar, "the run calendar did not move");
  assert.ok(after.calendar <= LAST);
  assert.equal(after.index, AI);
  assert.equal(after.player, 2016);
  assert.equal(after.year, 2016);
  assert.ok(after.year >= before.year && after.decade >= before.decade);
  // The toast: "8 years behind history. Run calendar: 2024. History got there in 2016."
  assert.equal(note.id, "ai");
  assert.equal(note.ahead, 2016 - LAST);
  assert.equal(ERA_YEAR.ai - note.ahead, LAST);
  assert.ok(headlinesFor(state).length > 0);
});

test("opening any era, in any order, never lowers a shown year or era", () => {
  for (let owned = 0; owned < BUSINESSES.length; owned++) {
    for (let open = 0; open < BUSINESSES.length; open++) {
      const state = strongRun(owned);
      const before = shown(state);
      state.biz[open].owned = (state.biz[open].owned || 0) + 1;
      noteCompanyYear(state, NOW);
      noteCalendar(state, NOW);
      const after = shown(state);
      const at = `own through ${BUSINESSES[owned].id}, open ${BUSINESSES[open].id}`;
      assert.equal(after.calendar, before.calendar, at);
      assert.ok(after.index >= before.index, at);
      assert.ok(after.player >= before.player, at);
      assert.ok(after.year >= before.year, at);
      assert.ok(after.decade >= before.decade, at);
      // HQ floor art follows the same year, so it never steps back a decade.
      after.floors.forEach((src, i) => {
        const keys = Object.keys(Object.values(HQ_FLOOR_ART)[i]).map(Number);
        const pick = (s) => keys.find((d) => Object.values(HQ_FLOOR_ART)[i][d] === s);
        assert.ok((pick(src) ?? 0) >= (pick(before.floors[i]) ?? 0), at);
      });
    }
  }
});
