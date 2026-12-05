// Critical fixes from the 0.0.33 audit (Dec 5, 2026), in the real build:
// coming back saves at once, a clock moved forward on screen is paid as time
// away, and an unreadable save waits for the player instead of being replaced.
import { test, expect } from "@playwright/test";
import { open, SAVE_KEY } from "./helpers.js";
import { BUSINESSES } from "../../src/lib/gameConfig.js";
import { BACKUP_KEY } from "../../src/lib/saveBackups.js";
import { CORRUPT_KEY } from "../../src/lib/gameSave.js";

const COUNTS = { timber: 52, paper: 10, loom: 10, punchcards: 10 };
const far = Date.now() + 9e9;
const steadySave = (cash = 0) => ({
  version: 20, cash, lifetime: 1e6, investors: 0, lastSeen: Date.now(), restartSeen: true, sawPit: true, starterGranted: true, hubSeen: true, companyAsked: true,
  tutorial: { seen: [], tips: [], tipsOff: true, done: true }, nextWindfallAt: far, nextDilemmaAt: far, nextBubbleAt: far, nextShortageAt: far,
  supply: { wood: 3490, paper: 1361 },
  eventsDone: ["moore", "moth"], contractsDone: ["census", "codebreak", "ballistics"],
  biz: BUSINESSES.map((b) => ({ id: b.id, owned: COUNTS[b.id] || 0, manager: !!COUNTS[b.id] })),
});
const stored = (page) => page.evaluate((k) => localStorage.getItem(k), SAVE_KEY);
const setHidden = (page, hidden) =>
  page.evaluate((h) => {
    Object.defineProperty(document, "hidden", { configurable: true, get: () => h });
    document.dispatchEvent(new Event("visibilitychange"));
  }, hidden);

test("coming back from the background saves straight away", async ({ page }) => {
  await open(page, "/", steadySave());
  await setHidden(page, true);
  await page.waitForTimeout(1200);
  const hiddenSeen = JSON.parse(await stored(page)).lastSeen;
  await setHidden(page, false);
  // Well inside the 5 s autosave: the stored save no longer points at the
  // moment the app was hidden, so a kill now can't pay that time twice.
  await expect.poll(async () => JSON.parse(await stored(page)).lastSeen, { timeout: 400, intervals: [50] }).toBeGreaterThan(hiddenSeen + 1000);
});

test("a clock moved forward on screen is paid as time away, once", async ({ page }) => {
  await page.clock.install({ time: Date.now() });
  await open(page, "/", steadySave());
  const dialog = page.getByRole("dialog", { name: "Offline earnings" });
  await expect(dialog).toHaveCount(0);
  const now = await page.evaluate(() => Date.now());
  await page.clock.setSystemTime(now + 30 * 3600e3);
  // Paid through the away replay, so the welcome-back report shows it, and
  // only up to the 24 hour budget.
  await expect(dialog).toBeVisible({ timeout: 5000 });
  await expect(dialog).toContainText("up to 24h, and you hit it");
  await dialog.locator("[data-offline-collect]").click();
  await expect(dialog).toHaveCount(0);
  // Jumping again right away pays almost nothing: the budget was spent and
  // only seconds of play have earned it back, so no report.
  const later = await page.evaluate(() => Date.now());
  await page.clock.setSystemTime(later + 30 * 3600e3);
  await page.waitForTimeout(1500);
  await expect(dialog).toHaveCount(0);
});

const corrupt = '{"version":20,"cash":12345,"biz":[{"id":"timber","own';

test("an unreadable save waits for the player and can be restored from a backup", async ({ page }) => {
  const backupSave = { ...steadySave(777), lastSeen: Date.now() };
  const backups = [{ at: Date.now() - 60e3, lifetime: 1e6, investors: 0, eras: 4, data: backupSave }];
  await open(page, "/", null, { extra: { [SAVE_KEY]: corrupt, [BACKUP_KEY]: JSON.stringify(backups) } });
  const prompt = page.locator("[data-save-trouble]");
  await expect(prompt).toBeVisible();
  await expect(prompt).toContainText("SAVE DATA CORRUPTED");
  await expect(prompt.locator("[data-save-trouble-body]")).toHaveText(
    "Your save file couldn't be loaded, so autosave was paused to protect your data. Restore your latest backup or start a new game?",
  );
  // Autosave is paused: the unreadable text is still there after a save cycle.
  await page.waitForTimeout(5500);
  expect(await stored(page)).toBe(corrupt);
  await prompt.locator("[data-save-trouble-restore]").click();
  await expect(prompt).toHaveCount(0);
  const restored = JSON.parse(await stored(page));
  expect(restored.cash).toBeGreaterThanOrEqual(777);
  expect(await page.evaluate((k) => localStorage.getItem(k), CORRUPT_KEY)).toBe(corrupt);
});

test("an unreadable save with no backup offers only a new game", async ({ page }) => {
  await open(page, "/", null, { extra: { [SAVE_KEY]: corrupt } });
  const prompt = page.locator("[data-save-trouble]");
  await expect(prompt).toBeVisible();
  await expect(prompt.locator("[data-save-trouble-body]")).toHaveText(
    "Your save file couldn't be loaded, so autosave was paused to protect your data. Start a new game?",
  );
  await expect(prompt.locator("[data-save-trouble-restore]")).toHaveCount(0);
  await prompt.locator("[data-save-trouble-new]").click();
  await expect(prompt).toHaveCount(0);
  const fresh = JSON.parse(await stored(page));
  expect(fresh.version).toBeGreaterThanOrEqual(20);
  expect(await page.evaluate((k) => localStorage.getItem(k), CORRUPT_KEY)).toBe(corrupt);
});

// --- Performance and UI fixes (8-12) ---

test("the hint bulb's touch area stays clear of the help button beside it", async ({ page }) => {
  await open(page, "/", "late");
  for (const route of ["/", "/tech", "/facilities/bench"]) {
    await page.goto(route);
    const bulb = page.locator("[data-hint-bulb]");
    await bulb.waitFor();
    const gap = await page.evaluate(() => {
      const b = document.querySelector("[data-hint-bulb]").getBoundingClientRect();
      const hit = { left: b.left + b.width / 2 - 24, right: b.left + b.width / 2 + 24, top: b.top + b.height / 2 - 24, bottom: b.top + b.height / 2 + 24 };
      let worst = Infinity;
      for (const el of document.querySelectorAll("button, a[href]")) {
        if (el.matches("[data-hint-bulb]")) continue;
        const x = el.getBoundingClientRect();
        if (!x.width || x.bottom < hit.top || x.top > hit.bottom) continue;
        if (x.right <= hit.left) continue;
        worst = Math.min(worst, x.left - hit.right);
      }
      return worst;
    });
    expect(gap, `${route}: hit area overlaps a control by ${-gap}px`).toBeGreaterThanOrEqual(0);
  }
});

test("the volume sliders have a 44 px touch row", async ({ page }) => {
  await open(page, "/more", "mid");
  for (const which of ["music", "effects"]) {
    const box = await page.locator(`[data-volume='${which}']`).boundingBox();
    expect(box.height).toBeGreaterThanOrEqual(44);
  }
});

test("STATS reads the save after it opens, not while drawing", async ({ page }) => {
  await open(page, "/progress#stats", "late");
  await expect(page.locator("[data-stats-company]")).toBeVisible();
  await expect(page.getByText("Reading your save…")).toHaveCount(0, { timeout: 3000 });
});
