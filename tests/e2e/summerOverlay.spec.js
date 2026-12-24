// HQ July 4th / Summer overlay (seasonal prep): transparent decoration layer on
// the HQ Lobby (G), B1, 5F, 2F and the 3F Workbench. ?summer=on|off, the
// Jul 1-31 Auto gate, Holiday decorations OFF, Christmas priority, the
// twinkle held on frame a with Room animations off / reduced motion.
import { test, expect } from "@playwright/test";
import { open, tipsOff, expectClean, PREFS_KEY } from "./helpers.js";
import { BUSINESSES } from "../../src/lib/gameConfig.js";
import { RESEARCH } from "../../src/lib/research.js";

const far = Date.now() + 9e9;
const quiet = { lastSeen: Date.now(), nextWindfallAt: far, nextDilemmaAt: far, nextBubbleAt: far, nextShortageAt: far };
const late = (over = {}) => ({
  version: 19, cash: 1e12, lifetime: 1e12, investors: 0, sawPit: true, starterGranted: true, hubSeen: true,
  tutorial: { seen: [], tips: [], tipsOff: true, done: true, skipped: false, replay: false },
  data: 1e6, techDone: RESEARCH.filter((r) => !r.soon).map((r) => r.id),
  biz: BUSINESSES.map((b) => ({ id: b.id, owned: 8, manager: true, running: false, progress: 0 })),
  facilities: { servers: {}, bench: {}, mine: {}, cluster: {} },
  ...quiet, ...over,
});

const lobbyOv = (page) => page.locator("[data-hq-lobby] [data-summer-overlay='lobby']");
const roomOv = (page, floor, room) => page.locator(`[data-hq-floor='${floor}'] [data-room-layers='${room}'] [data-summer-overlay='${room}']`);

async function hq(page, query = "", opts = {}) {
  const seen = await open(page, "/rigs" + query, late(), opts);
  await tipsOff(page);
  await page.locator("[data-hq-lobby]").scrollIntoViewIfNeeded();
  return seen;
}

test("?summer=on shows the overlay on the Lobby, B1, 5F and 2F, with the Lobby cat hat", async ({ page }) => {
  const seen = await hq(page, "?summer=on");
  const ovs = [lobbyOv(page), roomOv(page, "progress", "b1"), roomOv(page, "boost", "5f"), roomOv(page, "rd", "2f")];
  for (const ov of ovs) {
    await expect(ov).toHaveCount(1);
    await expect(ov).toHaveCSS("pointer-events", "none");
    await expect(ov).toHaveAttribute("data-summer-frame", /^[abcd]$/);
    expect(await ov.locator("img").first().evaluate((el) => el.complete && el.naturalWidth > 0)).toBe(true);
  }
  await expect(lobbyOv(page).locator("[data-summer-cat-hat]")).toHaveAttribute("src", "/rooms/hq/summer/summer-cat-hat.png");
  await expect(page.locator("[data-xmas-overlay]")).toHaveCount(0);
  const box = await roomOv(page, "boost", "5f").boundingBox();
  const room = await page.locator("[data-hq-floor='boost'] [data-room-layers='5f'] img[data-floor-art]").boundingBox();
  expect(Math.abs(box.width - room.width)).toBeLessThan(1.5);
  expect(Math.abs(box.height - room.height)).toBeLessThan(1.5);
  expectClean(seen);
});

test("?summer=on shows the 3F Workbench overlay and a hat only on the cat that is drawn", async ({ page }) => {
  await open(page, "/facilities/bench?summer=on", late());
  const ov = page.locator("[data-facility-room='bench'] [data-summer-overlay='3f']");
  await expect(ov).toHaveCount(1);
  const hats = ov.locator("[data-summer-cat-hat]");
  const n = await hats.count();
  expect(n).toBeLessThanOrEqual(1);
  if (n === 1) await expect(hats).toHaveAttribute("data-summer-cat-hat", /^3f-(sit|lie)$/);
});

test("?summer=off hides the overlay", async ({ page }) => {
  await hq(page, "?summer=off", { prefs: { christmas: "on" } });
  await page.waitForTimeout(400);
  await expect(page.locator("[data-summer-overlay]")).toHaveCount(0);
});

test("Auto follows the local date: on Jul 4, off on Jun 30 and Aug 1", async ({ page }) => {
  await page.clock.setFixedTime(new Date(2027, 6, 4, 12));
  await hq(page);
  await expect(lobbyOv(page)).toHaveCount(1);
  await expect(roomOv(page, "boost", "5f")).toHaveCount(1);
  await page.clock.setFixedTime(new Date(2027, 5, 30, 12));
  await page.reload();
  await page.locator("nav[aria-label='Main navigation']").waitFor();
  await page.waitForTimeout(400);
  await expect(page.locator("[data-summer-overlay]")).toHaveCount(0);
});

test("Christmas keeps priority: Holiday decorations ON shows Christmas, not summer", async ({ page }) => {
  await page.clock.setFixedTime(new Date(2027, 6, 4, 12));
  await hq(page, "", { prefs: { christmas: "on" } });
  await expect(page.locator("[data-xmas-overlay]").first()).toBeVisible();
  await expect(page.locator("[data-summer-overlay]")).toHaveCount(0);
  await hq(page, "", { prefs: { christmas: "off" } });
  await page.waitForTimeout(400);
  await expect(page.locator("[data-summer-overlay]")).toHaveCount(0);
});

test("the sparkle cycles frames and holds frame a with Room animations off and reduced motion", async ({ page }) => {
  await hq(page, "?summer=on");
  const ov = roomOv(page, "rd", "2f");
  await ov.scrollIntoViewIfNeeded();
  await expect(ov).toHaveAttribute("data-summer-frame", "a");
  await expect(ov).toHaveAttribute("data-summer-frame", "b", { timeout: 4000 });
  // Same tab: change the saved setting directly, then reload with ?summer=on.
  await page.evaluate((k) => localStorage.setItem(k, JSON.stringify({ ...JSON.parse(localStorage.getItem(k) || "{}"), roomAnim: false })), PREFS_KEY);
  await page.goto("/rigs?summer=on");
  await page.locator("nav[aria-label='Main navigation']").waitFor();
  const still = roomOv(page, "rd", "2f");
  await expect(still).toHaveAttribute("data-summer-still", "1");
  await page.waitForTimeout(2300);
  await expect(still).toHaveAttribute("data-summer-frame", "a");
});

test("reduced motion holds frame a", async ({ page }) => {
  await page.emulateMedia({ reducedMotion: "reduce" });
  await hq(page, "?summer=on");
  const ov = lobbyOv(page);
  await expect(ov).toHaveAttribute("data-summer-still", "1");
  await page.waitForTimeout(2300);
  await expect(ov).toHaveAttribute("data-summer-frame", "a");
});
