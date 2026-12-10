// The HQ floor bar (Dec 9, 2026): one tap to any floor, the current floor
// lit, 3F dimmed until the workbench is built, 48 px buttons that wrap onto
// a second line on narrow phones, so every floor stays on screen.
import { test, expect } from "@playwright/test";
import { expectClean, open, tipsOff } from "./helpers.js";

test("the floor bar lights the current floor and hops between floors in one tap", async ({ page }) => {
  const seen = await open(page, "/research", "late");
  await tipsOff(page);
  const bar = page.locator("[data-floor-bar]");
  await expect(bar.locator("[data-floor-link]")).toHaveText(["HQ", "5F", "4F", "3F", "2F", "1F", "B1", "B2"]);
  await expect(bar.locator("[data-floor-current]")).toHaveAttribute("data-floor-link", "rd");
  await bar.locator("[data-floor-link='storage']").click();
  await expect(page).toHaveURL(/\/warehouse$/);
  await expect(page.locator("[data-floor-bar] [data-floor-current]")).toHaveAttribute("data-floor-link", "storage");
  await page.locator("[data-floor-bar] [data-floor-link='progress']").click();
  await expect(page).toHaveURL(/\/progress/);
  await page.locator("[data-floor-bar] [data-floor-link='hq']").click();
  await expect(page).toHaveURL(/\/rigs$/);
  await expect(page.locator("[data-floor-bar]")).toHaveCount(0);
  expectClean(seen);
});

test("3F is dimmed and not a link before the workbench is built", async ({ page }) => {
  const seen = await open(page, "/research", "early");
  await tipsOff(page);
  const bench = page.locator("[data-floor-bar] [data-floor-link='bench']");
  await expect(bench).toHaveAttribute("data-floor-locked", "");
  await expect(bench).toHaveAttribute("aria-disabled", "true");
  expect(await bench.evaluate((el) => el.tagName)).toBe("SPAN");
  expectClean(seen);
});

for (const [w, h] of [[320, 640], [412, 915]]) {
  test(`floor buttons are 48 px, all on screen, and the page never scrolls sideways at ${w}px`, async ({ page }) => {
    await page.setViewportSize({ width: w, height: h });
    const seen = await open(page, "/warehouse", "late");
    await tipsOff(page);
    const boxes = await page.locator("[data-floor-bar] [data-floor-link]").evaluateAll((els) => els.map((e) => e.getBoundingClientRect()).map((b) => [b.width, b.height]));
    for (const [bw, bh] of boxes) {
      expect(bw).toBeGreaterThanOrEqual(48);
      expect(bh).toBeGreaterThanOrEqual(48);
    }
    expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(w);
    for (const el of await page.locator("[data-floor-bar] [data-floor-link]").all()) await expect(el).toBeInViewport();
    expectClean(seen);
  });
}
