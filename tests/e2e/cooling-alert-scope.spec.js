// Tester clip, Dec 5, 2026: the cooling alert and the HEAT bar disagreed, the
// alert asked for a loop whose shop card said nothing was left to buy, and the
// better part (the CHx650 coolant unit) wasn't researched.
import { test, expect } from "@playwright/test";
import { expectClean, open } from "./helpers.js";
import { BUSINESSES } from "../../src/lib/gameConfig.js";
import { RESEARCH } from "../../src/lib/research.js";

const far = Date.now() + 9e9;
const quiet = { lastSeen: Date.now(), nextWindfallAt: far, nextDilemmaAt: far, nextBubbleAt: far, nextShortageAt: far };
// 16 Chippewa EX + 16 T3E need 128 units of chilled water; 81 loops give 81.
const late = (without = []) => ({
  version: 19, cash: 1e30, lifetime: 1e30, investors: 0, sawPit: true, starterGranted: true, hubSeen: true,
  tutorial: { seen: [], tips: [], tipsOff: true, done: true, skipped: false, replay: false },
  data: 1e9, techDone: RESEARCH.filter((r) => !r.soon && !without.includes(r.id)).map((r) => r.id),
  biz: BUSINESSES.map((b, i) => ({ id: b.id, owned: i <= BUSINESSES.findIndex((x) => x.id === "chatbots") ? 8 : 0, manager: false, running: false, progress: 0 })),
  facilities: { servers: { crayex: 16, t3e: 16, mgset: 200, flasharray: 3, chiller: 81 }, bench: {}, mine: {}, cluster: {} },
  supply: { copper: 1000 },
  ...quiet,
});

test("the HEAT bar shows the short pool, the same numbers as the alert, and the alert opens the TECH row", async ({ page }) => {
  const seen = await open(page, "/facilities/servers", late(["cool-cdu"]));
  const heat = page.locator("[data-room-status='servers'] [data-status-bar='cooling']");
  await expect(heat).toHaveAttribute("data-bad", "");
  const alert = heat.locator("[data-status-alert]");
  await expect(alert).toContainText("research Coolant distribution unit in TECH for the Glacier Works CHx650 coolant unit");
  await expect(alert).toContainText("TAP TO OPEN TECH");
  const text = (await alert.innerText()).replace(/\s+/g, " ");
  const pair = text.match(/\((.+?) for (.+?) of heat\)/);
  expect(pair).not.toBeNull();
  await expect(heat.locator("[data-status-value]")).toHaveText(`${pair[1]} / ${pair[2]} chilled-water`);
  await alert.click();
  await expect(page).toHaveURL(/\/research#tech-cool-cdu$/);
  await expect(page.locator("[data-research-item='cool-cdu']")).toBeVisible();
  expectClean(seen);
});

test("a loop that still helps never says there is nothing left to buy; the card gives the gain of one more", async ({ page }) => {
  const seen = await open(page, "/facilities/servers", late(["cool-cdu"]));
  await page.locator("[data-server-tab='room']").click();
  const value = page.locator("[data-part='chiller'] [data-part-value]");
  await expect(value).toContainText("for one more");
  await expect(value).toContainText("the room needs about 46 more");
  await expect(value).not.toContainText("no more parts");
  expectClean(seen);
});

test("once the CHx650 is researched the alert names it and a tap opens its shop row", async ({ page }) => {
  const seen = await open(page, "/facilities/servers", late());
  const alert = page.locator("[data-room-status='servers'] [data-status-bar='cooling'] [data-status-alert]");
  await expect(alert).toContainText("add a Glacier Works CHx650 coolant unit");
  await expect(alert).toContainText("TAP TO OPEN IT");
  await alert.click();
  await expect(page.locator("[data-part='cdu']")).toHaveAttribute("data-part-focus", "");
  expectClean(seen);
});
