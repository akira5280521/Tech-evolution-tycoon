// Servers room idle timer and amber shortage cue (owner, Dec 18, 2026;
// lib/roomMotion.js). Running: the room moves as before. Short of power or
// cooling: everything holds frame 0 and the machine lights pulse 4F's amber
// (steady under Reduce motion / Room animations off). Idle, not short: the
// room stands still. Same for the storage tab.
import { test, expect } from "@playwright/test";
import { expectClean, open, tipsOff, PREFS_KEY } from "./helpers.js";
import { BUSINESSES } from "../../src/lib/gameConfig.js";
import { ERA_YEAR } from "../../src/lib/eraYear.js";
import { SAVE_VERSION } from "../../src/lib/gameSave.js";
import { RESEARCH } from "../../src/lib/research.js";

const far = () => Date.now() + 9e9;
function throughYear(year) {
  let reached = 0;
  for (let i = 0; i < BUSINESSES.length; i++) {
    reached = Math.max(reached, ERA_YEAR[BUSINESSES[i].id] || 0);
    if (reached >= year) return i;
  }
  return BUSINESSES.length - 1;
}
const roomSave = (year, servers) => {
  const last = throughYear(year);
  const yr = Math.max(...BUSINESSES.slice(0, last + 1).map((b) => ERA_YEAR[b.id] || 0));
  return {
    version: SAVE_VERSION, cash: 1e15, lifetime: 1e15, investors: 0, lastSeen: Date.now(),
    sawPit: true, starterGranted: true, hubSeen: true, data: 1e6,
    tutorial: { seen: [], tips: [], tipsOff: true, done: true, skipped: false, replay: false, toursReady: true, toursDone: ["tour-servers", "tour-bench", "tour-mine", "tour-cluster"] },
    nextWindfallAt: far(), nextDilemmaAt: far(), nextBubbleAt: far(), nextShortageAt: far(),
    facilities: { servers, bench: {}, mine: {}, cluster: {} },
    techDone: RESEARCH.filter((r) => r.year <= yr && !r.soon).map((r) => r.id),
    biz: BUSINESSES.map((b, i) => ({ id: b.id, owned: i <= last ? 30 : 0, manager: i <= last, running: false, progress: 0 })),
  };
};

const BARE = { cray1: 1 }; // no power, no cooling
const PART_COOLED = { cray1: 1, ups: 1, freon: 1 }; // runs part speed, short of Freon
const POWERED = { cray1: 1, ups: 1, freon: 2, disk3380: 2 };
const STORAGE_SHORT = { tab601: 1, cray1: 1, tape: 3, ramac: 2, pack2311: 4, pack3330: 3, disk3380: 4 };
const STORAGE_OK = { tab601: 1, cray1: 1, ups: 1, freon: 2, tape: 3, ramac: 2, pack2311: 4, pack3330: 3, disk3380: 4 };
const OFF = { extra: { [PREFS_KEY]: JSON.stringify({ roomAnim: false }) } };
const ROOM = "[data-facility-room='servers']";

// The whole moving picture: strip frames, every light and every canvas.
const snapshot = (room) => room.evaluate((el) => {
  let h = 0;
  for (const cv of el.querySelectorAll("canvas")) {
    const s = cv.toDataURL();
    for (let i = 0; i < s.length; i += 7) h = (h * 31 + s.charCodeAt(i)) | 0;
  }
  return [
    ...[...el.querySelectorAll("[data-strip-frame]")].map((n) => n.getAttribute("data-strip-frame")),
    ...[...el.querySelectorAll("[data-led-lit]")].map((n) => n.dataset.ledLit),
    h,
  ].join(",");
});
const strips0 = (room) => room.evaluate((el) => [...el.querySelectorAll("[data-strip-frame]")].every((n) => n.getAttribute("data-strip-frame") === "0"));
const lit = (room) => room.evaluate((el) => [...el.querySelectorAll("[data-led-lit]")].reduce((s, n) => s + Number(n.dataset.ledLit), 0));
const ambers = (room) => room.evaluate((el) => [...el.querySelectorAll("canvas[data-led-lit]")].map((n) => n.dataset.ledAmber));

async function watch(page, room, ms = 2200, every = 80) {
  const snaps = new Set();
  const lits = new Set();
  let strips = true;
  for (let t = 0; t < ms; t += every) {
    snaps.add(await snapshot(room));
    lits.add(await lit(room));
    strips = strips && (await strips0(room));
    await page.waitForTimeout(every);
  }
  return { snaps, lits, strips };
}

async function machineRoom(page, servers, opts) {
  const seen = await open(page, "/facilities/servers", roomSave(1979, servers), opts);
  await tipsOff(page);
  const room = page.locator(ROOM).first();
  await room.scrollIntoViewIfNeeded();
  await page.waitForTimeout(300);
  return { seen, room };
}

test("an unpowered Cray is idle and short: its lights pulse amber, nothing else moves", async ({ page }) => {
  const { seen, room } = await machineRoom(page, BARE);
  await expect(room).toHaveAttribute("data-room-short", "1");
  await expect(room).toHaveAttribute("data-room-running", "0");
  const a = await ambers(room);
  expect(a.length).toBeGreaterThan(0);
  expect(a.every((v) => v === "1")).toBe(true);
  const w = await watch(page, room);
  expect(w.strips).toBe(true);
  expect(w.lits.has(0)).toBe(true); // dim half of the pulse
  expect([...w.lits].some((n) => n > 0)).toBe(true); // bright half
  expectClean(seen);
});

test("a Cray short of Freon runs part speed but still shows amber", async ({ page }) => {
  const { seen, room } = await machineRoom(page, PART_COOLED);
  await expect(room).toHaveAttribute("data-room-short", "1");
  await expect(room).toHaveAttribute("data-room-running", "1");
  expect((await ambers(room)).every((v) => v === "1")).toBe(true);
  expect((await watch(page, room)).strips).toBe(true);
  expectClean(seen);
});

test("a powered, cooled Cray runs as before: own light pattern, no amber", async ({ page }) => {
  const { seen, room } = await machineRoom(page, POWERED);
  await expect(room).toHaveAttribute("data-room-short", "0");
  await expect(room).toHaveAttribute("data-room-running", "1");
  expect((await ambers(room)).every((v) => v === "0")).toBe(true);
  expect((await watch(page, room)).snaps.size).toBeGreaterThan(1);
  expectClean(seen);
});

test("an empty machine room is idle, not short, and stands still", async ({ page }) => {
  const { seen, room } = await machineRoom(page, {});
  await expect(room).toHaveAttribute("data-room-short", "0");
  await expect(room).toHaveAttribute("data-room-running", "0");
  const w = await watch(page, room, 1500);
  expect(w.snaps.size).toBe(1);
  expect(w.strips).toBe(true);
  expectClean(seen);
});

for (const [how, opts, prep] of [["Reduce motion", undefined, (p) => p.emulateMedia({ reducedMotion: "reduce" })], ["Room animations off", OFF, async () => {}]]) {
  test(`${how}: the amber stays lit and steady`, async ({ page }) => {
    await prep(page);
    const { seen, room } = await machineRoom(page, BARE, opts);
    await expect(room).toHaveAttribute("data-room-short", "1");
    expect((await ambers(room)).every((v) => v === "1")).toBe(true);
    const w = await watch(page, room, 1500);
    expect(w.snaps.size).toBe(1);
    expect([...w.lits][0]).toBeGreaterThan(0);
    expect(w.strips).toBe(true);
    expectClean(seen);
  });
}

async function storageRoom(page, servers, opts) {
  const seen = await open(page, "/facilities/servers", roomSave(1979, servers), opts);
  await tipsOff(page);
  await page.locator("[data-sub-tab='storage']").click();
  const room = page.locator("[data-storage-room]");
  await expect(room).toBeVisible();
  await page.waitForTimeout(300);
  return { seen, room };
}

test("storage tab, machines short: reels and packs hold frame 0, drive lights pulse amber", async ({ page }) => {
  const { seen, room } = await storageRoom(page, STORAGE_SHORT);
  await expect(room).toHaveAttribute("data-room-short", "1");
  const a = await ambers(room);
  expect(a.length).toBeGreaterThan(0);
  expect(a.every((v) => v === "1")).toBe(true);
  const w = await watch(page, room);
  expect(w.strips).toBe(true);
  expect(w.lits.has(0)).toBe(true);
  expect([...w.lits].some((n) => n > 0)).toBe(true);
  expectClean(seen);
});

test("storage tab, machines running: reels turn, no amber", async ({ page }) => {
  const { seen, room } = await storageRoom(page, STORAGE_OK);
  await expect(room).toHaveAttribute("data-room-short", "0");
  await expect(room).toHaveAttribute("data-room-running", "1");
  expect((await ambers(room)).every((v) => v === "0")).toBe(true);
  expect((await watch(page, room)).snaps.size).toBeGreaterThan(1);
  expectClean(seen);
});
