// Shortage and recall timers when the phone clock moves back (owner, Dec 17,
// 2026). Same rule as the research, upgrade, project and refine jobs: a clock
// more than 5 s before the event started ends it instead of stretching it.
import { test } from "node:test";
import assert from "node:assert/strict";
import { RECALL_MS, SHORTAGE_MS, recallMult, shortageOn } from "../../src/lib/empire.js";

const start = 1_800_000_000_000;

test("a shortage runs its ten minutes and ends on time", () => {
  const s = { shortage: { key: "sand", until: start + SHORTAGE_MS } };
  assert.equal(shortageOn(s, start + 1000), "sand");
  assert.equal(shortageOn(s, start + SHORTAGE_MS - 1), "sand");
  assert.equal(shortageOn(s, start + SHORTAGE_MS), null);
  assert.equal(shortageOn(s, 0), null);
  assert.equal(shortageOn({}, start), null);
});

test("a shortage ends when the clock moves back past its start", () => {
  const s = { shortage: { key: "sand", until: start + SHORTAGE_MS } };
  assert.equal(shortageOn(s, start - 4000), "sand", "small clock jitter is tolerated");
  assert.equal(shortageOn(s, start - 6000), null);
  assert.equal(shortageOn(s, start - 3 * 86400e3), null, "days back");
});

test("a recall runs its ten minutes and ends when the clock moves back past its start", () => {
  const s = { recall: { era: "gpu", until: start + RECALL_MS } };
  assert.equal(recallMult(s, "gpu", start + 1000), 0.5);
  assert.equal(recallMult(s, "cpu", start + 1000), 1, "only the recalled row");
  assert.equal(recallMult(s, "gpu", start + RECALL_MS), 1);
  assert.equal(recallMult(s, "gpu", start - 4000), 0.5);
  assert.equal(recallMult(s, "gpu", start - 6000), 1);
  assert.equal(recallMult(s, "gpu", start - 3 * 86400e3), 1);
  assert.equal(recallMult({}, "gpu", start), 1);
});
