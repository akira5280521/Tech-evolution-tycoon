// P2 batch (approved by Andrew Dec 14, 2026): every badge has a picture, the
// three refined grades have their own icons on the warehouse shelves, and a
// picture that fails to load falls back to /icons/placeholder-era.png.
import { test, expect } from "@playwright/test";
import { SAVES, expectClean, open, tipsOff } from "./helpers.js";
import { BUSINESSES } from "../../src/lib/gameConfig.js";
import { RESEARCH } from "../../src/lib/research.js";

const quiet = { nextDilemmaAt: Date.now() + 864e5, nextWindfallAt: Date.now() + 864e5, nextBubbleAt: Date.now() + 864e5, dilemma: null, bubble: null, sawPit: true };
const late = (extra = {}) => ({
  ...SAVES.late, ...quiet, lastSeen: Date.now(), bestEra: 30, cash: 1e6,
  tutorial: { ...(SAVES.late.tutorial || {}), done: true, tipsOff: true },
  ...extra,
});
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
const loaded = (loc) => loc.evaluateAll((imgs) => imgs.filter((img) => !(img.complete && img.naturalWidth > 0) || img.dataset.iconFallback).map((img) => img.getAttribute("src")));

test("every shown badge has a picture, and the P2 pictures load", async ({ page }) => {
  const seen = await open(page, "/badges", late());
  await tipsOff(page);
  const cards = page.locator("[data-badge]");
  await expect(cards.first()).toBeVisible();
  const shown = await cards.count();
  const hidden = await page.locator("[data-badge]:has-text('???')").count();
  await expect(page.locator("[data-badge-icon]")).toHaveCount(shown - hidden);
  const want = {
    "life-1": "/icons/badges/life-1.png",
    "compute-frontier": "/icons/badges/compute-frontier.png",
    "made-polysilicon": "/icons/badges/made-polysilicon.png",
    "room-upgrades": "/icons/badges/room-upgrades.png",
    "room-plant": "/icons/badges/room-plant.png",
    "time-fork": "/icons/badges/time-fork.png",
    "room-rooms": "/icons/parts/ibm701.png",
    "room-mice": "/icons/museum/ms-lisa.png",
    "moore-all": "/icons/tech/20-moores-law.png",
  };
  for (const [id, src] of Object.entries(want)) {
    await expect(page.locator("[data-badge-icon='" + id + "']")).toHaveAttribute("src", src);
  }
  const imgs = page.locator("[data-badge-icon]");
  for (let i = 0; i < 40; i += 1) {
    await page.waitForTimeout(250);
    if ((await loaded(imgs)).length === 0) break;
  }
  expect(await loaded(imgs), "badge pictures that did not load").toEqual([]);
  await expect(page.locator("[data-badge-icon='life-1']")).toHaveClass(/pixel-art/);
  expectClean(seen);
});

test("a badge picture that fails to load falls back to placeholder-era.png", async ({ page }) => {
  await page.route("**/icons/badges/life-1.png", (route) => route.abort());
  await open(page, "/badges", late());
  await expect(page.locator("[data-badge-icon='life-1']")).toHaveAttribute("src", "/icons/placeholder-era.png");
  await expect(page.locator("[data-badge-icon='life-1']")).toHaveAttribute("data-icon-fallback", "1");
  await expect(page.locator("[data-badge-icon='life-2']")).toHaveAttribute("src", "/icons/badges/life-2.png");
});

test("the warehouse shows the refined grades with their own icons", async ({ page }) => {
  const seen = await open(page, "/warehouse", at("ics", { supply: { silicon: 50, copper: 50, germanium: 50, polysilicon: 5, ofcopper: 5, hpge: 5 } }));
  await tipsOff(page);
  for (const key of ["polysilicon", "ofcopper", "hpge"]) {
    await expect(page.locator("[data-material-icon='" + key + "']")).toHaveAttribute("src", "/icons/" + key + ".png");
  }
  const silicon = await page.locator("[data-material-icon='silicon']").getAttribute("src");
  expect(silicon).not.toBe("/icons/polysilicon.png");
  const imgs = page.locator("[data-material-icon]");
  for (let i = 0; i < 40; i += 1) {
    await page.waitForTimeout(250);
    if ((await loaded(imgs)).length === 0) break;
  }
  expect(await loaded(imgs), "material pictures that did not load").toEqual([]);
  expectClean(seen);
});

test("a refined icon that fails to load falls back to placeholder-era.png", async ({ page }) => {
  await page.route("**/icons/hpge.png", (route) => route.abort());
  await open(page, "/warehouse", at("ics", { supply: { germanium: 50, hpge: 5 } }));
  await expect(page.locator("[data-material-icon='hpge']")).toHaveAttribute("src", "/icons/placeholder-era.png");
});
