// Space Age E1 (Andrew, Dec 20, 2026): the welcome-back sheet reports what the
// Space world made while away, and HQ buys say they are paid from Earth cash.
import { test, expect } from "@playwright/test";
import { expectClean, open, tipsOff } from "./helpers.js";
import { SAVE_VERSION } from "../../src/lib/gameSave.js";
import { MOON_UNIT } from "../../src/lib/moonRocks.js";

const HOURS = 3 * 3600e3;
const save = (extra = {}) => ({
  version: SAVE_VERSION,
  cash: 5e9,
  lifetime: 5e9,
  investors: 50,
  lastSeen: Date.now() - HOURS,
  sawPit: true,
  starterGranted: true,
  hubSeen: true,
  tutorial: { seen: [], tips: [], tipsOff: true, done: true, skipped: false, replay: false, toursReady: true, toursDone: [] },
  singularities: 1,
  biz: [{ owned: 30, manager: true }, { owned: 26, manager: true }, { owned: 12, manager: true }],
  ...extra,
});
const space = (extra = {}) => ({ cash: 1e6, lifetime: MOON_UNIT - 1, biz: [{ id: "rockets", owned: 300, manager: true }], upgrades: {}, upgradeJob: null, paidTo: Date.now() - HOURS, ...extra });

test("Earth on screen: the sheet adds a SPACE block with cash paid and Moon Rocks earned", async ({ page }) => {
  const errs = await open(page, "/", save({ worlds: { space: space() } }));
  const block = page.locator("[data-offline-space]");
  await expect(block).toBeVisible({ timeout: 10000 });
  await expect(page.locator("[data-offline-total]")).toBeVisible();
  await expect(page.locator("[data-offline-space-cash]")).toContainText("+");
  await expect(page.locator("[data-offline-space-rocks]")).toContainText("Moon Rocks earned");
  expect(Number(await block.getAttribute("data-rocks"))).toBeGreaterThanOrEqual(1);
  await expect(page.locator("[data-offline-space-note]")).toHaveText("At half speed, up to your away cap.");
  await page.locator("[data-offline-collect]").click();
  await expect(block).toHaveCount(0);
  expectClean(errs);
});

test("Space on screen: the sheet shows Earth's parked rows and the SPACE block", async ({ page }) => {
  const errs = await open(page, "/", save({
    activeWorld: "space",
    earthPaidTo: Date.now() - HOURS,
    worlds: { space: space() },
  }));
  await expect(page.locator("[data-offline-space]")).toBeVisible({ timeout: 10000 });
  await expect(page.locator("[data-offline-total]")).toBeVisible();
  await expect(page.locator("[data-offline-rows] li").first()).toBeVisible();
  await page.locator("[data-offline-collect]").click();
  expectClean(errs);
});

test("no Space world: no SPACE block", async ({ page }) => {
  const errs = await open(page, "/", save());
  await expect(page.locator("[data-offline-total]")).toBeVisible({ timeout: 10000 });
  await expect(page.locator("[data-offline-space]")).toHaveCount(0);
  expectClean(errs);
});

test("HQ from the Space screen says parts are paid from Earth cash", async ({ page }) => {
  const errs = await open(page, "/facilities/servers", save({ lastSeen: Date.now(), activeWorld: "space", earthPaidTo: Date.now(), worlds: { space: space({ cash: 3, paidTo: Date.now() }) } }));
  await tipsOff(page);
  const note = page.locator("[data-earth-wallet]");
  await expect(note).toBeVisible();
  await expect(note).toContainText("EARTH cash");
  expectClean(errs);
});
