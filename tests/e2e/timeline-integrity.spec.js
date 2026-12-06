// Timeline integrity (docs/game-rules.md): nothing from past the company's
// current year shows its name anywhere, and lists run strictly by year.
// The tester's Dec 1977 save for R&D, the Workbench, the Machine Room and
// the Museum; a 2016 save for the mine and cluster (closed in 1977).
import { readFileSync } from "node:fs";
import { test, expect } from "@playwright/test";
import { expectClean, open, tipsOff } from "./helpers.js";
import { BUSINESSES } from "../../src/lib/gameConfig.js";
import { PARTS } from "../../src/lib/facilities.js";
import { RESEARCH } from "../../src/lib/research.js";

const TESTER = JSON.parse(readFileSync(new URL("../fixtures/tester-1977.json", import.meta.url), "utf8"));
const far = Date.now() + 365 * 864e5;
const quiet = { lastSeen: Date.now(), nextWindfallAt: far, nextDilemmaAt: far, nextBubbleAt: far, nextShortageAt: far };

// Names of everything after `year` that never appear in anything up to it.
function futureNames(year) {
  const items = [...PARTS, ...RESEARCH].filter((x) => !x.soon && x.name);
  const pastText = items.filter((x) => (x.year || 0) <= year).map((x) => `${x.name} ${x.spec || ""}`).join(" | ");
  return [...new Set(items.filter((x) => (x.year || 0) > year).map((x) => x.name))].filter((n) => n.length >= 6 && !pastText.includes(n));
}

async function expectNoFuture(page, names, where) {
  const text = await page.locator("main, body").first().innerText();
  const leaks = names.filter((n) => text.includes(n));
  expect(leaks, `${where} shows future names`).toEqual([]);
}

async function phone(browser) {
  return (await browser.newContext({ viewport: { width: 412, height: 915 } })).newPage();
}

test("1977: R&D shows nothing past 1977, each tab by year, hidden rows read YYYY: ???", async ({ browser }) => {
  const page = await phone(browser);
  const seen = await open(page, "/research#tech", { ...TESTER, ...quiet });
  await tipsOff(page);
  const names = futureNames(1977);
  for (const section of await page.locator("[data-tech-section]").evaluateAll((els) => els.map((e) => e.getAttribute("data-tech-section")))) {
    await page.locator(`[data-tech-section='${section}']`).click();
    for (const tab of await page.locator("[data-research-tab]").evaluateAll((els) => els.map((e) => e.getAttribute("data-research-tab")))) {
      await page.locator(`[data-research-tab='${tab}']`).click();
      await expectNoFuture(page, names, `R&D ${section}/${tab}`);
      const years = await page.locator("[data-research-item], [data-research-hidden]").evaluateAll((els) =>
        els.map((e) => Number((e.textContent.match(/(\d{4})/) || [])[1])).filter(Boolean),
      );
      expect(years, `R&D ${tab} by year`).toEqual([...years].sort((a, b) => a - b));
      for (const hidden of await page.locator("[data-research-hidden]").all()) await expect(hidden).toContainText(/\d{4}: \?\?\?/);
      const shown = await page.locator("[data-research-item]").evaluateAll((els) => els.map((e) => e.getAttribute("data-research-item")));
      for (const id of shown) expect(RESEARCH.find((r) => r.id === id)?.year, id).toBeLessThanOrEqual(1977);
    }
  }
  expectClean(seen);
});

test("1977: the Workbench and Machine Room list by year and show nothing past 1977", async ({ browser }) => {
  const page = await phone(browser);
  const seen = await open(page, "/facilities/bench", { ...TESTER, ...quiet });
  await tipsOff(page);
  const names = futureNames(1977);
  for (const tab of await page.locator("[data-bench-tab]").evaluateAll((els) => els.map((e) => e.getAttribute("data-bench-tab")))) {
    await page.locator(`[data-bench-tab='${tab}']`).click();
    await expectNoFuture(page, names, `bench ${tab}`);
    const ids = await page.locator("[data-facility='bench'] [data-part]").evaluateAll((els) => els.map((e) => e.getAttribute("data-part")));
    const years = ids.map((id) => PARTS.find((p) => p.id === id)?.year);
    expect(years, `bench ${tab} by year`).toEqual([...years].sort((a, b) => a - b));
    for (const y of years) expect(y).toBeLessThanOrEqual(1977);
  }
  await page.goto("/facilities/servers");
  for (const tab of await page.locator("[data-server-tab]").evaluateAll((els) => els.map((e) => e.getAttribute("data-server-tab")))) {
    await page.locator(`[data-server-tab='${tab}']`).click();
    await expectNoFuture(page, names, `machine room ${tab}`);
  }
  expectClean(seen);
});

test("1977: the Museum shows no name past 1977", async ({ browser }) => {
  const page = await phone(browser);
  const seen = await open(page, "/museum", { ...TESTER, ...quiet });
  await tipsOff(page);
  const names = futureNames(1977);
  const wings = await page.locator("[data-wing]").evaluateAll((els) => els.map((e) => e.getAttribute("data-wing")));
  expect(wings.length).toBeGreaterThan(0);
  for (const wing of wings) {
    await page.locator(`[data-wing='${wing}']`).click();
    await expectNoFuture(page, names, `museum ${wing}`);
  }
  // RECORDS: later records keep their FLOPS goal but not their name or story.
  await page.locator("[data-wing='records']").click();
  await expect(page.locator("[data-compute-next]")).toHaveText("Next record: 1985: ???, 1.41 GFLOPS");
  await expect(page.locator("[data-record-future]").first()).toContainText(/Requires \d{4}\./);
  expectClean(seen);
});

test("2016: the mine and cluster mask parts past 2016 as silhouettes, listed by year", async ({ browser }) => {
  const page = await phone(browser);
  const ai = BUSINESSES.findIndex((b) => b.id === "ai");
  const save = {
    version: 17, cash: 1e15, lifetime: 1e15, investors: 0, sawPit: true, starterGranted: true, hubSeen: true,
    tutorial: { seen: [], tips: [], tipsOff: true, done: true, skipped: false, replay: false },
    data: 1e6, techDone: RESEARCH.filter((r) => r.year <= 2016).map((r) => r.id),
    biz: BUSINESSES.map((b, i) => ({ id: b.id, owned: i <= ai ? 8 : 0, manager: true, running: false, progress: 0 })),
    facilities: { servers: {}, bench: {}, mine: {}, cluster: {} },
    ...quiet,
  };
  const seen = await open(page, "/facilities/mine", save);
  await tipsOff(page);
  const names = futureNames(2016);
  for (const room of ["mine", "cluster"]) {
    await page.goto(`/facilities/${room}`);
    await expect(page.locator(`[data-facility='${room}'] [data-part]`).first()).toBeVisible();
    await expectNoFuture(page, names, room);
    const rows = page.locator(`[data-facility='${room}'] [data-part]`);
    const ids = await rows.evaluateAll((els) => els.map((e) => e.getAttribute("data-part")));
    const years = ids.map((id) => PARTS.find((p) => p.id === id)?.year);
    expect(years, `${room} by year`).toEqual([...years].sort((a, b) => a - b));
    const future = page.locator(`[data-facility='${room}'] [data-part-future]`);
    expect(await future.count(), `${room} has future parts`).toBeGreaterThan(0);
    for (const row of await future.all()) {
      await expect(row).toContainText(/\d{4}: \?\?\?/);
      await expect(row.locator("img")).toHaveClass(/museum-sil/);
    }
  }
  expectClean(seen);
});
