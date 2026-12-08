// Every manual run lasts exactly the row's shown cycle, the 2nd and 3rd tap
// too, and a managed row pays one lap per cycle. Real time for the Jacquard
// Loom (the reported row); a fake clock to loop over every row.
import { test, expect } from "@playwright/test";
import { seed } from "./helpers.js";
import { SAVE_VERSION } from "../../src/lib/gameSave.js";
import { BUSINESSES, cycleLabel } from "../../src/lib/gameConfig.js";
import { effectiveCycleMs } from "../../src/lib/empire.js";
import { rowSection } from "../../src/lib/sections.js";

const MATERIALS = [...new Set(BUSINESSES.flatMap((b) => [...Object.keys(b.uses || {}), ...Object.keys(b.makes || {})]))];
function build(id, { owned = 1, manager = false, stock = 1e7, all = false, extraRows = {} } = {}) {
  const target = BUSINESSES.findIndex((b) => b.id === id);
  const far = Date.now() + 9e9;
  const supply = Object.fromEntries(MATERIALS.map((k) => [k, stock]));
  return {
    version: SAVE_VERSION, cash: 0, lifetime: 1, investors: 0, lastSeen: Date.now(), sawPit: true, restartSeen: true, starterGranted: true, hubSeen: true,
    tutorial: { seen: [], tips: [], tipsOff: true, done: true, skipped: false, replay: false },
    nextWindfallAt: far, nextDilemmaAt: far, nextBubbleAt: far, nextShortageAt: far, supply, upgrades: {}, specialties: [],
    biz: BUSINESSES.map((b, i) => ({ id: b.id, owned: all ? owned : i === target ? owned : i < target ? 1 : 0, manager: i === target && manager, running: i === target && manager, progress: 0, activeMs: 0, commissionUntil: 0, ...(extraRows[b.id] || {}) })),
  };
}
const num = (page, id, name) => page.locator(`[data-row='${id}']`).getAttribute(name).then(Number);
async function load(page, save, section) {
  await seed(page, save, { extra: { "pc-tycoon-prefs-v1": JSON.stringify({ gameSection: section }) } });
  await page.goto("/");
}

// Fake clock, held still: only the test moves the page's time (runFor /
// fastForward), so a busy machine can slow the test down but can't stretch or
// shrink a game cycle. Install before the page loads, hold once it has.
async function holdClock(page) {
  // Hold only once the game has loaded: held during LOADING… it never
  // finishes, and the first tap waits out the whole test (Dec 6, 2026).
  await page.locator("nav[aria-label='Main navigation']").waitFor();
  await page.locator("[data-section]").first().waitFor();
  // On a busy machine more than a second can pass between reading the clock
  // and pausing it, and pausing in the past is an error: try further ahead.
  for (const ahead of [1000, 5000, 20000]) {
    const now = await page.evaluate(() => Date.now());
    try {
      await page.clock.pauseAt(now + ahead);
      return;
    } catch (e) {
      if (!/to the past/.test(String(e?.message || e)) || ahead === 20000) throw e;
    }
  }
}
// Step the held clock until check() is true. False if it never gets there.
async function stepUntil(page, check, { step = 20, max = 200 } = {}) {
  for (let k = 0; k < max; k++) {
    if (await check()) return true;
    await page.clock.runFor(step);
  }
  return check();
}
const pageNow = (page) => page.evaluate(() => Date.now());

// One tap: returns how long the run took on the game's own clock.
async function tapRun(page, id, step = (ms) => page.waitForTimeout(ms)) {
  const before = await num(page, id, "data-gain-at");
  await page.locator(`[data-tile='${id}']`).click();
  await expect.poll(() => num(page, id, "data-cycle-start")).toBeGreaterThan(0);
  const start = await num(page, id, "data-cycle-start");
  for (let k = 0; k < 2000; k++) {
    const at = await num(page, id, "data-gain-at");
    if (at > before) return at - start;
    await step(k);
  }
  return null;
}

// On the test clock (Dec 7, 2026): on the real clock a busy machine could
// make a run look up to 80 ms late. Same limits; time now moves in 10 ms steps.
test("Jacquard Loom: 1st, 2nd and 3rd manual runs each take the shown 2.6s, with a managed Timber Camp and its bin FULL", async ({ page }) => {
  test.setTimeout(180_000);
  await page.clock.install({ time: Date.now() });
  await load(page, build("loom", { extraRows: { timber: { owned: 30, manager: true, running: true } }, stock: 1e9 }), "tech");
  await holdClock(page);
  const row = page.locator("[data-row='loom']");
  await expect(row).toContainText("/ 2.6s cycle");
  expect(await num(page, "loom", "data-cycle-ms")).toBe(2600);
  for (let k = 0; k < 3; k++) {
    const took = await tapRun(page, "loom", () => page.clock.runFor(10));
    expect(took, `run ${k + 1}`).toBeGreaterThanOrEqual(2600);
    expect(took, `run ${k + 1}`).toBeLessThan(2600 + 80);
    expect(await stepUntil(page, async () => (await num(page, "loom", "data-running")) === 0)).toBe(true);
  }
});

test("a Loom short of paper still runs its full cycle and pays nothing once paper is gone", async ({ page }) => {
  test.setTimeout(180_000);
  const save = build("loom");
  save.supply.paper = 1;
  await page.clock.install({ time: Date.now() });
  await load(page, save, "tech");
  await holdClock(page);
  const took = await tapRun(page, "loom", () => page.clock.runFor(20));
  expect(took).toBeGreaterThanOrEqual(2600);
  // Paper is used up: the next run takes the same time and pays $0. The
  // warning is smoothed (src/lib/shortHold.js): it comes on once the row has
  // been short for a moment, so let the held clock run until it shows (at
  // most 5 s of game time). Before Dec 5, 2026 it showed at once only because
  // the row was not looked at during the run and the whole run was counted as
  // short.
  const shortText = () => page.evaluate(() => document.querySelector("[data-row='loom'] [data-short]")?.textContent || "");
  expect(await stepUntil(page, async () => /Out of paper/.test(await shortText()), { step: 250, max: 20 })).toBe(true);
  const gains = await num(page, "loom", "data-gain");
  // Let the short pause after a payout pass before tapping again.
  await page.clock.runFor(300);
  await page.locator("[data-tile='loom']").click();
  await expect.poll(() => num(page, "loom", "data-running")).toBe(1);
  const start = await num(page, "loom", "data-cycle-start");
  expect(start).toBeGreaterThan(0);
  // Halfway through the cycle it is still running, however busy the machine.
  await page.clock.runFor(1300);
  expect(await num(page, "loom", "data-running")).toBe(1);
  // Just short of the full cycle, still running.
  await page.clock.runFor(2600 - 1300 - 50);
  expect(await num(page, "loom", "data-running")).toBe(1);
  // Then it finishes: never before the full cycle, and pays nothing.
  expect(await stepUntil(page, async () => (await num(page, "loom", "data-running")) === 0)).toBe(true);
  expect((await pageNow(page)) - start).toBeGreaterThanOrEqual(2600);
  expect(await num(page, "loom", "data-gain")).toBe(gains);
});

// One test per section (Dec 6, 2026): both sections in one test ran past its
// time budget under a full run's load. Same rows, same exact limits.
for (const section of ["tech", "supply"]) {
  test(`every ${section} row (fake clock): manual runs take the shown cycle, and the label matches`, async ({ page }) => {
    // Every row in turn on a held clock: slow when the machine is busy.
    test.setTimeout(600_000);
    await page.clock.install({ time: Date.now() });
    await load(page, build("timber", { all: true }), section);
    await holdClock(page);
    await page.locator(`[data-section='${section}']`).click();
    for (const [i, cfg] of BUSINESSES.entries()) {
      if (rowSection(i) !== section) continue;
      const row = page.locator(`[data-row='${cfg.id}']`);
      await row.scrollIntoViewIfNeeded();
      const cycle = effectiveCycleMs(cfg, { biz: BUSINESSES.map((b) => ({ id: b.id, owned: 1 })), upgrades: {}, specialties: [] });
      await expect(row).toContainText(`/ ${cycleLabel(cycle)}s cycle`);
      // Let the short pause after the last payout pass (time is held).
      await page.clock.runFor(300);
      const before = await num(page, cfg.id, "data-gain-at");
      await page.locator(`[data-tile='${cfg.id}']`).click();
      await expect.poll(() => num(page, cfg.id, "data-cycle-start")).toBeGreaterThan(0);
      const start = await num(page, cfg.id, "data-cycle-start");
      await page.clock.fastForward(Math.max(0, cycle - 200));
      let took = null;
      await stepUntil(page, async () => {
        const at = await num(page, cfg.id, "data-gain-at");
        if (at > before) took = at - start;
        return took != null;
      });
      expect(took, cfg.id).not.toBeNull();
      // Never pays early: exact.
      expect(took, cfg.id).toBeGreaterThanOrEqual(cycle - 1);
      // Pays within one game tick (250 ms) of the cycle. Time only moves when
      // the test moves it, so this doesn't depend on how busy the machine is.
      expect(took, cfg.id).toBeLessThan(cycle + 250);
    }
  });
}
