// The Welcome Back sheet says when the servers' disks capped the R&D banked
// while away (Andrew, Dec 24, 2026): "R&D banked up to {hours}h of full output
// (disk storage cap).", plus "More disk raises it." below the 8h maximum.
import { test } from "node:test";
import assert from "node:assert/strict";
import { AWAY_BANK, advanceResearch, awayBankCap, awayBankHours, awayBankLine } from "../../src/lib/research.js";
import { replayAway } from "../../src/lib/empire.js";
import { OFFLINE_RATE } from "../../src/lib/gameConfig.js";

const plant = (parts) => ({ facilities: { servers: parts }, data: 0, techDone: [], biz: [] });

test("advanceResearch says when the away cap held R&D back", () => {
  const s = plant({ rack1: 1, psu400: 1, labfan: 1, hdd1t: 1 });
  const out = {};
  advanceResearch(s, 10 * 3600e3, OFFLINE_RATE, awayBankCap(s), out);
  assert.equal(out.capped, true);
  assert.ok(out.banked > 0);
  const short = plant({ rack1: 1, psu400: 1, labfan: 1, hdd1t: 1 });
  const o2 = {};
  advanceResearch(short, 10 * 60e3, OFFLINE_RATE, awayBankCap(short), o2);
  assert.equal(o2.capped, false);
  // Live play has no cap.
  const o3 = {};
  advanceResearch(plant({ rack1: 1, psu400: 1, labfan: 1 }), 48 * 3600e3, 1, Infinity, o3);
  assert.equal(o3.capped, false);
  // Bad input: nothing banked, not capped.
  const o4 = {};
  advanceResearch(plant({}), NaN, 1, 0, o4);
  assert.deepEqual(o4, { banked: 0, capped: false });
});

test("replayAway reports the disk cap only when it bit, with its hours", () => {
  const night = plant({ rack1: 2, psu400: 1, labfan: 2, hdd1t: 1 });
  const hours = awayBankHours(night);
  const r = replayAway(night, 10 * 3600e3, Date.now(), OFFLINE_RATE);
  assert.deepEqual(r.rdCap, { hours });
  assert.ok(hours > AWAY_BANK.baseHours && hours < AWAY_BANK.maxHours);
  const lunch = plant({ rack1: 2, psu400: 1, labfan: 2, hdd1t: 1 });
  assert.equal(replayAway(lunch, 30 * 60e3, Date.now(), OFFLINE_RATE).rdCap, null);
  // No servers at all: nothing to cap.
  assert.equal(replayAway(plant({}), 10 * 3600e3, Date.now(), OFFLINE_RATE).rdCap, null);
  // A full disk set: the 8h maximum.
  const big = plant({ rack1: 1, psu400: 1, labfan: 1, hdd1t: 24, ssd2t: 24 });
  assert.deepEqual(replayAway(big, 30 * 3600e3, Date.now(), OFFLINE_RATE).rdCap, { hours: AWAY_BANK.maxHours });
});

test("the cap line: one decimal, rounded down, and 'More disk raises it.' below 8h", () => {
  assert.equal(awayBankLine(1), "R&D banked up to 1h of full output (disk storage cap). More disk raises it.");
  assert.equal(awayBankLine(2.47), "R&D banked up to 2.4h of full output (disk storage cap). More disk raises it.");
  assert.equal(awayBankLine(7.99), "R&D banked up to 7.9h of full output (disk storage cap). More disk raises it.");
  assert.equal(awayBankLine(8), "R&D banked up to 8h of full output (disk storage cap).");
  assert.equal(awayBankLine(12), "R&D banked up to 12h of full output (disk storage cap).");
  assert.equal(awayBankLine(NaN), "R&D banked up to 0h of full output (disk storage cap). More disk raises it.");
});

// "R&D points are full." whenever the sheet opens at the 1B limit (Andrew,
// Dec 25, 2026), whether it filled while away or was full already.
test("rdFull: true at or over the 1B R&D limit only", async () => {
  const { rdFull, RD_FULL_LINE } = await import("../../src/lib/research.js");
  assert.equal(RD_FULL_LINE, "R&D points are full.");
  assert.equal(rdFull({ data: 1e9 }), true);
  assert.equal(rdFull({ data: 2e9 }), true);
  assert.equal(rdFull({ data: 1e9 - 1 }), false);
  assert.equal(rdFull({ data: 0 }), false);
  assert.equal(rdFull({}), false);
  assert.equal(rdFull(null), false);
  assert.equal(rdFull({ data: "junk" }), false);
});
