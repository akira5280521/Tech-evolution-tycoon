// UI polish before 0.0.40 (owner, Dec 19, 2026): toasts above the tab bar
// (two at most), the room-frame NO POWER / SHORT pill with a 1 px amber line,
// ROOM STATUS contrast and zero/blocking tints, the ticker's stepped edge
// fade, and tabular figures.
import { test, expect } from "@playwright/test";
import { expectClean, open, tipsOff } from "./helpers.js";
import { BUSINESSES } from "../../src/lib/gameConfig.js";
import { ERA_YEAR } from "../../src/lib/eraYear.js";
import { SAVE_VERSION } from "../../src/lib/gameSave.js";
import { RESEARCH } from "../../src/lib/research.js";

const far = () => Date.now() + 9e9;
function throughYear(year) {
  let reached = 0;
  for (let i = 0; i < BUSINESSES.length; i++) {
    reached = Math.max(reached, ERA_YEAR[BUSINESSES[i].id] || 0);
    if (reached >= year) return i;
  }
  return BUSINESSES.length - 1;
}
const roomSave = (year, fac) => {
  const last = throughYear(year);
  const yr = Math.max(...BUSINESSES.slice(0, last + 1).map((b) => ERA_YEAR[b.id] || 0));
  return {
    version: SAVE_VERSION, cash: 1e15, lifetime: 1e15, investors: 0, lastSeen: Date.now(),
    sawPit: true, starterGranted: true, hubSeen: true, data: 1e6,
    tutorial: { seen: [], tips: [], tipsOff: true, done: true, skipped: false, replay: false, toursReady: true, toursDone: ["tour-servers", "tour-bench", "tour-mine", "tour-cluster"] },
    nextWindfallAt: far(), nextDilemmaAt: far(), nextBubbleAt: far(), nextShortageAt: far(),
    facilities: { servers: {}, bench: {}, mine: {}, cluster: {}, ...fac },
    techDone: RESEARCH.filter((r) => r.year <= yr && !r.soon).map((r) => r.id),
    biz: BUSINESSES.map((b, i) => ({ id: b.id, owned: i <= last ? 30 : 0, manager: i <= last, running: false, progress: 0 })),
  };
};

const FED = { psu1600: 24, liquid: 24 };
const PHONE = { width: 412, height: 915 };

async function go(page, path, save) {
  await page.setViewportSize(PHONE);
  const errs = await open(page, path, save);
  await tipsOff(page);
  return errs;
}

test("toasts sit bottom-centre above the tab bar, two at most", async ({ page }) => {
  const errs = await go(page, "/facilities/cluster", roomSave(2018, { cluster: { tensorP100: 4, tensorV100: 5, ...FED } }));
  const toast = page.locator("[data-sonner-toast]").first();
  await expect(toast).toBeVisible();
  const nav = await page.locator("nav[aria-label='Main navigation']").boundingBox();
  const t = await toast.boundingBox();
  expect(t.y + t.height).toBeLessThanOrEqual(nav.y);
  expect(Math.abs(t.x + t.width / 2 - PHONE.width / 2)).toBeLessThan(4);
  expect(await page.locator("[data-sonner-toaster]").getAttribute("data-y-position")).toBe("bottom");
  expect(await page.locator("[data-sonner-toaster]").getAttribute("data-x-position")).toBe("center");
  // The visibleToasts cap (2) itself is sonner's; this checks the screen.
  const shown = await page.locator("[data-sonner-toast][data-visible='true']").count();
  expect(shown).toBeLessThanOrEqual(2);
  expectClean(errs);
});

const PILLS = [
  ["servers, no power", "/facilities/servers", () => roomSave(1979, { servers: { cray1: 1 } }), "servers", "NO POWER"],
  ["servers, short of Freon", "/facilities/servers", () => roomSave(1979, { servers: { cray1: 1, ups: 1, freon: 1 } }), "servers", "SHORT"],
  ["mine, no power", "/facilities/mine", () => roomSave(2021, { mine: { "rack-t12": 1, raster3090: 3, ddr4_16: 1 } }), "mine", "NO POWER"],
  ["cluster, no power", "/facilities/cluster", () => roomSave(2018, { cluster: { tensorP100: 4 } }), "cluster", "NO POWER"],
];
for (const [name, path, save, id, label] of PILLS) {
  test(`room frame pill: ${name}`, async ({ page }) => {
    const errs = await go(page, path, save());
    const host = page.locator(`[data-room-alert-host='${id}']`);
    await expect(host).toHaveAttribute("data-room-alert", label === "SHORT" ? "short" : "nopower");
    await expect(host.locator("[data-room-alert-pill]")).toHaveText(label);
    const border = host.locator("[data-room-alert-border]");
    expect(await border.evaluate((el) => getComputedStyle(el).borderTopWidth)).toBe("1px");
    expect(await border.evaluate((el) => getComputedStyle(el).borderTopColor)).toBe("rgb(250, 200, 96)");
    const [h, p] = await Promise.all([host.boundingBox(), host.locator("[data-room-alert-pill]").boundingBox()]);
    expect(p.x + p.width).toBeLessThanOrEqual(h.x + h.width);
    expect(p.y).toBeLessThan(h.y + 20);
    expectClean(errs);
  });
}

test("room frame pill: none when fed, none for memory or network shortages", async ({ page }) => {
  const errs = await go(page, "/facilities/cluster", roomSave(2018, { cluster: { tensorP100: 4, ...FED } }));
  const host = page.locator("[data-room-alert-host='cluster']");
  await expect(host).toBeVisible();
  await expect(host).not.toHaveAttribute("data-room-alert", /.+/);
  await expect(page.locator("[data-room-alert-pill]")).toHaveCount(0);
  expectClean(errs);
});

test("room frame pill: the storage tab shows the servers room's sign", async ({ page }) => {
  const errs = await go(page, "/facilities/servers", roomSave(1979, { servers: { tab601: 1, cray1: 1, tape: 2, disk3380: 2 } }));
  await page.locator("[data-sub-tab='storage']").click();
  await expect(page.locator("[data-storage-room]")).toBeVisible();
  await expect(page.locator("[data-room-alert-host='servers'] [data-room-alert-pill]")).toHaveText("NO POWER");
  expectClean(errs);
});

test("ROOM STATUS: helper contrast, red when 0 of a need, dimmed when 0 of nothing, tabular figures", async ({ page }) => {
  let errs = await go(page, "/facilities/servers", roomSave(1979, { servers: { cray1: 1 } }));
  const legend = page.locator("[data-status-legend]").first();
  expect(await legend.evaluate((el) => getComputedStyle(el).color)).toBe("rgb(180, 174, 200)");
  const power = page.locator("[data-status-bar='power']").first();
  await expect(power).toHaveAttribute("data-tint", "blocking");
  expect(await power.locator("[data-status-label]").evaluate((el) => getComputedStyle(el).color)).toBe("rgb(255, 180, 180)");
  expect(await power.locator("[data-status-value]").evaluate((el) => getComputedStyle(el).fontVariantNumeric)).toContain("tabular-nums");
  expect(await page.locator("[data-status-summary]").first().evaluate((el) => getComputedStyle(el).fontVariantNumeric)).toContain("tabular-nums");
  expectClean(errs);
  errs = await go(page, "/facilities/cluster", roomSave(2018, {}));
  const memory = page.locator("[data-status-bar='memory']").first();
  await expect(memory).toHaveAttribute("data-tint", "idle");
  expect(await memory.evaluate((el) => getComputedStyle(el).opacity)).toBe("0.6");
  expectClean(errs);
});

// Widened to four 4 px steps (16 px) on Dec 30, 2026, so half letters at the
// edges fade out instead of looking clipped.
test("news ticker: stepped 16 px edge fade on the moving track", async ({ page }) => {
  const errs = await go(page, "/", roomSave(1990, {}));
  const mask = await page.locator(".news-ticker-track").first().evaluate((el) => getComputedStyle(el).maskImage || getComputedStyle(el).webkitMaskImage);
  for (const step of ["0.2", "0.4", "0.6", "0.8"]) expect(mask).toContain(step);
  expect(mask).toContain("16px");
  expect(mask).not.toContain("transparent");
  expectClean(errs);
});

test("business rows: buy cost and to-go figures are tabular", async ({ page }) => {
  const errs = await go(page, "/", roomSave(1990, {}));
  const row = page.locator("[data-exact]").filter({ hasText: "$" }).first();
  await expect(row).toBeVisible();
  const nums = await page.evaluate(() => [...document.querySelectorAll("[data-need], [data-hire-need], button [data-exact]")].map((el) => getComputedStyle(el).fontVariantNumeric));
  expect(nums.length).toBeGreaterThan(0);
  expect(nums.every((v) => v.includes("tabular-nums"))).toBe(true);
  expectClean(errs);
});
