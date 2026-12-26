// Animated 1980s era card icons (Dec 25, 2026): Supercomputers (gleam down
// the column panels), Workstations (GUI arrow pointer + tower LED) and
// Laptops (LCD block cursor + refresh row + base LED) draw
// full frames from public/icons/motion/<id>-strip.png over the still icon
// while the row works. Idle / reduced motion / Room animations off show the
// still icon only (canvas cleared, data-step -1).
import { test, expect } from "@playwright/test";
import { expectClean, open, tipsOff } from "./helpers.js";
import { BUSINESSES } from "../../src/lib/gameConfig.js";

const at = BUSINESSES.findIndex((b) => b.id === "laptops");
const save = (over = {}) => ({
  version: 12,
  cash: 1e12,
  lifetime: 1e12,
  investors: 0,
  lastSeen: Date.now(),
  restartSeen: true,
  sawPit: true,
  starterGranted: true,
  hubSeen: true,
  erasPaid: BUSINESSES.map((b) => b.id),
  biz: BUSINESSES.map((_, i) => ({ owned: i <= at ? 25 : 0, manager: i <= at })),
  tutorial: { seen: [], tips: [], tipsOff: true, done: true },
  nextWindfallAt: Date.now() + 9e9,
  nextDilemmaAt: Date.now() + 9e9,
  nextBubbleAt: Date.now() + 9e9,
  nextShortageAt: Date.now() + 9e9,
  ...over,
});

async function steps(page, id, ms = 4000) {
  const canvas = page.locator("[data-icon-motion='" + id + "']");
  await canvas.scrollIntoViewIfNeeded();
  const seen = new Set();
  const end = Date.now() + ms;
  while (Date.now() < end) {
    seen.add(await canvas.getAttribute("data-step"));
    await page.waitForTimeout(120);
  }
  return seen;
}

// Pixels the motion canvas has painted (alpha > 0).
async function painted(page, id) {
  return page.locator("[data-icon-motion='" + id + "']").evaluate((c) => {
    const d = c.getContext("2d").getImageData(0, 0, c.width, c.height).data;
    let n = 0;
    for (let i = 3; i < d.length; i += 4) if (d[i] > 0) n++;
    return n;
  });
}

const ROWS = [["supercomputers", 16], ["workstations", 12], ["laptops", 8]];
const IDS = ROWS.map(([id]) => id);

for (const [id, frames] of ROWS) {
  test(id + ": a working 1980s row animates its icon from the frame strip", async ({ page }) => {
    const seen = await open(page, "/", save());
    await tipsOff(page);
    const got = await steps(page, id, 5000);
    got.delete("-1");
    got.delete(null);
    expect(got.size, id + " steps").toBeGreaterThanOrEqual(2);
    for (const s of got) {
      expect(Number(s)).toBeGreaterThanOrEqual(0);
      expect(Number(s)).toBeLessThan(frames);
    }
    await expect.poll(() => painted(page, id)).toBe(128 * 128);
    const loaded = await page.evaluate(async (src) => (await fetch(src)).status, "/icons/motion/" + id + "-strip.png");
    expect(loaded).toBe(200);
    expectClean(seen);
  });
}

test("1980s icon motion holds still for reduced motion", async ({ page }) => {
  await page.emulateMedia({ reducedMotion: "reduce" });
  const seen = await open(page, "/", save());
  await tipsOff(page);
  for (const id of IDS) {
    expect([...(await steps(page, id, 2000))], id).toEqual(["-1"]);
    expect(await painted(page, id), id + " canvas clear").toBe(0);
  }
  expectClean(seen);
});

test("1980s rows that are not working show the still icon", async ({ page }) => {
  const idle = save();
  idle.biz = BUSINESSES.map((_, i) => ({ owned: i <= at ? 25 : 0, manager: false }));
  const seen = await open(page, "/", idle);
  await tipsOff(page);
  for (const id of IDS) {
    expect([...(await steps(page, id, 1500))], id).toEqual(["-1"]);
    expect(await painted(page, id), id + " canvas clear").toBe(0);
  }
  // The still icon itself is unchanged.
  for (const id of IDS) {
    await expect(page.locator("[data-tile='" + id + "'] img")).toHaveAttribute("src", "/icons/eras/" + id + ".png");
  }
  expectClean(seen);
});

for (const width of [412, 360, 320]) {
  test("1980s rows animate inside their tiles at " + width + "px", async ({ page }) => {
    await page.setViewportSize({ width, height: 900 });
    const seen = await open(page, "/", save());
    await tipsOff(page);
    for (const [id, frames] of ROWS) {
      const got = await steps(page, id, 4000);
      got.delete("-1");
      got.delete(null);
      expect(got.size, id + " steps at " + width).toBeGreaterThanOrEqual(2);
      for (const s of got) {
        expect(Number(s)).toBeGreaterThanOrEqual(0);
        expect(Number(s)).toBeLessThan(frames);
      }
      await expect.poll(() => painted(page, id)).toBe(128 * 128);
      // The motion canvas sits exactly over the still icon.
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

test("1980s rows hold the still icon at 320px for reduced motion", async ({ page }) => {
  await page.setViewportSize({ width: 320, height: 900 });
  await page.emulateMedia({ reducedMotion: "reduce" });
  const seen = await open(page, "/", save());
  await tipsOff(page);
  for (const id of IDS) {
    expect([...(await steps(page, id, 1500))], id).toEqual(["-1"]);
    expect(await painted(page, id), id + " canvas clear").toBe(0);
  }
  expectClean(seen);
});
