// HQ restructure, slice 1 (owner, Dec 6, 2026): one NEXT AVAILABLE EXPANSION
// card behind caution tape, a renovation bar with era news while it builds,
// and floors two or more steps ahead kept hidden.
import { test, expect } from "@playwright/test";
import { expectClean, open, tipsOff } from "./helpers.js";
import { BUSINESSES } from "../../src/lib/gameConfig.js";

const far = Date.now() + 9e9;
const quiet = { lastSeen: Date.now(), nextWindfallAt: far, nextDilemmaAt: far, nextBubbleAt: far, nextShortageAt: far };
const save = (era, over = {}) => ({
  version: 19, cash: 1e9, lifetime: 1e9, investors: 0, sawPit: true, starterGranted: true, hubSeen: true,
  tutorial: { seen: [], tips: [], tipsOff: true, done: true, skipped: false, replay: false },
  data: 1e3, techDone: [],
  biz: BUSINESSES.map((b, i) => ({ id: b.id, owned: i <= BUSINESSES.findIndex((x) => x.id === era) ? 5 : 0, manager: true, running: false, progress: 0, activeMs: 0 })),
  facilities: { servers: {}, bench: {}, mine: {}, cluster: {} },
  roomsBuilt: ["servers"], stages: [],
  ...quiet, ...over,
});

test("before Home Computers the workbench waits behind caution tape and the wings stay hidden", async ({ page }) => {
  const seen = await open(page, "/rigs", save("cpu"));
  await tipsOff(page);
  const card = page.locator("[data-hq-expansion]");
  await expect(card).toHaveCount(1);
  await expect(card).toHaveAttribute("data-hq-expansion", "bench");
  await expect(card).toHaveAttribute("data-expansion-status", "locked");
  await expect(card).toContainText("NEXT AVAILABLE EXPANSION");
  await expect(card).toContainText("3F WORKBENCH & ASSEMBLY");
  await expect(card.locator(".caution-tape").first()).toBeVisible();
  await expect(card.locator("[data-hub-need]")).toContainText("Needs Home Computers this run");
  await expect(page.locator("[data-hub-item='mine'], [data-hub-item='cluster']")).toHaveCount(0);
  expectClean(seen);
});

test("a renovating workbench shows its bar and the decade's news, and opens its page", async ({ page }) => {
  const now = Date.now();
  const seen = await open(page, "/rigs", save("homepc", {
    stages: [{ id: "room-bench", kind: "room", facilityId: "bench", partId: null, set: "room", startedAt: now - 10e3, readyAt: now + 10 * 60e3 }],
  }));
  await tipsOff(page);
  const card = page.locator("[data-hq-expansion='bench']");
  await expect(card).toHaveAttribute("data-expansion-status", "renovating");
  await expect(card.locator("[data-expansion-flavor]")).toContainText("orange carpet");
  await expect(page.locator("[data-hq-expansion]")).toHaveCount(1);
  await card.click();
  await expect(page).toHaveURL(/\/facilities\/bench$/);
  expectClean(seen);
});

// The Crypto wing opens with Tablets (2010): in the 1970s it stays hidden,
// with no "Needs Tablets this run" teaser (tester, Dec 9, 2026). It shows
// as the next expansion from Smartphones, one era before.
test("with the workbench built in the 1970s, 3F opens and no future wing is teased", async ({ page }) => {
  const seen = await open(page, "/rigs", save("homepc", { roomsBuilt: ["servers", "bench"] }));
  await tipsOff(page);
  await expect(page.locator("[data-hq-floor='bench'] [data-hub-item='bench']")).not.toHaveAttribute("data-locked", "");
  await expect(page.locator("[data-floor-flavor='bench']")).toContainText("soldering iron");
  await expect(page.locator("[data-floor-flavor='plants']")).toContainText("Disk packs");
  await expect(page.locator("[data-hq-expansion]")).toHaveCount(0);
  await expect(page.getByText("4F CRYPTO WING")).toHaveCount(0);
  await expect(page.getByText("Needs Tablets this run")).toHaveCount(0);
  await expect(page.locator("[data-hub-item='mine'], [data-hub-item='cluster']")).toHaveCount(0);
  expectClean(seen);
});

test("from Smartphones the Crypto wing becomes the next expansion", async ({ page }) => {
  const seen = await open(page, "/rigs", save("phones", { roomsBuilt: ["servers", "bench"] }));
  await tipsOff(page);
  const next = page.locator("[data-hq-expansion]");
  await expect(next).toHaveCount(1);
  await expect(next).toHaveAttribute("data-hq-expansion", "mine");
  await expect(next).toContainText("4F CRYPTO WING");
  await expect(page.locator("[data-hub-item='cluster']")).toHaveCount(0);
  expectClean(seen);
});
