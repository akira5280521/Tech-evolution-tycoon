// Dec 16, 2026 fix PR: MPU-401 on SOUND, and the 1970s supplies as
// Museum-only exhibits (Andrew, Nov 29, 2026).
import { test } from "node:test";
import assert from "node:assert/strict";
import { existsSync, readFileSync } from "node:fs";
import { RESEARCH, researchItem, readTechDone, readTechJob, readTechQueue } from "../../src/lib/research.js";
import { MUSEUM_SUPPLIES, WINGS, exhibitStatus, roomItems, allExhibits } from "../../src/lib/museum.js";
import { PARTS } from "../../src/lib/facilities.js";

test("the MPU-401 MIDI interface is researched on the SOUND tab", () => {
  const e = researchItem("add-mpu401");
  assert.equal(e.tab, "sound");
  assert.equal(e.prereq, null);
  // Other add-in cards stay on BOARDS; the Language Card stays on MEMORY.
  assert.equal(researchItem("add-sixpak").tab, "boards");
  assert.equal(researchItem("add-langcard").tab, "memory");
});

test("the three 1970s supplies left POWER research and hang in the Museum's POWER SUPPLIES room", () => {
  const ids = ["pwr-altair", "pwr-holt", "pwr-trs80"];
  for (const id of ids) {
    assert.equal(researchItem(id), null, id);
    assert.ok(!RESEARCH.some((r) => [].concat(r.prereq || []).includes(id)), id + " is nobody's prerequisite");
    assert.ok(!PARTS.some((p) => p.id === id || p.research === id), id + " is not a part");
  }
  assert.deepEqual(MUSEUM_SUPPLIES.map((p) => p.id), ids);
  const room = WINGS.flatMap((w) => w.rooms).find((r) => r.id === "power");
  const inRoom = roomItems("power").map((p) => p.id);
  for (const p of MUSEUM_SUPPLIES) {
    assert.ok(room.match(p), p.id);
    assert.ok(inRoom.includes(p.id), p.id);
    assert.ok(allExhibits().includes(p), p.id);
    assert.ok(existsSync(new URL("../../public" + p.icon, import.meta.url)), p.id + " picture");
    assert.ok(p.spec.startsWith(p.year + ": "), p.id + " spec starts with its year");
    const homes = WINGS.flatMap((w) => w.rooms).filter((r) => r.match(p));
    assert.equal(homes.length, 1, p.id + " in one room");
  }
  assert.deepEqual(roomItems("power").slice(0, 1).map((p) => p.id), ["pwr-altair"], "1975 supply first by year");
});

test("the museum supplies open by year, like the other museum-only exhibits", () => {
  const altair = MUSEUM_SUPPLIES[0];
  assert.equal(exhibitStatus({ biz: [], techDone: [], facilities: {} }, altair), "locked");
  const late = JSON.parse(readFileSync(new URL("../fixtures/saves.json", import.meta.url), "utf8")).late;
  assert.equal(exhibitStatus({ ...late, techDone: [] }, altair), "seen");
});

test("old saves that researched or were researching a 1970s supply still load", () => {
  assert.deepEqual(readTechDone(["pwr-switch", "pwr-altair", "pwr-holt", "pwr-trs80"]), ["pwr-switch"]);
  assert.equal(readTechJob({ id: "pwr-holt", progressMs: 5000 }), null);
  assert.deepEqual(readTechQueue(["pwr-trs80", "pwr-at"]), ["pwr-at"]);
});
