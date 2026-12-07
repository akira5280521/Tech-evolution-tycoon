// End-of-shift briefing on Welcome Back (owner, Dec 7, 2026).
import { test } from "node:test";
import assert from "node:assert/strict";
import { BUSINESSES } from "../../src/lib/gameConfig.js";
import { SHIFT_BRIEFINGS, briefingBand, shiftBriefing, softLine } from "../../src/lib/awayReport.js";

const H = 3600e3;
const at = (id) => {
  const last = BUSINESSES.findIndex((b) => b.id === id);
  return { biz: BUSINESSES.map((b, i) => ({ owned: i <= last ? 1 : 0 })) };
};

test("no line under an hour; overnight, full shift and long haul after", () => {
  assert.equal(briefingBand(59 * 60e3), null);
  assert.equal(briefingBand(H), "overnight");
  assert.equal(briefingBand(8 * H), "shift");
  assert.equal(briefingBand(16 * H), "long");
  assert.equal(briefingBand(48 * H), "long");
  assert.equal(shiftBriefing(at("homepc"), 30 * 60e3), "");
});

test("the line follows the company's decade, and the same absence always gets the same line", () => {
  assert.equal(shiftBriefing(at("homepc"), 9 * H), SHIFT_BRIEFINGS[1970].shift);
  assert.equal(shiftBriefing(at("homepc"), 9 * H), shiftBriefing(at("homepc"), 9 * H));
  assert.equal(shiftBriefing(at("timber"), 2 * H), SHIFT_BRIEFINGS[1930].overnight);
  assert.equal(shiftBriefing(at("supercluster"), 30 * H), SHIFT_BRIEFINGS[2020].long);
  assert.equal(shiftBriefing({}, 2 * H), SHIFT_BRIEFINGS[1930].overnight);
});

test("ten decades, three lines each, short and plain", () => {
  assert.deepEqual(Object.keys(SHIFT_BRIEFINGS).map(Number), [1930, 1940, 1950, 1960, 1970, 1980, 1990, 2000, 2010, 2020]);
  const all = Object.values(SHIFT_BRIEFINGS).flatMap((d) => [d.overnight, d.shift, d.long]);
  assert.equal(all.length, 30);
  assert.equal(new Set(all).size, 30);
  for (const line of all) {
    assert.ok(line.length > 20 && line.length <= 90, line);
    assert.match(line, /[.!]$/, line);
    assert.doesNotMatch(line, /IBM|Intel|Microsoft|Apple|Cisco|Nvidia|AOL|Slack/i, line);
  }
});

test("the slowdown line names the era and the time; nothing for under a minute", () => {
  assert.equal(softLine(null), "");
  assert.equal(softLine({ era: "ics", ms: 30e3 }), "");
  assert.equal(softLine({ era: "nope", ms: 2 * H }), "");
  assert.equal(softLine({ era: "ics", ms: 6 * H + 10 * 60e3 }), "Away pay ran at 25% for 6h 10m once you had earned enough for Integrated Circuits: open it to get full pay again.");
});
