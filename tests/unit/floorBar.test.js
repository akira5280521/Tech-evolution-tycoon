// The HQ floor bar (Dec 9, 2026): every floor's link and which floor each
// screen lights.
import { test } from "node:test";
import assert from "node:assert/strict";
import { floorForPath, floorLinks } from "../../src/lib/hqNav.js";
import { HQ_DIRECTORY } from "../../src/lib/hqFloors.js";

test("the bar reads HQ, then 5F down to B2, without the lobby picture", () => {
  assert.deepEqual(floorLinks().map((f) => f.label), ["HQ", "5F", "4F", "3F", "2F", "1F", "B1", "B2"]);
  for (const f of floorLinks()) assert.ok(f.to.startsWith("/"), f.id);
  const labels = new Set(HQ_DIRECTORY.map((f) => f.floor));
  for (const f of floorLinks().slice(1)) assert.ok(labels.has(f.label), f.label);
});

test("each department screen lights its own floor", () => {
  const cases = {
    "/rigs": "hq", "/": "game", "/boost": "boost", "/board": "boost",
    "/facilities/servers": "plants", "/facilities/mine": "plants", "/facilities/cluster": "plants",
    "/facilities/bench": "bench", "/garage": "bench", "/research": "rd", "/tech": "rd",
    "/progress": "progress", "/runs": "progress", "/badges": "progress", "/museum": "progress",
    "/warehouse": "storage", "/more": null, "/settings": null, "/rigs/": "hq",
  };
  for (const [path, floor] of Object.entries(cases)) assert.equal(floorForPath(path), floor, path);
});
