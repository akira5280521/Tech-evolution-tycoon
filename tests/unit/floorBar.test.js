// The HQ floor bar (Dec 9, 2026): every floor's link and which floor each
// screen lights.
import { test } from "node:test";
import assert from "node:assert/strict";
import { floorForPath, floorLinks } from "../../src/lib/hqNav.js";
import { HQ_DIRECTORY } from "../../src/lib/hqFloors.js";

test("the bar reads 5F down to B2, without HQ (the bottom tab) or the lobby picture", () => {
  assert.deepEqual(floorLinks().map((f) => f.label), ["5F", "4F", "3F", "2F", "1F", "B1", "B2"]);
  assert.ok(!floorLinks().some((f) => f.id === "hq" || f.to === "/rigs"), "HQ has one trigger: the bottom tab");
  for (const f of floorLinks()) assert.ok(f.to.startsWith("/"), f.id);
  const labels = new Set(HQ_DIRECTORY.map((f) => f.floor));
  for (const f of floorLinks()) assert.ok(labels.has(f.label), f.label);
});

test("tutorial and tips point at the HQ bottom tab, not a removed button", async () => {
  const { TUTORIAL_STEPS } = await import("../../src/lib/tutorial.js").catch(() => ({}));
  const src = (await import("node:fs")).readFileSync(new URL("../../src/lib/tips.js", import.meta.url), "utf8")
    + (await import("node:fs")).readFileSync(new URL("../../src/lib/tutorial.js", import.meta.url), "utf8");
  assert.doesNotMatch(src, /data-open-facilities/);
  assert.doesNotMatch(src, /beside BUY AMOUNT/);
  assert.equal((src.match(/\[data-tab="hq"\]/g) || []).length, 4);
  void TUTORIAL_STEPS;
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
