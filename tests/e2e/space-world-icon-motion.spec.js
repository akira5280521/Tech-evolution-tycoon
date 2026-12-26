// Animated Space world icons (Dec 26, 2026): all 9 Space rows draw full frames
// from public/icons/motion/<id>-strip.png over the still icon while the row
// works. Idle / reduced motion / Room animations off show the still icon only
// (canvas cleared, data-step -1).
import { test, expect } from "@playwright/test";
import { expectClean, open, tipsOff } from "./helpers.js";
import { SAVE_VERSION } from "../../src/lib/gameSave.js";
import { SPACE_BUSINESSES } from "../../src/lib/worldSpace.js";

const ROWS = SPACE_BUSINESSES.map((b) => [b.id, b.id === "dyson" ? 16 : 12, b.icon]);
const IDS = ROWS.map(([id]) => id);
const SAMPLE_IDS = ["rockets", "landers", "stations", "orbitaldc", "dyson"];

const save = (working = true) => ({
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
  activeWorld: "space",
  worlds: {
    space: {
      cash: 1e30,
      lifetime: 1e30,
      biz: SPACE_BUSINESSES.map((b) => ({ id: b.id, owned: 25, manager: working })),
      upgrades: {},
      upgradeJob: null,
    },
  },
});

async function steps(page, id, ms = 1500) {
  const canvas = page.locator("[data-icon-motion='" + id + "']");
  await canvas.scrollIntoViewIfNeeded();
  const seen = new Set();
  const end = Date.now() + ms;
  while (Date.now() < end) {
    seen.add(await canvas.getAttribute("data-step"));
    await page.waitForTimeout(100);
  }
  return seen;
}

async function painted(page, id) {
  return page.locator("[data-icon-motion='" + id + "']").evaluate((c) => {
    const d = c.getContext("2d").getImageData(0, 0, c.width, c.height).data;
    let n = 0;
    for (let i = 3; i < d.length; i += 4) if (d[i] > 0) n++;
    return n;
  });
}

async function openSpace(page, working = true) {
  const seen = await open(page, "/", save(working));
  await tipsOff(page);
  await expect(page.locator("[data-world-toggle]")).toHaveAttribute("data-world-toggle", "space");
  await expect(page.locator("[data-row='dyson']")).toBeVisible();
  return seen;
}

test("all 9 working Space world rows animate from their frame strips", async ({ page }) => {
  const seen = await openSpace(page);
  for (const [id, frames] of ROWS) {
    const got = await steps(page, id, 1500);
    got.delete("-1");
    got.delete(null);
    expect(got.size, id + " steps").toBeGreaterThanOrEqual(2);
    for (const s of got) {
      expect(Number(s)).toBeGreaterThanOrEqual(0);
      expect(Number(s)).toBeLessThan(frames);
    }
    await expect.poll(() => painted(page, id)).toBe(128 * 128);
    const loaded = await page.evaluate(async (src) => (await fetch(src)).status, "/icons/motion/" + id + "-strip.png");
    expect(loaded, id + " strip HTTP 200").toBe(200);
  }
  expectClean(seen);
});

test("Space world icon motion holds still for reduced motion", async ({ page }) => {
  await page.emulateMedia({ reducedMotion: "reduce" });
  const seen = await openSpace(page);
  for (const id of IDS) {
    const canvas = page.locator("[data-icon-motion='" + id + "']");
    await canvas.scrollIntoViewIfNeeded();
    expect(await canvas.getAttribute("data-step"), id).toBe("-1");
    expect(await painted(page, id), id + " canvas clear").toBe(0);
  }
  expectClean(seen);
});

test("Space world rows that are not working show the locked still icons", async ({ page }) => {
  const seen = await openSpace(page, false);
  for (const [id, , stillSrc] of ROWS) {
    const canvas = page.locator("[data-icon-motion='" + id + "']");
    await canvas.scrollIntoViewIfNeeded();
    expect(await canvas.getAttribute("data-step"), id).toBe("-1");
    expect(await painted(page, id), id + " canvas clear").toBe(0);
    await expect(page.locator("[data-tile='" + id + "'] img")).toHaveAttribute("src", stillSrc);
  }
  expectClean(seen);
});

for (const width of [412, 360, 320]) {
  test("Space world rows animate aligned inside their tiles at " + width + "px", async ({ page }) => {
    await page.setViewportSize({ width, height: 900 });
    const seen = await openSpace(page);
    for (const id of SAMPLE_IDS) {
      const frames = ROWS.find(([r]) => r === id)[1];
      const got = await steps(page, id, 1300);
      got.delete("-1");
      got.delete(null);
      expect(got.size, id + " steps at " + width).toBeGreaterThanOrEqual(2);
      for (const s of got) {
        expect(Number(s)).toBeGreaterThanOrEqual(0);
        expect(Number(s)).toBeLessThan(frames);
      }
      await expect.poll(() => painted(page, id)).toBe(128 * 128);
      const tile = await page.locator("[data-tile='" + id + "'] img").boundingBox();
      const canvas = await page.locator("[data-icon-motion='" + id + "']").boundingBox();
      expect(Math.abs(tile.x - canvas.x), id + " x").toBeLessThanOrEqual(1);
      expect(Math.abs(tile.y - canvas.y), id + " y").toBeLessThanOrEqual(1);
      expect(Math.abs(tile.width - canvas.width), id + " w").toBeLessThanOrEqual(1);
      expect(Math.abs(tile.height - canvas.height), id + " h").toBeLessThanOrEqual(1);
    }
    expectClean(seen);
  });
}

test("Space world rows hold the still icon at 320px for reduced motion", async ({ page }) => {
  await page.setViewportSize({ width: 320, height: 900 });
  await page.emulateMedia({ reducedMotion: "reduce" });
  const seen = await openSpace(page);
  for (const id of SAMPLE_IDS) {
    const canvas = page.locator("[data-icon-motion='" + id + "']");
    await canvas.scrollIntoViewIfNeeded();
    expect(await canvas.getAttribute("data-step"), id).toBe("-1");
    expect(await painted(page, id), id + " canvas clear").toBe(0);
  }
  expectClean(seen);
});
