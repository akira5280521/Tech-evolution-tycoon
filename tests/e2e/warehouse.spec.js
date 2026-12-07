// B2 Warehouse & Supply Vault and the 1F refinery (HQ slice 2, owner, Dec 7,
// 2026): every material on a shelf, bigger bins bought there, refining there.
import { test, expect } from "@playwright/test";
import { expectClean, open, saved, tipsOff } from "./helpers.js";
import { BUSINESSES } from "../../src/lib/gameConfig.js";
import { RESEARCH } from "../../src/lib/research.js";

const far = Date.now() + 9e9;
const at = (era, over = {}) => ({
  version: 19, cash: 1e12, lifetime: 1e12, investors: 0, sawPit: true, starterGranted: true, hubSeen: true,
  tutorial: { seen: [], tips: [], tipsOff: true, done: true, skipped: false, replay: false },
  data: 1e6, techDone: RESEARCH.filter((r) => !r.soon).map((r) => r.id),
  biz: BUSINESSES.map((b, i) => ({ id: b.id, owned: i <= BUSINESSES.findIndex((x) => x.id === era) ? 8 : 0, manager: false, running: false, progress: 0 })),
  facilities: { servers: {}, bench: {}, mine: {}, cluster: {} },
  lastSeen: Date.now(), nextWindfallAt: far, nextDilemmaAt: far, nextBubbleAt: far, nextShortageAt: far,
  ...over,
});

test("B2 opens the warehouse: a shelf per material, filled as its bins fill", async ({ page }) => {
  const seen = await open(page, "/rigs", at("tubes", { supply: { wood: 0, copper: 900, glass: 300 } }));
  await tipsOff(page);
  await page.locator("[data-hub-room='warehouse-shelves']").click();
  await expect(page).toHaveURL(/\/warehouse$/);
  await expect(page.locator("[data-warehouse] [data-shelf]").first()).toBeVisible();
  await expect(page.locator("[data-shelf='wood']")).toHaveAttribute("data-shelf-frame", "0");
  await expect(page.locator("[data-shelf='glass']")).toHaveAttribute("data-shelf-frame", "1");
  await expect(page.locator("[data-shelf='copper'] [data-shelf-count]")).toContainText("900 /");
  await expect(page.locator("[data-shelf='wafers']")).toHaveCount(0);
  await expect(page.locator("[data-shelf='copper'] [data-tier]")).toHaveCount(12);
  // the shelf picture is drawn sharp, from the strip
  await expect(page.locator("[data-shelf='copper'] [data-shelf-art]")).toHaveAttribute("style", /\/rooms\/hq\/warehouse-shelf\.png/);
  await expect(page.locator("[data-shelf='copper'] [data-shelf-art]")).toHaveCSS("image-rendering", "pixelated");
  // HQ stays the current tab, and BACK returns to HQ
  await expect(page.locator("[data-tab='hq'][aria-current='page']")).toBeVisible();
  await page.locator("[data-back]").click();
  await expect(page).toHaveURL(/\/rigs$/);
  expectClean(seen);
});

test("BIGGER BINS on a shelf buys the next bins and lights a tier", async ({ page }) => {
  const seen = await open(page, "/warehouse", at("tubes"));
  await tipsOff(page);
  const copper = page.locator("[data-shelf='copper']");
  await expect(copper).toHaveAttribute("data-shelf-level", "0");
  await copper.locator("[data-shelf-upgrade]").click();
  await expect(copper).toHaveAttribute("data-shelf-level", "1");
  await expect(copper.locator("[data-tier='bought']")).toHaveCount(1);
  await expect.poll(async () => (await saved(page)).storage?.copper).toBe(1);
  expectClean(seen);
});

test("1F REFINERY: locked before Integrated Circuits, then refines from the warehouse", async ({ page }) => {
  const seen = await open(page, "/rigs", at("tubes"));
  await tipsOff(page);
  await expect(page.locator("[data-hq-floor='game'] [data-hub-room='game-refinery']")).toHaveAttribute("data-locked", "");
  await page.close();

  const page2 = await page.context().newPage();
  const seen2 = await open(page2, "/rigs", at("cpu", { supply: { copper: 5000 } }));
  await tipsOff(page2);
  await page2.locator("[data-hq-floor='game'] [data-hub-room='game-refinery']").click();
  await expect(page2).toHaveURL(/\/warehouse#refinery$/);
  await expect(page2.locator("[data-refinery='open']")).toBeVisible();
  await page2.locator("[data-refine-start='ofcopper']").click();
  await expect(page2.locator("[data-refine-running]")).toContainText("Refining 100 OF copper");
  await expect.poll(async () => (await saved(page2)).refineJob?.id).toBe("ofcopper");
  expectClean(seen);
  expectClean(seen2);
});

test("the machine room's DISK STORAGE moved up to 4F", async ({ page }) => {
  const seen = await open(page, "/rigs", at("tubes"));
  await tipsOff(page);
  await expect(page.locator("[data-hq-floor='plants'] [data-hub-room='storage-room']")).toContainText("DISK STORAGE");
  await expect(page.locator("[data-hq-floor='storage'] [data-hub-room='storage-room']")).toHaveCount(0);
  await page.locator("[data-hub-room='storage-room']").click();
  await expect(page).toHaveURL(/\/facilities\/servers#storage$/);
  expectClean(seen);
});
