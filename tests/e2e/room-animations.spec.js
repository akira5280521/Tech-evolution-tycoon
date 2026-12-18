// Room animations (Dec 4, 2026): mine card fans, rack and case lights, case fans,
// the CRT roll, the Cray panel lights and (Dec 15) the lamp moths. Same loop as the storage reels (24
// frames, 70 ms); held still with Reduce motion; paused while the page is hidden.
import { test, expect } from "@playwright/test";
import { expectClean, open, tipsOff } from "./helpers.js";
import { BUSINESSES } from "../../src/lib/gameConfig.js";
import { ERA_YEAR } from "../../src/lib/eraYear.js";
import { SAVE_VERSION } from "../../src/lib/gameSave.js";
import { RESEARCH } from "../../src/lib/research.js";

const far = () => Date.now() + 9e9;
const SUPPLY = ["wood", "paper", "copper", "glass", "sand", "silicon", "wafers", "polysilicon", "ofcopper", "hpge", "germanium"];

function throughYear(year) {
  let reached = 0;
  for (let i = 0; i < BUSINESSES.length; i++) {
    reached = Math.max(reached, ERA_YEAR[BUSINESSES[i].id] || 0);
    if (reached >= year) return i;
  }
  return BUSINESSES.length - 1;
}

const roomSave = (year, facilities) => {
  const last = throughYear(year);
  const yr = Math.max(...BUSINESSES.slice(0, last + 1).map((b) => ERA_YEAR[b.id] || 0));
  return {
    version: SAVE_VERSION,
    cash: 1e15,
    lifetime: 1e15,
    investors: 0,
    lastSeen: Date.now(),
    sawPit: true,
    starterGranted: true,
    hubSeen: true,
    data: 1e6,
    supply: Object.fromEntries(SUPPLY.map((k) => [k, 500])),
    tutorial: { seen: [], tips: [], tipsOff: true, done: true, skipped: false, replay: false, toursReady: true, toursDone: ["tour-servers", "tour-bench", "tour-mine", "tour-cluster"] },
    nextWindfallAt: far(), nextDilemmaAt: far(), nextBubbleAt: far(), nextShortageAt: far(),
    facilities: { servers: {}, bench: {}, mine: {}, cluster: {}, ...facilities },
    techDone: RESEARCH.filter((r) => r.year <= yr && !r.soon).map((r) => r.id),
    biz: BUSINESSES.map((b, i) => ({ id: b.id, owned: i <= last ? 30 : 0, manager: i <= last, running: false, progress: 0 })),
  };
};

const MINE = { "rack-t12": 1, alder6990: 2, artix5870: 1, raster3060: 3, raster3090: 3, raster4090: 3, psu1600: 10, liquid: 10, ddr4_16: 1 };
// Powered and cooled (Dec 18, 2026): an unpowered servers room now holds
// still and pulses amber instead (servers-shortage.spec.js).
const SERVERS_2012 = { xc30: 1, rack1: 1, rack4: 1, calx: 1, psu1200: 4, liquid: 4, ups: 3, chiller: 4 };
const CRAY = { cray1: 1, ups: 1, freon: 2 };
const XMP = { xmp: 1, ups: 2, freon: 3 };
const BENCH = { "k-haf932": 1, "y-5151": 1 };

const frameOf = (loc) => loc.first().evaluate((el) => Number(el.getAttribute("data-strip-frame")));
const lit = (loc) => loc.evaluateAll((els) => els.map((el) => el.dataset.ledLit).join(","));

// Watch an attribute-derived value for a while and return every distinct value.
async function sample(page, read, ms = 1800, every = 60) {
  const seen = new Set();
  for (let t = 0; t < ms; t += every) {
    seen.add(await read());
    await page.waitForTimeout(every);
  }
  return seen;
}

test.describe("motion on", () => {
  test("the mine cards' tail fans turn through 24 frames while the mine runs", async ({ page }) => {
    const seen = await open(page, "/facilities/mine", roomSave(2021, { mine: MINE }));
    await tipsOff(page);
    const fans = page.locator("[data-mine-fan]");
    await expect(fans.first()).toBeVisible();
    expect(await fans.count()).toBeGreaterThanOrEqual(9);
    await expect(fans.first()).toHaveAttribute("data-strip-src", /tail-.*-strip\.png$/);
    const frames = await sample(page, () => frameOf(fans));
    expect(frames.size).toBeGreaterThan(8);
    for (const f of frames) expect(f).toBeGreaterThanOrEqual(0);
    for (const f of frames) expect(f).toBeLessThan(24);
    await expect(page.locator("[data-mine-card]")).not.toHaveCount(0);
    expectClean(seen);
  });

  test("server rack lights blink out of step, on every machine", async ({ page }) => {
    const seen = await open(page, "/facilities/servers", roomSave(2012, { servers: SERVERS_2012 }));
    await tipsOff(page);
    const leds = page.locator("[data-room-leds]");
    await expect(leds.first()).toBeVisible();
    expect(await leds.count()).toBeGreaterThanOrEqual(3);
    const states = await sample(page, () => lit(leds), 2400);
    expect(states.size).toBeGreaterThan(4);
    expectClean(seen);
  });

  for (const [name, year, servers] of [["Cray-1", 1979, CRAY], ["X-MP", 1985, XMP]]) {
    test(`the ${name} panel lights glow in slow patterns`, async ({ page }) => {
      const seen = await open(page, "/facilities/servers", roomSave(year, { servers }));
      await tipsOff(page);
      const leds = page.locator("[data-room-leds]");
      await expect(leds).toHaveCount(1);
      const states = await sample(page, () => lit(leds), 3500, 70);
      expect(states.size).toBeGreaterThan(2);
      expectClean(seen);
    });
  }

  test("a bench case shows its fan and a flickering disk light; the CRT rolls", async ({ page }) => {
    const seen = await open(page, "/facilities/bench", roomSave(2009, { bench: BENCH }));
    await tipsOff(page);
    const fan = page.locator("[data-room-fan]");
    await expect(fan.first()).toBeVisible();
    await expect(fan.first()).toHaveAttribute("data-strip-src", /haf932-strip\.png$/);
    const crt = page.locator("[data-room-crt]");
    await expect(crt.first()).toBeVisible();
    await expect(crt.first()).toHaveAttribute("data-strip-src", /y-5151-.*-strip\.png$/);
    const leds = page.locator("[data-room-leds]");
    const fanFrames = await sample(page, () => frameOf(fan), 1500);
    expect(fanFrames.size).toBeGreaterThan(6);
    const crtFrames = await sample(page, () => frameOf(crt), 1500);
    expect(crtFrames.size).toBeGreaterThan(6);
    const lamp = await sample(page, () => lit(leds), 5000, 100);
    expect(lamp.size).toBeGreaterThan(1);
    expectClean(seen);
  });

  test("the 2021 mine wall fan spins while the mine runs", async ({ page }) => {
    const seen = await open(page, "/facilities/mine", roomSave(2021, { mine: MINE }));
    await tipsOff(page);
    const fan = page.locator("[data-mine-wall-fan]");
    await expect(fan).toHaveCount(1);
    await expect(fan).toHaveAttribute("data-strip-src", /fan-2021-strip\.png$/);
    const frames = await sample(page, () => frameOf(fan), 1500);
    expect(frames.size).toBeGreaterThan(6);
    expectClean(seen);
  });

  test("the bench case and CRT stay pixel-locked while the fan turns", async ({ page }) => {
    const seen = await open(page, "/facilities/bench", roomSave(2009, { bench: BENCH }));
    await tipsOff(page);
    const fan = page.locator("[data-room-fan]").first();
    const crt = page.locator("[data-room-crt]").first();
    await expect(fan).toBeVisible();
    await expect(crt).toBeVisible();
    const keyOf = async (loc) => {
      const b = await loc.boundingBox();
      return `${b.x.toFixed(2)},${b.y.toFixed(2)},${b.width.toFixed(2)},${b.height.toFixed(2)}`;
    };
    const fanBoxes = await sample(page, () => keyOf(fan), 1500);
    const crtBoxes = await sample(page, () => keyOf(crt), 1500);
    expect([...fanBoxes]).toHaveLength(1);
    expect([...crtBoxes]).toHaveLength(1);
    expectClean(seen);
  });

  // The lamp moths (Dec 15, 2026): drawn on their own canvas from a
  // 120-frame loop, not from the 24-frame lamp strip.
  test("the lamp moths fly on the 120-frame loop and are really drawn", async ({ page }) => {
    const seen = await open(page, "/facilities/servers", roomSave(1979, { servers: CRAY }));
    await tipsOff(page);
    const moths = page.locator("[data-room-moths]");
    await expect(moths).toHaveCount(1);
    const frames = await sample(page, () => moths.evaluate((el) => Number(el.getAttribute("data-moth-frame"))), 2600, 70);
    expect(frames.size).toBeGreaterThan(12);
    expect(Math.max(...frames)).toBeGreaterThan(23); // past one strip turn: the 120-frame clock
    const opaque = await moths.evaluate((cv) => {
      const d = cv.getContext("2d").getImageData(0, 0, cv.width, cv.height).data;
      let n = 0;
      for (let i = 3; i < d.length; i += 4) if (d[i] > 0) n++;
      return n;
    });
    expect(opaque).toBeGreaterThanOrEqual(14); // two small moths
    expectClean(seen);
  });

  test("everything pauses while the page is hidden", async ({ page }) => {
    const seen = await open(page, "/facilities/bench", roomSave(2009, { bench: BENCH }));
    await tipsOff(page);
    const fan = page.locator("[data-room-fan]");
    await expect(fan.first()).toBeVisible();
    await page.evaluate(() => {
      Object.defineProperty(document, "hidden", { configurable: true, get: () => true });
      document.dispatchEvent(new Event("visibilitychange"));
    });
    await page.waitForTimeout(300);
    const a = await frameOf(fan);
    await page.waitForTimeout(700);
    expect(await frameOf(fan)).toBe(a);
    await page.evaluate(() => {
      Object.defineProperty(document, "hidden", { configurable: true, get: () => false });
      document.dispatchEvent(new Event("visibilitychange"));
    });
    const back = await sample(page, () => frameOf(fan), 800);
    expect(back.size).toBeGreaterThan(3);
    expectClean(seen);
  });
});

test.describe("reduced motion", () => {
  test.use({ reducedMotion: "reduce" });

  test("the mine fans hold frame 0", async ({ page }) => {
    const seen = await open(page, "/facilities/mine", roomSave(2021, { mine: MINE }));
    await tipsOff(page);
    const fans = page.locator("[data-mine-fan]");
    await expect(fans.first()).toBeVisible();
    const frames = await sample(page, () => frameOf(fans), 1000);
    expect([...frames]).toEqual([0]);
    expectClean(seen);
  });

  test("the 2021 mine wall fan holds frame 0", async ({ page }) => {
    const seen = await open(page, "/facilities/mine", roomSave(2021, { mine: MINE }));
    await tipsOff(page);
    const fan = page.locator("[data-mine-wall-fan]");
    await expect(fan).toHaveCount(1);
    expect([...(await sample(page, () => frameOf(fan), 800))]).toEqual([0]);
    expectClean(seen);
  });

  test("the lamp moths hold frame 0", async ({ page }) => {
    const seen = await open(page, "/facilities/servers", roomSave(1979, { servers: CRAY }));
    await tipsOff(page);
    const moths = page.locator("[data-room-moths]");
    await expect(moths).toHaveCount(1);
    expect([...(await sample(page, () => moths.evaluate((el) => Number(el.getAttribute("data-moth-frame"))), 800))]).toEqual([0]);
    expectClean(seen);
  });

  test("the bench fan and CRT hold frame 0 and the lights stand still", async ({ page }) => {
    const seen = await open(page, "/facilities/bench", roomSave(2009, { bench: BENCH }));
    await tipsOff(page);
    for (const sel of ["[data-room-fan]", "[data-room-crt]"]) {
      const loc = page.locator(sel);
      await expect(loc.first()).toBeVisible();
      expect([...(await sample(page, () => frameOf(loc), 800))]).toEqual([0]);
    }
    const leds = page.locator("[data-room-leds]");
    expect((await sample(page, () => lit(leds), 2500, 100)).size).toBe(1);
    expectClean(seen);
  });

  test("Cray lights stand still", async ({ page }) => {
    const seen = await open(page, "/facilities/servers", roomSave(1985, { servers: XMP }));
    await tipsOff(page);
    const leds = page.locator("[data-room-leds]");
    await expect(leds).toHaveCount(1);
    expect((await sample(page, () => lit(leds), 2500, 100)).size).toBe(1);
    expectClean(seen);
  });
});
