// Versioned legacy 1970s PSU save fixture (v19): verifies the #252 refund
// migration against a real pre-refund save file, including completed, running,
// and queued 1970s supply research, stale legacy bench PSU keys, Museum-only
// exhibit visibility, and reload idempotency.
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { SAVE_VERSION } from "../../src/lib/gameSave.js";
import { MUSEUM_SUPPLIES, exhibitStatus, roomItems } from "../../src/lib/museum.js";
import { RESEARCH } from "../../src/lib/research.js";
import { loadLikeGame } from "./oldSaveLoad.js";

const LEGACY_V19 = JSON.parse(readFileSync(new URL("../fixtures/legacy-1970s-psu-v19.json", import.meta.url), "utf8"));
const IDS = ["pwr-altair", "pwr-holt", "pwr-trs80"];
const clone = (x) => JSON.parse(JSON.stringify(x));

test("legacy v19 fixture has pre-refund 1970s PSU state and schema version 19", () => {
  assert.equal(LEGACY_V19.version, 19);
  assert.equal(LEGACY_V19.data, 1000);
  assert.ok(LEGACY_V19.techDone.includes("pwr-altair"));
  assert.ok(LEGACY_V19.techDone.includes("pwr-holt"));
  assert.equal(LEGACY_V19.techJob?.id, "pwr-trs80");
  assert.ok(LEGACY_V19.techQueue.includes("pwr-altair"));
  assert.equal(LEGACY_V19.facilities.bench["p-altair"], 1);
});

test("loading legacy-1970s-psu-v19 refunds 118 R&D, strips legacy PSU keys/research, shows Museum exhibits, and is idempotent", () => {
  const { state, prior } = loadLikeGame(LEGACY_V19);
  assert.equal(prior, 19);

  // Exact R&D refund: pwr-altair (30) + pwr-holt (44) + pwr-trs80 running (44) = 118; queued pwr-altair does not double-refund.
  assert.equal(state.data, 1118);

  // All three 1970s supply research IDs are dropped from techDone, techJob, techJob2, and techQueue; non-PSU queue entries stay.
  for (const id of IDS) {
    assert.ok(!state.techDone.includes(id), id + " removed from techDone");
    assert.ok(!state.techQueue.includes(id), id + " removed from techQueue");
    assert.ok(!RESEARCH.some((r) => r.id === id), id + " is not a RESEARCH row");
  }
  assert.equal(state.techJob, null, "running pwr-trs80 job cleared");
  assert.deepEqual(state.techQueue, ["cpu-8080"], "non-PSU queued research preserved");

  // Stale legacy bench PSU key removed cleanly by migrateFacilities.
  assert.equal(state.facilities.bench["p-altair"], undefined, "stale p-altair removed from bench");

  // News headline announces the exact 118 R&D refund.
  const headline = state.news.find((n) => n.id === "museum-supply-refund");
  assert.ok(headline && headline.text.includes("118 R&D REFUNDED"), JSON.stringify(headline));

  // Museum state: all three 1970s supplies are in the POWER SUPPLIES room and ON DISPLAY ("seen") in 1977.
  const powerRoom = roomItems("power");
  for (const id of IDS) {
    const item = MUSEUM_SUPPLIES.find((x) => x.id === id);
    assert.ok(item && item.museumOnly, id + " is museumOnly");
    assert.ok(powerRoom.some((x) => x.id === id), id + " appears in power Museum room");
    assert.equal(exhibitStatus(state, item), "seen", id + " is ON DISPLAY in 1977 save");
  }

  // Idempotency: saving the migrated state at SAVE_VERSION and loading it again does NOT double-refund.
  const resaved = {
    ...clone(LEGACY_V19),
    version: SAVE_VERSION,
    data: state.data,
    facilities: state.facilities,
    techDone: state.techDone,
    techJob: state.techJob,
    techJob2: state.techJob2,
    techQueue: state.techQueue,
  };
  const second = loadLikeGame(resaved).state;
  assert.equal(second.data, 1118, "no second refund on reload");
  assert.equal(second.news.find((n) => n.id === "museum-supply-refund"), undefined, "no duplicate refund headline");
});
