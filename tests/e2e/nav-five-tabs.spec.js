// Five-button bottom bar (Dec 11, 2026): GAME, HQ, R&D, BOOST, MORE in one
// row, PROGRESS inside MORE, and RUN ALL beside BUY AMOUNT instead of on a
// row of its own. Checked at 360x800, the narrowest phone we support.
import { test, expect } from "@playwright/test";
import { SAVES, expectClean, open, tipsOff } from "./helpers.js";

const NAV = "nav[aria-label='Main navigation']";

async function boxes(page, selector) {
  return page.locator(selector).evaluateAll((els) =>
    els.map((el) => {
      const r = el.getBoundingClientRect();
      return { id: el.getAttribute("data-tab") || "", x: r.x, y: r.y, w: r.width, h: r.height, right: r.right, bottom: r.bottom };
    }),
  );
}

test.describe("360x800", () => {
  test.use({ viewport: { width: 360, height: 800 } });

  test("five tabs in one row, none clipped or overlapping", async ({ page }) => {
    const seen = await open(page, "/", "late");
    await tipsOff(page);
    const tabs = await boxes(page, `${NAV} [data-tab]`);
    expect(tabs.map((t) => t.id)).toEqual(["game", "hq", "research", "boost", "more"]);
    // One row: every tab has the same top.
    for (const t of tabs) expect(Math.abs(t.y - tabs[0].y), t.id).toBeLessThan(1);
    // Inside the screen, in order, no overlap.
    expect(tabs[0].x).toBeGreaterThanOrEqual(0);
    expect(tabs[tabs.length - 1].right).toBeLessThanOrEqual(360.5);
    for (let i = 1; i < tabs.length; i++) expect(tabs[i].x, tabs[i].id).toBeGreaterThanOrEqual(tabs[i - 1].right - 0.5);
    // Each button keeps a 44 px tap height and a usable width.
    for (const t of tabs) {
      expect(t.h, t.id).toBeGreaterThanOrEqual(44);
      expect(t.w, t.id).toBeGreaterThanOrEqual(60);
    }
    // Labels are whole: no label is cut off inside its button.
    const clipped = await page.locator(`${NAV} [data-tab-label]`).evaluateAll((els) =>
      els.filter((el) => el.scrollWidth > el.clientWidth + 1 || el.scrollHeight > el.clientHeight + 1).map((el) => el.textContent),
    );
    expect(clipped).toEqual([]);
    expectClean(seen);
  });

  test("no Foreman: no RUN ALL, BUY AMOUNT takes the row", async ({ page }) => {
    const seen = await open(page, "/", { ...SAVES.late, foreman: false, lastSeen: Date.now() });
    await tipsOff(page);
    await expect(page.locator("[data-buy-modes]")).toBeVisible();
    await expect(page.locator("[data-run-all]")).toHaveCount(0);
    expectClean(seen);
  });

  test("with the Foreman, RUN ALL sits in the BUY AMOUNT row", async ({ page }) => {
    const seen = await open(page, "/", { ...SAVES.late, foreman: true, lastSeen: Date.now() });
    await tipsOff(page);
    const buy = await page.locator("[data-buy-modes]").boundingBox();
    const run = await page.locator("[data-run-all]").boundingBox();
    expect(buy && run).toBeTruthy();
    // Same row, side by side, both on screen, no overlap.
    expect(Math.abs(run.y - buy.y)).toBeLessThan(1);
    expect(run.x).toBeGreaterThanOrEqual(buy.x + buy.width - 0.5);
    expect(run.x + run.width).toBeLessThanOrEqual(360.5);
    expect(run.height).toBeGreaterThanOrEqual(44);
    // No row of its own above BUY AMOUNT any more.
    const above = await page.locator("[data-run-all]").evaluate((el) => el.parentElement.querySelector("[data-buy-modes]") !== null);
    expect(above).toBe(true);
    expectClean(seen);
  });

  test("PROGRESS opens from MORE and /progress lights MORE", async ({ page }) => {
    const seen = await open(page, "/more", "late");
    await tipsOff(page);
    await page.locator("[data-more-tabs] [data-sub-tab='progress']").click();
    await expect(page).toHaveURL(/\/progress/);
    await expect(page.locator(`${NAV} [data-tab='more']`)).toHaveAttribute("aria-current", "page");
    for (const id of ["runs", "badges", "museum", "stats"]) {
      await expect(page.locator(`[data-sub-tabs='progress'] [data-sub-tab='${id}']`)).toBeVisible();
    }
    // Back to SETTINGS from the same row.
    await page.locator("[data-more-tabs] [data-sub-tab='settings']").click();
    await expect(page).toHaveURL(/\/more#settings/);
    expectClean(seen);
  });
});
