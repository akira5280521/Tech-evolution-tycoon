// 0.0.40 room motion audit (owner, Dec 18, 2026): the facility rooms (servers,
// storage, mine) against the HQ room rules. Every strip holds frame 0 with
// Reduce motion and with Room animations off (the Settings switch, not
// covered for these rooms before); the mine's clock stops while it isn't
// running; the storage room's reels and disks hold too. Shortage cues are
// reported, not tested here: see the PR.
import { test, expect } from "@playwright/test";
import { expectClean, open, tipsOff, PREFS_KEY } from "./helpers.js";
import { BUSINESSES } from "../../src/lib/gameConfig.js";
import { ERA_YEAR } from "../../src/lib/eraYear.js";
import { SAVE_VERSION } from "../../src/lib/gameSave.js";
import { RESEARCH } from "../../src/lib/research.js";

const far = () => Date.now() + 9e9;
const SUPPLY = ["wood", "paper", "copper", "glass", "sand", "silicon", "wafers", "polysilicon", "ofcopper", "hpge", "germanium"];
function throughYear(year) {
  let reached = 0;
  for (let i = 0; i < BUSINESSES.length; i++) {
    reached = Math.max(reached, ERA_YEAR[BUSINESSES[i].id] || 0);
    if (reached >= year) return i;
  }
  return BUSINESSES.length - 1;
}
const roomSave = (year, facilities) => {
  const last = throughYear(year);
  const yr = Math.max(...BUSINESSES.slice(0, last + 1).map((b) => ERA_YEAR[b.id] || 0));
  return {
    version: SAVE_VERSION, cash: 1e15, lifetime: 1e15, investors: 0, lastSeen: Date.now(),
    sawPit: true, starterGranted: true, hubSeen: true, data: 1e6,
    supply: Object.fromEntries(SUPPLY.map((k) => [k, 500])),
    tutorial: { seen: [], tips: [], tipsOff: true, done: true, skipped: false, replay: false, toursReady: true, toursDone: ["tour-servers", "tour-bench", "tour-mine", "tour-cluster"] },
    nextWindfallAt: far(), nextDilemmaAt: far(), nextBubbleAt: far(), nextShortageAt: far(),
    facilities: { servers: {}, bench: {}, mine: {}, cluster: {}, ...facilities },
    techDone: RESEARCH.filter((r) => r.year <= yr && !r.soon).map((r) => r.id),
    biz: BUSINESSES.map((b, i) => ({ id: b.id, owned: i <= last ? 30 : 0, manager: i <= last, running: false, progress: 0 })),
  };
};

const MINE = { "rack-t12": 1, alder6990: 2, artix5870: 1, raster3060: 3, raster3090: 3, raster4090: 3, psu1600: 10, liquid: 10, ddr4_16: 1 };
const MINE_NO_POWER = { "rack-t12": 1, raster3090: 3, ddr4_16: 1 };
// Powered and cooled (Dec 18, 2026): an unpowered room now holds still and
// pulses amber instead (servers-shortage.spec.js).
const SERVERS_1979 = { cray1: 1, ups: 1, freon: 2, disk3380: 2 };
const SERVERS_2012 = { xc30: 1, rack1: 1, rack4: 1, calx: 1, psu1200: 4, liquid: 4, ups: 3, chiller: 4 };
const STORAGE = { tab601: 1, tape: 3, ramac: 2, pack2311: 4, pack3330: 3, disk3380: 4 };

const OFF = { extra: { [PREFS_KEY]: JSON.stringify({ roomAnim: false }) } };

// Every strip frame and every light in a room, as one string.
const snapshot = (room) => room.evaluate((el) => [
  ...[...el.querySelectorAll("[data-strip-frame]")].map((n) => n.getAttribute("data-strip-frame")),
  ...[...el.querySelectorAll("[data-led-lit]")].map((n) => n.dataset.ledLit),
].join(","));

async function distinct(page, room, ms = 2200, every = 90) {
  const seen = new Set();
  for (let t = 0; t < ms; t += every) {
    seen.add(await snapshot(room));
    await page.waitForTimeout(every);
  }
  return seen;
}

const allZero = (room) => room.evaluate((el) => [...el.querySelectorAll("[data-strip-frame]")].every((n) => n.getAttribute("data-strip-frame") === "0"));

const ROOMS = [
  ["servers 1979 (Cray lights)", "/facilities/servers", () => roomSave(1979, { servers: SERVERS_1979 }), "[data-facility-room='servers']"],
  ["servers 2012 (racks)", "/facilities/servers", () => roomSave(2012, { servers: SERVERS_2012 }), "[data-facility-room='servers']"],
  ["mine (fans)", "/facilities/mine", () => roomSave(2021, { mine: MINE }), "[data-facility-room='mine']"],
];

for (const [name, path, save, sel] of ROOMS) {
  test(`${name}: moves normally`, async ({ page }) => {
    const seen = await open(page, path, save());
    await tipsOff(page);
    const room = page.locator(sel).first();
    await room.scrollIntoViewIfNeeded();
    expect((await distinct(page, room)).size).toBeGreaterThan(1);
    expectClean(seen);
  });
  for (const [how, opts, prep] of [["Reduce motion", undefined, (p) => p.emulateMedia({ reducedMotion: "reduce" })], ["Room animations off", OFF, async () => {}]]) {
    test(`${name}: ${how} holds every strip on frame 0 and every light still`, async ({ page }) => {
      await prep(page);
      const seen = await open(page, path, save(), opts);
      await tipsOff(page);
      const room = page.locator(sel).first();
      await room.scrollIntoViewIfNeeded();
      await page.waitForTimeout(400);
      expect(await allZero(room)).toBe(true);
      expect((await distinct(page, room, 1500)).size).toBe(1);
      expectClean(seen);
    });
  }
}

test("the mine stops while it isn't running (no power): fans hold frame 0, no wall fan", async ({ page }) => {
  const seen = await open(page, "/facilities/mine", roomSave(2021, { mine: MINE_NO_POWER }));
  await tipsOff(page);
  const room = page.locator("[data-facility-room='mine']").first();
  await room.scrollIntoViewIfNeeded();
  await page.waitForTimeout(400);
  expect(await allZero(room)).toBe(true);
  expect((await distinct(page, room, 1500)).size).toBe(1);
  expectClean(seen);
});

for (const [how, opts, prep] of [["Reduce motion", undefined, (p) => p.emulateMedia({ reducedMotion: "reduce" })], ["Room animations off", OFF, async () => {}]]) {
  test(`storage room: ${how} holds the reels, packs and disks on frame 0`, async ({ page }) => {
    await prep(page);
    const seen = await open(page, "/facilities/servers", roomSave(1979, { servers: STORAGE }), opts);
    await tipsOff(page);
    await page.locator("[data-sub-tab='storage']").click();
    const room = page.locator("[data-storage-room]");
    await expect(room).toBeVisible();
    await page.waitForTimeout(400);
    expect(await allZero(room)).toBe(true);
    expect((await distinct(page, room, 1500)).size).toBe(1);
    expectClean(seen);
  });
}

test("storage room: the reels and packs move normally", async ({ page }) => {
  const seen = await open(page, "/facilities/servers", roomSave(1979, { servers: STORAGE }));
  await tipsOff(page);
  await page.locator("[data-sub-tab='storage']").click();
  const room = page.locator("[data-storage-room]");
  await expect(room).toBeVisible();
  expect((await distinct(page, room)).size).toBeGreaterThan(1);
  expectClean(seen);
});
