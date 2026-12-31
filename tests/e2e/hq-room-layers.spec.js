// Layered HQ rooms (owner, Dec 7, 2026): B2 fills in four tiers with the
// warehouse, and 1F swaps to a roaring kiln while a refining batch runs.
import { test, expect } from "@playwright/test";
import { HISTORY_CARDS } from "../../src/lib/history.js";
import { generationCards } from "../../src/lib/generations.js";
import { archiveSummary } from "../../src/lib/archiveRoom.js";
import { expectClean, open, tipsOff } from "./helpers.js";
import { BUSINESSES } from "../../src/lib/gameConfig.js";
import { RESEARCH } from "../../src/lib/research.js";

const far = Date.now() + 9e9;
const at = (era, over = {}) => ({
  version: 19, cash: 1e12, lifetime: 1e12, investors: 0, sawPit: true, starterGranted: true, hubSeen: true,
  tutorial: { seen: [], tips: [], tipsOff: true, done: true, skipped: false, replay: false },
  data: 1e6, techDone: RESEARCH.filter((r) => !r.soon).map((r) => r.id),
  biz: BUSINESSES.map((b, i) => ({ id: b.id, owned: i <= BUSINESSES.findIndex((x) => x.id === era) ? 8 : 0, manager: false, running: false, progress: 0 })),
  facilities: { servers: {}, bench: {}, mine: {}, cluster: {} },
  lastSeen: Date.now(), nextWindfallAt: far, nextDilemmaAt: far, nextBubbleAt: far, nextShortageAt: far,
  ...over,
});

const loaded = (loc) => loc.evaluateAll((imgs) => imgs.every((i) => i.complete && i.naturalWidth > 0));

test("an empty warehouse shows B2 at tier 0: bare racks, the cat and the clipboard worker", async ({ page }) => {
  const seen = await open(page, "/rigs", at("tubes", { supply: {} }));
  await tipsOff(page);
  const room = page.locator("[data-hq-floor='storage'] [data-room-layers='b2']");
  await expect(room).toHaveAttribute("data-fill-tier", "0");
  await expect(room.locator("[data-room-layer='worker']")).toHaveCount(1);
  await expect(room.locator("[data-room-layer='cat-crate']")).toHaveCount(1);
  await expect(room.locator("[data-room-layer^='shelf-']")).toHaveCount(0);
  await expect(room.locator("[data-floor-art='storage']")).toBeVisible();
  await expect.poll(() => loaded(room.locator("img"))).toBe(true);
  expectClean(seen);
});

test("a full warehouse shows B2 at tier 3 with every bay stocked and the overflow", async ({ page }) => {
  const full = Object.fromEntries(["wood", "paper", "sand", "copper", "glass", "filament"].map((k) => [k, 1e30]));
  const seen = await open(page, "/rigs", at("tubes", { supply: full }));
  await tipsOff(page);
  const room = page.locator("[data-room-layers='b2']");
  await expect(room).toHaveAttribute("data-fill-tier", "3");
  for (const n of ["shelf-low", "shelf-mid", "shelf-top", "bay-floor", "overflow", "forklift-full", "cage-stock-3", "forklift-beacon"]) {
    await expect(room.locator(`[data-room-layer='${n}']`)).toHaveCount(1);
  }
  await expect(room.locator("[data-room-layer='forklift'], [data-room-layer='forklift-double']")).toHaveCount(0);
  expectClean(seen);
});

test("1F swaps to the roaring kiln and firelit worker while a batch refines", async ({ page }) => {
  const seen = await open(page, "/rigs", at("cpu", { supply: { copper: 5000 }, refineJob: { id: "ofcopper", amount: 100, startedAt: Date.now(), readyAt: far } }));
  await tipsOff(page);
  const room = page.locator("[data-hq-floor='game'] [data-room-layers='1f']");
  await expect(room).toHaveAttribute("data-refining", "1");
  for (const n of ["firebox-hot", "moulds-glow", "firelight", "worker-firelit"]) await expect(room.locator(`[data-room-layer='${n}']`)).toHaveCount(1);
  await expect(room.locator("[data-room-layer='firebox-cold'], [data-room-layer='worker']")).toHaveCount(0);
  await expect.poll(() => loaded(room.locator("img"))).toBe(true);
  expectClean(seen);
});

test("1F is cold with no batch running, and the room strip keeps the old card height", async ({ page }) => {
  const seen = await open(page, "/rigs", at("cpu", { supply: {} }));
  await tipsOff(page);
  const room = page.locator("[data-room-layers='1f']");
  await expect(room).toHaveAttribute("data-refining", "0");
  await expect(room.locator("[data-room-layer='firebox-cold']")).toHaveCount(1);
  const box = await room.boundingBox();
  expect(Math.round(box.height)).toBe(96);
  // the shell fills the strip's width, like the single pictures (object-cover)
  const shell = await room.locator("[data-floor-art='game']").boundingBox();
  expect(Math.abs(shell.width - box.width)).toBeLessThan(5);
  expectClean(seen);
});

// Motion pass (Dec 17, 2026): strips on the room clock, still when it must be.
const frames = async (loc, ms = 3000) => {
  const seen = new Set();
  const end = Date.now() + ms;
  while (Date.now() < end) {
    seen.add(await loc.getAttribute("data-strip-frame"));
    await loc.page().waitForTimeout(120);
  }
  return seen;
};
const refining = (over = {}) => at("cpu", { supply: { copper: 5000 }, refineJob: { id: "ofcopper", amount: 100, startedAt: Date.now(), readyAt: far }, ...over });

test("1F moves only while a batch runs: fire, firelight, moulds and the stoking worker", async ({ page }) => {
  const seen = await open(page, "/rigs", refining());
  await tipsOff(page);
  const room = page.locator("[data-room-layers='1f']");
  await room.scrollIntoViewIfNeeded();
  await expect(room).toHaveAttribute("data-room-moving", "1");
  expect((await frames(room.locator("[data-room-layer='firebox-hot']"))).size).toBeGreaterThan(1);
  expect((await frames(room.locator("[data-room-layer='worker-firelit']"), 4000)).size).toBeGreaterThan(1);
  expectClean(seen);
});

test("1F is cold and still once a batch is past its finish time", async ({ page }) => {
  const seen = await open(page, "/rigs", refining({ refineJob: { id: "ofcopper", amount: 100, startedAt: Date.now() - 60_000, readyAt: Date.now() - 1000 } }));
  await tipsOff(page);
  const room = page.locator("[data-room-layers='1f']");
  await expect(room).toHaveAttribute("data-refining", "0");
  await expect(room).toHaveAttribute("data-room-moving", "0");
  await expect(room.locator("[data-strip-frame]")).toHaveCount(0);
  expectClean(seen);
});

test("B2: the forklift lamp blinks only while loaded; the cat and worker are strips", async ({ page }) => {
  const seen = await open(page, "/rigs", at("tubes", { supply: Object.fromEntries(["wood", "paper", "sand", "copper", "glass", "filament"].map((k) => [k, 1e30])) }));
  await tipsOff(page);
  const room = page.locator("[data-room-layers='b2']");
  await room.scrollIntoViewIfNeeded();
  expect((await frames(room.locator("[data-room-layer='forklift-beacon']"), 2500)).size).toBe(2);
  await expect(room.locator("[data-room-layer='cat-crate'][data-strip-frame]")).toHaveCount(1);
  await expect(room.locator("[data-room-layer='worker'][data-strip-frame]")).toHaveCount(1);
  expectClean(seen);
});

for (const how of ["reduced motion", "Room animations off"]) {
  test(`${how} holds every HQ strip on frame 0 (the still picture)`, async ({ page }) => {
    if (how === "reduced motion") await page.emulateMedia({ reducedMotion: "reduce" });
    const opts = how === "reduced motion" ? undefined : { extra: { "pc-tycoon-prefs-v1": JSON.stringify({ roomAnim: false }) } };
    const seen = await open(page, "/rigs", refining(), opts);
    await tipsOff(page);
    const fire = page.locator("[data-room-layers='1f'] [data-room-layer='firebox-hot']");
    await fire.scrollIntoViewIfNeeded();
    expect([...(await frames(fire, 2000))]).toEqual(["0"]);
    expectClean(seen);
  });
}

const servers = (era, fac) => at(era, { supply: {}, facilities: { servers: fac, bench: {}, mine: {}, cluster: {} } });

test("4F starts with the punch-card room: two tabulators on the bench, lamps green", async ({ page }) => {
  const seen = await open(page, "/rigs", servers("tubes", { tab601: 2 }));
  await tipsOff(page);
  const room = page.locator("[data-hq-floor='plants'] [data-room-layers='4f']");
  await expect(room).toHaveAttribute("data-machine-family", "tab");
  await expect(room).toHaveAttribute("data-room-state", /tier:2/);
  await expect(room).toHaveAttribute("data-machine-lamps", "green");
  for (const n of ["tab-bench1", "tab-bench2", "tab-bench1-green", "tab-bench2-green", "operator"]) await expect(room.locator(`[data-room-layer='${n}']`)).toHaveCount(1);
  await expect(room.locator("[data-floor-art='plants']")).toBeVisible();
  await expect.poll(() => loaded(room.locator("img"))).toBe(true);
  expectClean(seen);
});

test("4F turns to the machine-room era with its first computer, amber while it has no power", async ({ page }) => {
  const seen = await open(page, "/rigs", servers("mainframes", { tab601: 6, mark1: 1 }));
  await tipsOff(page);
  const room = page.locator("[data-room-layers='4f']");
  await expect(room).toHaveAttribute("data-machine-family", "room");
  await expect(room).toHaveAttribute("data-machine-lamps", "amber");
  await expect(room.locator("[data-room-layer$='-amber']")).toHaveCount(5);
  await expect(room.locator("[data-room-layer='room-b2']")).toHaveCount(1);
  await expect(room.locator("[data-room-layer^='tab-']")).toHaveCount(0);
  expectClean(seen);
});

test("a full rack-era 4F fills every bay and keeps the card height", async ({ page }) => {
  const seen = await open(page, "/rigs", servers("cloud", { tab601: 6, towerT4: 4 }));
  await tipsOff(page);
  const room = page.locator("[data-room-layers='4f']");
  await expect(room).toHaveAttribute("data-machine-family", "rack");
  await expect(room).toHaveAttribute("data-room-state", /tier:4/);
  for (const b of ["bench1", "bench2", "b1", "b2", "b3", "b4", "b5", "b6"]) await expect(room.locator(`[data-room-layer='rack-${b}']`)).toHaveCount(1);
  await expect(room.locator("[data-room-layer='cables-high']")).toHaveCount(1);
  expect(Math.round((await room.boundingBox()).height)).toBe(96);
  expectClean(seen);
});

// 4F motion (Dec 17, 2026): lamps work while green, pulse while amber, and
// hold frame 0 for reduced motion or Room animations off.
async function fourFrames(page, sel, ms = 3000) {
  const loc = page.locator(`[data-room-layers='4f'] ${sel}`).first();
  await loc.scrollIntoViewIfNeeded();
  return frames(loc, ms);
}

test("4F green: the tabulators' lamps work through their patterns", async ({ page }) => {
  const seen = await open(page, "/rigs", servers("tubes", { tab601: 2 }));
  await tipsOff(page);
  await expect(page.locator("[data-room-layers='4f']")).toHaveAttribute("data-room-moving", "1");
  expect((await fourFrames(page, "[data-room-layer='tab-bench1-green']")).size).toBeGreaterThan(2);
  expectClean(seen);
});

test("4F amber: a machine short of power pulses its lamps", async ({ page }) => {
  const seen = await open(page, "/rigs", servers("mainframes", { tab601: 6, mark1: 1 }));
  await tipsOff(page);
  expect([...(await fourFrames(page, "[data-room-layer$='-amber']", 3500))].sort()).toEqual(["0", "1"]);
  expectClean(seen);
});

for (const how of ["reduced motion", "Room animations off"]) {
  test(`4F: ${how} holds the lamps on frame 0`, async ({ page }) => {
    if (how === "reduced motion") await page.emulateMedia({ reducedMotion: "reduce" });
    const opts = how === "reduced motion" ? undefined : { extra: { "pc-tycoon-prefs-v1": JSON.stringify({ roomAnim: false }) } };
    const seen = await open(page, "/rigs", servers("tubes", { tab601: 2 }), opts);
    await tipsOff(page);
    expect([...(await fourFrames(page, "[data-room-layer='tab-bench1-green']", 2000))]).toEqual(["0"]);
    expectClean(seen);
  });
}

// B1 Archives & Museum (Dec 18, 2026): boxes by share collected, a lamp per
// completed decade, the archivist's reader only while something waits.
const everything = () => ({
  ...at(BUSINESSES[BUSINESSES.length - 1].id),
  museum: [...HISTORY_CARDS, ...generationCards()].map((c) => c.id),
});
const seenAll = (save) => {
  const a = archiveSummary(save);
  return { extra: { "pc-tycoon-prefs-v1": JSON.stringify({ museumViewed: a.foundExhibits, archiveSeen: a.cardCount }) } };
};

test("B1 with everything collected and seen: three box stacks, all ten lamps, no reader", async ({ page }) => {
  const save = everything();
  const seen = await open(page, "/rigs", save, seenAll(save));
  await tipsOff(page);
  const room = page.locator("[data-hq-floor='progress'] [data-room-layers='b1']");
  await room.scrollIntoViewIfNeeded();
  await expect(room).toHaveAttribute("data-room-state", /tier:3/);
  await expect(room).toHaveAttribute("data-archive-waiting", "0");
  for (const n of ["boxes-1", "boxes-2", "boxes-3"]) await expect(room.locator(`[data-room-layer='${n}']`)).toHaveCount(1);
  // Dec 31, 2026: each lit lamp has its flicker strip, and the cat moves
  await expect(room.locator("[data-room-layer^='lamp-']:not([data-room-layer$='-flicker'])")).toHaveCount(10);
  await expect(room.locator("[data-room-layer$='-flicker']")).toHaveCount(10);
  await expect(room.locator("[data-room-layer='reader'], [data-room-layer='archivist']")).toHaveCount(0);
  await expect(room).toHaveAttribute("data-room-moving", "1");
  await expect.poll(() => loaded(room.locator("img"))).toBe(true);
  expectClean(seen);
});

test("B1: a new exhibit not yet opened brings the archivist to the reader, and the screen flickers", async ({ page }) => {
  const save = everything();
  const a = archiveSummary(save);
  const opts = { extra: { "pc-tycoon-prefs-v1": JSON.stringify({ museumViewed: a.foundExhibits.slice(1), archiveSeen: a.cardCount }) } };
  const seen = await open(page, "/rigs", save, opts);
  await tipsOff(page);
  const room = page.locator("[data-room-layers='b1']");
  await room.scrollIntoViewIfNeeded();
  await expect(room).toHaveAttribute("data-archive-waiting", "1", { timeout: 6000 });
  await expect(room.locator("[data-room-layer='archivist']")).toHaveCount(1);
  expect((await frames(room.locator("[data-room-layer='reader']"), 3000)).size).toBeGreaterThan(1);
  expectClean(seen);
});

test("B1: opening Progress marks new cards seen", async ({ page }) => {
  const save = everything();
  const a = archiveSummary(save);
  const opts = { extra: { "pc-tycoon-prefs-v1": JSON.stringify({ museumViewed: a.foundExhibits, archiveSeen: a.cardCount - 2 }) } };
  const seen = await open(page, "/rigs", save, opts);
  await tipsOff(page);
  await expect(page.locator("[data-room-layers='b1']")).toHaveAttribute("data-archive-waiting", "1", { timeout: 6000 });
  await page.goto("/progress");
  await expect.poll(() => page.evaluate(() => JSON.parse(localStorage.getItem("pc-tycoon-prefs-v1") || "{}").archiveSeen)).toBe(a.cardCount);
  expectClean(seen);
});

test("B1: reduced motion holds the reader on frame 0", async ({ page }) => {
  await page.emulateMedia({ reducedMotion: "reduce" });
  const save = everything();
  const a = archiveSummary(save);
  const opts = { extra: { "pc-tycoon-prefs-v1": JSON.stringify({ museumViewed: [], archiveSeen: a.cardCount }) } };
  const seen = await open(page, "/rigs", save, opts);
  await tipsOff(page);
  const reader = page.locator("[data-room-layers='b1'] [data-room-layer='reader']");
  await expect(reader).toHaveCount(1, { timeout: 6000 });
  expect([...(await frames(reader, 2000))]).toEqual(["0"]);
  expectClean(seen);
});

// 2F R&D Lab (Dec 18, 2026): the lab fills with tech research done and comes
// alive (scopes, lamp, scientist) only while a tech job runs.
const TECH = RESEARCH.filter((r) => !r.soon).map((r) => r.id);
// the longest research, so a late-game lab can't finish it during the test
const LONG = RESEARCH.filter((r) => !r.soon).sort((x, y) => y.durationMs - x.durationMs)[0];
const techJob = { id: LONG.id, progressMs: 0, durationMs: LONG.durationMs };
const lab = (page) => page.locator("[data-hq-floor='rd'] [data-room-layers='2f']");

test("2F idle with all research done: every bench prop, the lamp off, nothing moving", async ({ page }) => {
  const seen = await open(page, "/rigs", at(BUSINESSES[BUSINESSES.length - 1].id, { techDone: TECH }));
  await tipsOff(page);
  const room = lab(page);
  await room.scrollIntoViewIfNeeded();
  await expect(room).toHaveAttribute("data-room-state", /running:0,tier:3/);
  for (const n of ["shelf", "crates", "cabinet", "breadboard", "multimeter", "lamp-off"]) await expect(room.locator(`[data-room-layer='${n}']`)).toHaveCount(1);
  await expect(room.locator("[data-room-layer='scientist'], [data-room-layer^='scope-'], [data-room-layer='lamp-on']")).toHaveCount(0);
  await expect(room).toHaveAttribute("data-room-moving", "0");
  await expect.poll(() => loaded(room.locator("img"))).toBe(true);
  expectClean(seen);
});

test("2F while a tech job runs: traces sweep, the lamp is lit, the scientist works", async ({ page }) => {
  const seen = await open(page, "/rigs", at(BUSINESSES[BUSINESSES.length - 1].id, { techDone: TECH.filter((id) => id !== LONG.id), techJob }));
  await tipsOff(page);
  const room = lab(page);
  await room.scrollIntoViewIfNeeded();
  await expect(room).toHaveAttribute("data-room-state", /running:1/);
  await expect(room.locator("[data-room-layer='lamp-on']")).toHaveCount(1);
  await expect(room.locator("[data-room-layer='scientist']")).toHaveCount(1);
  expect((await frames(room.locator("[data-room-layer='scope-1']"), 2000)).size).toBe(4);
  expectClean(seen);
});

test("2F early with a job: scopes, the terminal typing and the scientist, no tier props yet", async ({ page }) => {
  const seen = await open(page, "/rigs", at("radios", { techDone: [], techJob }));
  await tipsOff(page);
  const room = lab(page);
  await expect(room).toHaveAttribute("data-room-state", /running:1,tier:0/);
  // Dec 31, 2026: the terminal (crt) types while research runs
  await expect(room.locator("[data-room-layer]")).toHaveCount(4);
  await expect(room.locator("[data-room-layer='crt']")).toHaveCount(1);
  expectClean(seen);
});

for (const how of ["reduced motion", "Room animations off"]) {
  test(`2F: ${how} holds the scopes and scientist on frame 0`, async ({ page }) => {
    if (how === "reduced motion") await page.emulateMedia({ reducedMotion: "reduce" });
    const opts = how === "reduced motion" ? undefined : { extra: { "pc-tycoon-prefs-v1": JSON.stringify({ roomAnim: false }) } };
    const seen = await open(page, "/rigs", at("radios", { techDone: [], techJob }), opts);
    await tipsOff(page);
    const scope = lab(page).locator("[data-room-layer='scope-1']");
    await scope.scrollIntoViewIfNeeded();
    expect([...(await frames(scope, 1500))]).toEqual(["0"]);
    expectClean(seen);
  });
}

// 5F Executive Suite (Dec 18, 2026): the banker's lamp off when idle; while a
// boost runs the ticker rolls and the lamp is lit.
const suite = (page) => page.locator("[data-hq-floor='boost'] [data-room-layers='5f']");

test("5F idle: the lamp sits off on the table, nothing moves", async ({ page }) => {
  const seen = await open(page, "/rigs", at("radios"));
  await tipsOff(page);
  const room = suite(page);
  await room.scrollIntoViewIfNeeded();
  await expect(room).toHaveAttribute("data-room-state", "boosting:0");
  await expect(room.locator("[data-room-layer]")).toHaveCount(1);
  await expect(room.locator("[data-room-layer='lamp-off']")).toHaveCount(1);
  await expect(room).toHaveAttribute("data-room-moving", "0");
  await expect.poll(() => loaded(room.locator("img"))).toBe(true);
  expectClean(seen);
});

test("5F during a boost: the ticker rolls and the lamp is lit", async ({ page }) => {
  const seen = await open(page, "/rigs", at("radios", { boostUntil: Date.now() + 3_600_000 }));
  await tipsOff(page);
  const room = suite(page);
  await room.scrollIntoViewIfNeeded();
  await expect(room).toHaveAttribute("data-room-state", "boosting:1");
  for (const n of ["lamp-on", "lamp-pool", "ticker"]) await expect(room.locator(`[data-room-layer='${n}']`)).toHaveCount(1);
  expect((await frames(room.locator("[data-room-layer='ticker']"), 2500)).size).toBeGreaterThan(4);
  expectClean(seen);
});

for (const how of ["reduced motion", "Room animations off"]) {
  test(`5F: ${how} holds the ticker on frame 0`, async ({ page }) => {
    if (how === "reduced motion") await page.emulateMedia({ reducedMotion: "reduce" });
    const opts = how === "reduced motion" ? undefined : { extra: { "pc-tycoon-prefs-v1": JSON.stringify({ roomAnim: false }) } };
    const seen = await open(page, "/rigs", at("radios", { boostUntil: Date.now() + 3_600_000 }), opts);
    await tipsOff(page);
    const ticker = suite(page).locator("[data-room-layer='ticker']");
    await ticker.scrollIntoViewIfNeeded();
    expect([...(await frames(ticker, 1500))]).toEqual(["0"]);
    expectClean(seen);
  });
}
