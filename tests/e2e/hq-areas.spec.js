// HQ is the menu for each plant and the Hardware Museum. The servers page
// shows the starter rate clearly, and tape drives wait for TECH research.
import { test, expect } from "@playwright/test";
import { expectClean, open, tipsOff } from "./helpers.js";
import { BUSINESSES } from "../../src/lib/gameConfig.js";
import { SAVE_VERSION } from "../../src/lib/gameSave.js";

const far = () => Date.now() + 9e9;
const through = (id, extra = {}) => {
  const last = BUSINESSES.findIndex((b) => b.id === id);
  return {
    version: SAVE_VERSION,
    cash: 5e6,
    lifetime: 1e7,
    data: 10,
    investors: 0,
    lastSeen: Date.now(),
    sawPit: true,
    starterGranted: true,
    hubSeen: true,
    tutorial: { seen: [], tips: [], tipsOff: true, done: true, skipped: false, replay: false, toursReady: true, toursDone: ["tour-servers", "tour-bench", "tour-mine", "tour-cluster"] },
    nextWindfallAt: far(), nextDilemmaAt: far(), nextBubbleAt: far(), nextShortageAt: far(),
    supply: { wood: 100, paper: 100, sand: 100, copper: 100, glass: 50, filament: 20 },
    facilities: { servers: { tab601: 1 }, bench: {}, mine: {}, cluster: {} },
    biz: BUSINESSES.map((b, i) => ({
      id: b.id, owned: i <= last ? 8 : 0, manager: i <= last, running: false, progress: 0, commissionUntil: 0,
    })),
    ...extra,
  };
};

test("HQ opens each plant on its own page, and the Museum card leaves More", async ({ page }) => {
  const seen = await open(page, "/rigs", through("tubes"));
  await tipsOff(page);
  // The machine room, and the workbench as the one next expansion.
  await expect(page.locator("[data-hub-item]")).toHaveCount(2);
  await page.locator("[data-hub-item='servers']").click();
  await expect(page).toHaveURL(/\/facilities\/servers$/);
  await expect(page.locator("[data-facility='servers']")).toBeVisible();
  await expect(page.locator("[data-facility='mine']")).toHaveCount(0);
  await expect(page.locator("[data-facility-yield]")).toContainText("+0.005");
  await expect(page.getByText("Add a GPU")).toHaveCount(0);
  await expect(page.getByText("Irwell Mark 1")).toHaveCount(0);
  await page.getByRole("link", { name: "< BACK" }).click();
  await expect(page).toHaveURL(/\/rigs$/);
  await page.goto("/museum");
  await expect(page).toHaveURL(/\/progress#museum/);
  await expect(page.locator("[data-hw-museum]")).toBeVisible();
  await page.goto("/more#settings");
  await page.locator("nav[aria-label='Main navigation']").waitFor();
  await expect(page.locator("[data-more-tabs]")).not.toContainText("MUSEUM");
  expectClean(seen);
});

test("a tape drive cannot be bought until its TECH project is done", async ({ page }) => {
  const seen = await open(page, "/facilities/servers", through("mainframes", { techDone: [] }));
  await tipsOff(page);
  await page.locator("[data-server-tab='room']").click();
  const tape = page.locator("[data-part='tape']");
  await expect(tape).toBeVisible();
  await expect(tape.locator("[data-part-lock]")).toContainText(/Research/);
  await expect(tape.locator('[data-action="buy-tape"]')).toBeDisabled();
  expectClean(seen);
});

test("How to Play locks later facility guides until their era", async ({ page }) => {
  const seen = await open(page, "/more#howto", through("tubes"));
  await tipsOff(page);
  await expect(page.locator("[data-howto='howto-starter']")).toBeVisible();
  await expect(page.locator("[data-howto='howto-museum']")).toBeVisible();
  await expect(page.locator("[data-howto='howto-bench']")).toHaveAttribute("data-howto-locked", "");
  await expect(page.locator("[data-howto='howto-bench']")).toContainText("LOCKED · Unlocks with Home Computers");
  await expect(page.locator("[data-howto='howto-bench']")).not.toContainText("COMING SOON");
  expectClean(seen);
});

test("HQ is a building of department cards with room tiles, and every menu has an HQ breadcrumb", async ({ page }) => {
  const seen = await open(page, "/rigs", "late");
  await tipsOff(page);
  const floors = page.locator("[data-hq-floor]");
  // The B2-to-5F directory (src/lib/hqFloors.js); the lobby picture is G.
  await expect(floors).toHaveCount(7);
  const ids = await floors.evaluateAll((els) => els.map((el) => el.getAttribute("data-hq-floor")));
  expect(ids).toEqual(["boost", "plants", "bench", "rd", "game", "progress", "storage"]);
  await expect(page.locator("[data-hq-floor] [data-floor-label]")).toHaveText(["5F", "4F", "3F", "2F", "1F", "B1", "B2"]);
  await expect(page.locator("[data-breadcrumb]")).toHaveCount(0);
  await page.locator("[data-hub-room='rd-tech']").click();
  await expect(page).toHaveURL(/\/research#tech/);
  await expect(page.locator("[data-floor-bar] [data-floor-current]")).toHaveAttribute("data-floor-link", "rd");
  await page.locator("nav[aria-label='Main navigation'] [data-tab='hq']").click();
  await expect(page).toHaveURL(/\/rigs$/);
  await page.locator("[data-hub-item='servers']").click();
  await expect(page.locator("[data-floor-bar] [data-floor-current]")).toHaveAttribute("data-floor-link", "plants");
  await page.locator("nav[aria-label='Main navigation'] [data-tab='hq']").click();
  await page.locator("[data-hub-room='progress-museum']").click();
  await expect(page).toHaveURL(/\/progress#museum/);
  expectClean(seen);
});

test("a locked HQ room is greyed and can't be tapped", async ({ page }) => {
  const seen = await open(page, "/rigs", "newrich");
  await tipsOff(page);
  const prestige = page.locator("[data-hub-room='boost-prestige']");
  await expect(prestige).toHaveAttribute("data-locked", "");
  await expect(prestige).toHaveAttribute("aria-disabled", "true");
  expectClean(seen);
});

test("every HQ plant card is the same fixed height with one short line", async ({ page }) => {
  const seen = await open(page, "/rigs", "late");
  await tipsOff(page);
  const heights = await page.locator("[data-hub-item]").evaluateAll((els) => els.map((el) => Math.round(el.getBoundingClientRect().height)));
  expect(heights.length).toBe(4);
  expect(new Set(heights).size).toBe(1);
  await expect(page.locator("[data-hub-item='servers'] [data-hub-text]")).toHaveText("Makes R&D points for research.");
  expectClean(seen);
});
