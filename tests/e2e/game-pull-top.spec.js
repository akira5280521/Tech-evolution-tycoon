// GAME stops dead at the top (Dec 15, 2026): dragging down at the top edge
// leaves the page at scrollY 0, adds no "PULL TO REFRESH" gap, and nothing
// on the screen moves. The old pull-to-refresh (0.0.20) is gone.
import { test, expect } from "@playwright/test";
import { expectClean, open, tipsOff } from "./helpers.js";

test.use({ viewport: { width: 412, height: 915 }, hasTouch: true, isMobile: true });

test("dragging down at the top of GAME stops at the top edge", async ({ page }) => {
  const seen = await open(page, "/", "late");
  await tipsOff(page);
  await page.evaluate(() => window.scrollTo(0, 0));
  const hud = page.locator("[data-sticky-hud]").first();
  const before = await hud.boundingBox();
  expect(await page.locator(".game-root").evaluate((el) => getComputedStyle(el).overscrollBehaviorY)).toBe("none");

  // A real touch drag, 200 px down from near the top, through the browser's
  // own input pipeline.
  const cdp = await page.context().newCDPSession(page);
  const x = 200;
  await cdp.send("Input.dispatchTouchEvent", { type: "touchStart", touchPoints: [{ x, y: 300 }] });
  for (let y = 310; y <= 500; y += 10) {
    await cdp.send("Input.dispatchTouchEvent", { type: "touchMove", touchPoints: [{ x, y }] });
    expect(await page.evaluate(() => window.scrollY)).toBe(0);
    await expect(page.getByText(/PULL TO REFRESH|REFRESHING/)).toHaveCount(0);
  }
  const during = await hud.boundingBox();
  await cdp.send("Input.dispatchTouchEvent", { type: "touchEnd", touchPoints: [] });
  await page.waitForTimeout(700);

  expect(await page.evaluate(() => window.scrollY)).toBe(0);
  await expect(page.getByText(/PULL TO REFRESH|REFRESHING/)).toHaveCount(0);
  const after = await hud.boundingBox();
  expect(Math.round(during.y)).toBe(Math.round(before.y));
  expect(Math.round(after.y)).toBe(Math.round(before.y));
  expectClean(seen);
});
