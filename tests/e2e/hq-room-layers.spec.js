// Layered HQ rooms (owner, Dec 7, 2026): B2 fills in four tiers with the
// warehouse, and 1F swaps to a roaring kiln while a refining batch runs.
import { test, expect } from "@playwright/test";
import { expectClean, open, tipsOff } from "./helpers.js";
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

const loaded = (loc) => loc.evaluateAll((imgs) => imgs.every((i) => i.complete && i.naturalWidth > 0));

test("an empty warehouse shows B2 at tier 0: bare racks, the cat and the clipboard worker", async ({ page }) => {
  const seen = await open(page, "/rigs", at("tubes", { supply: {} }));
  await tipsOff(page);
  const room = page.locator("[data-hq-floor='storage'] [data-room-layers='b2']");
  await expect(room).toHaveAttribute("data-fill-tier", "0");
  await expect(room.locator("[data-room-layer='worker']")).toHaveCount(1);
  await expect(room.locator("[data-room-layer='cat-crate']")).toHaveCount(1);
  await expect(room.locator("[data-room-layer^='shelf-']")).toHaveCount(0);
  await expect(room.locator("[data-floor-art='storage']")).toBeVisible();
  await expect.poll(() => loaded(room.locator("img"))).toBe(true);
  expectClean(seen);
});

test("a full warehouse shows B2 at tier 3 with every bay stocked and the overflow", async ({ page }) => {
  const full = Object.fromEntries(["wood", "paper", "sand", "copper", "glass", "filament"].map((k) => [k, 1e30]));
  const seen = await open(page, "/rigs", at("tubes", { supply: full }));
  await tipsOff(page);
  const room = page.locator("[data-room-layers='b2']");
  await expect(room).toHaveAttribute("data-fill-tier", "3");
  for (const n of ["shelf-low", "shelf-mid", "shelf-top", "bay-floor", "overflow", "forklift-double"]) {
    await expect(room.locator(`[data-room-layer='${n}']`)).toHaveCount(1);
  }
  await expect(room.locator("[data-room-layer='forklift']")).toHaveCount(0);
  expectClean(seen);
});

test("1F swaps to the roaring kiln and firelit worker while a batch refines", async ({ page }) => {
  const seen = await open(page, "/rigs", at("cpu", { supply: { copper: 5000 }, refineJob: { id: "ofcopper", amount: 100, startedAt: Date.now(), readyAt: far } }));
  await tipsOff(page);
  const room = page.locator("[data-hq-floor='game'] [data-room-layers='1f']");
  await expect(room).toHaveAttribute("data-refining", "1");
  for (const n of ["firebox-hot", "moulds-glow", "firelight", "worker-firelit"]) await expect(room.locator(`[data-room-layer='${n}']`)).toHaveCount(1);
  await expect(room.locator("[data-room-layer='firebox-cold'], [data-room-layer='worker']")).toHaveCount(0);
  await expect.poll(() => loaded(room.locator("img"))).toBe(true);
  expectClean(seen);
});

test("1F is cold with no batch running, and the room strip keeps the old card height", async ({ page }) => {
  const seen = await open(page, "/rigs", at("cpu", { supply: {} }));
  await tipsOff(page);
  const room = page.locator("[data-room-layers='1f']");
  await expect(room).toHaveAttribute("data-refining", "0");
  await expect(room.locator("[data-room-layer='firebox-cold']")).toHaveCount(1);
  const box = await room.boundingBox();
  expect(Math.round(box.height)).toBe(96);
  // the shell fills the strip's width, like the single pictures (object-cover)
  const shell = await room.locator("[data-floor-art='game']").boundingBox();
  expect(Math.abs(shell.width - box.width)).toBeLessThan(5);
  expectClean(seen);
});

const servers = (era, fac) => at(era, { supply: {}, facilities: { servers: fac, bench: {}, mine: {}, cluster: {} } });

test("4F starts with the punch-card room: two tabulators on the bench, lamps green", async ({ page }) => {
  const seen = await open(page, "/rigs", servers("tubes", { tab601: 2 }));
  await tipsOff(page);
  const room = page.locator("[data-hq-floor='plants'] [data-room-layers='4f']");
  await expect(room).toHaveAttribute("data-machine-family", "tab");
  await expect(room).toHaveAttribute("data-room-state", /tier:2/);
  await expect(room).toHaveAttribute("data-machine-lamps", "green");
  for (const n of ["tab-bench1", "tab-bench2", "tab-bench1-green", "tab-bench2-green", "operator"]) await expect(room.locator(`[data-room-layer='${n}']`)).toHaveCount(1);
  await expect(room.locator("[data-floor-art='plants']")).toBeVisible();
  await expect.poll(() => loaded(room.locator("img"))).toBe(true);
  expectClean(seen);
});

test("4F turns to the machine-room era with its first computer, amber while it has no power", async ({ page }) => {
  const seen = await open(page, "/rigs", servers("mainframes", { tab601: 6, mark1: 1 }));
  await tipsOff(page);
  const room = page.locator("[data-room-layers='4f']");
  await expect(room).toHaveAttribute("data-machine-family", "room");
  await expect(room).toHaveAttribute("data-machine-lamps", "amber");
  await expect(room.locator("[data-room-layer$='-amber']")).toHaveCount(5);
  await expect(room.locator("[data-room-layer='room-b2']")).toHaveCount(1);
  await expect(room.locator("[data-room-layer^='tab-']")).toHaveCount(0);
  expectClean(seen);
});

test("a full rack-era 4F fills every bay and keeps the card height", async ({ page }) => {
  const seen = await open(page, "/rigs", servers("cloud", { tab601: 6, towerT4: 4 }));
  await tipsOff(page);
  const room = page.locator("[data-room-layers='4f']");
  await expect(room).toHaveAttribute("data-machine-family", "rack");
  await expect(room).toHaveAttribute("data-room-state", /tier:4/);
  for (const b of ["bench1", "bench2", "b1", "b2", "b3", "b4", "b5", "b6"]) await expect(room.locator(`[data-room-layer='rack-${b}']`)).toHaveCount(1);
  await expect(room.locator("[data-room-layer='cables-high']")).toHaveCount(1);
  expect(Math.round((await room.boundingBox()).height)).toBe(96);
  expectClean(seen);
});
