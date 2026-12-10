// Player-facing messages for saved builds and save codes (Dec 9, 2026).
import { test } from "node:test";
import assert from "node:assert/strict";
import { RIGS_CAP, rigMessage } from "../../src/lib/rigs.js";
import { summarize } from "../../src/lib/saveCode.js";

test("every saved-build refusal has a plain message", () => {
  assert.match(rigMessage("empty"), /Bench/);
  assert.match(rigMessage("full"), new RegExp(`full \\(${RIGS_CAP}\\)`));
  assert.match(rigMessage("locked"), /Home Computers/);
  assert.match(rigMessage("missing"), /already deleted/);
  assert.match(rigMessage("no-state"), /Try again/);
  assert.match(rigMessage(undefined), /Try again/);
});

test("a save code's summary says when it came from a newer build", () => {
  const base = { biz: [{ owned: 3 }, { owned: 0 }], lifetime: 5, investors: 2, lastSeen: 1 };
  assert.equal(summarize(base).newerVersion, null);
  assert.equal(summarize({ ...base, newerVersion: 21 }).newerVersion, 21);
  assert.equal(summarize({ ...base, newerVersion: "x" }).newerVersion, null);
});
