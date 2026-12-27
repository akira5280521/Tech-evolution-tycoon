// T3 BOOST: NOW / UPGRADES / BONUSES / PRESTIGE tabs, the Foreman as a perk,
// prestige off the GAME screen, the saved PCs inside the bench.
import { test, expect } from "@playwright/test";
import { expectClean, open, tipsOff } from "./helpers.js";

test("BOOST has four tabs with a one-line total; prestige and the Foreman left GAME", async ({ page }) => {
  const seen = await open(page, "/", "late");
  await tipsOff(page);
  await expect(page.locator("[data-prestige='recruit']")).toHaveCount(0);
  await expect(page.locator("[data-action='buy-foreman']")).toHaveCount(0);
  await page.locator("nav[aria-label='Main navigation'] [data-tab='boost']").click();
  await expect(page.locator("[data-boost-total]")).toContainText("All boosts: income x");
  for (const id of ["now", "upgrades", "bonuses", "prestige"]) {
    await expect(page.locator(`[data-sub-tabs='boost'] [data-sub-tab='${id}']`)).toBeVisible();
  }
  await expect(page.locator("[data-foreman-perk]")).toBeVisible();
  await page.locator("[data-sub-tab='now']").click();
  await expect(page.locator("[data-boost-now], [data-boost-now-empty]").first()).toBeVisible();
  await page.locator("[data-sub-tab='bonuses']").click();
  await expect(page.getByText("YOUR BONUSES")).toBeVisible();
  await page.locator("[data-sub-tab='prestige']").click();
  await expect(page.locator("[data-boost-prestige]")).toBeVisible();
  expectClean(seen);
});

// Five tabs with CONTRACTS (Dec 7, 2026): one row at phone width, every label
// on one line, the tabs all the same height.
test("BOOST's five tabs share one row at phone width", async ({ page }) => {
  await page.setViewportSize({ width: 412, height: 915 });
  const seen = await open(page, "/boost#upgrades", "late");
  await tipsOff(page);
  const tabs = page.locator("[data-sub-tabs='boost'] [data-sub-tab]");
  await expect(tabs).toHaveCount(5);
  const boxes = await tabs.evaluateAll((els) => els.map((el) => {
    const r = el.getBoundingClientRect();
    const label = el.firstElementChild;
    return { top: Math.round(r.top), height: Math.round(r.height), right: r.right, over: label ? label.scrollWidth - label.clientWidth : 0 };
  }));
  expect(new Set(boxes.map((b) => b.top)).size).toBe(1);
  expect(new Set(boxes.map((b) => b.height)).size).toBe(1);
  expect(Math.max(...boxes.map((b) => b.right))).toBeLessThanOrEqual(412);
  for (const b of boxes) expect(b.over).toBeLessThanOrEqual(0.5);
  expectClean(seen);
});

test("the Foreman is hired from BOOST > UPGRADES and RUN ALL shows on GAME", async ({ page }) => {
  const seen = await open(page, "/boost#upgrades", { version: 7, cash: 1e6, lifetime: 1e6, investors: 0, lastSeen: Date.now(), supply: {}, sawPit: true,
    tutorial: { seen: [], done: true, skipped: false, replay: false, tips: [], tipsOff: true },
    nextWindfallAt: Date.now() + 9e9, nextDilemmaAt: Date.now() + 9e9, nextBubbleAt: Date.now() + 9e9,
    biz: [{ id: "timber", owned: 10, manager: false, running: false, progress: 0, activeMs: 0, commissionUntil: 0 }] });
  await expect(page.locator("[data-foreman-perk='open']")).toBeVisible();
  await page.locator("[data-action='buy-foreman']").click();
  await expect(page.locator("[data-foreman-perk='hired']")).toBeVisible();
  await page.locator("nav[aria-label='Main navigation'] [data-tab='game']").click();
  await expect(page.locator("[data-run-all]")).toBeVisible();
  expectClean(seen);
});

test("the bench has a SAVED BUILDS tab with the saved PCs", async ({ page }) => {
  const seen = await open(page, "/facilities/bench", "late");
  await tipsOff(page);
  await page.locator("[data-sub-tabs='bench'] [data-sub-tab='saved']").click();
  await expect(page).toHaveURL(/#saved/);
  await expect(page.locator("[data-rigs-garage], [data-rigs-locked]").first()).toBeVisible();
  await page.locator("[data-sub-tabs='bench'] [data-sub-tab='build']").click();
  await expect(page.locator("[data-facility='bench']")).toBeVisible();
  expectClean(seen);
});

// Playtest, Dec 26, 2026: buying an upgrade (or cash changing) never moves
// the cards. Each card keeps the group it had when the tab opened; one that
// finishes both upgrades moves into ALL BOUGHT only when the tab reopens.
// No managers, so cash only changes by buying. At $1.05M rows 10 and 12
// ($1M each) are ready; after a $75k buy they no longer are, and before
// this fix they jumped below the cards around them.
import { SAVES } from "./helpers.js";
const still = () => {
  const far = Date.now() + 9e9;
  return {
    ...SAVES.mid, cash: 1.05e6, lastSeen: Date.now(), nextWindfallAt: far, nextDilemmaAt: far, nextBubbleAt: far, nextShortageAt: far,
    tutorial: { ...(SAVES.mid.tutorial || {}), tipsOff: true, done: true, seen: [], tips: [] },
    biz: SAVES.mid.biz.map((b) => ({ ...b, manager: false, running: false })),
  };
};
const order = (page) => page.locator("[data-boost-upgrades] > [data-boost-biz], [data-boost-upgrades] [data-boost-biz]").evaluateAll((els) => els.map((e) => e.getAttribute("data-boost-biz")));

for (const [w, h] of [[320, 640], [360, 640], [412, 915]]) {
  test(`UPGRADES keeps its order and scroll place after a buy at ${w} px`, async ({ page }) => {
    await page.setViewportSize({ width: w, height: h });
    const seen = await open(page, "/boost#upgrades", still());
    await tipsOff(page);
    const ids = await order(page);
    expect(ids.length).toBeGreaterThan(5);
    const card = page.locator("[data-boost-biz]").nth(4);
    const id = await card.getAttribute("data-boost-biz");
    const buy = page.locator(`xpath=//*[@data-boost-biz="${id}"]/parent::*`).locator("[data-action='upgrade-rev']");
    await expect(buy).toBeEnabled();
    // Scroll the button under the "finger" first, as a player would.
    await buy.scrollIntoViewIfNeeded();
    await page.waitForTimeout(200);
    const before = (await card.boundingBox()).y;
    await buy.click();
    await expect(page.locator(`[data-boost-biz="${id}"]`)).toBeVisible();
    await page.waitForTimeout(400);
    expect(await order(page)).toEqual(ids);
    const after = (await page.locator(`[data-boost-biz="${id}"]`).boundingBox()).y;
    expect(Math.abs(after - before), "bought card stays under the finger").toBeLessThanOrEqual(4);
    // The install finishes (12 s): still the same order, and the toast.
    await expect(page.getByText("Upgrade installed")).toBeVisible({ timeout: 20000 });
    expect(await order(page)).toEqual(ids);
    await page.screenshot({ path: test.info().outputPath(`upgrades-after-buy-${w}.png`) });
    // The toast leaves after 2 s, uncovering ERA MASTERY.
    await expect(page.getByText("Upgrade installed")).toHaveCount(0, { timeout: 4500 });
    await page.screenshot({ path: test.info().outputPath(`upgrades-mastery-${w}.png`) });
    // ERA MASTERY: success-coloured ✓ when met, no plain "X" anywhere.
    const lines = page.locator("[data-mastery-upgrades]");
    await expect(lines.first()).toHaveText(/^upgrades [012]\/2$|^✓ upgrades 2\/2$/);
    expect(await page.locator("[data-boost-upgrades]").evaluate((el) => /ERA MASTERY: X|· X /.test(el.innerText))).toBe(false);
    const ok = page.locator('[data-mastery-owned][data-met="1"] > span').first();
    if (await ok.count()) await expect(ok).toHaveCSS("color", await page.evaluate(() => getComputedStyle(document.documentElement).getPropertyValue("--game-success").trim()).then((c) => c.startsWith("#") ? `rgb(${parseInt(c.slice(1, 3), 16)}, ${parseInt(c.slice(3, 5), 16)}, ${parseInt(c.slice(5, 7), 16)})` : c));
    expectClean(seen);
  });
}

test("a card with both upgrades moves into ALL BOUGHT only when UPGRADES reopens", async ({ page }) => {
  test.setTimeout(90000);
  await page.setViewportSize({ width: 360, height: 640 });
  const save = still();
  save.cash = 1e12;
  const seen = await open(page, "/boost#upgrades", save);
  await tipsOff(page);
  const ids = await order(page);
  // The first card with both upgrades on offer.
  const pick = await page.locator("[data-boost-upgrades] [data-boost-biz]").evaluateAll((els) => els.map((e) => e.parentElement).find((p) => p.querySelector("[data-action='upgrade-rev']:not([disabled])") && p.querySelector("[data-action='upgrade-spd']:not([disabled])"))?.querySelector("[data-boost-biz]").getAttribute("data-boost-biz"));
  expect(pick, "a card with both upgrades on offer").toBeTruthy();
  const panel = page.locator(`xpath=//*[@data-boost-biz="${pick}"]/parent::*`);
  await panel.locator("[data-action='upgrade-rev']").first().click();
  await expect(panel.locator("[data-mastery-upgrades]")).toHaveText(/upgrades 1\/2/, { timeout: 20000 });
  await expect(panel.locator("[data-action='upgrade-spd']").first()).toBeEnabled({ timeout: 25000 });
  await panel.locator("[data-action='upgrade-spd']").first().click();
  await expect(panel.locator("[data-mastery-upgrades]")).toHaveText(/✓ upgrades 2\/2/, { timeout: 20000 });
  expect(await order(page)).toEqual(ids);
  await expect(page.locator("[data-boost-owned]")).toHaveCount(0);
  // Leave and come back: now it sits in ALL BOUGHT.
  await page.locator("[data-sub-tabs='boost'] [data-sub-tab='now']").click();
  await page.locator("[data-sub-tabs='boost'] [data-sub-tab='upgrades']").click();
  await expect(page.locator(`[data-boost-owned] [data-boost-biz="${pick}"]`)).toHaveCount(1);
  expectClean(seen);
});
