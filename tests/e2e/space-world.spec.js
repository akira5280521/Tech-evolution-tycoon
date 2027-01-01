// Space Age Stage 3 C2 (Andrew, Dec 20, 2026): the EARTH | SPACE switch, Space
// rows, the masked next row, the SPACE cash label, the space-open tip and the
// SPACE AGE guide. Nothing about Space shows before the first fork.
import { test, expect } from "@playwright/test";
import { expectClean, open, tipsOff, saved } from "./helpers.js";
import { SAVE_VERSION } from "../../src/lib/gameSave.js";

const save = (extra = {}) => ({
  version: SAVE_VERSION,
  cash: 5e6,
  lifetime: 5e6,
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
const SPACE = { cash: 5e5, lifetime: 5e5, biz: [{ id: "rockets", owned: 12, manager: true }], upgrades: {}, upgradeJob: null };
const PREFORK = { singularities: 0 };

async function toSpace(page) {
  await page.locator("[data-world='space']").click();
  await expect(page.locator("[data-world-toggle]")).toHaveAttribute("data-world-toggle", "space");
}

test("before the first fork: no switch, no SPACE label, no Space rows, no SPACE AGE guide", async ({ page }) => {
  const errs = await open(page, "/", save(PREFORK));
  await tipsOff(page);
  await expect(page.locator("[data-row]").first()).toBeVisible();
  await expect(page.locator("[data-world-toggle]")).toHaveCount(0);
  await expect(page.locator("[data-cash-world]")).toHaveCount(0);
  await expect(page.locator("[data-row='rockets']")).toHaveCount(0);
  await expect(page.locator("[data-space-locked]")).toHaveCount(0);
  await expect(page.getByText(/Sounding Rocket|SPACE AGE/)).toHaveCount(0);
  await page.goto("/more#howto");
  await expect(page.locator("[data-howto='howto-starter']")).toBeVisible();
  await expect(page.locator("[data-howto='howto-space']")).toHaveCount(0);
  await expect(page.getByText("SPACE AGE")).toHaveCount(0);
  expectClean(errs);
});

test("after the fork: the switch shows EARTH, and How to Play has the SPACE AGE guide", async ({ page }) => {
  const errs = await open(page, "/", save({ worlds: { space: SPACE } }));
  await tipsOff(page);
  const toggle = page.locator("[data-world-toggle]");
  await expect(toggle).toHaveAttribute("data-world-toggle", "earth");
  await expect(toggle.locator("[data-world='earth']")).toHaveAttribute("aria-pressed", "true");
  await expect(page.locator("[data-supply]")).toBeVisible();
  // UI redesign R1: the switch sits in the top bar, between the hint bulb
  // (the gear went on Jan 1, 2027) and the alert button, above the stats bar.
  const [hud, sw, bulb, alert] = await Promise.all([page.locator("[data-cash-panel]").boundingBox(), toggle.boundingBox(), page.locator("[data-hud-top] [data-hint-bulb]").boundingBox(), page.locator("[data-hud-alert]").boundingBox()]);
  expect(sw.y + sw.height).toBeLessThanOrEqual(hud.y + 1);
  expect(sw.x).toBeGreaterThan(bulb.x + bulb.width - 1);
  expect(sw.x + sw.width).toBeLessThanOrEqual(alert.x + 1);
  // The switch adds nothing to the bottom bar (FACTORY, R&D LAB, HQ HUB, UPGRADES, MORE).
  await expect(page.locator("nav[aria-label='Main navigation'] a, nav[aria-label='Main navigation'] button")).toHaveCount(5);
  await page.goto("/more#howto");
  await expect(page.locator("[data-howto='howto-space']")).toBeVisible();
  expectClean(errs);
});

test("the one-time space-open tip points at the switch", async ({ page }) => {
  const s = save({ worlds: { space: SPACE } });
  s.tutorial = { ...s.tutorial, tipsOff: false };
  const errs = await open(page, "/", s);
  await expect(page.locator("[data-tip='space-open']")).toBeVisible();
  await expect(page.locator("[data-tip='space-open']")).toHaveAttribute("data-tip-target", "[data-world-toggle]");
  await page.locator("[data-tip-ok]").click();
  await expect(page.locator("[data-tip='space-open']")).toHaveCount(0);
  expectClean(errs);
});

test("SPACE: Space rows and cash only; the next row is masked until you own one of the row before", async ({ page }) => {
  const errs = await open(page, "/", save({ worlds: { space: SPACE } }));
  await tipsOff(page);
  await toSpace(page);
  await expect(page.locator("[data-cash-world='space']")).toHaveText("SPACE");
  await expect(page.locator("[data-row='rockets']")).toBeVisible();
  await expect(page.locator("[data-row='satellites']")).toBeVisible();
  // Earth's rows, materials, sections and goal chips wait on Earth.
  for (const sel of ["[data-row='tubes']", "[data-supply]", "[data-section-toggle]", "[data-next-goal]", "[data-starter-goal]", "[data-locked-era]:not([data-space-locked])"]) {
    await expect(page.locator(sel)).toHaveCount(0);
  }
  // Moon Landers (c. 1969) waits for a Satellite: year, ??? and a shape only.
  const locked = page.locator("[data-space-locked='2']");
  await expect(locked).toBeVisible();
  await expect(locked).toContainText("???");
  await expect(locked).toContainText("c. 1969");
  await expect(locked).toContainText("Own 1 Satellite");
  await expect(page.getByText("Moon Landers")).toHaveCount(0);
  await expect(locked.locator("img.locked-rim")).toHaveCount(1);
  // Buy a Satellite: the row opens at once, no opening timer.
  await page.locator("[data-buy='satellites']").click();
  await expect(page.locator("[data-row='landers']")).toBeVisible();
  await expect(page.locator("[data-row='landers']")).toContainText("Moon Landers");
  await expect(page.locator("[data-space-locked='3']")).toContainText("c. 1981");
  expectClean(errs);
});

test("the Space row's ? explains the Space rules", async ({ page }) => {
  const errs = await open(page, "/", save({ worlds: { space: SPACE } }));
  await tipsOff(page);
  await toSpace(page);
  await page.locator("[data-row='rockets'] [data-help]").first().click();
  await expect(page.getByRole("heading", { name: "SOUNDING ROCKETS", exact: true })).toBeVisible();
  await expect(page.getByText(/Space has its own cash/)).toBeVisible();
  expectClean(errs);
});

test("switching back and forth keeps each world's cash; Space stays on screen after a reload", async ({ page }) => {
  const errs = await open(page, "/", save({ worlds: { space: SPACE } }));
  await tipsOff(page);
  await toSpace(page);
  await expect(page.locator("[data-cash]")).toHaveAttribute("data-exact", /^\$5[0-9]{2},/);
  await page.locator("[data-world='earth']").click();
  await expect(page.locator("[data-world-toggle]")).toHaveAttribute("data-world-toggle", "earth");
  await expect(page.locator("[data-row='tubes'], [data-row]").first()).toBeVisible();
  await expect(page.locator("[data-cash-world]")).toHaveCount(0);
  await expect(page.locator("[data-supply]")).toBeVisible();
  await toSpace(page);
  await expect.poll(async () => (await saved(page))?.activeWorld, { timeout: 15000 }).toBe("space");
  const s = await saved(page);
  expect(s.biz.length).toBeGreaterThan(9);
  expect(s.worlds.space.biz[0].owned).toBe(12);
  await page.reload();
  await expect(page.locator("[data-world-toggle]")).toHaveAttribute("data-world-toggle", "space");
  await expect(page.locator("[data-row='rockets']")).toBeVisible();
  expectClean(errs);
});
