// Nothing on the main screens jumps while the game runs: no block changes
// height or moves up and down because a number ticked, a timer crossed a
// minute, a warning blinked, or cash came and went (Dec 1, 2026 tester report:
// the storage sheet bounced at the cap). Animations that only slide (the news
// ticker, +cash pops, toasts) are left out.
import { test, expect } from "@playwright/test";
import { SAVES, expectClean, open, tipsOff } from "./helpers.js";
import { jumps, sampleJumps } from "./jumps.js";

const IGNORE = [".news-ticker-track", ".gain-pop", "ol.toaster", "[data-sonner-toaster]"];
const describe = (list) => list.slice(0, 8).map((f) => `${f.label} h=${f.h} y=${f.y} ${JSON.stringify(f.text)}`).join("\n");

function running(name) {
  const now = Date.now();
  return {
    ...SAVES[name],
    lastSeen: now,
    boostUntil: now + 64_000,
    data: 1e12,
    techJob: { id: name === "late" ? "cpu-8080" : "tab-hollerith", progressMs: 0, durationMs: 4_000_000 },
  };
}

const SCREENS = [
  ["mid", "/", true],
  ["mid", "/research", false],
  ["late", "/boost", false],
  ["late", "/rigs", false],
  ["late", "/facilities/bench", false],
  ["late", "/facilities/servers", false],
  ["late", "/progress", false],
  ["late", "/museum", false],
];

for (const [name, route, whole] of SCREENS) {
  test(`${route} (${name} save) holds still while the game runs`, async ({ page }) => {
    test.setTimeout(60_000);
    const seen = await open(page, route, running(name));
    await tipsOff(page);
    // Let one-off changes at load (first deliveries, a starved row filling up) settle.
    await page.waitForTimeout(route === "/" ? 6000 : 1500);
    const found = jumps(await sampleJumps(page, { ms: 6000, ignore: IGNORE, whole }));
    expect(found, describe(found)).toEqual([]);
    expectClean(seen);
  });
}

test("business rows keep one height whether or not you can afford the next buy or hire", async ({ browser }) => {
  const heights = {};
  for (const [tag, cash] of [["rich", 1e30], ["poor", 0]]) {
    const page = await browser.newPage({ viewport: { width: 412, height: 915 } });
    const biz = SAVES.late.biz.map((b, i) => ({ ...b, manager: i % 2 === 0, running: false }));
    await open(page, "/", { ...SAVES.late, biz, lastSeen: Date.now(), cash });
    await tipsOff(page);
    heights[tag] = await page.locator("[data-row]").evaluateAll((els) => Object.fromEntries(els.map((el) => [el.getAttribute("data-row"), Math.round(el.getBoundingClientRect().height)])));
    await page.close();
  }
  expect(Object.keys(heights.rich).length).toBeGreaterThan(5);
  expect(heights.poor).toEqual(heights.rich);
});
