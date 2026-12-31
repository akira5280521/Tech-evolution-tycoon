// The HQ floor bar (Dec 9, 2026): one tap to any floor, the current floor
// lit, 3F dimmed until the workbench is built, 48 px buttons that wrap onto
// a second line on narrow phones, so every floor stays on screen.
import { test, expect } from "@playwright/test";
import { SAVES, expectClean, open, tipsOff } from "./helpers.js";

test("the floor bar lights the current floor and hops between floors in one tap", async ({ page }) => {
  const seen = await open(page, "/research", "late");
  await tipsOff(page);
  const bar = page.locator("[data-floor-bar]");
  await expect(bar.locator("[data-floor-link]")).toHaveText(["5F", "4F", "3F", "2F", "1F", "B1", "B2"]);
  await expect(bar.locator("[data-floor-current]")).toHaveAttribute("data-floor-link", "rd");
  await bar.locator("[data-floor-link='storage']").click();
  await expect(page).toHaveURL(/\/warehouse$/);
  await expect(page.locator("[data-floor-bar] [data-floor-current]")).toHaveAttribute("data-floor-link", "storage");
  await page.locator("[data-floor-bar] [data-floor-link='progress']").click();
  await expect(page).toHaveURL(/\/progress/);
  await page.locator("nav[aria-label='Main navigation'] [data-tab='hq']").click();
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
  // Since Dec 30, 2026 (#330) 5F to B2 share one row, as the owner asked, so
  // on a 320 px phone each floor button is about 39 px wide; they stay 48 px
  // tall and at least 36 px wide, and 48 px wide where the row has room.
  test(`floor buttons are 48 px tall, in one row, all on screen, and the page never scrolls sideways at ${w}px`, async ({ page }) => {
    await page.setViewportSize({ width: w, height: h });
    const seen = await open(page, "/warehouse", "late");
    await tipsOff(page);
    const boxes = await page.locator("[data-floor-bar] [data-floor-link]").evaluateAll((els) => els.map((e) => e.getBoundingClientRect()).map((b) => [b.width, b.height, Math.round(b.top)]));
    for (const [bw, bh] of boxes) {
      expect(bw).toBeGreaterThanOrEqual(w >= 412 ? 48 : 36);
      expect(bh).toBeGreaterThanOrEqual(48);
    }
    expect(new Set(boxes.map((b) => b[2])).size, "one row").toBe(1);
    expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(w);
    for (const el of await page.locator("[data-floor-bar] [data-floor-link]").all()) await expect(el).toBeInViewport();
    expectClean(seen);
  });
}

// One trigger per destination (Dec 10, 2026): HQ is reached only by the HQ
// bottom tab, on GAME and on every department screen; the HQ button beside
// BUY AMOUNT and the HQ chip in the floor bar are gone.
test("GAME and every department screen have exactly one way to HQ: the bottom tab", async ({ page }) => {
  test.setTimeout(120_000);
  const seen = await open(page, "/", "late");
  await tipsOff(page);
  for (const path of ["/", "/research", "/boost", "/progress", "/warehouse", "/facilities/servers", "/facilities/bench"]) {
    if (path !== "/") await page.goto(path);
    await page.locator("nav[aria-label='Main navigation']").waitFor();
    // The HQ tab is a button in the bottom bar; no other visible link goes to
    // /rigs. BACK (data-back) is kept on purpose: it returns to the parent
    // screen, which for an HQ floor is HQ.
    await expect(page.locator("nav[aria-label='Main navigation'] [data-tab='hq']"), path).toHaveCount(1);
    const otherHqLinks = await page.locator("a[href$='/rigs']:not([data-back])").evaluateAll((els) => els.filter((e) => e.getClientRects().length > 0).map((e) => e.outerHTML.slice(0, 80)));
    expect(otherHqLinks, path).toEqual([]);
    await expect(page.locator("[data-open-facilities], [data-back-hq], [data-floor-link='hq']"), path).toHaveCount(0);
  }
  expectClean(seen);
});

test("RUN ALL stays for a player who hired the Foreman (kept on purpose)", async ({ page }) => {
  const seen = await open(page, "/", { ...SAVES.late, foreman: true, lastSeen: Date.now() });
  await tipsOff(page);
  await expect(page.locator("[data-run-all]")).toHaveCount(1);
  expectClean(seen);
});
