// Dec 16, 2026 fix PR: the HQ floor bar only on HQ floor screens, the
// MPU-401 on the SOUND research tab, the three 1970s supplies as Museum-only
// exhibits, and bench tabs listing every reached part oldest first.
import { test, expect } from "@playwright/test";
import { SAVES, expectClean, open, tipsOff } from "./helpers.js";

test("MORE > SETTINGS and HOW TO PLAY have no floor bar; floor screens keep it", async ({ page }) => {
  test.setTimeout(120_000);
  const seen = await open(page, "/more#settings", "late");
  await tipsOff(page);
  await expect(page.locator("[data-back]")).toBeVisible();
  await expect(page.locator("[data-floor-bar]")).toHaveCount(0);
  await page.goto("/more#howto");
  await page.locator("nav[aria-label='Main navigation']").waitFor();
  await page.waitForTimeout(500);
  await expect(page.locator("[data-back]")).toBeVisible();
  await expect(page.locator("[data-floor-bar]")).toHaveCount(0);
  await page.goto("/settings");
  await page.locator("nav[aria-label='Main navigation']").waitFor();
  await page.waitForTimeout(500);
  await expect(page.locator("[data-floor-bar]")).toHaveCount(0);
  for (const path of ["/boost", "/research", "/progress", "/warehouse", "/facilities/bench", "/facilities/servers"]) {
    await page.goto(path);
    await page.locator("nav[aria-label='Main navigation']").waitFor();
    await expect(page.locator("[data-floor-bar]"), path).toHaveCount(1);
  }
  // HQ itself never shows the bar (the HQ check stays).
  await page.goto("/rigs");
  await page.locator("nav[aria-label='Main navigation']").waitFor();
  await expect(page.locator("[data-floor-bar]")).toHaveCount(0);
  expectClean(seen);
});

test("the MPU-401 is on the SOUND research tab, not BOARDS", async ({ page }) => {
  const seen = await open(page, "/research#tech-add-mpu401", { ...SAVES.late, lastSeen: Date.now() });
  await tipsOff(page);
  await expect(page.locator("[data-research-item='add-mpu401']")).toBeVisible();
  await expect(page.locator("[data-research-tab='sound']")).toHaveAttribute("aria-selected", "true");
  expectClean(seen);
});

test("the 1970s supplies are Museum-only exhibits in POWER SUPPLIES, not POWER research", async ({ page }) => {
  const seen = await open(page, "/progress#museum", { ...SAVES.late, lastSeen: Date.now() });
  await tipsOff(page);
  await expect(page.locator("[data-hw-museum]")).toBeVisible();
  await page.click("[data-wing='parts']");
  await page.click("[data-room='power']");
  for (const id of ["pwr-altair", "pwr-holt", "pwr-trs80"]) {
    await expect(page.locator("[data-museum-grid] [data-exhibit='" + id + "']")).toHaveCount(1);
  }
  await page.goto("/research#tech-power");
  await page.locator("nav[aria-label='Main navigation']").waitFor();
  await page.waitForTimeout(500);
  for (const id of ["pwr-altair", "pwr-holt", "pwr-trs80"]) {
    await expect(page.locator("[data-research-item='" + id + "']")).toHaveCount(0);
  }
  expectClean(seen);
});

test("a bench tab lists every reached part, oldest first, with no SHOW OLDER", async ({ page }) => {
  const seen = await open(page, "/facilities/bench", { ...SAVES.late, lastSeen: Date.now() });
  await tipsOff(page);
  const bench = page.locator("[data-facility='bench']");
  await bench.locator("[data-bench-tab='cpu']").click();
  await expect(bench.locator("[data-action='bench-show-all']")).toHaveCount(0);
  const ids = await bench.locator("[data-part]").evaluateAll((els) => els.map((e) => e.getAttribute("data-part")));
  expect(ids.length).toBeGreaterThan(6);
  const { PARTS } = await import("../../src/lib/facilities.js");
  const years = ids.map((id) => PARTS.find((p) => p.id === id)?.year);
  for (let i = 1; i < years.length; i++) expect(years[i]).toBeGreaterThanOrEqual(years[i - 1]);
  expect(years[0]).toBeLessThanOrEqual(1975);
  expectClean(seen);
});
