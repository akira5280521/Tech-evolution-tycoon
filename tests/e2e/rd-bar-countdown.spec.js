// GD-15 (Dec 2, 2026): the R&D nav bar looked frozen and a queued row read
// "IN THE QUEUE 40s" without ever counting down. With no research servers
// paying and no row finishing a cycle, nothing else asks for a paint, so the
// running TECH project itself has to keep the screen moving.
import { test, expect } from "@playwright/test";
import { expectClean, open } from "./helpers.js";
import { BUSINESSES } from "../../src/lib/gameConfig.js";
import { ERA_YEAR } from "../../src/lib/eraYear.js";
import { PROJECTS } from "../../src/lib/empire.js";

const far = () => Date.now() + 9e9;
const throughYear = (year) => {
  let last = 0;
  BUSINESSES.forEach((b, i) => { if ((ERA_YEAR[b.id] ?? 0) <= year) last = i; });
  return last;
};
// No managers (rows sit idle), no research servers (no R&D gain), every
// mega-project done (none auto-starts and keeps the screen painting), one lab
// queue slot, VDM-1 running and the 4-bit CPU waiting behind it.
const quietSave = (extra = {}) => ({
  version: 17,
  cash: 1e12, lifetime: 1e12, investors: 0, lastSeen: Date.now(), sawPit: true, starterGranted: true, hubSeen: true,
  tutorial: { seen: [], tips: [], tipsOff: true, done: true, skipped: false, replay: false },
  nextWindfallAt: far(), nextDilemmaAt: far(), nextBubbleAt: far(), nextShortageAt: far(),
  facilities: { servers: {}, bench: {}, mine: {}, cluster: {} },
  data: 1e6,
  techDone: ["tab-hollerith", "srv-mark1"],
  lab: { queueSlots: 1 },
  projectsDone: PROJECTS.map((p) => p.id),
  techJob: { id: "vid-vdm1", progressMs: 2000 },
  techQueue: ["cpu-4bit"],
  biz: BUSINESSES.map((b, i) => ({ id: b.id, owned: i <= throughYear(1977) ? 8 : 0, manager: false, running: false, progress: 0 })),
  ...extra,
});
const secs = (text) => {
  const m = /(?:(\d+)m )?(\d+)s/.exec(text || "");
  return m ? Number(m[1] || 0) * 60 + Number(m[2]) : NaN;
};

test("the R&D nav bar keeps moving on a quiet screen", async ({ page }) => {
  const seen = await open(page, "/", quietSave());
  const bar = page.locator("[data-tab='research'] [data-tab-progress]");
  await expect(bar).toHaveCount(1);
  const fill = bar.locator("[data-tab-fill]");
  const first = await fill.evaluate((el) => parseFloat(el.style.width));
  await expect.poll(() => fill.evaluate((el) => parseFloat(el.style.width)), { timeout: 4000 }).toBeGreaterThan(first + 2);
  await expect.poll(() => bar.getAttribute("data-pct").then(Number), { timeout: 4000 }).toBeGreaterThan(Math.floor(first) + 2);
  expectClean(seen);
});

test("a queued project counts down to its start on TECH and in the QUEUE tab", async ({ page }) => {
  const seen = await open(page, "/research#tech", quietSave());
  // TECH row: "STARTS IN 38S" and falling, while the project's own length stays on the cost line.
  const starts = page.locator("[data-research-item='cpu-4bit'] [data-research-starts]");
  await expect(starts).toHaveText(/^STARTS IN \d+S$/);
  const t0 = secs((await starts.textContent()).toLowerCase());
  expect(t0).toBeLessThanOrEqual(38);
  await expect.poll(async () => secs((await starts.textContent()).toLowerCase()), { timeout: 5000 }).toBeLessThan(t0 - 1);
  // QUEUE tab: the slot's bar reads "Starts in Ns" and falls too.
  await page.locator("[data-sub-tab='queue']").click();
  const text = page.locator("[data-queued='cpu-4bit'] [data-progress-bar='queued'] [data-progress-text]");
  await expect(text).toHaveText(/^Starts in \d+s$/);
  const q0 = secs(await text.textContent());
  await expect.poll(async () => secs(await text.textContent()), { timeout: 5000 }).toBeLessThan(q0 - 1);
  expectClean(seen);
});

test("an idle lab with a held-up queue says why instead of a time", async ({ page }) => {
  const seen = await open(page, "/research#tech", quietSave({ techJob: null, data: 0 }));
  await expect(page.locator("[data-research-item='cpu-4bit'] [data-research-starts]")).toHaveText(/^WAITS: Waiting for/);
  await page.locator("[data-sub-tab='queue']").click();
  await expect(page.locator("[data-queued='cpu-4bit'] [data-progress-text]")).toHaveText(/^Waiting for/);
  expectClean(seen);
});
