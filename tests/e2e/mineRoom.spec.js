// The Bitbark mine room (Dec 4, 2026): tail-out cards in their frames, the
// era backdrop, the +N chip, the rack sheet, the 2010 unlock and tour-mine.
import { test, expect } from "@playwright/test";
import { coachStep, expectClean, open, tipsOff } from "./helpers.js";
import { BUSINESSES } from "../../src/lib/gameConfig.js";
import { ERA_YEAR } from "../../src/lib/eraYear.js";
import { SAVE_VERSION } from "../../src/lib/gameSave.js";
import { PARTS } from "../../src/lib/facilities.js";

const far = () => Date.now() + 9e9;
const DONE_TOURS = ["tour-servers", "tour-bench", "tour-mine", "tour-cluster"];

function throughYear(year) {
  let reached = 0;
  for (let i = 0; i < BUSINESSES.length; i++) {
    reached = Math.max(reached, ERA_YEAR[BUSINESSES[i].id] || 0);
    if (reached >= year) return i;
  }
  return BUSINESSES.length - 1;
}

const mineSave = (year, mine, { tech = ["vid-5870", "mine-opencl"], tours = DONE_TOURS } = {}) => ({
  version: SAVE_VERSION,
  cash: 1e15,
  lifetime: 1e15,
  investors: 0,
  lastSeen: Date.now(),
  sawPit: true,
  starterGranted: true,
  hubSeen: true,
  tutorial: { seen: [], tips: [], tipsOff: true, done: true, skipped: false, replay: false, toursReady: true, toursDone: tours },
  nextWindfallAt: far(), nextDilemmaAt: far(), nextBubbleAt: far(), nextShortageAt: far(),
  facilities: { servers: { tab601: 1 }, bench: {}, mine: { ...mine }, cluster: {} },
  techDone: [...new Set([...tech, ...Object.keys(mine).map((id) => PARTS.find((p) => p.id === id)?.research).filter(Boolean)])],
  biz: BUSINESSES.map((b, i) => {
    const last = throughYear(year);
    return { id: b.id, owned: i <= last ? 8 : 0, manager: i <= last, running: false, progress: 0 };
  }),
});

test("before the GPU miner the mine room is dimmed and names the research it needs", async ({ page }) => {
  const seen = await open(page, "/facilities/mine", mineSave(2010, {}, { tech: [] }));
  await tipsOff(page);
  const locked = page.locator("[data-room-locked='mine']");
  await expect(locked.locator("[data-facility-room='mine']")).toBeVisible();
  await expect(locked.locator("[data-room-locked-need]")).toContainText("LOCKED · Research the Artix 5870 first");
  await expect(page.locator("[data-mine-rack]")).toHaveCount(0);
  expectClean(seen);
});

test("an empty mine with a supply shows 0 draw, empty bars, and no short warning", async ({ page }) => {
  const seen = await open(page, "/facilities/mine", mineSave(2010, { psu750: 1, fans: 1, ddr3_2: 2 }));
  await tipsOff(page);
  const status = page.locator("[data-room-status='mine']");
  await expect(status.locator("[data-status-summary]")).toContainText("0 online");
  await expect(status.locator("[data-status-bar='power'] [data-status-value]")).toHaveText("750 W · no cards");
  await expect(status.locator("[data-status-bar='heat'] [data-status-value]")).toHaveText("250 W · no cards");
  await expect(status.locator("[data-status-bar='power']")).not.toHaveAttribute("data-bad", "");
  await expect(status.locator("[data-status-bar='heat']")).not.toHaveAttribute("data-bad", "");
  await expect(status.locator("[data-status-alert]")).toHaveCount(0);
  await expect(status.locator("[data-status-bar='power'] [data-status-fill]")).toHaveCount(0);
  await expect(status.locator("[data-status-bar='heat'] [data-status-fill]")).toHaveCount(0);
  expectClean(seen);
});

test("a 2010 mine shows its crates and cards; tapping rack A opens the rack sheet", async ({ page }) => {
  const seen = await open(page, "/facilities/mine", mineSave(2010, { artix5870: 2, artix5970: 1, psu1200: 1, liquid: 2, ddr3_2: 2 }));
  await tipsOff(page);
  const room = page.locator("[data-facility-room='mine']");
  await expect(room).toBeVisible();
  await expect(room).toHaveAttribute("data-mine-base", "/rooms/mine/base-2011.png");
  await expect(room.locator("[data-mine-frame='crates']")).toHaveCount(1);
  await expect(room.locator("[data-mine-card]")).toHaveCount(3);
  await expect(room.locator("[data-mine-card]").first()).toHaveAttribute("data-mine-card", "artix5870");
  await expect(room.locator("[data-plus-n]")).toHaveCount(0);
  const box = await page.locator("[data-mine-rack='A']").boundingBox();
  expect(box.width).toBeGreaterThanOrEqual(44);
  expect(box.height).toBeGreaterThanOrEqual(44);
  await page.locator("[data-mine-rack='A']").click();
  const sheet = page.locator("[data-rack-sheet='A']");
  await expect(sheet).toBeVisible();
  await expect(sheet.locator("[data-rack-name]")).toHaveText("Milk crates");
  await expect(sheet.locator("[data-rack-cards]")).toContainText("CARDS 3 / 4");
  await expect(sheet.locator("[data-rack-face]")).toHaveCount(3);
  await expect(sheet.locator("[data-rack-empty]")).toHaveCount(1);
  await expect(sheet.locator("[data-rack-status]")).toHaveText("RUNNING FULL");
  await expect(sheet.locator("[data-status-bar='heat']")).toBeVisible();
  await expect(sheet.locator("[data-status-bar='power']")).toBeVisible();
  for (const img of await sheet.locator("[data-rack-face]").all()) {
    expect(await img.evaluate((el) => el.naturalWidth)).toBeGreaterThan(0);
  }
  await sheet.locator("[data-rack-close]").click();
  await expect(sheet).toHaveCount(0);
  expectClean(seen);
});

test("a full 2021 mine draws two frames, largest first, and a +N chip for the rest", async ({ page }) => {
  const seen = await open(page, "/facilities/mine", mineSave(2021, { "rack-t12": 1, "rack-t6": 1, raster1080: 24, psu1600: 10, liquid: 10, ddr4_16: 1 }));
  await tipsOff(page);
  const room = page.locator("[data-facility-room='mine']");
  await expect(room).toHaveAttribute("data-mine-base", "/rooms/mine/base-2021.png");
  await expect(room.locator("[data-mine-frame]")).toHaveCount(2);
  await expect(room.locator("[data-mine-frame]").first()).toHaveAttribute("data-mine-frame", "rack-t12");
  await expect(room.locator("[data-mine-card]")).toHaveCount(18);
  await expect(room.locator("[data-plus-n]")).toHaveText("+6");
  await page.locator("[data-mine-rack='B']").click();
  await expect(page.locator("[data-rack-sheet='B'] [data-rack-name]")).toHaveText("6-card T-slot frame");
  expectClean(seen);
});

test("a full mine's card says RACKS FULL and the frame slots in use", async ({ page }) => {
  const seen = await open(page, "/facilities/mine", mineSave(2010, { artix5870: 4, psu1200: 2, liquid: 2, ddr3_2: 2 }));
  await tipsOff(page);
  const row = page.locator("[data-part='artix5870']");
  await expect(row.locator("[data-mine-slots]")).toContainText("Frame slots: 4 / 4 used.");
  await expect(row.locator("[data-action='buy-artix5870']")).toBeDisabled();
  await expect(row.locator("[data-action='buy-artix5870']")).toContainText("RACKS FULL");
  expectClean(seen);
});

test("tour-mine walks five steps and ends on rack A", async ({ page }) => {
  const seen = await open(page, "/facilities/mine", mineSave(2010, { artix5870: 1 }, { tours: ["tour-servers", "tour-bench", "tour-cluster"] }));
  await expect.poll(() => coachStep(page)).toBe("mine-intro");
  for (const next of ["mine-buy", "mine-run", "mine-frames", "mine-tap"]) {
    await page.locator("[data-coach-next]").click();
    await expect.poll(() => coachStep(page)).toBe(next);
  }
  await expect(page.locator("[data-coach-next]")).toHaveText("DONE");
  await page.locator("[data-coach-next]").click();
  await expect.poll(() => coachStep(page)).toBe(null);
  expectClean(seen);
});
