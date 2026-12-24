// Dec 4, 2026 audit follow-ups: locked rooms, the built case on the bench,
// stand-in racks, the upgrade install countdown and tappable storage alerts.
import { test, expect } from "@playwright/test";
import { expectClean, open, tipsOff } from "./helpers.js";
import { BUSINESSES } from "../../src/lib/gameConfig.js";
import { ERA_YEAR } from "../../src/lib/eraYear.js";
import { SAVE_VERSION } from "../../src/lib/gameSave.js";
import { PARTS } from "../../src/lib/facilities.js";

const far = () => Date.now() + 9e9;
const HOMEPC = BUSINESSES.findIndex((b) => b.id === "homepc");

function throughYear(year) {
  let reached = 0;
  for (let i = 0; i < BUSINESSES.length; i++) {
    reached = Math.max(reached, ERA_YEAR[BUSINESSES[i].id] || 0);
    if (reached >= year) return i;
  }
  return BUSINESSES.length - 1;
}

function mkSave(year, facilities, extra = {}, ownedHomepc = null) {
  const last = throughYear(year);
  return {
    version: SAVE_VERSION, cash: 1e15, lifetime: 1e15, investors: 0, lastSeen: Date.now(), sawPit: true, starterGranted: true, hubSeen: true,
    tutorial: { seen: [], tips: [], tipsOff: true, done: true, skipped: false, replay: false },
    nextWindfallAt: far(), nextDilemmaAt: far(), nextBubbleAt: far(), nextShortageAt: far(),
    facilities: { servers: { tab601: 1 }, bench: {}, mine: {}, cluster: {}, ...facilities },
    techDone: Object.values(facilities).flatMap((f) => Object.keys(f)).map((id) => PARTS.find((p) => p.id === id)?.research).filter(Boolean),
    biz: BUSINESSES.map((b, i) => ({ id: b.id, owned: i === HOMEPC && ownedHomepc != null ? ownedHomepc : i <= last ? 30 : 0, manager: i <= last, running: false, progress: 0 })),
    ...extra,
  };
}

test("a locked bench keeps its picture, dimmed, with a lock and what opens it; the mine does the same", async ({ page }) => {
  const seen = await open(page, "/facilities/bench", mkSave(1951, {}));
  await tipsOff(page);
  const room = page.locator("[data-room-locked='bench']");
  await expect(room).toBeVisible();
  await expect(room.locator("[data-facility-room='bench']")).toBeVisible();
  await expect(room.locator("[data-room-locked-need]")).toContainText("LOCKED · Needs Home Computers this run");
  await expect(page.locator("[data-facility='bench'] [data-facility-needs]")).toContainText("LOCKED · Needs Home Computers this run");
  await expect(page.locator("[data-room-status='bench'] [data-status-summary]")).toHaveText("LOCKED");
  await expect(page.locator("main, body").first()).not.toContainText("COMING SOON");
  await page.goto("/facilities/mine");
  await expect(page.locator("[data-room-locked='mine'] [data-room-locked-need]")).toContainText("LOCKED · Needs Tablets this run");
  await expect(page.locator("[data-facility='mine'] [data-facility-needs]")).toContainText("LOCKED · Needs Tablets this run");
  expectClean(seen);
});

test("the bench room shows the case the PC was built with", async ({ page }) => {
  const seen = await open(page, "/facilities/bench", mkSave(2018, { bench: { "k-o11": 1 } }, {}, 3));
  await tipsOff(page);
  const sprite = page.locator("[data-room-slot='built-case'][data-room-unlock='k-o11']");
  await expect(sprite).toBeVisible();
  await expect(sprite).toHaveAttribute("src", "/rooms/bench/sprites/cases/o11.png");
  expect(await sprite.evaluate((img) => img.naturalWidth)).toBeGreaterThan(0);
  expectClean(seen);
});

test("machines with no room picture stand in the back row with their own sprite", async ({ page }) => {
  const seen = await open(page, "/facilities/servers", mkSave(1977, { servers: { tab601: 1, mark1: 1, cdc6600: 1, ibm701: 1 } }));
  await tipsOff(page);
  const racks = page.locator("[data-room-placeholder]");
  await expect(racks).toHaveCount(2);
  for (const rack of await racks.all()) expect(await rack.evaluate((img) => img.naturalWidth)).toBeGreaterThan(0);
  // Newest first: Command Data 6600 (1964), then Inland 701 (1952), each with its own sprite.
  await expect(racks.nth(0)).toHaveAttribute("src", "/rooms/servers/sprites/cdc6600.png");
  await expect(racks.nth(1)).toHaveAttribute("src", "/rooms/servers/sprites/ibm701.png");
  expectClean(seen);
});

test("while one upgrade installs, the other BUY buttons count down the seconds", async ({ page }) => {
  const now = Date.now();
  const save = mkSave(1951, {}, { upgradeJob: { index: 0, id: BUSINESSES[0].id, kind: "rev", startedAt: now, readyAt: now + 12000 } });
  const seen = await open(page, "/boost#upgrades", save);
  await tipsOff(page);
  const wait = page.locator("[data-upgrade-wait]").first();
  await expect(wait).toHaveText(/^Installing, \d+s left$/);
  await expect(page.locator("[data-action='upgrade-spd']").first()).toBeDisabled();
  expectClean(seen);
});

test("a storage alert names the disk to add, and tapping it opens that disk in the shop", async ({ page }) => {
  const seen = await open(page, "/facilities/servers", mkSave(1985, { servers: { tab601: 1, cray1: 1 } }, { techDone: ["srv-cray1", PARTS.find((p) => p.id === "pack3330").research] }));
  await tipsOff(page);
  const alert = page.locator("[data-status-bar='storage'] [data-status-alert]");
  await expect(alert).toContainText("Storage short: add an Inland 3330 pack");
  await alert.click();
  await expect(page.locator("[data-server-tab='room']")).toHaveAttribute("aria-selected", "true");
  await expect(page.locator("[data-part='pack3330'][data-part-focus]")).toBeVisible();
  expectClean(seen);
});
