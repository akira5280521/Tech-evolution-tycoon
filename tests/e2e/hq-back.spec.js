// BACK from an HQ floor or room returns to HQ, not the shop floor. The same
// path is used by the on-screen BACK button and the Android hardware back.
import { test, expect } from "@playwright/test";
import { expectClean, open, tipsOff, SAVES } from "./helpers.js";

const far = () => Date.now() + 9e9;
// Built fresh for each test: a "last seen" fixed when the file loads is a
// minute old by the time a full run reaches these tests, and the Welcome Back
// window then covers every button (Dec 6, 2026).
const quietLate = () => ({
  ...SAVES.late,
  lastSeen: Date.now(),
  nextWindfallAt: far(),
  nextDilemmaAt: far(),
  nextBubbleAt: far(),
  nextShortageAt: far(),
});

function tab(page, id) {
  return page.locator(`[data-tab='${id}']`);
}

async function currentTab(page) {
  return page.locator("nav[aria-label='Main navigation'] [aria-current='page']").getAttribute("data-tab");
}

async function goHqFromGame(page) {
  const defer = page.locator("[data-dilemma='defer']");
  if (await defer.count()) await defer.click();
  await page.locator("nav[aria-label='Main navigation'] [data-tab='hq']").click();
  await expect(page).toHaveURL(/\/rigs$/);
  await expect(page.locator("[data-hq-floors]")).toBeVisible();
}

test("BACK from every HQ floor and room returns to HQ, then BACK on HQ returns to GAME", async ({ page }) => {
  // 12 rooms and back: about 56 s alone, so the default 90 s ran out under a
  // full run's load (Dec 6, 2026). Same checks, more time.
  test.setTimeout(240_000);
  const seen = await open(page, "/", quietLate());
  await tipsOff(page);

  const rooms = [
    ["boost-now", /\/boost#now/],
    ["boost-upgrades", /\/boost#upgrades/],
    ["boost-bonuses", /\/boost#bonuses/],
    ["boost-prestige", /\/boost#prestige/],
    ["rd-queue", /\/research$/],
    ["rd-tech", /\/research#tech/],
    ["rd-specialty", /\/research#specialty/],
    ["rd-lab", /\/research#lab/],
    ["progress-runs", /\/progress#runs/],
    ["progress-badges", /\/progress#badges/],
    ["progress-museum", /\/progress#museum/],
    ["progress-stats", /\/progress#stats/],
  ];

  for (const [room, url] of rooms) {
    await goHqFromGame(page);
    await page.locator(`[data-hub-room='${room}']`).click();
    await expect(page).toHaveURL(url);
    await expect.poll(() => currentTab(page)).toBe("hq");
    await page.locator("[data-back]").click();
    await expect(page).toHaveURL(/\/rigs$/);
    await expect(page.locator("[data-hq-floors]")).toBeVisible();
    await expect.poll(() => currentTab(page)).toBe("hq");
    await page.locator("[data-back]").click();
    await expect(page).toHaveURL(/\/$/);
    await expect.poll(() => currentTab(page)).toBe("game");
  }

  // Plant cards already went to HQ; keep them on the same path.
  await goHqFromGame(page);
  await page.locator("[data-hub-item='servers']").click();
  await expect(page).toHaveURL(/\/facilities\/servers$/);
  await expect.poll(() => currentTab(page)).toBe("hq");
  await page.locator("[data-back]").click();
  await expect(page).toHaveURL(/\/rigs$/);
  await page.locator("[data-back]").click();
  await expect(page).toHaveURL(/\/$/);

  // The 4F / 3F / 1F headings themselves (not only the room tiles).
  for (const [floor, url] of [["boost", /\/boost/], ["rd", /\/research/], ["progress", /\/progress/]]) {
    await goHqFromGame(page);
    await page.locator(`[data-hq-floor='${floor}'] [data-floor-label]`).click();
    await expect(page).toHaveURL(url);
    await expect.poll(() => currentTab(page)).toBe("hq");
    await page.locator("[data-back]").click();
    await expect(page).toHaveURL(/\/rigs$/);
    await page.locator("[data-back]").click();
    await expect(page).toHaveURL(/\/$/);
  }

  expectClean(seen);
});

test("hardware back from an HQ floor follows the same path as the BACK button", async ({ page }) => {
  const seen = await open(page, "/", quietLate());
  await tipsOff(page);
  await goHqFromGame(page);
  await page.locator("[data-hub-room='rd-lab']").click();
  await expect(page).toHaveURL(/\/research#lab/);
  await expect.poll(() => currentTab(page)).toBe("hq");
  await page.evaluate(() => window.__tetNativeBack?.(true));
  await expect(page).toHaveURL(/\/rigs$/);
  await expect(page.locator("[data-hq-floors]")).toBeVisible();
  await page.evaluate(() => window.__tetNativeBack?.(true));
  await expect(page).toHaveURL(/\/$/);
  await expect.poll(() => currentTab(page)).toBe("game");
  expectClean(seen);
});

test("a department opened from its own tab still sends BACK to HQ, and keeps its own tab lit", async ({ page }) => {
  const seen = await open(page, "/", quietLate());
  await tipsOff(page);
  await tab(page, "boost").click();
  await expect(page).toHaveURL(/\/boost/);
  await expect.poll(() => currentTab(page)).toBe("boost");
  await page.locator("[data-back]").click();
  await expect(page).toHaveURL(/\/rigs$/);
  await expect.poll(() => currentTab(page)).toBe("hq");

  await tab(page, "research").click();
  await expect(page).toHaveURL(/\/research/);
  await expect.poll(() => currentTab(page)).toBe("research");
  await page.locator("[data-back]").click();
  await expect(page).toHaveURL(/\/rigs$/);

  // PROGRESS is in MORE since the bar went to five buttons (Dec 11, 2026).
  await tab(page, "more").click();
  await page.locator("[data-more-tabs] [data-sub-tab='progress']").click();
  await expect(page).toHaveURL(/\/progress/);
  await expect.poll(() => currentTab(page)).toBe("more");
  await page.locator("[data-back]").click();
  await expect(page).toHaveURL(/\/rigs$/);
  expectClean(seen);
});

test("BACK on HQ opened from MORE returns to MORE, not the shop floor", async ({ page }) => {
  const seen = await open(page, "/", quietLate());
  await tipsOff(page);
  await tab(page, "more").click();
  await expect(page).toHaveURL(/\/more/);
  await expect.poll(() => currentTab(page)).toBe("more");
  await tab(page, "hq").click();
  await expect(page).toHaveURL(/\/rigs$/);
  await page.locator("[data-back]").click();
  await expect(page).toHaveURL(/\/more/);
  await expect.poll(() => currentTab(page)).toBe("more");
  expectClean(seen);
});

test("How to Play describes BACK from an HQ floor", async ({ page }) => {
  const seen = await open(page, "/more#howto", quietLate());
  await tipsOff(page);
  const nav = page.locator("[data-howto='howto-nav']");
  await expect(nav).toContainText("BACK, or the HQ HUB button in the bottom bar, returns you to HQ");
  await expect(nav).toContainText("BACK on HQ returns to the screen you opened it from");
  expectClean(seen);
});
