// News ticker motion on a phone-like screen (Android WebView stutter after PR #190).
// - Each headline is its own small layer: nothing near the 4096 px texture limit.
// - Every position is on a device pixel and every frame moves the same amount.
// - A headline list change (a new era here) moves nothing already on screen.
// - Press-and-hold and html[data-paused] stop it; letting go starts it again.
import { test, expect } from "@playwright/test";
import { SAVES, expectClean, open, tipsOff } from "./helpers.js";

const DPR = 2.625;

async function phone(browser) {
  const ctx = await browser.newContext({ viewport: { width: 412, height: 915 }, deviceScaleFactor: DPR, isMobile: true, hasTouch: true });
  return ctx.newPage();
}

// Positions of every headline on each animation frame, by element.
async function sample(page, ms) {
  return page.evaluate(
    (ms) =>
      new Promise((resolve) => {
        const ids = new WeakMap();
        let next = 0;
        const frames = [];
        const end = performance.now() + ms;
        const tick = (now) => {
          const row = { t: now, at: {} }; // frame time, the clock animations use
          for (const el of document.querySelectorAll("[data-news] .news-item")) {
            if (!ids.has(el)) ids.set(el, next++);
            const m = new DOMMatrixReadOnly(getComputedStyle(el).transform);
            row.at[ids.get(el)] = { x: m.m41, w: el.getBoundingClientRect().width, text: el.textContent };
          }
          frames.push(row);
          if (now < end) requestAnimationFrame(tick);
          else resolve(frames);
        };
        requestAnimationFrame(tick);
      }),
    ms,
  );
}

// Per-frame moves (device px) of headlines seen in consecutive frames.
function moves(frames) {
  const out = [];
  for (let i = 1; i < frames.length; i++) {
    for (const [id, now] of Object.entries(frames[i].at)) {
      const before = frames[i - 1].at[id];
      if (before) out.push(Math.round((before.x - now.x) * DPR * 100) / 100);
    }
  }
  return out;
}

// The same moves, each divided by how many display frames passed between the
// two samples (the gap measured in 60 Hz display frames). Under a loaded full test
// run the sampling page itself can miss a frame, and the ticker then shows a
// double step that it really took over two frames (Dec 9, 2026: 0.82 even
// in the full run, 3/3 alone). A real stutter is still caught: it changes the
// move within one frame, and worstStray checks the motion against time.
function movesPerFrame(frames) {
  const gap = 1000 / 60; // one display frame at 60 Hz
  const out = [];
  for (let i = 1; i < frames.length; i++) {
    const n = Math.max(1, Math.round((frames[i].t - frames[i - 1].t) / gap));
    for (const [id, now] of Object.entries(frames[i].at)) {
      const before = frames[i - 1].at[id];
      if (before) out.push(Math.round(((before.x - now.x) * DPR * 100) / n) / 100);
    }
  }
  return out;
}

// How far (device px) any headline strays from steady motion at one speed,
// measured against time, so a frame the test page missed is not a jump.
function worstStray(frames) {
  const pts = [];
  for (const f of frames) for (const [id, it] of Object.entries(f.at)) pts.push({ id, t: f.t, x: it.x });
  const byId = Object.groupBy(pts, (p) => p.id);
  const speeds = [];
  for (const list of Object.values(byId)) {
    if (list.length < 10) continue;
    const a = list[0], b = list.at(-1);
    speeds.push((a.x - b.x) / (b.t - a.t));
  }
  const speed = speeds.sort((p, q) => p - q)[Math.floor(speeds.length / 2)];
  let worst = 0;
  for (const list of Object.values(byId)) {
    const a = list[0];
    for (const p of list) worst = Math.max(worst, Math.abs(a.x - speed * (p.t - a.t) - p.x) * DPR);
  }
  return { worst, speed: speed * 1000 };
}

const mode = (list) => {
  const count = new Map();
  for (const v of list) count.set(v, (count.get(v) || 0) + 1);
  return [...count].sort((a, b) => b[1] - a[1])[0][0];
};

test("ticker headlines are small layers moving in whole device pixels", async ({ browser }) => {
  const page = await phone(browser);
  const seen = await open(page, "/", "early");
  await tipsOff(page);
  // Let the page settle (fonts, the first headline layers) before measuring.
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(1500);
  const frames = await sample(page, 3000);
  const items = frames.flatMap((f) => Object.values(f.at));
  expect(items.length).toBeGreaterThan(0);
  for (const it of items) {
    expect(it.w * DPR, it.text).toBeLessThan(4096);
    expect(Math.abs(it.x * DPR - Math.round(it.x * DPR)), `${it.x} is between device pixels`).toBeLessThan(0.01);
  }
  expect(Math.max(...frames.map((f) => Object.keys(f.at).length))).toBeLessThanOrEqual(4);
  // Nothing painted in the ticker is a wide strip any more (the screen-reader
  // copy of the headlines is clipped to 1 px and never painted).
  const widest = await page
    .locator("[data-news] .news-ticker-track *:not(.sr-only)")
    .evaluateAll((els) => Math.max(0, ...els.map((e) => e.getBoundingClientRect().width)));
  expect(widest * DPR).toBeLessThan(4096);
  // An even cadence: nearly every frame moves the same whole number of pixels.
  const all = movesPerFrame(frames);
  const step = mode(all);
  expect(step).toBeGreaterThan(0);
  expect(Number.isInteger(step)).toBe(true);
  const even = all.filter((v) => v === step).length / all.length;
  expect(even, JSON.stringify(all.slice(0, 40))).toBeGreaterThan(0.85);
  expectClean(seen);
});

test("a new headline list moves nothing already on screen", async ({ browser }) => {
  const page = await phone(browser);
  const seen = await open(page, "/", { ...SAVES.early, cash: 1e12, lastSeen: Date.now() });
  await tipsOff(page);
  await page.waitForTimeout(800);
  const lines = () => page.locator("[data-news] .sr-only").textContent();
  const before = await lines();
  // Buying the first Tubes opens a new era, which changes the headlines.
  const sampling = sample(page, 2500);
  await page.waitForTimeout(600);
  await page.locator("[data-row='tubes'] button", { hasText: /^Buy/ }).first().click();
  const frames = await sampling;
  await expect.poll(lines).not.toBe(before);
  // No jumps and no change of speed: every headline stays on one straight
  // line of position against time (within a few device pixels of frame timing).
  expect(moves(frames).every((v) => v >= 0)).toBe(true);
  const { worst, speed } = worstStray(frames);
  expect(worst, `strayed ${worst.toFixed(1)} device px at ${speed.toFixed(1)} px/s`).toBeLessThan(6);
  expect(speed).toBeGreaterThan(20);
  expect(speed).toBeLessThan(70);
  expectClean(seen);
});

test("press-and-hold and the background pause stop the ticker", async ({ browser }) => {
  const page = await phone(browser);
  const seen = await open(page, "/", "early");
  await tipsOff(page);
  await page.waitForTimeout(800);
  const still = async () => moves(await sample(page, 500)).every((v) => v === 0);

  const box = await page.locator("[data-news]").boundingBox();
  await page.mouse.move(box.x + box.width / 2, box.y + box.height / 2);
  await page.mouse.down();
  await page.waitForTimeout(100);
  expect(await still()).toBe(true);
  await page.mouse.up();
  await page.mouse.move(box.x + box.width / 2, box.y - 200);
  await page.waitForTimeout(100);
  expect(await still()).toBe(false);

  await page.evaluate(() => document.documentElement.setAttribute("data-paused", ""));
  await page.waitForTimeout(100);
  expect(await still()).toBe(true);
  await page.evaluate(() => document.documentElement.removeAttribute("data-paused"));
  await page.waitForTimeout(100);
  expect(await still()).toBe(false);
  expectClean(seen);
});
