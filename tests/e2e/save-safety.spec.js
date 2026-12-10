// PR 1 (Safety & Save Fixes): the Welcome Back card shows the R&D points the
// research servers banked, a save from a newer build keeps its version and
// fields, and a set-up bar saved with the clock ahead restarts from now.
import { readFileSync } from "node:fs";
import { test, expect } from "@playwright/test";
import { expectClean, open, saved } from "./helpers.js";
import { ERA_BUILD } from "../../src/lib/gameConfig.js";
import { NEWER_KEY, SAVE_VERSION } from "../../src/lib/gameSave.js";

const OLD = JSON.parse(readFileSync(new URL("../fixtures/old-saves.json", import.meta.url), "utf8"));
const far = () => Date.now() + 9e9;
const quiet = (save) => ({ ...save, nextWindfallAt: far(), nextDilemmaAt: far(), nextBubbleAt: far(), nextShortageAt: far(), tutorial: { ...(save.tutorial || {}), tipsOff: true, done: true } });

test("three hours away with a Mark 1 running: Welcome Back shows the R&D points it banked", async ({ page }) => {
  const before = quiet({ ...OLD["v0.0.35-late"], lastSeen: Date.now() - 3 * 3600e3 });
  const seen = await open(page, "/", before);
  const dialog = page.getByRole("dialog", { name: "Offline earnings" });
  await expect(dialog).toBeVisible();
  const line = dialog.locator("[data-offline-rd]");
  await expect(line).toBeVisible();
  await expect(line).toHaveText(/^\+[\d,.]+ R&D points$/);
  const shown = Number((await line.textContent()).replace(/[^\d.]/g, ""));
  expect(shown).toBeGreaterThan(0);
  await dialog.locator("[data-offline-collect]").click();
  await expect.poll(async () => (await saved(page))?.data || 0, { timeout: 20_000 }).toBeGreaterThan((before.data || 0) + shown * 0.9);
  expectClean(seen);
});

test("a save from a newer build (v21) loads, and the game's own save keeps v21 and its unknown fields", async ({ page }) => {
  const newer = quiet({ ...OLD["v0.0.35-late"], version: SAVE_VERSION + 1, lastSeen: Date.now(), futureField: { stockrooms: { raw: 3 } } });
  const seen = await open(page, "/", newer);
  await expect(page.locator("[data-cash-panel]")).toBeVisible();
  // Wait for the game's own write (lastSeen moves on every save).
  await expect.poll(async () => (await saved(page))?.lastSeen, { timeout: 20_000 }).toBeGreaterThan(newer.lastSeen);
  const after = await saved(page);
  expect(after.version).toBe(SAVE_VERSION + 1);
  expect(after.futureField).toEqual({ stockrooms: { raw: 3 } });
  expect(after.investors).toBe(newer.investors);
  for (const id of newer.techDone) expect(after.techDone).toContain(id);
  const kept = await page.evaluate((k) => JSON.parse(localStorage.getItem(k) || "null"), NEWER_KEY);
  expect(kept?.version).toBe(SAVE_VERSION + 1);
  expect(JSON.parse(kept.raw).futureField).toEqual({ stockrooms: { raw: 3 } });
  expectClean(seen);
});

test("an era set-up saved with the clock two days ahead restarts from now instead of locking OPEN ERA", async ({ page }) => {
  const ahead = Date.now() + 2 * 24 * 3600e3;
  const save = quiet({ ...OLD["v0.0.35-late"], lastSeen: Date.now(), eraBuild: { id: "vr", startedAt: ahead, readyAt: ahead + 60e3 } });
  const seen = await open(page, "/", save);
  await expect(page.locator("[data-cash-panel]")).toBeVisible();
  await expect.poll(async () => (await saved(page))?.lastSeen, { timeout: 20_000 }).toBeGreaterThan(save.lastSeen);
  const b = (await saved(page)).eraBuild;
  // Either still setting up, from now and for at most one set-up, or already open.
  if (b) {
    expect(b.startedAt).toBeLessThanOrEqual(Date.now());
    expect(b.readyAt - Date.now()).toBeLessThanOrEqual(ERA_BUILD.maxMs);
  }
  expectClean(seen);
});
