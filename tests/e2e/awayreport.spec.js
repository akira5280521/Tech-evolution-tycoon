// Welcome Back says which material ran short while away, and for how long.
import { test, expect } from "@playwright/test";
import { expectClean, open } from "./helpers.js";
import { readFileSync } from "node:fs";
import { BUSINESSES } from "../../src/lib/gameConfig.js";

const COUNTS = { timber: 52, paper: 10, loom: 10, punchcards: 10 };
test("23 minutes away with paper running out: the report names paper and the rows that paid less", async ({ page }) => {
  const far = Date.now() + 9e9;
  const save = {
    version: 12, cash: 0, lifetime: 1e6, investors: 0, lastSeen: Date.now() - 23 * 60_000, restartSeen: true, sawPit: true, starterGranted: true, hubSeen: true,
    tutorial: { seen: [], tips: [], tipsOff: true, done: true }, nextWindfallAt: far, nextDilemmaAt: far, nextBubbleAt: far, nextShortageAt: far,
    supply: { wood: 3490, paper: 1361 },
    biz: BUSINESSES.map((b) => ({ id: b.id, owned: COUNTS[b.id] || 0, manager: !!COUNTS[b.id] })),
  };
  const seen = await open(page, "/", save);
  const dialog = page.getByRole("dialog", { name: "Offline earnings" });
  await expect(dialog).toBeVisible();
  await expect(dialog.locator("[data-offline-short='paper']")).toContainText(/Paper ran short for \d+ min: .*Jacquard Loom.* paid less\./);
  await dialog.locator("[data-offline-collect]").click();
  expectClean(seen);
});

test("the welcome back card is one summary: income list with room, the away cap, and Collect", async ({ page }) => {
  const far = Date.now() + 9e9;
  const save = {
    version: 12, cash: 0, lifetime: 1e6, investors: 0, lastSeen: Date.now() - 30 * 3600e3, restartSeen: true, sawPit: true, starterGranted: true, hubSeen: true,
    tutorial: { seen: [], tips: [], tipsOff: true, done: true }, nextWindfallAt: far, nextDilemmaAt: far, nextBubbleAt: far, nextShortageAt: far,
    supply: { wood: 3490, paper: 1361 },
    biz: BUSINESSES.map((b) => ({ id: b.id, owned: COUNTS[b.id] || 0, manager: !!COUNTS[b.id] })),
  };
  const seen = await open(page, "/", save);
  const dialog = page.getByRole("dialog", { name: "Offline earnings" });
  await expect(dialog).toBeVisible();
  await expect(dialog.locator("[data-offline-cap]")).toContainText("up to 24h, and you hit it");
  const rows = dialog.locator("[data-offline-rows]");
  expect((await rows.boundingBox()).height).toBeGreaterThanOrEqual(100);
  await expect(dialog.locator("[data-offline-full]")).toHaveCount(0);
  await dialog.locator("[data-offline-collect]").click();
  expectClean(seen);
});

// The R&D disk cap line (Andrew, Dec 24, 2026): shown only when the servers'
// disks held R&D back, beside the away cap; fits at 320, 360 and 412 px.
const rdSave = (hoursAway, servers) => {
  const far = Date.now() + 9e9;
  return {
    version: 12, cash: 0, lifetime: 1e6, investors: 0, lastSeen: Date.now() - hoursAway * 3600e3, restartSeen: true, sawPit: true, starterGranted: true, hubSeen: true,
    tutorial: { seen: [], tips: [], tipsOff: true, done: true }, nextWindfallAt: far, nextDilemmaAt: far, nextBubbleAt: far, nextShortageAt: far,
    supply: { wood: 3490, paper: 1361 }, data: 0,
    facilities: { servers },
    biz: BUSINESSES.map((b) => ({ id: b.id, owned: COUNTS[b.id] || 0, manager: !!COUNTS[b.id] })),
  };
};
// A real 0.0.35 late save: a Mark 1 era research room with a small disk set.
const OLD = JSON.parse(readFileSync(new URL("../fixtures/old-saves.json", import.meta.url), "utf8"));
const lateAway = (hoursAway) => {
  const far = Date.now() + 9e9;
  const late = OLD["v0.0.35-late"];
  return { ...late, lastSeen: Date.now() - hoursAway * 3600e3, nextWindfallAt: far, nextDilemmaAt: far, nextBubbleAt: far, nextShortageAt: far, tutorial: { ...(late.tutorial || {}), tipsOff: true, done: true } };
};

for (const width of [320, 360, 412]) {
  test(`R&D cap line when the disks filled, at ${width} px`, async ({ page }) => {
    await page.setViewportSize({ width, height: 800 });
    const seen = await open(page, "/", lateAway(20));
    const dialog = page.getByRole("dialog", { name: "Offline earnings" });
    await expect(dialog).toBeVisible();
    const line = dialog.locator("[data-offline-rd-cap]");
    await expect(line).toHaveText(/^R&D banked up to \d+(\.\d)?h of full output \(disk storage cap\)\. More disk raises it\.$/);
    await expect(dialog.locator("[data-offline-rd]")).toBeVisible();
    // Beside the away cap note, inside the card, nothing sideways.
    const [l, c, d] = await Promise.all([line.boundingBox(), dialog.locator("[data-offline-cap]").boundingBox(), dialog.boundingBox()]);
    expect(l.y + l.height).toBeLessThanOrEqual(c.y + 1);
    expect(l.x).toBeGreaterThanOrEqual(d.x - 0.5);
    expect(l.x + l.width).toBeLessThanOrEqual(d.x + d.width + 0.5);
    expect(await line.evaluate((el) => el.scrollWidth <= el.clientWidth + 1)).toBe(true);
    await expect(dialog.locator("[data-offline-collect]")).toBeVisible();
    expect(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth)).toBe(true);
    await page.screenshot({ path: test.info().outputPath(`rd-cap-${width}.png`) });
    await dialog.locator("[data-offline-collect]").click();
    expectClean(seen);
  });
}

for (const [name, save] of [["after a short break", () => lateAway(1)], ["with no servers", () => rdSave(10, {})]]) {
  test(`no R&D cap line ${name}`, async ({ page }) => {
    const seen = await open(page, "/", save());
    const dialog = page.getByRole("dialog", { name: "Offline earnings" });
    await expect(dialog).toBeVisible();
    await expect(dialog.locator("[data-offline-cap]")).toBeVisible();
    await expect(dialog.locator("[data-offline-rd-cap]")).toHaveCount(0);
    await dialog.locator("[data-offline-collect]").click();
    expectClean(seen);
  });
}

// "R&D points are full." whenever the sheet opens at the 1B limit (Andrew,
// Dec 25, 2026): filled while away, or full already with no servers.
for (const [name, save] of [["with servers running", () => ({ ...lateAway(20), data: 1e9 - 3 })], ["already full, no servers", () => ({ ...rdSave(10, {}), data: 1e9 })]]) {
  test(`R&D full line when at the 1B limit, ${name}`, async ({ page }) => {
    await page.setViewportSize({ width: 320, height: 640 });
    const seen = await open(page, "/", save());
    const dialog = page.getByRole("dialog", { name: "Offline earnings" });
    await expect(dialog).toBeVisible();
    const line = dialog.locator("[data-offline-rd-full]");
    await expect(line).toHaveText("R&D points are full.");
    const [l, c] = await Promise.all([line.boundingBox(), dialog.locator("[data-offline-cap]").boundingBox()]);
    expect(l.y + l.height).toBeLessThanOrEqual(c.y + 1);
    expect(await line.evaluate((el) => el.scrollWidth <= el.clientWidth + 1)).toBe(true);
    await page.screenshot({ path: test.info().outputPath(`rd-full-${name.split(",")[0].replace(/ /g, "-")}.png`) });
    await dialog.locator("[data-offline-collect]").click();
    expectClean(seen);
  });
}

test("no R&D full line below the 1B limit", async ({ page }) => {
  const seen = await open(page, "/", lateAway(20));
  const dialog = page.getByRole("dialog", { name: "Offline earnings" });
  await expect(dialog).toBeVisible();
  await expect(dialog.locator("[data-offline-rd-cap]")).toBeVisible();
  await expect(dialog.locator("[data-offline-rd-full]")).toHaveCount(0);
  await dialog.locator("[data-offline-collect]").click();
  expectClean(seen);
});
