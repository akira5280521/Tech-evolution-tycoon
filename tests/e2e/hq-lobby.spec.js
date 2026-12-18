// HQ lobby picture (Dec 5, 2026): one lobby per decade, chosen by the newest
// era reached, rows 40-239 at rest, +20% on a tap, floors open after the grow.
import { test, expect } from "@playwright/test";
import { expectClean, open, tipsOff, PREFS_KEY } from "./helpers.js";
import { BUSINESSES } from "../../src/lib/gameConfig.js";
import { RESEARCH } from "../../src/lib/research.js";
import { LOBBY_GROW_MS } from "../../src/lib/hqLobby.js";

const far = Date.now() + 9e9;
const quiet = { lastSeen: Date.now(), nextWindfallAt: far, nextDilemmaAt: far, nextBubbleAt: far, nextShortageAt: far };
const at = (era, over = {}) => ({
  version: 19, cash: 1e12, lifetime: 1e12, investors: 0, sawPit: true, starterGranted: true, hubSeen: true,
  tutorial: { seen: [], tips: [], tipsOff: true, done: true, skipped: false, replay: false },
  data: 1e6, techDone: RESEARCH.filter((r) => !r.soon).map((r) => r.id),
  biz: BUSINESSES.map((b, i) => ({ id: b.id, owned: i <= BUSINESSES.findIndex((x) => x.id === era) ? 8 : 0, manager: true, running: false, progress: 0 })),
  facilities: { servers: {}, bench: {}, mine: {}, cluster: {} },
  ...quiet, ...over,
});

const win = (page) => page.locator("[data-hq-lobby] [data-lobby-window]");
const ratio = async (page) => win(page).evaluate((el) => el.getBoundingClientRect().height / el.getBoundingClientRect().width);

for (const [era, decade] of [["timber", "1930s"], ["radios", "1930s"], ["relay", "1940s"], ["transistors", "1950s"], ["ics", "1960s"], ["homepc", "1970s"], ["laptops", "1980s"], ["accel3d", "1990s"], ["phones", "2000s"], ["ai", "2010s"], ["chatbots", "2020s"]]) {
  test(`the ${era} era shows the ${decade} lobby, 360x240, with the lower 200 rows showing at rest`, async ({ page }) => {
    const seen = await open(page, "/rigs", at(era));
    await tipsOff(page);
    const lobby = page.locator("[data-hq-lobby]");
    await expect(lobby).toHaveAttribute("data-lobby-era", decade);
    const art = page.locator(`[data-lobby-art='${decade}']`);
    await expect(art).toBeVisible();
    expect(await art.evaluate((img) => img.complete && [img.naturalWidth, img.naturalHeight])).toEqual([360, 240]);
    expect(await ratio(page)).toBeCloseTo(200 / 360, 2);
    // 1x: 360 CSS px wide on a 412 px phone, so the pixels stay on the grid
    expect(await art.evaluate((img) => img.getBoundingClientRect().width)).toBe(360);
    await expect(lobby).not.toHaveAttribute("data-lobby-open", "");
    expectClean(seen);
  });
}

test("tapping the lobby looks up (+20%, rows 0-239) and tapping again lowers it", async ({ page }) => {
  const seen = await open(page, "/rigs", at("homepc"));
  await tipsOff(page);
  await page.locator("[data-lobby-toggle]").click();
  await expect(page.locator("[data-hq-lobby]")).toHaveAttribute("data-lobby-open", "");
  await expect.poll(() => ratio(page)).toBeCloseTo(240 / 360, 2);
  const art = page.locator("[data-lobby-art]");
  const [w, h, wb, ab] = await art.evaluate((img) => {
    const r = img.getBoundingClientRect(); const wr = img.closest("[data-lobby-window]").getBoundingClientRect();
    return [r.width, r.height, wr.bottom, r.bottom];
  });
  expect(h / w).toBeCloseTo(240 / 360, 2);   // the art is never stretched
  expect(Math.abs(wb - ab)).toBeLessThan(1);   // pinned to the floor
  await page.locator("[data-lobby-toggle]").click();
  await expect(page.locator("[data-hq-lobby]")).not.toHaveAttribute("data-lobby-open", "");
  await expect.poll(() => ratio(page)).toBeCloseTo(200 / 360, 2);
  expectClean(seen);
});

test("tapping a floor grows the lobby, lights the floor, then opens it", async ({ page }) => {
  // The lit floor lasts only the grow (LOBBY_GROW_MS); on a busy machine the
  // floor could open before the test looked. Time is held during the tap so
  // the lit, growing state is checked for certain, then let run. The test
  // clock goes in only for that tap: installed from the start, it also ran
  // the first tap's grow and that could lag past 10 s on a busy machine
  // (Dec 7, 2026).
  const seen = await open(page, "/rigs", at("homepc"));
  await tipsOff(page);
  await page.locator("[data-hub-room='rd-tech']").click();
  await expect(page).toHaveURL(/\/research#tech/);
  await page.locator("nav[aria-label='Main navigation'] [data-tab='hq']").click();
  await expect(page).toHaveURL(/\/rigs$/);
  // back on HQ the lobby is at rest again
  await expect(page.locator("[data-hq-lobby]")).not.toHaveAttribute("data-lobby-open", "");
  await expect.poll(() => ratio(page)).toBeCloseTo(200 / 360, 2);
  // press with time held: the picked floor is lit and the lobby is opening,
  // and the floor has not opened yet
  // Wait for the page slide (__root.jsx, 0.2 s) to finish first: frozen
  // mid-slide, the tap lands on the outgoing copy of HQ and nothing shows.
  await expect.poll(() => page.evaluate(() => {
    let n = document.querySelector("[data-hq-floors]");
    while (n && !(n.style && n.style.opacity !== "")) n = n.parentElement;
    return n ? `${n.style.opacity}|${n.style.transform || "none"}` : "none";
  })).toMatch(/^(1\|(none|translateX\(0px\))|none)$/);
  await expect(page.locator("[data-hq-floors]")).toHaveCount(1);
  await page.clock.install();
  // (pausing in the past is an error on a busy machine: try further ahead)
  for (const ahead of [200, 2000, 10000]) {
    try {
      await page.clock.pauseAt((await page.evaluate(() => Date.now())) + ahead);
      break;
    } catch (e) {
      if (!/to the past/.test(String(e?.message || e)) || ahead === 10000) throw e;
    }
  }
  await page.evaluate(() => document.querySelector("[data-hq-floor='boost'] a[href]").click());
  await expect(page.locator("[data-hq-floors]")).toHaveAttribute("data-picked", "boost");
  await expect(page.locator("[data-hq-lobby]")).toHaveAttribute("data-lobby-open", "");
  await expect(page).toHaveURL(/\/rigs$/);
  // once the grow has run its course, the floor opens
  await page.clock.runFor(LOBBY_GROW_MS);
  await page.clock.resume();
  await expect(page).toHaveURL(/\/boost/);
  expectClean(seen);
});

test("with the lobby already up, a floor opens at once", async ({ page }) => {
  const seen = await open(page, "/rigs", at("homepc"));
  await tipsOff(page);
  await page.locator("[data-lobby-toggle]").click();
  await expect(page.locator("[data-hq-lobby]")).toHaveAttribute("data-lobby-open", "");
  await page.locator("[data-hub-room='progress-museum']").click();
  await expect(page).toHaveURL(/\/progress#museum/);
  expectClean(seen);
});

test("Reduce motion: the lobby never grows and a floor opens right away", async ({ page }) => {
  await page.emulateMedia({ reducedMotion: "reduce" });
  const seen = await open(page, "/rigs", at("homepc"));
  await tipsOff(page);
  await page.locator("[data-lobby-toggle]").click();
  await expect(page.locator("[data-hq-lobby]")).not.toHaveAttribute("data-lobby-open", "");
  expect(await ratio(page)).toBeCloseTo(200 / 360, 2);
  await page.evaluate(() => document.querySelector("[data-hub-room='rd-tech']").click());
  await expect(page).toHaveURL(/\/research#tech/, { timeout: 1000 });
  expectClean(seen);
});

test("ROOM ANIMATIONS off in Settings also holds the lobby still", async ({ page }) => {
  const seen = await open(page, "/rigs", at("homepc"), { extra: { [PREFS_KEY]: JSON.stringify({ roomAnim: false }) } });
  await tipsOff(page);
  await page.locator("[data-lobby-toggle]").click();
  await expect(page.locator("[data-hq-lobby]")).not.toHaveAttribute("data-lobby-open", "");
  await page.evaluate(() => document.querySelector("[data-hub-room='rd-tech']").click());
  await expect(page).toHaveURL(/\/research#tech/, { timeout: 1000 });
  expectClean(seen);
});

test("the directory floors match the HQ cards: 5F down to B2", async ({ page }) => {
  const seen = await open(page, "/rigs", at("homepc"));
  await tipsOff(page);
  await expect(page.locator("[data-hq-floor] [data-floor-label]")).toHaveText(["5F", "4F", "3F", "2F", "1F", "B1", "B2"]);
  await expect(page.locator("[data-hq-floor='progress']")).toContainText("ARCHIVES & MUSEUM");
  await expect(page.locator("[data-hq-floor='game']")).toContainText("MATERIALS & REFINING");
  await expect(page.locator("[data-hq-floor='storage']")).toContainText("WAREHOUSE & SUPPLY VAULT");
  expectClean(seen);
});

// Lobby motion (Dec 18, 2026): strips over the picture on the room clock.
async function lobbyFrames(page, name, ms = 3000) {
  const layer = page.locator(`[data-hq-lobby] [data-lobby-layer='${name}']`);
  await layer.scrollIntoViewIfNeeded();
  const seen = new Set();
  const end = Date.now() + ms;
  while (Date.now() < end) {
    seen.add(await layer.getAttribute("data-strip-frame"));
    await page.waitForTimeout(80);
  }
  return seen;
}

test("the 1980s lobby: the cat, the elevator arrow and the door glass are motion strips over the picture", async ({ page }) => {
  const seen = await open(page, "/rigs", at("laptops"));
  await tipsOff(page);
  const motion = page.locator("[data-hq-lobby] [data-lobby-motion='1980s']");
  await expect(motion).toHaveCount(1);
  for (const n of ["cat", "lamp-l", "door"]) await expect(motion.locator(`[data-lobby-layer='${n}']`)).toHaveCount(1);
  expect([...(await lobbyFrames(page, "lamp-l", 2500))].sort()).toEqual(["0", "1"]);
  expectClean(seen);
});

test("the 1940s lobby: the dial needles swing and the clock ticks", async ({ page }) => {
  const seen = await open(page, "/rigs", at("relay"));
  await tipsOff(page);
  expect((await lobbyFrames(page, "dial-l", 3500)).size).toBe(3);
  expect((await lobbyFrames(page, "clock", 2500)).size).toBeGreaterThan(1);
  expectClean(seen);
});

for (const how of ["reduced motion", "Room animations off"]) {
  test(`the lobby holds frame 0 (the picture) with ${how}`, async ({ page }) => {
    if (how === "reduced motion") await page.emulateMedia({ reducedMotion: "reduce" });
    const opts = how === "reduced motion" ? undefined : { extra: { [PREFS_KEY]: JSON.stringify({ roomAnim: false }) } };
    const seen = await open(page, "/rigs", at("laptops"), opts);
    await tipsOff(page);
    expect([...(await lobbyFrames(page, "lamp-l", 2000))]).toEqual(["0"]);
    expectClean(seen);
  });
}

test("the motion layers ride with the picture when the lobby opens", async ({ page }) => {
  const seen = await open(page, "/rigs", at("laptops"));
  await tipsOff(page);
  const art = page.locator("[data-lobby-art='1980s']");
  const motion = page.locator("[data-lobby-motion='1980s']");
  const same = async () => {
    const [a, m] = await Promise.all([art.boundingBox(), motion.boundingBox()]);
    return Math.abs(a.x - m.x) < 0.5 && Math.abs(a.y - m.y) < 0.5 && Math.abs(a.width - m.width) < 0.5 && Math.abs(a.height - m.height) < 0.5;
  };
  expect(await same()).toBe(true);
  await page.locator("[data-lobby-toggle]").click();
  await expect(page.locator("[data-hq-lobby]")).toHaveAttribute("data-lobby-open", "");
  await page.waitForTimeout(LOBBY_GROW_MS + 100);
  expect(await same()).toBe(true);
  expectClean(seen);
});
