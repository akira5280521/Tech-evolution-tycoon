// 5F Executive Suite & Contracts (HQ slice 2, owner, Dec 7, 2026): the
// contract desk on BOOST, and contracts that take older materials from the
// warehouse when handed in, never on accept.
import { test, expect } from "@playwright/test";
import { expectClean, open, saved, tipsOff } from "./helpers.js";
import { BUSINESSES } from "../../src/lib/gameConfig.js";

const far = Date.now() + 9e9;
const at = (era, over = {}) => ({
  version: 19, cash: 1e9, lifetime: 1e9, investors: 0, sawPit: true, starterGranted: true, hubSeen: true,
  tutorial: { seen: [], tips: [], tipsOff: true, done: true, skipped: false, replay: false },
  data: 1e3, techDone: [],
  biz: BUSINESSES.map((b, i) => ({ id: b.id, owned: i <= BUSINESSES.findIndex((x) => x.id === era) ? 8 : 0, manager: false, running: false, progress: 0 })),
  facilities: { servers: {}, bench: {}, mine: {}, cluster: {} },
  eventsDone: ["moore", "moth"], contractsDone: ["census", "codebreak", "ballistics"],
  lastSeen: Date.now(), nextWindfallAt: far, nextDilemmaAt: far, nextBubbleAt: far, nextShortageAt: far,
  ...over,
});

test("5F CONTRACTS: the airline contract lists its materials, and accepting takes nothing", async ({ page }) => {
  const seen = await open(page, "/boost#contracts", at("mainframes", { supply: { copper: 120, glass: 900 } }), { historyEvents: true });
  await tipsOff(page);
  const desk = page.locator("[data-contract-desk='airline']");
  await expect(desk).toHaveAttribute("data-contract-status", "offered");
  await expect(desk.locator("[data-contract-material='copper']")).toContainText("400 copper (have 120)");
  await expect(desk.locator("[data-contract-material='copper']")).toHaveAttribute("data-short", "");
  await expect(desk.locator("[data-contract-material='glass']")).not.toHaveAttribute("data-short", "");
  await desk.locator("[data-desk-accept]").click();
  await expect(desk).toHaveAttribute("data-contract-status", "active");
  await expect.poll(async () => (await saved(page)).contract?.status).toBe("active");
  expect((await saved(page)).supply.copper).toBeGreaterThanOrEqual(120);
  expectClean(seen);
});

test("runs done but the shelves are short: it waits; with stock it is handed in and paid", async ({ page }) => {
  const now = Date.now();
  const running = { id: "airline", status: "active", progress: 150, acceptedAt: now - 60e3, deadlineAt: now - 1000, remainMs: 0 };
  const seen = await open(page, "/boost#contracts", at("mainframes", { supply: { copper: 10, glass: 900 }, contract: running }), { historyEvents: true });
  await tipsOff(page);
  const desk = page.locator("[data-contract-desk='airline']");
  await expect(desk.locator("[data-contract-progress]")).toContainText("waiting for materials");
  await page.waitForTimeout(1500);
  await expect(desk).toHaveAttribute("data-contract-status", "active");
  await page.close();

  const page2 = await page.context().newPage();
  const seen2 = await open(page2, "/boost#contracts", at("mainframes", { tokens: 0, supply: { copper: 450, glass: 250 }, contract: running }), { historyEvents: true });
  await tipsOff(page2);
  await expect.poll(async () => (await saved(page2)).contractsDone || []).toContain("airline");
  const s = await saved(page2);
  expect(s.supply.glass).toBeLessThan(250);
  expect(s.supply.copper).toBeLessThan(450);
  await expect(page2.locator("[data-contract-done='airline']")).toBeVisible();
  expectClean(seen);
  expectClean(seen2);
});

test("the 5F floor card has a CONTRACTS room that opens the desk", async ({ page }) => {
  const seen = await open(page, "/rigs", at("tubes"), { historyEvents: true });
  await tipsOff(page);
  await page.locator("[data-hub-room='boost-contracts']").click();
  await expect(page).toHaveURL(/\/boost#contracts$/);
  await expect(page.locator("[data-boost-contracts]")).toBeVisible();
  await expect(page.locator("[data-contract-none]")).toContainText("Next: AIRLINE RESERVATIONS, with Mainframes.");
  expectClean(seen);
});
