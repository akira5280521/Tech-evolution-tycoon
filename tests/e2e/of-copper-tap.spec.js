// GD-15 item 13: tapping a locked era bill or a short TECH row that needs
// OF copper (or another refined grade) opens REFINE on that material's sheet.
import { test, expect } from "@playwright/test";
import { expectClean, open, tipsOff } from "./helpers.js";
import { BUSINESSES } from "../../src/lib/gameConfig.js";
import { RESEARCH } from "../../src/lib/research.js";

function shortOf(eraId, extra = {}) {
  const at = BUSINESSES.findIndex((b) => b.id === eraId);
  return {
    version: 19,
    cash: 1e30,
    lifetime: 1e300,
    data: 1e9,
    investors: 0,
    lastSeen: Date.now(),
    restartSeen: true,
    sawPit: true,
    starterGranted: true,
    hubSeen: true,
    tutorial: { seen: [], tips: [], tipsOff: true, done: true, skipped: false, replay: false },
    erasOpened: BUSINESSES.slice(0, at).map((b) => b.id),
    biz: BUSINESSES.map((b, i) => ({ id: b.id, owned: i < at ? 25 : 0, manager: false, running: false, progress: 0 })),
    nextWindfallAt: Date.now() + 9e9,
    nextDilemmaAt: Date.now() + 9e9,
    nextBubbleAt: Date.now() + 9e9,
    nextShortageAt: Date.now() + 9e9,
    ...extra,
  };
}

test("a locked Supercomputers bill short of OF copper opens REFINE on that sheet", async ({ page }) => {
  const seen = await open(page, "/", shortOf("supercomputers", {
    erasPaid: [],
    supply: { wafers: 5000, copper: 5000, ofcopper: 0, silicon: 5000 },
  }));
  await tipsOff(page);
  const need = page.locator("[data-locked-era] [data-era-material='ofcopper']");
  await need.scrollIntoViewIfNeeded();
  await expect(need).toContainText("Needs OF copper: tap to refine");
  await need.locator("[data-era-material-tap='ofcopper']").click();
  const sheet = page.locator("[data-storage-sheet='ofcopper']");
  await expect(sheet).toBeVisible();
  await expect(sheet.locator("[data-refine='ofcopper']")).toBeVisible();
  await expect(sheet.locator("[data-refine-highlight]")).toBeVisible();
  await expect(sheet.locator("[data-refine-start='ofcopper']")).toBeVisible();
  expectClean(seen);
});

test("a locked Microprocessors bill short of polysilicon uses the same tap-through", async ({ page }) => {
  const seen = await open(page, "/", shortOf("cpu", {
    techDone: [],
    erasPaid: [],
    supply: { wafers: 5000, polysilicon: 0, silicon: 5000 },
  }));
  await tipsOff(page);
  const need = page.locator("[data-locked-era] [data-era-material='polysilicon']");
  await need.scrollIntoViewIfNeeded();
  await expect(need).toContainText("Needs polysilicon: tap to refine");
  await need.locator("[data-era-material-tap='polysilicon']").click();
  const sheet = page.locator("[data-storage-sheet='polysilicon']");
  await expect(sheet).toBeVisible();
  await expect(sheet.locator("[data-refine='polysilicon']")).toBeVisible();
  await expect(sheet.locator("[data-refine-highlight]")).toBeVisible();
  expectClean(seen);
});

test("a TECH row short of OF copper takes the player to REFINE", async ({ page }) => {
  // InfiniBand HDR is 2018, revealed once Quantum (2019) is owned.
  const quantumAt = BUSINESSES.findIndex((b) => b.id === "quantum");
  const seen = await open(page, "/research#tech-net-ibhdr", shortOf("vr", {
    bestEra: quantumAt,
    techDone: RESEARCH.filter((r) => r.id !== "net-ibhdr" && !r.soon).map((r) => r.id),
    supply: { wafers: 1e6, copper: 1e6, silicon: 1e6, ofcopper: 0, polysilicon: 1e6 },
  }));
  await tipsOff(page);
  const row = page.locator("[data-research-item='net-ibhdr']");
  await expect(row).toBeVisible();
  await expect(row.locator("[data-research-materials]")).toContainText("OF copper");
  await expect(row.locator("[data-research-refine='ofcopper']")).toHaveText("Needs OF copper: tap to refine");
  await row.locator("[data-research-refine='ofcopper']").click();
  await expect(page).toHaveURL(/\/#storage-ofcopper$/);
  const sheet = page.locator("[data-storage-sheet='ofcopper']");
  await expect(sheet).toBeVisible();
  await expect(sheet.locator("[data-refine='ofcopper']")).toBeVisible();
  await expect(sheet.locator("[data-refine-highlight]")).toBeVisible();
  expectClean(seen);
});
