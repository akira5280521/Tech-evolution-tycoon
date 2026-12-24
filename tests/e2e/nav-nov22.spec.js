import { test, expect } from "@playwright/test";
import { SAVES, open, tipsOff, expectClean, PREFS_KEY } from "./helpers.js";
import { STARTER_GOALS } from "../../src/lib/goals.js";

function midSave(over = {}, prefs = {}) {
  return {
    save: { ...SAVES.mid, lastSeen: Date.now(), goalsDone: STARTER_GOALS.map((g) => g.id), tutorial: { done: true, seen: [], tips: [], tipsOff: true }, starterGranted: true, facilities: { ...(SAVES.mid.facilities || {}), servers: { "tab601": 1 } }, ...over },
    opts: { prefs: { goalsHidden: true, gameSection: "supply", ...prefs }, extra: prefs.collapseMaxed ? { [PREFS_KEY]: JSON.stringify({ collapseMaxed: true, goalsHidden: true, gameSection: "supply" }) } : undefined },
  };
}

test("GAME has no shortcut strip of era buttons under TECH / SUPPLY", async ({ page }) => {
  const { save, opts } = midSave();
  const seen = await open(page, "/", save, opts);
  await tipsOff(page);
  await expect(page.locator("[data-row=timber]")).toBeVisible();
  await expect(page.locator("[data-era-chips]")).toHaveCount(0);
  await expect(page.locator("[data-era-chip]")).toHaveCount(0);
  expectClean(seen);
});

test("next goal chip sits under the buy-amount row and jumps to a row", async ({ page }) => {
  const { save, opts } = midSave({
    biz: SAVES.mid.biz.map((row, i) => (i === 0 ? { ...row, owned: 20 } : row)),
  });
  const seen = await open(page, "/", save, opts);
  await tipsOff(page);
  const chip = page.locator("[data-next-goal]");
  await expect(chip).toBeVisible();
  await expect(chip).toContainText("Next:");
  const row = page.locator("[data-buy-modes]");
  const chipBox = await chip.boundingBox();
  const rowBox = await row.boundingBox();
  expect(chipBox.y).toBeGreaterThan(rowBox.y + rowBox.height - 1);
  const goalId = await chip.getAttribute("data-next-goal");
  await chip.click();
  if (goalId && /^(buy|open|ms|hire)-/.test(goalId)) {
    const target = goalId.startsWith("ms-") ? goalId.split("-")[1] : goalId.split("-")[1];
    await expect(page.locator(`[data-row="${target}"]`)).toBeVisible();
  }
  expectClean(seen);
});

test("GAME has no second row of buy-amount buttons; BUY AMOUNT cycles the mode", async ({ page }) => {
  const { save, opts } = midSave({ buyMode: "x1" });
  const seen = await open(page, "/", save, opts);
  await tipsOff(page);
  await expect(page.locator("[data-buy-bar]")).toHaveCount(0);
  await page.locator("[data-buy-modes]").click();
  await expect(page.locator("[data-buy-modes]")).toHaveAttribute("data-mode", "x10");
  expectClean(seen);
});

test("the status bar shows cash, income, R&D points, era and month on every screen; no game title", async ({ page }) => {
  const { save, opts } = midSave({ data: 12.34 });
  const seen = await open(page, "/", save, opts);
  await tipsOff(page);
  await expect(page.getByText("TECH EVOLUTION TYCOON", { exact: true })).toHaveCount(0);
  for (const path of ["/", "/boost", "/research", "/more"]) {
    if (path !== "/") await page.goto(path);
    const bar = page.locator("[data-status-bar]");
    await expect(bar).toHaveCount(1);
    await expect(bar.locator("[data-cash]")).toBeVisible();
    await expect(bar.locator("[data-cash-rate]")).toContainText(/^\+\$.+\/s$/);
    await expect(bar.locator("[data-rd-points]")).toHaveText(/^R&D 1\d\.\d$/);
    await expect(bar.locator("[data-calendar-month]")).toHaveText(/^(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) \d{4}$/);
    // UI redesign R1: the era column, with the month on its label line just
    // above the era, and cash in the column to its left.
    const era = await bar.locator("[data-era-progress]").boundingBox();
    const month = await bar.locator("[data-calendar-month]").boundingBox();
    const cash = await bar.locator("[data-cash]").boundingBox();
    expect(month.y + month.height).toBeLessThanOrEqual(era.y + 1);
    expect(Math.abs(month.x + month.width / 2 - (era.x + era.width / 2))).toBeLessThan(era.width);
    expect(cash.x).toBeLessThan(era.x);
    expect((await bar.boundingBox()).height).toBeLessThan(70);
  }
  expectClean(seen);
});

test("collapse maxed rows, expand on tap, and the Settings toggle", async ({ page }) => {
  const { save, opts } = midSave(
    { upgrades: { timber: { rev: true, spd: true } } },
    { collapseMaxed: true },
  );
  const seen = await open(page, "/", save, opts);
  await tipsOff(page);
  const row = page.locator("[data-row=timber]");
  await expect(row).toHaveAttribute("data-row-collapsed", "");
  await expect(row.locator("[data-action=buy], [data-buy]")).toHaveCount(0);
  await row.click();
  await expect(page.locator("[data-row=timber][data-row-collapsed]")).toHaveCount(0);
  await expect(page.locator("[data-row=timber] [data-row-collapse]")).toBeVisible();
  await page.locator("[data-row-collapse]").click();
  await expect(page.locator("[data-row=timber][data-row-collapsed]")).toHaveCount(1);

  await page.locator("[data-tab=more]").click();
  await page.getByRole("tab", { name: "SETTINGS" }).click();
  const toggle = page.locator("[data-collapse-maxed]");
  await expect(toggle).toContainText("ON");
  await toggle.click();
  await expect(toggle).toContainText("OFF");
  await page.locator("[data-tab=game]").click();
  await expect(page.locator("[data-row=timber][data-row-collapsed]")).toHaveCount(0);
  expectClean(seen);
});

test("R&D sub-tabs: QUEUE first, and SPECIALTY and LAB PROJECTS each show their own content", async ({ page }) => {
  const { save, opts } = midSave();
  const seen = await open(page, "/research", save, opts);
  await tipsOff(page);
  const tabs = page.locator("[data-sub-tabs=rd] [data-sub-tab]");
  await expect(tabs).toHaveText(["QUEUE", "TECH", "SPECIALTY", "LAB PROJECTS"]);
  await expect(page.locator("[data-rd-queue]")).toBeVisible();
  // No R&D points card on the queue page: the points are in the status bar.
  await expect(page.locator("main")).not.toContainText("R&D POINTS");
  await page.locator("[data-sub-tab=lab]").click();
  await expect(page).toHaveURL(/#lab/);
  await expect(page.locator("[data-rd-section=lab] [data-rd-summary=lab]")).toBeVisible();
  await expect(page.locator("[data-lab]").first()).toBeVisible();
  await expect(page.locator("[data-action^='commit-'], [data-rd-section=specialty]")).toHaveCount(0);
  await page.locator("[data-sub-tab=specialty]").click();
  await expect(page).toHaveURL(/#specialty/);
  await expect(page.locator("[data-rd-section=specialty] [data-rd-summary=specialty]")).toBeVisible();
  await expect(page.locator("[data-lab]")).toHaveCount(0);
  await expect(page.locator("[data-rd-section=specialty]")).toContainText("COMPANY SPECIALTY");
  expectClean(seen);
});

test("More holds settings, help and PROGRESS; Progress holds runs, badges, museum and stats", async ({ page }) => {
  const { save, opts } = midSave();
  const seen = await open(page, "/more", save, opts);
  await tipsOff(page);
  const tabs = page.locator("[data-more-tabs] [data-sub-tab]");
  await expect(tabs).toHaveCount(3);
  await expect(page.locator("[data-more-tabs]")).toContainText("SETTINGS");
  await expect(page.locator("[data-more-tabs]")).toContainText("HOW TO PLAY");
  await expect(page.locator("[data-more-tabs]")).toContainText("PROGRESS");
  await expect(page.locator("[data-more-tabs]")).not.toContainText("STATS");
  await page.locator("[data-more-tabs] [data-sub-tab='howto']").click();
  await expect(page.locator("[data-howto=navigation]")).toBeVisible();
  await page.locator("[data-more-tabs] [data-sub-tab='progress']").click();
  await expect(page).toHaveURL(/\/progress/);
  // MORE stays lit on PROGRESS, and its own row shows PROGRESS picked.
  await expect(page.locator("nav[aria-label='Main navigation'] [data-tab='more']")).toHaveAttribute("aria-current", "page");
  await expect(page.locator("[data-more-tabs] [data-sub-tab='progress']")).toHaveAttribute("aria-selected", "true");
  for (const id of ["runs", "badges", "museum", "stats"]) {
    await expect(page.locator(`[data-sub-tabs='progress'] [data-sub-tab='${id}']`)).toBeVisible();
  }
  await page.locator("[data-sub-tab='stats']").click();
  await expect(page).toHaveURL(/#stats/);
  await page.goto("/more#stats");
  await expect(page).toHaveURL(/\/progress#stats/);
  expectClean(seen);
});

test("bottom bar: FACTORY, R&D LAB, HQ HUB, UPGRADES, MORE (5 buttons)", async ({ page }) => {
  const { save, opts } = midSave();
  const seen = await open(page, "/", save, opts);
  await tipsOff(page);
  const nav = page.locator("nav[aria-label='Main navigation'] [data-tab]");
  await expect(nav).toHaveCount(5);
  const ids = await nav.evaluateAll((els) => els.map((el) => el.getAttribute("data-tab")));
  expect(ids).toEqual(["game", "research", "hq", "boost", "more"]);
  await expect(page.locator("nav[aria-label='Main navigation'] [data-tab-label]")).toHaveText(["FACTORY", "R&D LAB", "HQ HUB", "UPGRADES", "MORE"]);
  await page.goto("/board");
  await expect(page).toHaveURL(/\/boost#bonuses/);
  await page.goto("/runs");
  await expect(page).toHaveURL(/\/progress#runs/);
  await expect(page.locator("nav[aria-label='Main navigation'] [data-tab='more']")).toHaveAttribute("aria-current", "page");
  await page.goto("/garage");
  await expect(page).toHaveURL(/\/facilities\/bench#saved/);
  expectClean(seen);
});

test("TECH search filters by visible name", async ({ page }) => {
  const { save, opts } = midSave();
  const seen = await open(page, "/tech", save, opts);
  await tipsOff(page);
  const box = page.locator("[data-search=tech]");
  await expect(box).toBeVisible();
  await box.fill("hollerith");
  await expect(page.locator("[data-research-item=tab-hollerith]")).toBeVisible();
  await page.locator("[data-search-clear=tech]").click();
  await expect(box).toHaveValue("");
  expectClean(seen);
});

test("Museum search does not leak locked names", async ({ page }) => {
  const { save, opts } = midSave();
  const seen = await open(page, "/progress#museum", save, opts);
  await tipsOff(page);
  const box = page.locator("[data-search=museum]");
  await expect(box).toBeVisible();
  const locked = page.locator("[data-museum-grid] [data-status=locked]").first();
  if (await locked.count()) {
    const id = await locked.getAttribute("data-exhibit");
    // A name search for a locked id (not shown as a name) should not reveal it
    // if we search a distinctive future name.
    await box.fill("Hooting 60HE");
    await expect(page.locator("[data-exhibit=kb-60he]")).toHaveCount(0);
    await page.locator("[data-search-clear=museum]").click();
    // empty query still lists locked exhibits
    if (id) await expect(page.locator(`[data-exhibit="${id}"]`)).toBeVisible();
  }
  expectClean(seen);
});

test("ready dots appear for unseen boosts and clear after viewing BOOST", async ({ page }) => {
  const { save, opts } = midSave({
    readySeen: { seeded: true, boost: [], research: [], tech: [], hq: [] },
    cash: 1e18,
    upgrades: {},
  });
  const seen = await open(page, "/", save, opts);
  await tipsOff(page);
  await expect(page.locator("[data-tab=boost] [data-ready-dot]")).toBeVisible();
  await page.locator("[data-tab=boost]").click();
  await page.waitForTimeout(300);
  await page.locator("[data-tab=game]").click();
  await expect(page.locator("[data-tab=boost] [data-ready-dot]")).toHaveCount(0);
  expectClean(seen);
});
