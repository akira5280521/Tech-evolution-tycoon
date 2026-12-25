// Top-bar labels and bottom tab labels keep every letter at 320, 360 and
// 412 px (UI R2, Dec 25, 2026). Below 340 px the labels drop one font step
// (0.45rem -> 0.4rem top bar, 0.5rem -> 0.45rem tabs); 360 and 412 px keep
// the sizes they had. The ERA month beside its label is not covered here
// (it still clips at 320 px; separate follow-up).
import { test, expect } from "@playwright/test";
import { expectClean, open } from "./helpers.js";

const SIZES = { 320: { hud: 6.4, tab: 7.2 }, 360: { hud: 7.2, tab: 8 }, 412: { hud: 7.2, tab: 8 } };

for (const [w, size] of Object.entries(SIZES)) {
  test(`header and tab labels fit at ${w} px`, async ({ page }) => {
    await page.setViewportSize({ width: Number(w), height: 640 });
    const seen = await open(page, "/", "late");
    await expect(page.locator("[data-tab-label]").first()).toBeVisible();
    const hud = await page.evaluate(() =>
      [...document.querySelectorAll("[data-hud-col] > p:first-child > span")].filter((s) => s.textContent.trim() && !s.hasAttribute("data-calendar-month")).map((s) => {
        const p = s.parentElement.getBoundingClientRect();
        const r = s.getBoundingClientRect();
        return { text: s.textContent, fits: r.left >= p.left - 0.5 && r.right <= p.right + 0.5, px: parseFloat(getComputedStyle(s).fontSize) };
      }),
    );
    const points = hud.find((h) => h.text === "R&D POINTS");
    expect(points, "R&D POINTS label").toBeTruthy();
    for (const h of hud) {
      expect(h.fits, `${h.text} fits its column`).toBe(true);
      expect(h.px).toBeCloseTo(size.hud, 1);
    }
    const tabs = await page.locator("[data-tab-label]").evaluateAll((els) =>
      els.map((e) => ({ text: e.textContent, sw: e.scrollWidth, cw: e.clientWidth, h: e.scrollHeight, ch: e.clientHeight, px: parseFloat(getComputedStyle(e).fontSize) })),
    );
    expect(tabs.map((t) => t.text)).toContain("UPGRADES");
    for (const t of tabs) {
      expect(t.sw, `${t.text} width`).toBeLessThanOrEqual(t.cw);
      expect(t.h, `${t.text} height`).toBeLessThanOrEqual(t.ch);
      expect(t.px).toBeCloseTo(size.tab, 1);
    }
    await page.screenshot({ path: test.info().outputPath(`labels-${w}.png`) });
    expectClean(seen);
  });
}
