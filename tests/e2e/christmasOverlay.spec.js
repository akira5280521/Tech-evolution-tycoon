// HQ Christmas overlay (Andrew, Dec 21, 2026): a transparent decoration layer
// on the HQ Lobby (G), 2F R&D Lab and B1 Archives & Museum. ?xmas=on|off,
// the Dec 1-31 Auto gate, Settings > DISPLAY > HOLIDAY DECORATIONS, the
// 4-frame twinkle (held on frame a with Room animations off), and the room
// status lamps left as they were.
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

const lobbyOv = (page) => page.locator("[data-hq-lobby] [data-xmas-overlay='lobby']");
const labOv = (page) => page.locator("[data-hq-floor='rd'] [data-room-layers='2f'] [data-xmas-overlay='2f']");
const b1Ov = (page) => page.locator("[data-hq-floor='progress'] [data-room-layers='b1'] [data-xmas-overlay='b1']");

async function hq(page, query = "", opts = {}) {
  const seen = await open(page, "/rigs" + query, late(), opts);
  await tipsOff(page);
  await page.locator("[data-hq-lobby]").scrollIntoViewIfNeeded();
  return seen;
}

async function loaded(img) {
  return img.evaluate((el) => el.complete && el.naturalWidth > 0);
}

test("?xmas=on shows the overlay on the Lobby, 2F and B1, with the Lobby cat Santa hat", async ({ page }) => {
  const seen = await hq(page, "?xmas=on");
  for (const ov of [lobbyOv(page), labOv(page), b1Ov(page)]) {
    await expect(ov).toHaveCount(1);
    await expect(ov).toHaveCSS("pointer-events", "none");
    await expect(ov).toHaveAttribute("data-xmas-frame", /^[abcd]$/);
    expect(await loaded(ov.locator("img").first())).toBe(true);
  }
  const hat = lobbyOv(page).locator("[data-xmas-cat-hat]");
  await expect(hat).toHaveCount(1);
  await expect(hat).toHaveAttribute("src", "/rooms/hq/xmas/xmas-lobby-cat-hat.png");
  expect(await loaded(hat)).toBe(true);
  await expect(labOv(page).locator("img").first()).toHaveAttribute("src", /^\/rooms\/hq\/xmas\/xmas-2f-[abcd]\.png$/);
  // The overlay lines up with the room picture.
  const box = await labOv(page).boundingBox();
  const room = await page.locator("[data-hq-floor='rd'] [data-room-layers='2f'] img[data-floor-art]").boundingBox();
  expect(Math.abs(box.width - room.width)).toBeLessThan(1.5);
  expect(Math.abs(box.height - room.height)).toBeLessThan(1.5);
  expect(Math.abs(box.x - room.x)).toBeLessThan(1.5);
  expect(Math.abs(box.y - room.y)).toBeLessThan(1.5);
  expectClean(seen);
});

test("?xmas=off hides the overlay even when the setting is On", async ({ page }) => {
  await hq(page, "?xmas=off", { prefs: { christmas: "on" } });
  await page.waitForTimeout(400);
  await expect(page.locator("[data-xmas-overlay]")).toHaveCount(0);
});

test("Auto follows the local date: on Dec 15, off on Jul 4", async ({ page }) => {
  await page.clock.setFixedTime(new Date(2026, 11, 15, 12));
  await hq(page);
  await expect(lobbyOv(page)).toHaveCount(1);
  await expect(labOv(page)).toHaveCount(1);
  await expect(b1Ov(page)).toHaveCount(1);
});

test("Auto is off outside December", async ({ page }) => {
  await page.clock.setFixedTime(new Date(2026, 6, 4, 12));
  await hq(page);
  await page.waitForTimeout(400);
  await expect(page.locator("[data-xmas-overlay]")).toHaveCount(0);
});

test("Settings HOLIDAY DECORATIONS: ON shows it out of season, OFF hides it in December", async ({ page }) => {
  await page.clock.setFixedTime(new Date(2026, 6, 4, 12));
  await open(page, "/more#settings", late());
  const group = page.locator("[data-settings-group='display']");
  await expect(group.locator("[data-christmas-pref]")).toHaveCount(3);
  await expect(group.locator("[data-christmas-pref='auto']")).toHaveAttribute("aria-pressed", "true");
  await group.locator("[data-christmas-pref='on']").click();
  await expect(group.locator("[data-christmas-pref='on']")).toHaveAttribute("aria-pressed", "true");
  expect(await page.evaluate((k) => JSON.parse(localStorage.getItem(k)).christmas, PREFS_KEY)).toBe("on");
  await page.goto("/rigs");
  await page.locator("nav[aria-label='Main navigation']").waitFor();
  await expect(lobbyOv(page)).toHaveCount(1);
  await expect(labOv(page)).toHaveCount(1);

  await page.clock.setFixedTime(new Date(2026, 11, 20, 12));
  await page.goto("/more#settings");
  await page.locator("nav[aria-label='Main navigation']").waitFor();
  await group.locator("[data-christmas-pref='off']").click();
  await page.goto("/rigs");
  await page.locator("nav[aria-label='Main navigation']").waitFor();
  await page.waitForTimeout(400);
  await expect(page.locator("[data-xmas-overlay]")).toHaveCount(0);
});

test("the twinkle cycles frames and holds frame a with Room animations off", async ({ page }) => {
  await hq(page, "?xmas=on");
  const ov = labOv(page);
  await ov.scrollIntoViewIfNeeded();
  await expect(ov).toHaveAttribute("data-xmas-frame", "a");
  await expect(ov).not.toHaveAttribute("data-xmas-still", "1");
  await expect(ov).toHaveAttribute("data-xmas-frame", "b", { timeout: 4000 });

  // Same tab: change the saved setting directly, then reload with ?xmas=on.
  await page.evaluate((k) => localStorage.setItem(k, JSON.stringify({ ...JSON.parse(localStorage.getItem(k) || "{}"), roomAnim: false })), PREFS_KEY);
  await page.goto("/rigs?xmas=on");
  await page.locator("nav[aria-label='Main navigation']").waitFor();
  const still = labOv(page);
  await expect(still).toHaveAttribute("data-xmas-still", "1");
  await page.waitForTimeout(2300);
  await expect(still).toHaveAttribute("data-xmas-frame", "a");
});

test("reduced motion holds frame a", async ({ page }) => {
  await page.emulateMedia({ reducedMotion: "reduce" });
  await hq(page, "?xmas=on");
  const ov = lobbyOv(page);
  await expect(ov).toHaveAttribute("data-xmas-still", "1");
  await page.waitForTimeout(2300);
  await expect(ov).toHaveAttribute("data-xmas-frame", "a");
});
