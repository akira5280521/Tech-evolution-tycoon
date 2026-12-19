// 4F AI WING, the cluster's room (owner, Dec 18, 2026): the v5 layered room
// "ai" on /facilities/cluster. Family by the newest data-centre card, density
// by cards, lamps by power/cooling (lib/hqFill.js); frame 0 held under Reduce
// motion and Room animations off; a locked wing is dimmed with its lock.
import { test, expect } from "@playwright/test";
import { expectClean, open, tipsOff, PREFS_KEY } from "./helpers.js";
import { BUSINESSES } from "../../src/lib/gameConfig.js";
import { ERA_YEAR } from "../../src/lib/eraYear.js";
import { SAVE_VERSION } from "../../src/lib/gameSave.js";
import { RESEARCH } from "../../src/lib/research.js";

const far = () => Date.now() + 9e9;
function throughYear(year) {
  let reached = 0;
  for (let i = 0; i < BUSINESSES.length; i++) {
    reached = Math.max(reached, ERA_YEAR[BUSINESSES[i].id] || 0);
    if (reached >= year) return i;
  }
  return BUSINESSES.length - 1;
}
const roomSave = (year, cluster) => {
  const last = throughYear(year);
  const yr = Math.max(...BUSINESSES.slice(0, last + 1).map((b) => ERA_YEAR[b.id] || 0));
  return {
    version: SAVE_VERSION, cash: 1e15, lifetime: 1e15, investors: 0, lastSeen: Date.now(),
    sawPit: true, starterGranted: true, hubSeen: true, data: 1e6,
    tutorial: { seen: [], tips: [], tipsOff: true, done: true, skipped: false, replay: false, toursReady: true, toursDone: ["tour-servers", "tour-bench", "tour-mine", "tour-cluster"] },
    nextWindfallAt: far(), nextDilemmaAt: far(), nextBubbleAt: far(), nextShortageAt: far(),
    facilities: { servers: {}, bench: {}, mine: {}, cluster },
    techDone: RESEARCH.filter((r) => r.year <= yr && !r.soon).map((r) => r.id),
    biz: BUSINESSES.map((b, i) => ({ id: b.id, owned: i <= last ? 30 : 0, manager: i <= last, running: false, progress: 0 })),
  };
};

const FED = { psu1600: 24, liquid: 24 };
const SXM = { tensorP100: 4, tensorV100: 5, ...FED };          // 9 cards: tier 3
const SXM_SHORT = { tensorP100: 4, tensorV100: 5 };             // no power, no cooling
const PCIE = { raster1080: 2 };                                  // tier 1
const NVL = { tensorB200: 12, raster4090: 6, ...FED };           // 18 cards: tier 4
const OFF = { extra: { [PREFS_KEY]: JSON.stringify({ roomAnim: false }) } };

const frames = (room) => room.evaluate((el) => [...el.querySelectorAll("[data-strip-frame]")].map((n) => n.getAttribute("data-strip-frame")).join(","));
async function seen(page, room, ms = 2200, every = 80) {
  const s = new Set();
  for (let t = 0; t < ms; t += every) {
    s.add(await frames(room));
    await page.waitForTimeout(every);
  }
  return s;
}
async function wing(page, year, cluster, opts) {
  const errs = await open(page, "/facilities/cluster", roomSave(year, cluster), opts);
  await tipsOff(page);
  const host = page.locator("[data-facility-room='cluster']");
  await host.scrollIntoViewIfNeeded();
  const room = host.locator("[data-room-layers='ai']");
  await expect(room).toBeVisible();
  return { errs, host, room };
}

test("the cluster page shows the AI wing, not a coming-soon strip, inside its banner", async ({ page }) => {
  const { errs, host, room } = await wing(page, 2018, SXM);
  await expect(page.locator("[data-room-soon]")).toHaveCount(0);
  await expect(room.locator("[data-floor-art='ai']")).toBeVisible();
  // Fills the banner inside its 2 px border, at the room's 360:200 shape.
  const inner = await host.evaluate((el) => el.clientWidth);
  const b = await room.boundingBox();
  expect(Math.abs(inner - b.width)).toBeLessThan(1);
  expect(Math.abs(b.width / b.height - 1.8)).toBeLessThan(0.05);
  expectClean(errs);
});

test("V100s, fed: 8-GPU nodes, mid bays, lamps green and moving", async ({ page }) => {
  const { errs, room } = await wing(page, 2018, SXM);
  await expect(room).toHaveAttribute("data-machine-family", "sxm");
  await expect(room).toHaveAttribute("data-fill-tier", "3");
  await expect(room).toHaveAttribute("data-machine-lamps", "green");
  await expect(room).toHaveAttribute("data-room-moving", "1");
  await expect(room.locator("[data-room-layer='sxm-b2']")).toBeVisible();
  await expect(room.locator("[data-room-layer='sxm-b1']")).toHaveCount(0);
  await expect(room.locator("[data-room-layer='dash-green']")).toBeVisible();
  expect((await seen(page, room)).size).toBeGreaterThan(1);
  expectClean(errs);
});

test("no power or cooling: amber lamps and the frozen dashboard pulse", async ({ page }) => {
  const { errs, room } = await wing(page, 2018, SXM_SHORT);
  await expect(room).toHaveAttribute("data-machine-lamps", "amber");
  await expect(room.locator("[data-room-layer='dash-amber']")).toBeVisible();
  await expect(room.locator("[data-room-layer$='-green']")).toHaveCount(0);
  expect((await seen(page, room)).size).toBeGreaterThan(1);
  expectClean(errs);
});

test("consumer cards only: the PCIe box on the desk", async ({ page }) => {
  const { errs, room } = await wing(page, 2017, PCIE);
  await expect(room).toHaveAttribute("data-machine-family", "pcie");
  await expect(room).toHaveAttribute("data-fill-tier", "1");
  await expect(room.locator("[data-room-layer='pcie-desk1']")).toBeVisible();
  expectClean(errs);
});

test("B200s with 4090s mixed in: the newest data-centre card picks the liquid racks", async ({ page }) => {
  const { errs, room } = await wing(page, 2024, NVL);
  await expect(room).toHaveAttribute("data-machine-family", "nvl");
  await expect(room).toHaveAttribute("data-fill-tier", "4");
  await expect(room.locator("[data-room-layer='nvl-b1']")).toBeVisible();
  await expect(room.locator("[data-room-layer='nvl-b6']")).toBeVisible();
  expectClean(errs);
});

test("no cards: the empty wing, nothing moving", async ({ page }) => {
  const { errs, room } = await wing(page, 2018, {});
  await expect(room).toHaveAttribute("data-fill-tier", "0");
  await expect(room).toHaveAttribute("data-machine-lamps", "off");
  await expect(room).toHaveAttribute("data-room-moving", "0");
  await expect(room.locator("[data-room-layer='researcher']")).toBeVisible();
  expectClean(errs);
});

for (const [how, opts, prep] of [["Reduce motion", undefined, (p) => p.emulateMedia({ reducedMotion: "reduce" })], ["Room animations off", OFF, async () => {}]]) {
  for (const [what, cluster] of [["running", SXM], ["short", SXM_SHORT]]) {
    test(`${how} (${what}): every strip holds frame 0`, async ({ page }) => {
      await prep(page);
      const { errs, room } = await wing(page, 2018, cluster, opts);
      await page.waitForTimeout(300);
      const s = await seen(page, room, 1500);
      expect(s.size).toBe(1);
      expect([...s][0].split(",").every((f) => f === "0")).toBe(true);
      expectClean(errs);
    });
  }
}

test("before the AI era the wing is locked: dimmed room with its lock and need", async ({ page }) => {
  const errs = await open(page, "/facilities/cluster", roomSave(2010, {}));
  await tipsOff(page);
  const locked = page.locator("[data-room-locked='cluster']");
  await expect(locked).toBeVisible();
  await expect(locked.locator("[data-room-layers='ai']")).toBeAttached();
  await expect(locked.locator("[data-room-locked-need]")).toContainText("LOCKED");
  await expect(page.locator("[data-room-soon]")).toHaveCount(0);
  expectClean(errs);
});
