// GAME polish (Dec 17, 2026): era names wrap at the space, manager names in
// the Auto box wrap instead of cutting off, the status bar's income rate is
// never clipped, and working rows with moving parts get small icon motion
// while still chips (Chipwright 4004) stay still.
import { test, expect } from "@playwright/test";
import { expectClean, open, tipsOff } from "./helpers.js";
import { BUSINESSES } from "../../src/lib/gameConfig.js";

const at = BUSINESSES.findIndex((b) => b.id === "cpu");
const save = () => ({
  version: 12,
  cash: 1e12,
  lifetime: 1e12,
  investors: 0,
  lastSeen: Date.now(),
  restartSeen: true,
  sawPit: true,
  starterGranted: true,
  hubSeen: true,
  erasPaid: BUSINESSES.map((b) => b.id),
  biz: BUSINESSES.map((_, i) => ({ owned: i <= at ? 25 : 0, manager: i <= at })),
  tutorial: { seen: [], tips: [], tipsOff: true, done: true },
  nextWindfallAt: Date.now() + 9e9,
  nextDilemmaAt: Date.now() + 9e9,
  nextBubbleAt: Date.now() + 9e9,
  nextShortageAt: Date.now() + 9e9,
});

const fits = (loc) => loc.evaluate((el) => el.scrollWidth <= el.clientWidth + 1);

async function steps(page, id, ms = 4000) {
  const canvas = page.locator(`[data-icon-motion='${id}']`);
  await canvas.scrollIntoViewIfNeeded();
  const seen = new Set();
  const end = Date.now() + ms;
  while (Date.now() < end) {
    seen.add(await canvas.getAttribute("data-step"));
    await page.waitForTimeout(150);
  }
  return seen;
}

test("names and the income rate fit at 360px without odd breaks or clipping", async ({ page }) => {
  await page.setViewportSize({ width: 360, height: 800 });
  const seen = await open(page, "/", save());
  await tipsOff(page);

  // "Relay Computers" wraps at the space: each word sits on one line.
  const words = page.locator("[data-row='relay'] h3.era-name > span");
  await expect(words).toHaveCount(2);
  for (const box of [await words.nth(0).boundingBox(), await words.nth(1).boundingBox()]) {
    expect(box.height).toBeLessThanOrEqual(21);
  }

  // Manager names are whole, not "Keypunch Opera…" / "Minicomputer T…".
  for (const id of ["punchcards", "minis"]) {
    const name = page.locator(`[data-manager-toggle='${id}'] [data-manager-name]`);
    await name.scrollIntoViewIfNeeded();
    await expect(name).toHaveText(BUSINESSES.find((b) => b.id === id).managerName);
    expect(await fits(name)).toBe(true);
  }

  // The rate itself is never cut off; "income" still reads in the bar's text.
  const rate = page.locator("[data-cash-rate]");
  await expect(rate).toContainText("/s income");
  expect(await fits(page.locator("[data-cash-rate-value]"))).toBe(true);
  expectClean(seen);
});

test("working rows with moving parts animate their icon; the 4004 stays still", async ({ page }) => {
  const seen = await open(page, "/", save());
  await tipsOff(page);
  for (const id of ["relay", "minis"]) {
    const got = await steps(page, id);
    got.delete("-1");
    expect(got.size, `${id} steps`).toBeGreaterThanOrEqual(2);
  }
  // Punch Cards has no paper in this save ("making nothing"): it holds still.
  expect([...(await steps(page, "punchcards", 1500))]).toEqual(["-1"]);
  await page.locator("[data-tile='cpu']").scrollIntoViewIfNeeded();
  await expect(page.locator("[data-tile='cpu'] canvas")).toHaveCount(0);
  expectClean(seen);
});

test("reduced motion keeps every icon still", async ({ page }) => {
  await page.emulateMedia({ reducedMotion: "reduce" });
  const seen = await open(page, "/", save());
  await tipsOff(page);
  const got = await steps(page, "relay", 2000);
  expect([...got]).toEqual(["-1"]);
  expectClean(seen);
});
