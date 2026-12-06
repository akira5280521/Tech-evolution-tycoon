// Opening an era never moves the player back in time (beta report, Dec 5, 2026:
// "in 2077, unlocked AI Accelerators, the year went back").
//
// Every year and era the game shows comes from the newest era owned, so
// buying anything can only keep it or move it forward. The 2077 is the run
// calendar ("Calendar 2077 · history got here in 2016" on the locked-era row
// and CALENDAR on Runs), which keeps counting past 2024 on a strong run; it
// must not move when an era opens either.
import { test } from "node:test";
import assert from "node:assert/strict";
import { BUSINESSES, reachedEraLabel } from "../../src/lib/gameConfig.js";
import { currentEraIndex, headlinesFor } from "../../src/lib/empire.js";
import { calendarYear, noteCalendar } from "../../src/lib/calendar.js";
import { playerYear } from "../../src/lib/eraYear.js";
import { inGameMonth, noteCompanyYear } from "../../src/lib/research.js";
import { HQ_FLOOR_ART, hqFloorArt } from "../../src/lib/hqArt.js";

const NOW = Date.UTC(2026, 11, 5, 12);
const AI = BUSINESSES.findIndex((cfg) => cfg.id === "ai");

// A strong run whose calendar has run past 2024 to about `target`.
function runAt(target, ownedThrough) {
  const state = { biz: BUSINESSES.map((cfg, i) => ({ owned: i <= ownedThrough ? 10 : 0 })), investors: 5e5, singularities: 2 };
  let lo = 1, hi = 5000 * 3600e3;
  for (let k = 0; k < 60; k++) {
    const mid = (lo + hi) / 2;
    state.runStartedAt = NOW - mid;
    if (calendarYear(state, NOW) < target) lo = mid;
    else hi = mid;
  }
  state.runStartedAt = NOW - hi;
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

test("in 2077, opening AI Accelerators keeps the calendar and moves the company forward", () => {
  const state = runAt(2077, AI - 1);
  const before = shown(state);
  assert.equal(before.calendar, 2077);
  state.biz[AI].owned = 1;
  noteCompanyYear(state, NOW);
  noteCalendar(state, NOW);
  const after = shown(state);
  assert.equal(after.calendar, 2077, "the run calendar did not move");
  assert.equal(after.index, AI);
  assert.equal(after.player, 2016);
  assert.equal(after.year, 2016);
  assert.ok(after.year >= before.year && after.decade >= before.decade);
  assert.ok(headlinesFor(state).length > 0);
});

test("opening any era, in any order, never lowers a shown year or era", () => {
  for (let owned = 0; owned < BUSINESSES.length; owned++) {
    for (let open = 0; open < BUSINESSES.length; open++) {
      const state = runAt(2077, owned);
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
