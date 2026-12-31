// The tutorial on a phone (OnePlus 15 playtest, Dec 30, 2026), at 320, 360
// and 412 px: the buy amount is back at X1 before HIRE, the copy names the
// button, the business and the number, the card never covers its target or
// the money bar, a target scrolled away (or another screen) shrinks the card
// to a pill that brings the player back, GO 8/13 sits above the tab bar, and
// toasts stay off the card and its target.
import { test, expect } from "@playwright/test";
import { SAVES, coachStep, expectClean, open } from "./helpers.js";

const SIZES = [[320, 640], [360, 640], [412, 915]];
// A new company with cash in the bank, already past RUN IT (it has earned),
// so the steps can be walked quickly.
const fresh = (extra = {}) => ({ ...SAVES.newrich, lifetime: 1000, lastSeen: Date.now(), nextWindfallAt: Date.now() + 9e9, ...extra });

const boxes = (page) => page.evaluate(() => {
  const r = (el) => {
    if (!el) return null;
    const b = el.getBoundingClientRect();
    return { top: b.top, bottom: b.bottom, left: b.left, right: b.right };
  };
  const root = getComputedStyle(document.documentElement);
  return {
    card: r(document.querySelector("[data-coach]:not([data-coach-pill])")),
    pill: r(document.querySelector("[data-coach-pill]")),
    spot: r(document.querySelector("[data-coach-spot]")),
    hud: parseFloat(root.getPropertyValue("--hud-h")) || 0,
    bar: window.innerHeight - (parseFloat(root.getPropertyValue("--tabbar-h")) || 0),
    toasts: [...document.querySelectorAll("[data-sonner-toast]")].map(r),
  };
});
// Buttons and links the pill sits on (it should sit on none).
const underPill = (page) => page.evaluate(() => {
  const pill = document.querySelector("[data-coach-pill]")?.getBoundingClientRect();
  if (!pill) return ["no pill"];
  const nav = document.querySelector("nav[aria-label='Main navigation']");
  const navBox = nav?.getBoundingClientRect();
  return [...document.querySelectorAll("button, a, [role='button'], input")]
    .filter((el) => !el.hasAttribute("data-coach-pill"))
    // Page content scrolled under the tab bar is behind it already.
    .filter((el) => nav?.contains(el) || !navBox || el.getBoundingClientRect().top < navBox.top - 1)
    .filter((el) => {
      const r = el.getBoundingClientRect();
      return r.width && r.height && r.top < pill.bottom - 1 && r.bottom > pill.top + 1 && r.left < pill.right - 1 && r.right > pill.left + 1;
    })
    .map((el) => (el.getAttribute("aria-label") || el.innerText || el.tagName).replace(/\s+/g, " ").slice(0, 30));
});
const meets = (a, b) => !!a && !!b && a.top < b.bottom - 1 && a.bottom > b.top + 1 && a.left < b.right - 1 && a.right > b.left + 1;
// The card is off its target and off the money bar; the target sits between
// the money bar and the tab bar (the spot is drawn 6 px around it).
const clean = async (page, label, { hudTarget = false } = {}) => {
  // The card settles once the target is pinned into view.
  await expect.poll(async () => {
    const x = await boxes(page);
    return !!x.card && !!x.spot && !meets(x.card, x.spot);
  }, { timeout: 4000, message: `${label}: card off its target` }).toBe(true);
  const b = await boxes(page);
  expect(b.card, `${label}: card shown`).toBeTruthy();
  expect(b.spot, `${label}: target highlighted`).toBeTruthy();
  expect(meets(b.card, b.spot), `${label}: card covers its target`).toBe(false);
  // The card stays under the money bar when the band has room for it
  // beside the target (at the end of a short page it may go over the bar
  // rather than cover the target).
  const cardH = b.card.bottom - b.card.top;
  const bandRoom = b.spot.top - b.hud >= cardH + 12 || b.bar - b.spot.bottom >= cardH + 12;
  if (!hudTarget && bandRoom) expect(b.card.top, `${label}: card under the money bar`).toBeGreaterThanOrEqual(b.hud - 1);
  if (!hudTarget) {
    expect(b.spot.top + 6, `${label}: target below the money bar`).toBeGreaterThanOrEqual(b.hud - 1);
  }
  expect(b.spot.bottom - 6, `${label}: target above the tab bar`).toBeLessThanOrEqual(b.bar + 1);
};
const buyTo = async (page, id, n) => {
  for (let i = 0; i < 40; i++) {
    const owned = await page.evaluate((key) => {
      const tile = document.querySelector(`[data-tile="${key}"]`);
      return Number(tile?.innerText.match(/\d+/)?.[0] || 0);
    }, id);
    if (owned >= n) return;
    await page.click(`[data-buy="${id}"]`);
    await page.waitForTimeout(120);
  }
};

for (const [w, h] of SIZES) {
  test(`tutorial on a ${w} px phone: X1 back before HIRE, clear copy, card off its target`, async ({ page }) => {
    test.setTimeout(120_000);
    await page.setViewportSize({ width: w, height: h });
    const seen = await open(page, "/", fresh());
    await expect.poll(() => coachStep(page)).toBe("buy");
    await expect(page.locator("[data-coach]")).toContainText("Tap BUY to buy one more Timber Camp. BUY uses your CASH (top left).");
    await clean(page, "2/13");
    await page.click('[data-buy="timber"]');

    // 3/13: one tap leaves X10, so the step waits for X1 again.
    await expect.poll(() => coachStep(page)).toBe("modes");
    await clean(page, "3/13", { hudTarget: true });
    const mode = async () => (await page.locator("[data-buy-modes]").innerText()).replace(/\s+/g, " ").trim();
    await page.click("[data-buy-modes]");
    await expect(page.locator("[data-coach='modes']")).toContainText("Keep tapping it until it says X1 again");
    expect(await coachStep(page)).toBe("modes");
    for (let i = 0; i < 8 && !/^X1(\s|$)/i.test(await mode()); i++) await page.click("[data-buy-modes]");
    await expect.poll(() => coachStep(page)).toBe("hire");

    // 4/13 HIRE: which business, how many, then the price in CASH.
    await expect(page.locator("[data-coach]")).toContainText(/Tap BUY until you own 5 Timber Camps \(you have \d+\)\. Then you can hire a manager\./);
    await expect(page.locator('[data-buy="timber"]')).not.toContainText("×10");
    await buyTo(page, "timber", 5);
    await expect(page.locator("[data-coach]")).toContainText(/Tap Hire\. It costs \$[\d.,KMB]+ of your CASH, and the manager runs Timber Camp for you\./);
    await clean(page, "4/13");
    await page.click('[data-hire="timber"]');

    // 5/13: Paper Mill by name, 10 Timber Camps, why 5 vs 10, and an X1 price.
    await expect.poll(() => coachStep(page), { timeout: 8000 }).toBe("next");
    if (!(await page.locator('[data-buy="paper"]').count())) {
      await expect(page.locator("[data-coach]")).toContainText(/Tap BUY until you own 10 Timber Camps \(you have \d+\)\. At 10, Paper Mill opens\./);
      await buyTo(page, "timber", 10);
    }
    const paperBuy = page.locator('[data-buy="paper"]');
    await expect(paperBuy).toHaveCount(1);
    await expect(page.locator("[data-coach]")).toContainText("Tap BUY on Paper Mill. Its manager unlocks at 10 Paper Mills. Timber Camp's unlocked at 5 because your first business starts easier.");
    await expect(paperBuy, "Paper Mill shows its one-at-a-time price, not ×10").toContainText(/×1\$80/);
    await expect(paperBuy).toBeEnabled();
    await clean(page, "5/13");
    await paperBuy.click();

    // 6/13 MATERIALS: names the panel; the card sits off the counts.
    await expect.poll(() => coachStep(page)).toBe("materials");
    await expect(page.locator("[data-coach]")).toContainText("Tap the wood count in the MATERIALS panel.");
    await page.waitForTimeout(1800);
    await clean(page, "6/13");
    await page.screenshot({ path: test.info().outputPath(`materials-${w}.png`) });

    // Scrolled away: a pill, no dimming, no card over the list.
    await page.evaluate(() => window.scrollBy(0, 2000));
    await expect(page.locator("[data-coach-pill]")).toBeVisible();
    await expect(page.locator("[data-coach]:not([data-coach-pill])")).toHaveCount(0);
    await expect(page.locator("[data-coach-spot]")).toHaveCount(0);
    expect(await underPill(page), "the pill covers no control").toEqual([]);
    await page.screenshot({ path: test.info().outputPath(`pill-scrolled-${w}.png`) });
    await page.click("[data-coach-pill]");
    await expect(page.locator("[data-coach='materials']:not([data-coach-pill])")).toBeVisible();
    await page.waitForTimeout(1800);
    await clean(page, "6/13 after the pill");

    // On MORE: the pill, which takes the player back to FACTORY.
    await page.locator("nav[aria-label='Main navigation'] [data-tab='more']").click();
    await expect(page.locator("[data-coach-pill]")).toBeVisible();
    await expect(page.locator("[data-coach]:not([data-coach-pill])")).toHaveCount(0);
    await expect(page.locator("[data-settings], h1, h2").first()).toBeVisible();
    await page.waitForTimeout(400);
    expect(await underPill(page), "the pill covers no control").toEqual([]);
    await page.screenshot({ path: test.info().outputPath(`pill-more-${w}.png`) });
    await page.click("[data-coach-pill]");
    await expect(page.locator("[data-supply]").first()).toBeVisible();
    await expect(page.locator("[data-coach='materials']:not([data-coach-pill])")).toBeVisible();
    await page.waitForTimeout(1800);
    await clean(page, "6/13 back from MORE");
    await page.locator("[data-supply]").first().click();
    if (await page.locator("[data-help-close]").count()) await page.click("[data-help-close]");

    // 7/13 and 8/13: HQ HUB by name, then the floor the GO button is on,
    // with GO above the tab bar.
    await expect.poll(() => coachStep(page)).toBe("hq");
    await expect(page.locator("[data-coach]")).toContainText("Tap HQ HUB in the bar below.");
    await page.locator("nav[aria-label='Main navigation'] [data-tab='hq']").click();
    await expect.poll(() => coachStep(page), { timeout: 8000 }).toBe("hq-go");
    await expect(page.locator("[data-coach]")).toContainText("Scroll to 4F MACHINE ROOM & DATA CENTER and tap its GO > button.");
    await page.waitForTimeout(1800);
    await clean(page, "8/13");
    await page.screenshot({ path: test.info().outputPath(`go-${w}.png`) });
    await page.locator("[data-action='go-servers']").click();
    await expect.poll(() => coachStep(page), { timeout: 8000 }).toBe("starter");
    expectClean(seen);
  });

  test(`a toast during the tutorial stays off the card and its target at ${w} px`, async ({ page }) => {
    await page.setViewportSize({ width: w, height: h });
    // PATENT WINDFALL a few seconds in (it needs income, so Timber Camp has
    // its manager), while 5/13 NEXT BUSINESS is open.
    const seen = await open(page, "/", fresh({
      nextWindfallAt: Date.now() + 4000,
      biz: [{ id: "timber", owned: 5, manager: true }],
      tutorial: { seen: ["run", "buy", "modes", "hire"], done: false, skipped: false, tips: [], tipsOff: true },
    }));
    await expect.poll(() => coachStep(page)).toBe("next");
    await expect(page.getByText("PATENT WINDFALL!")).toBeVisible({ timeout: 20000 });
    await page.waitForTimeout(600);
    const b = await boxes(page);
    expect(b.toasts.length).toBeGreaterThan(0);
    for (const t of b.toasts) {
      expect(meets(t, b.spot), "toast over the step's target").toBe(false);
      // With room above or below, it stays off the card too (on 320x640
      // there is none, and it covers the card's text, not the target).
      const room = Math.max(Math.min(b.card.top, b.spot.top) - b.hud, b.bar - Math.max(b.card.bottom, b.spot.bottom));
      if (room >= 84) expect(meets(t, b.card), "toast over the tutorial card").toBe(false);
    }
    await page.screenshot({ path: test.info().outputPath(`toast-${w}.png`) });
    expectClean(seen);
  });
}

// The highlight stops at the money bar's bottom edge (Dec 31, 2026: during
// 2/13 a target half scrolled under the sticky bar had its frame drawn over
// the cash figure).
for (const [w, h] of SIZES) {
  test(`the 2/13 highlight never covers the money bar at ${w} px`, async ({ page }) => {
    await page.setViewportSize({ width: w, height: h });
    const seen = await open(page, "/", fresh());
    await expect.poll(() => coachStep(page)).toBe("buy");
    await page.waitForTimeout(2600);
    // Scroll the BUY button half under the money bar (the player's own
    // scroll); a new company's page is short, so give it room to scroll.
    await page.evaluate(() => { document.body.style.paddingBottom = "1500px"; });
    const hud = (await boxes(page)).hud;
    const buy = await page.locator('[data-buy="timber"]').boundingBox();
    await page.mouse.wheel(0, buy.y + buy.height / 2 - hud);
    await page.waitForTimeout(400);
    const b = await boxes(page);
    const now = await page.locator('[data-buy="timber"]').boundingBox();
    expect(now.y, "BUY is half under the money bar").toBeLessThan(b.hud);
    expect(now.y + now.height).toBeGreaterThan(b.hud);
    expect(b.spot, "still highlighted").toBeTruthy();
    expect(b.spot.top, "highlight starts at the money bar's edge").toBeGreaterThanOrEqual(b.hud - 0.5);
    await page.screenshot({ path: test.info().outputPath(`spot-cut-${w}.png`) });
    expectClean(seen);
  });
}
