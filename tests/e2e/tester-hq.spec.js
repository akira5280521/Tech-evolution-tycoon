// GD-45, tester feedback Dec 3, 2026: HQ status bars (fill = made, marker =
// needed), no false "Cooling short", MAXED at a part's cap, and a storage
// sheet whose SWAP button holds still and whose footer hides nothing.
import { test, expect } from "@playwright/test";
import { expectClean, open, SAVES, tipsOff } from "./helpers.js";
import { BUSINESSES } from "../../src/lib/gameConfig.js";
import { RESEARCH } from "../../src/lib/research.js";

const far = Date.now() + 9e9;
const quiet = { lastSeen: Date.now(), nextWindfallAt: far, nextDilemmaAt: far, nextBubbleAt: far, nextShortageAt: far };
const late = (servers) => ({
  version: 19, cash: 1e30, lifetime: 1e30, investors: 0, sawPit: true, starterGranted: true, hubSeen: true,
  tutorial: { seen: [], tips: [], tipsOff: true, done: true, skipped: false, replay: false },
  data: 1e9, techDone: RESEARCH.filter((r) => !r.soon).map((r) => r.id),
  biz: BUSINESSES.map((b, i) => ({ id: b.id, owned: i <= BUSINESSES.findIndex((x) => x.id === "chatbots") ? 8 : 0, manager: false, running: false, progress: 0 })),
  facilities: { servers, bench: {}, mine: {}, cluster: {} },
  ...quiet,
});
const mark = (page, id) => page.locator(`[data-room-status='servers'] [data-status-bar='${id}']`).getAttribute("data-mark").then(Number);
const fill = (page, id) => page.locator(`[data-room-status='servers'] [data-status-bar='${id}']`).getAttribute("data-fill").then(Number);

test("the demand marker moves with the machines while the supply fill stays", async ({ page, browser }) => {
  const seen = await open(page, "/facilities/servers", late({ cray1: 1, mgset: 6, freon: 6, pack3330: 1 }));
  const heat1 = await mark(page, "cooling");
  const power1 = await mark(page, "power");
  expect(await fill(page, "cooling")).toBeGreaterThan(heat1);
  await expect(page.locator("[data-room-status='servers'] [data-status-bar][data-bad]")).toHaveCount(0);
  // A second machine in a fresh tab: more heat and draw, same coolers and sets.
  const ctx = await browser.newContext();
  const two = await ctx.newPage();
  const seen2 = await open(two, "/facilities/servers", late({ cray1: 2, mgset: 6, freon: 6, pack3330: 1 }));
  expect(await mark(two, "cooling")).toBeGreaterThan(heat1);
  expect(await mark(two, "power")).toBeGreaterThan(power1);
  expectClean(seen);
  expectClean(seen2);
  await ctx.close();
});

test("a chilled-water room past 60 loops: bar and alert agree, and the cap has grown so more can be bought", async ({ page }) => {
  const seen = await open(page, "/facilities/servers", late({ crayex: 13, chiller: 60, generator: 60, r710: 2, dlc: 10, smartups: 4, hdd1t: 1 }));
  const heat = page.locator("[data-room-status='servers'] [data-status-bar='cooling']");
  await expect(heat).toHaveAttribute("data-bad", "");
  expect(await fill(page, "cooling")).toBeLessThan(await mark(page, "cooling"));
  await expect(heat.locator("[data-status-alert]")).toContainText("Chilled-water cooling short in the machine room");
  await expect(heat.locator("[data-status-alert]")).not.toContainText("most you can own");
  // 13 Chippewa EX need 65 loops, so the 60-loop floor has moved up: BUY, not MAXED.
  await page.locator("[data-server-tab='room']").click();
  const loop = page.locator("[data-part='chiller']");
  await expect(loop.locator("[data-action='buy-chiller']")).toBeVisible();
  await expect(loop.locator("[data-part-maxed]")).toHaveCount(0);
  await expect(page.locator("[data-part='cdu'] [data-action='buy-cdu']")).toContainText("BUY");
  expectClean(seen);
});

test("loops at the live cap read MAXED with that number; a full room is cooled with no cap in the way", async ({ page, browser }) => {
  const seen = await open(page, "/facilities/servers", late({ crayex: 13, chiller: 65, generator: 60, r710: 2, dlc: 10, smartups: 4, hdd1t: 1 }));
  await page.locator("[data-server-tab='room']").click();
  const loop = page.locator("[data-part='chiller']");
  await expect(loop.locator("[data-part-maxed]")).toContainText("MAXED · 65 OF 65");
  await expect(loop.locator("[data-maxed-note]")).toContainText("grows with the machines");
  await expect(loop.locator("[data-action='buy-chiller']")).toHaveCount(0);
  await expect(page.locator("[data-room-status='servers'] [data-status-bar='cooling']")).not.toHaveAttribute("data-bad", "");
  // 24 EX need 120 loops; 24 coolant units (5 loops each) carry them too.
  const ctx = await browser.newContext();
  const full = await ctx.newPage();
  const seen2 = await open(full, "/facilities/servers", late({ crayex: 24, cdu: 24, generator: 60, r710: 2, dlc: 10, smartups: 4, hdd1t: 1 }));
  await expect(full.locator("[data-room-status='servers'] [data-status-bar='cooling']")).not.toHaveAttribute("data-bad", "");
  expectClean(seen);
  expectClean(seen2);
  await ctx.close();
});

test("a machine room past 60 motor-generator sets: the cap has grown so more can be bought", async ({ page, browser }) => {
  const seen = await open(page, "/facilities/servers", late({ crayex: 13, chiller: 65, mgset: 60 }));
  const power = page.locator("[data-room-status='servers'] [data-status-bar='power']");
  await expect(power).toHaveAttribute("data-bad", "");
  expect(await fill(page, "power")).toBeLessThan(await mark(page, "power"));
  await expect(power.locator("[data-status-alert]")).toContainText("Power short in the machine room");
  await expect(power.locator("[data-status-alert]")).not.toContainText("most you can own");
  await page.locator("[data-server-tab='room']").click();
  const set = page.locator("[data-part='mgset']");
  await expect(set.locator("[data-action='buy-mgset']")).toBeVisible();
  await expect(set.locator("[data-part-maxed]")).toHaveCount(0);
  // At the live cap of 65, MAXED names that number.
  const ctx = await browser.newContext();
  const full = await ctx.newPage();
  const seen2 = await open(full, "/facilities/servers", late({ crayex: 13, chiller: 65, mgset: 65 }));
  await full.locator("[data-server-tab='room']").click();
  const maxed = full.locator("[data-part='mgset']");
  await expect(maxed.locator("[data-part-maxed]")).toContainText("MAXED · 65 OF 65");
  await expect(maxed.locator("[data-maxed-note]")).toContainText("grows with the machines that need this power");
  await expect(maxed.locator("[data-action='buy-mgset']")).toHaveCount(0);
  await expect(full.locator("[data-room-status='servers'] [data-status-bar='power']")).not.toHaveAttribute("data-bad", "");
  expectClean(seen);
  expectClean(seen2);
  await ctx.close();
});

test("room equipment at its cap reads MAXED with no price", async ({ page }) => {
  const seen = await open(page, "/facilities/servers", late({ crayex: 2, chiller: 60, mgset: 60, generator: 2 }));
  await page.locator("[data-server-tab='room']").click();
  for (const id of ["chiller", "mgset"]) {
    const card = page.locator(`[data-part='${id}']`);
    await expect(card.locator("[data-part-maxed]")).toContainText("MAXED · 60 OF 60");
    await expect(card.locator("[data-part-maxed-badge]")).toBeVisible();
    await expect(card.locator(`[data-action='buy-${id}']`)).toHaveCount(0);
    await expect(card).not.toContainText("BUY $");
  }
  // One under the cap still has its BUY button.
  await expect(page.locator("[data-part='generator'] [data-action='buy-generator']")).toContainText("BUY");
  expectClean(seen);
});

test("SWAP holds still while the wood bins sit at the cap", async ({ page }) => {
  const base = SAVES.mid;
  const biz = base.biz.map((row) => ({ ...row, manager: false, running: false }));
  const seen = await open(page, "/", { ...base, biz, lastSeen: Date.now(), bestEra: 30, cash: 1e15, supply: { ...(base.supply || {}), copper: 5000, wood: 1e15 } });
  await tipsOff(page);
  await page.locator("[data-material='copper']").click();
  await page.locator("[data-swap-target]").selectOption("wood");
  const swap = page.locator("[data-swap='copper']");
  const states = new Set();
  for (let i = 0; i < 8; i++) {
    states.add(`${await swap.getAttribute("data-swap-status")}|${await swap.isDisabled()}`);
    await page.waitForTimeout(250);
  }
  expect([...states]).toEqual(["full|true"]);
  await expect(swap).toContainText("WOOD BINS FULL");
  expectClean(seen);
});

for (const [w, h] of [[360, 640], [412, 915]]) {
  test(`storage sheet at ${w}x${h}: the panels scroll above the footer and nothing hides behind it`, async ({ page }) => {
    await page.setViewportSize({ width: w, height: h });
    const base = SAVES.mid;
    const seen = await open(page, "/", { ...base, lastSeen: Date.now(), bestEra: 30, cash: 1e15, supply: { ...(base.supply || {}), copper: 5000 } });
    await tipsOff(page);
    await page.locator("[data-material='copper']").click();
    const sheet = page.locator("[data-storage-sheet='copper']");
    await expect(sheet).toBeVisible();
    const r = await page.evaluate(() => {
      const body = document.querySelector("[data-storage-sheet] .hint-sheet-body");
      body.scrollTop = body.scrollHeight;
      const b = body.getBoundingClientRect();
      const a = document.querySelector("[data-storage-sheet] .hint-sheet-actions").getBoundingClientRect();
      const s = document.querySelector("[data-storage-sheet]").getBoundingClientRect();
      const swap = document.querySelector("[data-swap]").getBoundingClientRect();
      return { bodyBottom: b.bottom, actTop: a.top, sheetTop: s.top, swapBottom: swap.bottom, vh: innerHeight };
    });
    expect(r.sheetTop).toBeGreaterThanOrEqual(0);
    expect(r.bodyBottom).toBeLessThanOrEqual(r.actTop + 0.5);
    // Scrolled to the end, the last control sits fully above the footer.
    expect(r.swapBottom).toBeLessThanOrEqual(r.bodyBottom + 0.5);
    // Back at the top, the first line is in view.
    await sheet.locator(".hint-sheet-body").evaluate((el) => { el.scrollTop = 0; });
    await expect(sheet.locator("[data-storage-blurb]")).toBeInViewport();
    expectClean(seen);
  });
}
