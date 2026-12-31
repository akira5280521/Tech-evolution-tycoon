// Rows don't leave a word alone on a line (Dec 31, 2026, OnePlus 15):
// challenge cards (NO BOSSES ...) put "Goal: $X this run" and "+10% all
// income, forever" on lines of their own, and STATS keeps every value and
// every "a · b · c" piece whole, at 320/360/412 px and text 100/150%.
import { test, expect } from "@playwright/test";
import { SAVES, expectClean, open, tipsOff } from "./helpers.js";

const zoomText = async (page, scale) => {
  const cdp = await page.context().newCDPSession(page);
  await cdp.send("Page.setFontSizes", { fontSizes: { standard: Math.round(16 * scale), fixed: Math.round(13 * scale) } });
};
// Each kept-whole piece is one line and inside its row; no row overflows.
const whole = (page, rows) => page.locator(rows).evaluateAll((els) => {
  const bad = [];
  for (const row of els) {
    if (row.scrollWidth > row.clientWidth + 1) bad.push(`overflow: ${row.innerText}`);
    for (const piece of row.querySelectorAll(".whitespace-nowrap")) {
      const lh = parseFloat(getComputedStyle(piece).lineHeight) || 24;
      // Chromium may hand back one box per text run on the same line
      // ("Goal: " and "$1.54B"), so count the lines the boxes sit on.
      const lines = new Set([...piece.getClientRects()].map((r) => Math.round(r.top)));
      if (lines.size > 1 || piece.getBoundingClientRect().height > lh * 1.5) bad.push(`split: ${piece.innerText}`);
    }
  }
  return bad;
});

for (const scale of [1, 1.5]) {
  for (const [w, h] of [[320, 640], [360, 640], [412, 915]]) {
    test(`challenge cards and STATS keep their pieces whole at ${w} px, text ${scale * 100}%`, async ({ page }) => {
      await page.setViewportSize({ width: w, height: h });
      const save = { ...SAVES.late, lastSeen: Date.now(), runs: [{ at: Date.now() - 9e6, eraId: "pc", eraName: "Personal Computers", earnings: 4.56e15, lengthMs: 5.4e6, investorsGained: 1234, challenge: "NO BOSSES" }] };
      const seen = await open(page, "/progress#runs", save);
      await tipsOff(page);
      if (scale !== 1) await zoomText(page, scale);
      const goal = page.locator("[data-challenge-goal]");
      await expect(goal.first()).toBeVisible();
      await expect(goal.first()).toContainText("+10% all income, forever");
      await page.waitForTimeout(300);
      expect(await whole(page, "[data-challenge-goal], [data-challenge-progress]")).toEqual([]);
      await goal.first().scrollIntoViewIfNeeded();
      if (scale === 1 && w === 320) await page.screenshot({ path: test.info().outputPath(`challenge-${w}.png`) });
      await page.goto("/progress#stats");
      await expect(page.locator("[data-stats-company]")).toBeVisible();
      await page.waitForTimeout(300);
      expect(await whole(page, "main li, main p.font-term")).toEqual([]);
      expect(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth)).toBe(true);
      if (scale === 1 && w === 320) await page.screenshot({ path: test.info().outputPath(`stats-${w}.png`), fullPage: true });
      expectClean(seen);
    });
  }
}
