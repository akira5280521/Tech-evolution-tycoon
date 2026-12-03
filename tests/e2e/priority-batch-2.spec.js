// Priority batch 2 (Dec 3, 2026): the bench's ROOM STATUS gives era-true,
// possible memory advice; HQ floors and their pages show the approved 1970s
// room art; Z80/8080 cards name the board; perks cost by year.
import { test, expect } from "@playwright/test";
import { expectClean, open, tipsOff } from "./helpers.js";
import { BUSINESSES } from "../../src/lib/gameConfig.js";
import { RESEARCH } from "../../src/lib/research.js";

const far = Date.now() + 9e9;
const quiet = { lastSeen: Date.now(), nextWindfallAt: far, nextDilemmaAt: far, nextBubbleAt: far, nextShortageAt: far };
const at = (era, bench = {}, over = {}) => ({
  version: 19, cash: 1e12, lifetime: 1e12, investors: 0, sawPit: true, starterGranted: true, hubSeen: true,
  tutorial: { seen: [], tips: [], tipsOff: true, done: true, skipped: false, replay: false },
  data: 1e6, techDone: RESEARCH.filter((r) => !r.soon).map((r) => r.id),
  biz: BUSINESSES.map((b, i) => ({ id: b.id, owned: i <= BUSINESSES.findIndex((x) => x.id === era) ? 8 : 0, manager: true, running: false, progress: 0 })),
  facilities: { servers: {}, bench, mine: {}, cluster: {} },
  ...quiet, ...over,
});

test("a full 1977 board's memory alert says swap, in chips, and never 'sticks'", async ({ page }) => {
  const seen = await open(page, "/facilities/bench", at("homepc", { "b-trs80": 1, "c-z80": 1, "m-4027": 2 }));
  const alert = page.locator("[data-room-status='bench'] [data-status-bar='memory'] [data-status-alert]");
  await expect(alert).toContainText("Memory short: all 2 slots are full; swap the 4 KB of 4027 chips for");
  await expect(alert).not.toContainText(/sticks/i);
  expectClean(seen);
});

test("a board too small for its CPU names the limit, not an upgrade", async ({ page }) => {
  const seen = await open(page, "/facilities/bench", at("laptops", { "b-deskpro": 1, "c-386": 1, "m-41256": 4 }));
  const alert = page.locator("[data-room-status='bench'] [data-status-bar='memory'] [data-status-alert]");
  await expect(alert).toContainText("Memory limited: the Compass Deskpro 386 board holds 1 MB at most");
  expectClean(seen);
});

test("the Z80 and 8080 cards name the board that fits", async ({ page }) => {
  const seen = await open(page, "/facilities/bench", at("homepc"));
  await tipsOff(page);
  await expect(page.locator("[data-part='c-z80'] [data-fits-board]")).toHaveText("Fits the Radio Shed Model I board.");
  await expect(page.locator("[data-part='c-8080'] [data-fits-board]")).toContainText("Fits the IMSANE 8080 or Mighty Systems Altair 8800 board");
  expectClean(seen);
});

test("HQ floors and the Boost, R&D and Progress pages show the approved room art", async ({ page }) => {
  const seen = await open(page, "/rigs", at("homepc"));
  await tipsOff(page);
  for (const floor of ["boost", "rd", "plants", "progress", "game"]) {
    const art = page.locator(`[data-hq-floor='${floor}'] [data-floor-art='${floor}']`);
    await expect(art).toBeVisible();
    expect(await art.evaluate((img) => img.complete && img.naturalWidth)).toBe(360);
  }
  for (const [path, floor] of [["/boost", "boost"], ["/research", "rd"], ["/progress", "progress"]]) {
    await page.goto(path);
    const art = page.locator(`[data-floor-art='${floor}']`);
    await expect(art).toBeVisible();
    expect(await art.evaluate((img) => img.complete && img.naturalWidth)).toBe(360);
  }
  expectClean(seen);
});

test("the GAME tab has no shortcut strip under TECH / SUPPLY", async ({ page }) => {
  const seen = await open(page, "/", at("homepc"));
  await tipsOff(page);
  await expect(page.locator("[data-era-chips]")).toHaveCount(0);
  expectClean(seen);
});

test("a permanent perk shows the year's price and is locked until you have it", async ({ page }) => {
  const seen = await open(page, "/research#specialty", at("homepc", {}, { data: 600 }));
  await tipsOff(page);
  const scale = page.locator("[data-action='scale']");
  await expect(scale).toBeDisabled();
  await expect(page.locator("text=690 R&D").first()).toBeVisible();
  expectClean(seen);
});
