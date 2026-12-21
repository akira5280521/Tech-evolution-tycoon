// Space Age E2 (Andrew, Dec 21, 2026): the two-line Moon Rocks chip, the
// switch toast, the "+$X waiting" cue and the BOOST header in Space.
import { test, expect } from "@playwright/test";
import { expectClean, open, tipsOff } from "./helpers.js";
import { SAVE_VERSION } from "../../src/lib/gameSave.js";

const HOUR = 3600e3;
const save = (extra = {}) => ({
  version: SAVE_VERSION,
  cash: 5e9,
  lifetime: 5e9,
  investors: 50,
  lastSeen: Date.now(),
  sawPit: true,
  starterGranted: true,
  hubSeen: true,
  tutorial: { seen: [], tips: [], tipsOff: true, done: true, skipped: false, replay: false, toursReady: true, toursDone: [] },
  singularities: 1,
  biz: [{ owned: 30, manager: true }, { owned: 26, manager: true }, { owned: 12, manager: true }],
  ...extra,
});
const space = (extra = {}) => ({ cash: 1e6, lifetime: 5e7, biz: [{ id: "rockets", owned: 300, manager: true }], upgrades: {}, upgradeJob: null, paidTo: Date.now(), ...extra });

for (const width of [412, 360, 320]) {
  test(`Moon Rocks chip at ${width} px: two lines, nothing cut off, fixed height`, async ({ page }) => {
    await page.setViewportSize({ width, height: 860 });
    const errs = await open(page, "/", save({ activeWorld: "space", earthPaidTo: Date.now(), worlds: { space: space() } }));
    await tipsOff(page);
    const chip = page.locator("[data-moon-chip]");
    await expect(chip).toBeVisible();
    const next = page.locator("[data-moon-chip-next]");
    await expect(next).toContainText(/^next at .+ earned$/);
    const fits = await next.evaluate((el) => el.scrollWidth <= el.clientWidth + 1 && el.getBoundingClientRect().right <= el.closest("[data-moon-chip]").getBoundingClientRect().right);
    expect(fits).toBe(true);
    const heights = [];
    for (let i = 0; i < 4; i++) {
      heights.push((await chip.boundingBox()).height);
      await page.waitForTimeout(500);
    }
    expect(new Set(heights).size).toBe(1);
    expect(heights[0]).toBeLessThanOrEqual(64);
    expectClean(errs);
  });
}

test("the parked world shows +$X waiting, and the switch toasts what it paid", async ({ page }) => {
  // Loading pays the parked Space world up to now (payParked); from then on
  // its managers' cycles pile up on the parked side.
  const errs = await open(page, "/", save({ worlds: { space: space({ paidTo: Date.now() - 2 * HOUR }) } }));
  await tipsOff(page);
  const cue = page.locator("[data-world='space'] [data-world-waiting]");
  await expect(cue).toContainText(/^\+\$.+ waiting$/, { timeout: 5000 });
  const box = await page.locator("[data-world-toggle]").boundingBox();
  await page.locator("[data-world='space']").click();
  await expect(page.locator("[data-world-toggle]")).toHaveAttribute("data-world-toggle", "space");
  await expect(page.getByText(/^SPACE: \+\$/)).toBeVisible();
  await expect(page.getByText(/^Earned while parked for (a moment|\d+ min), at half speed\.$/)).toBeVisible();
  // Earth is parked now: its side shows an estimate once time passes.
  await expect(page.locator("[data-world='space'] [data-world-waiting]")).toHaveCount(0);
  await expect(page.locator("[data-world='earth'] [data-world-waiting]")).toHaveCount(1);
  expect(Math.round((await page.locator("[data-world-toggle]").boundingBox()).height)).toBe(Math.round(box.height));
  expectClean(errs);
});

test("Earth parked for an hour: ~+$X waiting on EARTH", async ({ page }) => {
  const errs = await open(page, "/", save({ activeWorld: "space", earthPaidTo: Date.now() - HOUR, lastSeen: Date.now(), worlds: { space: space() } }));
  await tipsOff(page);
  await expect(page.locator("[data-world='earth'] [data-world-waiting]")).toContainText(/^~\+\$.+ waiting$/, { timeout: 5000 });
  expectClean(errs);
});

test("BOOST header says Space income on the Space screen, all boosts on Earth", async ({ page }) => {
  const errs = await open(page, "/boost", save({ activeWorld: "space", earthPaidTo: Date.now(), worlds: { space: space() } }));
  await expect(page.locator("[data-boost-total]")).toContainText(/^Space income x[\d.,]+/);
  await page.goto("/");
  await page.locator("[data-world='earth']").click();
  await page.goto("/boost");
  await expect(page.locator("[data-boost-total]")).toContainText(/^All boosts: income x[\d.,]+/);
  expectClean(errs);
});
