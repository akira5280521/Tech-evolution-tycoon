// Tester, Dec 9, 2026 (a Dec 1977 run): drive swaps on the bench, install
// toasts, the built PC in the bench room, no far-future HQ wing, BOOST tab
// labels and the lobby between 1F and B1.
import { test, expect } from "@playwright/test";
import { expectClean, open, saved, tipsOff } from "./helpers.js";
import { BUSINESSES } from "../../src/lib/gameConfig.js";
import { SAVE_VERSION } from "../../src/lib/gameSave.js";
import { PARTS } from "../../src/lib/facilities.js";

const far = () => Date.now() + 9e9;
const research = (ids) => ids.map((id) => PARTS.find((p) => p.id === id)?.research).filter(Boolean);
const OPEN = ["b-altair", "b-orchard1", "r-8inch", "r-sa400"];

function save1977(bench) {
  const last = BUSINESSES.findIndex((b) => b.id === "homepc");
  return {
    version: SAVE_VERSION, cash: 1e9, lifetime: 1e9, investors: 0, lastSeen: Date.now(), sawPit: true, starterGranted: true, hubSeen: true,
    tutorial: { seen: [], tips: [], tipsOff: true, done: true, skipped: false, replay: false },
    nextWindfallAt: far(), nextDilemmaAt: far(), nextBubbleAt: far(), nextShortageAt: far(),
    facilities: { servers: { tab601: 1 }, bench, mine: {}, cluster: {} },
    roomsBuilt: ["servers", "bench"], stages: [],
    supply: { glass: 500, wafers: 500 },
    techDone: research(OPEN),
    biz: BUSINESSES.map((b, i) => ({ id: b.id, owned: i <= last ? 30 : 0, manager: i <= last, running: false, progress: 0 })),
  };
}

test("swapping floppy drives: IN PC, the swap line, the toast, the save and Drive in the summary agree", async ({ page }) => {
  const seen = await open(page, "/facilities/bench", save1977({ "b-orchard1": 1, "r-8inch": 1 }));
  await tipsOff(page);
  const summary = page.locator("[data-bench-build]");
  await expect(summary).toContainText("Drive: Inland 8-inch floppy drive (removable)");
  await expect(page.locator("[data-bench-swap-rule]")).toContainText("sells back at half price");
  await page.locator("[data-bench-tab='drive']").click();
  const eight = page.locator("[data-part='r-8inch']");
  const sa = page.locator("[data-part='r-sa400']");
  await expect(eight.locator("[data-bench-in-pc]")).toBeVisible();
  await expect(sa.locator("[data-bench-in-pc]")).toHaveCount(0);
  await expect(sa.locator("[data-bench-swap='r-8inch']")).toContainText("Swaps out the Inland 8-inch floppy drive: it comes off the bench and sells back at half price, $140.00K.");
  await page.locator("[data-action='buy-r-sa400']").click();
  const toast = page.locator("[data-sonner-toast]").filter({ hasText: "Shoegart SA-400 installed" });
  await expect(toast).toContainText("Out: the Inland 8-inch floppy drive, sold back at half price: $140.00K.");
  await expect.poll(async () => (await saved(page)).facilities?.bench).toEqual({ "b-orchard1": 1, "r-sa400": 1 });
  await expect(summary).toContainText("Drive: Shoegart SA-400 (removable)");
  await expect(sa.locator("[data-bench-in-pc]")).toBeVisible();
  await expect(eight.locator("[data-bench-in-pc]")).toHaveCount(0);
  await expect(eight.locator("[data-bench-swap='r-sa400']")).toContainText("$2.00M");
  expectClean(seen);
});

test("a new board's toast names the board going in and the one coming out", async ({ page }) => {
  const seen = await open(page, "/facilities/bench", save1977({ "b-altair": 1 }));
  await tipsOff(page);
  await page.locator("[data-bench-tab='board']").click();
  await page.locator("[data-action='buy-b-orchard1']").click();
  const toast = page.locator("[data-sonner-toast]").filter({ hasText: "Orchard I board installed" });
  await expect(toast).toContainText("Out: the Mighty Systems Altair 8800 board");
  await expect.poll(async () => (await saved(page)).facilities?.bench?.["b-orchard1"]).toBe(1);
  expectClean(seen);
});

test("the bench room draws the built PC's board on the desk", async ({ page }) => {
  const seen = await open(page, "/facilities/bench", save1977({ "b-orchard1": 1, "r-sa400": 1 }));
  await tipsOff(page);
  const board = page.locator("[data-room-slot='built-board'][data-room-unlock='b-orchard1']");
  await expect(board).toBeVisible();
  await expect(board).toHaveAttribute("src", "/rooms/bench/sprites/boards/orchard1.png");
  expect(await board.evaluate((img) => img.naturalWidth)).toBeGreaterThan(0);
  expectClean(seen);
});

test("an empty bench draws no board", async ({ page }) => {
  const seen = await open(page, "/facilities/bench", save1977({}));
  await tipsOff(page);
  await expect(page.locator("[data-facility-room='bench']")).toBeVisible();
  await expect(page.locator("[data-room-slot='built-board']")).toHaveCount(0);
  expectClean(seen);
});

test("HQ in 1977: no 4F Crypto wing, and the lobby sits below 1F and above B1", async ({ page }) => {
  const seen = await open(page, "/rigs", save1977({ "b-orchard1": 1 }));
  await tipsOff(page);
  await expect(page.getByText("4F CRYPTO WING")).toHaveCount(0);
  await expect(page.getByText("Needs Tablets this run")).toHaveCount(0);
  const top = (sel) => page.locator(sel).first().evaluate((el) => el.getBoundingClientRect().top);
  const oneF = await top("[data-hq-floor='game']");
  const lobby = await top("[data-hq-lobby]");
  const b1 = await top("[data-hq-floor='progress']");
  expect(oneF).toBeLessThan(lobby);
  expect(lobby).toBeLessThan(b1);
  expect(await top("[data-hq-floor='boost']")).toBeLessThan(lobby);
  expectClean(seen);
});

for (const width of [320, 360, 412]) {
  test(`BOOST tabs show whole labels with their dots at ${width} px`, async ({ page }) => {
    await page.setViewportSize({ width, height: 800 });
    const seen = await open(page, "/boost#upgrades", "late");
    await tipsOff(page);
    const tabs = page.locator("[data-sub-tabs='boost'] [data-sub-tab]");
    await expect(tabs).toHaveCount(5);
    const boxes = await tabs.evaluateAll((els) => els.map((el) => {
      const label = el.querySelector("[data-tab-label]");
      return { id: el.getAttribute("data-sub-tab"), text: label.textContent, over: label.scrollWidth - label.clientWidth, right: el.getBoundingClientRect().right };
    }));
    for (const b of boxes) {
      expect(b.over, b.id).toBeLessThanOrEqual(0.5);
      expect(b.right, b.id).toBeLessThanOrEqual(width);
    }
    const text = Object.fromEntries(boxes.map((b) => [b.id, b.text]));
    expect(text.upgrades).toMatch(/^UPGRADES?$/);
    expect(text.prestige).toBe("PRESTIGE");
    if (width < 400) expect(text.upgrades).toBe("UPGRADES");
    expectClean(seen);
  });
}
