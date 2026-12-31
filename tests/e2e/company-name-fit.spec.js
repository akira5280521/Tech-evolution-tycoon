// The company name box fits a full 24-character name (Dec 31, 2026:
// "Analog Computing In..." on a OnePlus 15): the text shrinks to fit, down
// to 60% (the owner's floor), and the box stays 48 px tall, on the
// first-launch screen and in Settings. At normal text size it always fits;
// at 150-200% on a 320-360 px phone 60% isn't enough for 24 characters, so
// there the text is at the floor and the rest scrolls inside the box.
import { test, expect } from "@playwright/test";
import { SAVES, expectClean, open, tipsOff } from "./helpers.js";

const NAME = "Analog Computing Industry"; // 25 typed, the box keeps 24
const zoomText = async (page, scale) => {
  const cdp = await page.context().newCDPSession(page);
  await cdp.send("Page.setFontSizes", { fontSizes: { standard: Math.round(16 * scale), fixed: Math.round(13 * scale) } });
};
const fits = (input) => input.evaluate((el) => ({ sw: el.scrollWidth, cw: el.clientWidth, h: el.getBoundingClientRect().height, value: el.value }));

for (const scale of [1, 1.5, 2]) {
  for (const [w, h] of [[320, 640], [360, 640], [412, 915]]) {
    test(`a 24-character company name fits at ${w} px, text ${scale * 100}%`, async ({ page }) => {
      await page.setViewportSize({ width: w, height: h });
      // First launch: the name screen.
      const seen = await open(page, "/", null, { askName: true });
      const input = page.locator("[data-company-input]");
      await expect(input).toBeVisible();
      if (scale !== 1) await zoomText(page, scale);
      await input.fill(NAME);
      const base = await page.evaluate(() => parseFloat(getComputedStyle(document.documentElement).fontSize) * 1.25);
      await expect.poll(async () => {
        const f = await fits(input);
        const size = await input.evaluate((el) => parseFloat(getComputedStyle(el).fontSize));
        return f.sw <= f.cw + 1 || size <= base * 0.6 + 0.5;
      }, { timeout: 4000 }).toBe(true);
      const first = await fits(input);
      if (scale === 1 || w >= 412 && scale <= 1.5) expect(first.sw, "fits").toBeLessThanOrEqual(first.cw + 1);
      expect(first.value).toBe(NAME.slice(0, 24));
      expect(first.h).toBe(48);
      if (w !== 412 && scale !== 1.5) await page.screenshot({ path: test.info().outputPath(`company-first-${w}-${scale}.png`), clip: { x: 0, y: 0, width: w, height: 360 } });
      expectClean(seen);
    });
  }
}

test("the Settings name box fits a 24-character name too", async ({ page }) => {
  await page.setViewportSize({ width: 320, height: 640 });
  const seen = await open(page, "/more#settings", { ...SAVES.newrich, lastSeen: Date.now() });
  await tipsOff(page);
  const input = page.locator("[data-company-input]");
  await input.scrollIntoViewIfNeeded();
  await input.fill(NAME);
  await expect.poll(async () => {
    const f = await fits(input);
    return f.sw <= f.cw + 1;
  }, { timeout: 4000 }).toBe(true);
  expect((await fits(input)).h).toBe(48);
  expectClean(seen);
});
