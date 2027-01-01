// UI redesign R1 (Andrew, Dec 22, 2026): the shared chrome on every screen.
// Top bar (hint bulb, EARTH | SPACE, alert badge; the gear went on Jan 1,
// 2027, as MORE > SETTINGS covers it), the 3-column stats bar, the
// renamed bottom bar with its gold active tab, and the status line.
import { test, expect } from "@playwright/test";
import { expectClean, open, tipsOff } from "./helpers.js";

const NAV = "nav[aria-label='Main navigation']";

test("top bar, stats bar and status line show on every main screen", async ({ page }) => {
  const seen = await open(page, "/", "mid");
  await tipsOff(page);
  for (const path of ["/", "/research", "/rigs", "/boost", "/more"]) {
    if (path !== "/") await page.goto(path);
    await expect(page.locator("[data-hud-gear]")).toHaveCount(0);
    await expect(page.locator("[data-hud-top] [data-hint-bulb]")).toBeVisible();
    await expect(page.locator("[data-hud-alert]")).toBeVisible();
    const bar = page.locator("[data-cash-panel]");
    await expect(bar.locator("[data-cash-label]")).toHaveText("EARTH CASH");
    await expect(bar.locator("[data-cash]")).toHaveText(/^\$/);
    await expect(bar.locator("[data-era-progress]")).toHaveText(/^\d{4}s$/);
    await expect(bar.locator("[data-era-name]")).not.toHaveText("");
    await expect(bar.locator("[data-era-name]")).not.toContainText("SILICON BOOM");
    await expect(page.locator(`${NAV} [data-offline-rate]`)).toHaveText(/^Offline earning: \$.+\/hr$/);
  }
  expectClean(seen);
});

// Jan 1, 2027 (Andrew): no gear in the top bar; SETTINGS is reached from
// MORE in the bottom bar, and the top bar gives the room to EARTH | SPACE.
test("no gear: MORE > SETTINGS from the bottom bar; the switch starts right after the bulb", async ({ page }) => {
  const seen = await open(page, "/", "mid");
  await tipsOff(page);
  const [bulb, sw] = await Promise.all([page.locator("[data-hud-top] [data-hint-bulb]").boundingBox(), page.locator("[data-world-toggle]").boundingBox()]);
  expect(bulb.x, "the bulb opens the bar").toBeLessThan(20);
  expect(sw.x - (bulb.x + bulb.width), "the switch right after the bulb").toBeLessThanOrEqual(24);
  await page.locator(`${NAV} [data-tab='more']`).click();
  await page.locator("[data-sub-tabs='more'] [data-sub-tab='settings']").click();
  await expect(page).toHaveURL(/\/more#settings$/);
  await expect(page.locator(`${NAV} [data-tab='more']`)).toHaveAttribute("aria-current", "page");
  expectClean(seen);
});

test("the alert badge counts ready items and goes to the first one", async ({ page }) => {
  const seen = await open(page, "/more", "late");
  await tipsOff(page);
  const badge = page.locator("[data-hud-alert]");
  const n = Number(await badge.getAttribute("data-hud-alert"));
  expect(n).toBeGreaterThan(0);
  await expect(badge.locator("[data-hud-alert-count]")).toHaveText(n > 9 ? "9+" : String(n));
  await badge.click();
  await expect(page).not.toHaveURL(/\/more/);
  expectClean(seen);
});

test("bottom bar: FACTORY, R&D LAB, HQ HUB, UPGRADES, MORE; the active tab is outlined gold", async ({ page }) => {
  const seen = await open(page, "/", "mid");
  await tipsOff(page);
  await expect(page.locator(`${NAV} [data-tab-label]`)).toHaveText(["FACTORY", "R&D LAB", "HQ HUB", "UPGRADES", "MORE"]);
  const active = page.locator(`${NAV} [data-tab='game']`);
  await expect(active).toHaveAttribute("aria-current", "page");
  const ring = await active.evaluate((el) => getComputedStyle(el).boxShadow);
  expect(ring).toContain("inset");
  await expect(page.locator("h1", { hasText: /^(BOOST|R&D)$/ })).toHaveCount(0);
  await page.goto("/boost");
  await expect(page.locator("h1").first()).toHaveText("UPGRADES");
  await page.goto("/research");
  await expect(page.locator("h1").first()).toHaveText("R&D LAB");
  expectClean(seen);
});

for (const width of [412, 360, 320]) {
  test(`chrome at ${width} px: nothing overlaps, the bars keep their height`, async ({ page }) => {
    await page.setViewportSize({ width, height: 860 });
    const seen = await open(page, "/", "late");
    await tipsOff(page);
    const top = await page.locator("[data-hud-top]").boundingBox();
    const bar = await page.locator("[data-cash-panel]").boundingBox();
    expect(top.y + top.height).toBeLessThanOrEqual(bar.y + 1);
    expect(top.x + top.width).toBeLessThanOrEqual(width + 0.5);
    const cols = await page.locator("[data-cash-panel] [data-hud-col]").evaluateAll((els) => els.map((e) => e.getBoundingClientRect()).map((r) => ({ x: r.x, r: r.right })));
    for (let i = 1; i < cols.length; i++) expect(cols[i].x).toBeGreaterThanOrEqual(cols[i - 1].r - 0.5);
    const h = [];
    for (let i = 0; i < 3; i++) {
      h.push(Math.round((await page.locator("[data-cash-panel]").boundingBox()).height));
      await page.waitForTimeout(600);
    }
    expect(new Set(h).size).toBe(1);
    const footer = page.locator(`${NAV} [data-status-footer]`);
    await expect(footer).toBeVisible();
    expect(Math.round((await footer.boundingBox()).height)).toBe(20);
    expectClean(seen);
  });
}
