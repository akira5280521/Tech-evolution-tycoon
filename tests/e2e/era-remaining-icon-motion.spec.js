// Animated 1990s-2020s Earth era card icons (Dec 25, 2026): all 13 remaining
// Earth era rows draw full frames from public/icons/motion/<id>-strip.png over
// the still icon while the row works. Idle / reduced motion / Room animations
// off show the still icon only (canvas cleared, data-step -1).
import { test, expect } from "@playwright/test";
import { expectClean, open, tipsOff } from "./helpers.js";
import { BUSINESSES } from "../../src/lib/gameConfig.js";

const ROWS = [
  ["dialup", 12, "/icons/eras/dialup.png"],
  ["multimedia", 12, "/icons/eras/multimedia.png"],
  ["accel3d", 12, "/icons/eras/accel3d.png"],
  ["gpu", 8, "/icons/gpu.png"],
  ["cloud", 12, "/icons/eras/cloud.png"],
  ["phones", 12, "/icons/eras/phones.png"],
  ["tablets", 12, "/icons/eras/tablets.png"],
  ["rgb", 12, "/icons/rgb.png"],
  ["ai", 16, "/icons/eras/ai.png"],
  ["quantum", 12, "/icons/quantum.png"],
  ["vr", 12, "/icons/eras/vr.png"],
  ["chatbots", 12, "/icons/eras/chatbots.png"],
  ["supercluster", 12, "/icons/eras/supercluster.png"],
];
const IDS = ROWS.map(([id]) => id);
const SAMPLE_IDS = ["dialup", "gpu", "cloud", "rgb", "ai", "chatbots", "supercluster"];

const save = (over = {}) => ({
  version: 12,
  cash: 1e30,
  lifetime: 1e30,
  investors: 0,
  lastSeen: Date.now(),
  restartSeen: true,
  sawPit: true,
  starterGranted: true,
  hubSeen: true,
  erasPaid: BUSINESSES.map((b) => b.id),
  biz: BUSINESSES.map(() => ({ owned: 25, manager: true })),
  tutorial: { seen: [], tips: [], tipsOff: true, done: true },
  nextWindfallAt: Date.now() + 9e9,
  nextDilemmaAt: Date.now() + 9e9,
  nextBubbleAt: Date.now() + 9e9,
  nextShortageAt: Date.now() + 9e9,
  ...over,
});

async function steps(page, id, ms = 1800) {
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

test("all 13 working 1990s-2020s rows animate from their frame strips", async ({ page }) => {
  const seen = await open(page, "/", save());
  await tipsOff(page);
  for (const [id, frames] of ROWS) {
    const got = await steps(page, id, 1600);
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

test("1990s-2020s icon motion holds still for reduced motion", async ({ page }) => {
  await page.emulateMedia({ reducedMotion: "reduce" });
  const seen = await open(page, "/", save());
  await tipsOff(page);
  for (const id of IDS) {
    const canvas = page.locator("[data-icon-motion='" + id + "']");
    await canvas.scrollIntoViewIfNeeded();
    expect(await canvas.getAttribute("data-step"), id).toBe("-1");
    expect(await painted(page, id), id + " canvas clear").toBe(0);
  }
  expectClean(seen);
});

test("1990s-2020s rows that are not working show the locked still icons", async ({ page }) => {
  const idle = save({ biz: BUSINESSES.map(() => ({ owned: 25, manager: false })) });
  const seen = await open(page, "/", idle);
  await tipsOff(page);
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
  test("1990s-2020s rows animate aligned inside their tiles at " + width + "px", async ({ page }) => {
    await page.setViewportSize({ width, height: 900 });
    const seen = await open(page, "/", save());
    await tipsOff(page);
    for (const id of SAMPLE_IDS) {
      const frames = ROWS.find(([r]) => r === id)[1];
      const got = await steps(page, id, 1400);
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

test("1990s-2020s rows hold the still icon at 320px for reduced motion", async ({ page }) => {
  await page.setViewportSize({ width: 320, height: 900 });
  await page.emulateMedia({ reducedMotion: "reduce" });
  const seen = await open(page, "/", save());
  await tipsOff(page);
  for (const id of SAMPLE_IDS) {
    const canvas = page.locator("[data-icon-motion='" + id + "']");
    await canvas.scrollIntoViewIfNeeded();
    expect(await canvas.getAttribute("data-step"), id).toBe("-1");
    expect(await painted(page, id), id + " canvas clear").toBe(0);
  }
  expectClean(seen);
});
