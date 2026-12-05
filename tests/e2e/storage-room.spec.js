// The servers STORAGE room (Dec 4, 2026): a tab beside the machine room shows
// the era backdrop with the tapes and disks you own, xN and +N chips.
import { test, expect } from "@playwright/test";
import { expectClean, open, tipsOff } from "./helpers.js";
import { BUSINESSES } from "../../src/lib/gameConfig.js";
import { ERA_YEAR } from "../../src/lib/eraYear.js";
import { SAVE_VERSION } from "../../src/lib/gameSave.js";
import { PARTS } from "../../src/lib/facilities.js";
import { storageLayout } from "../../src/lib/rooms/storageRoom.js";

const far = () => Date.now() + 9e9;
function throughYear(year) {
  let reached = 0;
  for (let i = 0; i < BUSINESSES.length; i++) {
    reached = Math.max(reached, ERA_YEAR[BUSINESSES[i].id] || 0);
    if (reached >= year) return i;
  }
  return BUSINESSES.length - 1;
}
const serversSave = (servers, year) => {
  const last = throughYear(year);
  return {
    version: SAVE_VERSION,
    cash: 1e12,
    lifetime: 1e12,
    investors: 0,
    lastSeen: Date.now(),
    sawPit: true,
    starterGranted: true,
    hubSeen: true,
    tutorial: { seen: [], tips: [], tipsOff: true, done: true, skipped: false, replay: false, toursReady: true, toursDone: ["tour-servers", "tour-bench", "tour-mine", "tour-cluster"] },
    nextWindfallAt: far(), nextDilemmaAt: far(), nextBubbleAt: far(), nextShortageAt: far(),
    facilities: { servers: { tab601: 1, ...servers }, bench: {}, mine: {}, cluster: {} },
    techDone: Object.keys(servers).map((id) => PARTS.find((p) => p.id === id)?.research).filter(Boolean),
    biz: BUSINESSES.map((b, i) => ({ id: b.id, owned: i <= last ? 8 : 0, manager: i <= last, running: false, progress: 0 })),
  };
};

const FULL = { tape: 3, ramac: 2, pack2311: 4, pack3330: 3, disk3380: 4, tape3480: 3, nearline: 1, disk3390: 2, symm: 2, barracuda2: 3, faserver: 1, disk10k: 4, lto1: 2, cheetah15: 2, thumper: 2, hdd1t: 3, iodrive: 2, pod: 2, he6: 2, flasharray: 1, ssd2t: 3 };

const outside = (page) => page.evaluate(() => {
  const room = document.querySelector("[data-storage-room]").getBoundingClientRect();
  return [...document.querySelectorAll("[data-storage-room] .facility-room-layer, [data-storage-room] [data-storage-chip]")]
    .filter((el) => { const r = el.getBoundingClientRect(); return r.left < room.left - 1 || r.top < room.top - 1 || r.right > room.right + 1 || r.bottom > room.bottom + 1; })
    .map((el) => el.getAttribute("data-storage-item") || el.textContent || "base");
});

test("the STORAGE ROOM tab shows the storage you own, and MACHINE ROOM goes back", async ({ page }) => {
  const servers = { cray1: 1, ramac: 1, pack3330: 2, disk3380: 1 };
  const save = serversSave(servers, 1979);
  const seen = await open(page, "/facilities/servers", save);
  await tipsOff(page);
  await expect(page.locator("[data-sub-tabs='servers-room'] [data-sub-tab]")).toHaveCount(2);
  await expect(page.locator("[data-facility-room='servers'] [data-room-unlock='cray1']")).toBeVisible();
  await page.locator("[data-sub-tab='storage']").click();
  const room = page.locator("[data-storage-room]");
  await expect(room).toBeVisible();
  await expect(room).toHaveAttribute("data-storage-room", "g2");
  await expect(page).toHaveURL(/#storage$/);
  await expect(room.locator("[data-storage-item='ramac']")).toBeVisible();
  await expect(room.locator("[data-storage-item='disk3380']")).toBeVisible();
  await expect(room.locator("[data-storage-item='pack3330'][data-storage-zone='shelf']")).toBeVisible();
  await expect(room.locator("[data-storage-chip='count']")).toHaveText(["x2"]);
  await expect(room.locator("[data-storage-chip='more']")).toHaveCount(0);
  await expect(room).toHaveAttribute("aria-label", /2 × Inland 3330 pack/);
  expect(await outside(page)).toEqual([]);
  await page.locator("[data-sub-tab='room']").click();
  await expect(page.locator("[data-facility-room='servers'] [data-room-unlock='cray1']")).toBeVisible();
  await expect(page.locator("[data-storage-room]")).toHaveCount(0);
  expectClean(seen);
});

test("each era group has its own backdrop, and a full room caps at 3 + 6 with +N chips", async ({ browser }) => {
  test.setTimeout(120_000);
  const cases = [
    [1931, {}, "g1"],
    [1958, { tape: 2, ramac: 1 }, "g1"],
    [1985, { ramac: 1, pack3330: 2, disk3380: 1, tape3480: 2 }, "g2"],
    [1995, { disk3390: 1, symm: 1, barracuda2: 2, faserver: 1 }, "g3"],
    [2015, FULL, "g4"],
  ];
  for (const [year, servers, group] of cases) {
    const page = await browser.newPage();
    await page.setViewportSize({ width: 412, height: 915 });
    const save = serversSave(servers, year);
    await open(page, "/facilities/servers#storage", save);
    await tipsOff(page);
    const room = page.locator("[data-storage-room]");
    await expect(room, `${year}`).toHaveAttribute("data-storage-room", group);
    const want = storageLayout({ biz: save.biz, facilities: save.facilities });
    await expect(room.locator("[data-storage-item]"), `${year}`).toHaveCount(want.items.length);
    await expect(room.locator("[data-storage-chip]"), `${year}`).toHaveCount(want.chips.length);
    expect(await outside(page), `${year}`).toEqual([]);
    if (year === 2015) {
      await expect(room.locator("[data-storage-zone='floor']")).toHaveCount(3);
      await expect(room.locator("[data-storage-zone='shelf']")).toHaveCount(6);
      await expect(room.locator("[data-storage-chip='more']")).toHaveText([`+${want.selection.floorMore}`, `+${want.selection.shelfMore}`]);
    }
    await page.close();
  }
});

test("a tape drive in the storage room plays a 24-frame reel strip", async ({ page }) => {
  const save = serversSave({ tape: 2, ramac: 1 }, 1958);
  const seen = await open(page, "/facilities/servers#storage", save);
  await tipsOff(page);
  const reel = page.locator("[data-storage-item='tape'][data-storage-strip]");
  await expect(reel).toBeVisible();
  const img = reel.locator("img");
  await expect(img).toHaveAttribute("src", /tape-strip\.png$/);
  const first = await img.evaluate((el) => getComputedStyle(el).transform);
  await page.waitForTimeout(250);
  const later = await img.evaluate((el) => getComputedStyle(el).transform);
  expect(later).not.toEqual(first);
  expect(await outside(page)).toEqual([]);
  expectClean(seen);
});
