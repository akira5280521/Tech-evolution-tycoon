// Moon Rocks (Space Age Stage 4; Andrew, Dec 20, 2026): earned live from Space,
// spent in BOOST > BONUSES on permanent Earth boosts, nothing before the fork.
import { test, expect } from "@playwright/test";
import { expectClean, open, tipsOff, saved } from "./helpers.js";
import { SAVE_VERSION } from "../../src/lib/gameSave.js";
import { MOON_UNIT } from "../../src/lib/moonRocks.js";

const save = (extra = {}) => ({
  version: SAVE_VERSION,
  cash: 5e9,
  lifetime: 5e9,
  investors: 50,
  lastSeen: Date.now(),
  sawPit: true,
  starterGranted: true,
  hubSeen: true,
  tutorial: { seen: [], tips: [], tipsOff: true, done: true, skipped: false, replay: false, toursReady: true, toursDone: [] },
  singularities: 1,
  biz: [{ owned: 30, manager: true }, { owned: 26, manager: true }, { owned: 12, manager: true }],
  ...extra,
});
const space = (lifetime, extra = {}) => ({ cash: 1e6, lifetime, biz: [{ id: "rockets", owned: 300, manager: true }], upgrades: {}, upgradeJob: null, ...extra });
const ROCKS = (have, levels = {}) => ({ have, earned: have, spent: 0, run: 0, levels });

test("before the first fork: no Moon Rocks anywhere", async ({ page }) => {
  const errs = await open(page, "/boost#bonuses", save({ singularities: 0 }));
  await tipsOff(page);
  await expect(page.locator("[data-boost-total]")).toBeVisible();
  await expect(page.locator("[data-moon-panel]")).toHaveCount(0);
  await expect(page.getByText(/MOON ROCKS/i)).toHaveCount(0);
  await page.goto("/");
  await expect(page.locator("[data-moon-chip]")).toHaveCount(0);
  expectClean(errs);
});

test("Space earnings pay Moon Rocks live, shown on the Space screen chip", async ({ page }) => {
  // Just under the first rock: the managed rockets push it over.
  const errs = await open(page, "/", save({ worlds: { space: space(MOON_UNIT - 1) }, activeWorld: "space" }));
  await tipsOff(page);
  const chip = page.locator("[data-moon-chip]");
  await expect(chip).toBeVisible();
  await expect(page.locator("[data-moon-chip-have]")).toHaveText("1", { timeout: 10000 });
  await expect(chip).toContainText("earned");
  await expect.poll(async () => (await saved(page))?.moonRocks?.earned, { timeout: 15000 }).toBe(1);
  // Earth's screen has no chip.
  await page.locator("[data-world='earth']").click();
  await expect(page.locator("[data-moon-chip]")).toHaveCount(0);
  expectClean(errs);
});

test("BONUSES: buying a level spends rocks, raises the boost, and Earth earns more", async ({ page }) => {
  const errs = await open(page, "/boost#bonuses", save({ worlds: { space: space(0) }, moonRocks: ROCKS(3) }));
  await tipsOff(page);
  const panel = page.locator("[data-moon-panel]");
  await expect(panel).toBeVisible();
  await expect(page.locator("[data-moon-have]")).toHaveText("3");
  const total = async () => Number((await page.locator("[data-boost-total]").innerText()).match(/x([\d.,]+)/)[1].replace(/,/g, ""));
  const before = await total();
  await page.locator("[data-moon-buy='income']").click();
  await expect(page.locator("[data-moon-boost='income']")).toHaveAttribute("data-level", "1");
  await expect(page.locator("[data-moon-have]")).toHaveText("2");
  await page.locator("[data-moon-buy='income']").click();
  await expect(page.locator("[data-moon-boost='income']")).toHaveAttribute("data-level", "2");
  await expect(page.locator("[data-moon-have]")).toHaveText("0");
  await expect(page.locator("[data-moon-buy='income']")).toBeDisabled();
  expect(await total()).toBeCloseTo(before * 1.04, 1);
  await expect.poll(async () => (await saved(page))?.moonRocks?.levels?.income, { timeout: 15000 }).toBe(2);
  await page.reload();
  await expect(page.locator("[data-moon-boost='income']")).toHaveAttribute("data-level", "2");
  expectClean(errs);
});

test("the boosts are Earth's: Space income doesn't move", async ({ page }) => {
  const rate = async () => (await page.locator("[data-cash-rate-value]").innerText()).trim();
  let errs = await open(page, "/", save({ worlds: { space: space(0) }, activeWorld: "space" }));
  await tipsOff(page);
  const plain = await rate();
  expectClean(errs);
  errs = await open(page, "/", save({ worlds: { space: space(0) }, activeWorld: "space", moonRocks: ROCKS(0, { income: 50, cycles: 25 }) }));
  await tipsOff(page);
  expect(await rate()).toBe(plain);
  expectClean(errs);
});

test("MORE > STATS and How to Play mention Moon Rocks after the fork", async ({ page }) => {
  const errs = await open(page, "/progress#stats", save({ worlds: { space: space(0) }, moonRocks: { have: 2, earned: 5, spent: 3, run: 0, levels: { income: 2 } } }));
  await tipsOff(page);
  await expect(page.locator("[data-stats-moon]")).toContainText("5 earned · 3 spent · 2 to spend");
  await page.goto("/more#howto");
  await page.locator("[data-howto='howto-space'] summary").click();
  await expect(page.locator("[data-howto='howto-space']")).toContainText("MOON ROCKS");
  expectClean(errs);
});
