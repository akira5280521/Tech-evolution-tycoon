// Soft era cap, Design B (owner, Dec 7, 2026): a long shift pays in full, and
// what it earned past the next era's gate waits until you open that era.
import { test, expect } from "@playwright/test";
import { expectClean, open, saved } from "./helpers.js";
import { BUSINESSES, eraEarnNeed, indexOfBusiness } from "../../src/lib/gameConfig.js";

const H = 3600e3;
const far = () => Date.now() + 9e9;
const OWN = { timber: 200, paper: 200, loom: 200, punchcards: 200, sand: 200, copper: 200, glass: 200, filament: 200, radios: 200, relay: 200, tubes: 200, mainframes: 200, germanium: 200, transistors: 200, silicon: 200, wafers: 200 };
const need = eraEarnNeed({ investors: 0 }, indexOfBusiness("ics"));
const save = (over = {}) => ({
  version: 19, cash: 0, lifetime: need * 0.9, investors: 0, lastSeen: Date.now() - 30 * H, restartSeen: true, sawPit: true, starterGranted: true, hubSeen: true,
  tutorial: { seen: [], tips: [], tipsOff: true, done: true }, nextWindfallAt: far(), nextDilemmaAt: far(), nextBubbleAt: far(), nextShortageAt: far(),
  supply: { wood: 1e12, paper: 1e12, sand: 1e12, copper: 1e12, glass: 1e12, filament: 1e12, germanium: 1e12, silicon: 1e12, wafers: 1e12 },
  biz: BUSINESSES.map((b) => ({ id: b.id, owned: OWN[b.id] || 0, manager: !!OWN[b.id] })),
  erasOpened: [], erasPaid: [],
  ...over,
});

test("back from 30 h past the Integrated Circuits gate: full pay, the held line, and the gate itself met", async ({ page }) => {
  const seen = await open(page, "/", save());
  const dialog = page.getByRole("dialog", { name: "Offline earnings" });
  await expect(dialog.locator("[data-offline-held]")).toContainText("of this shift counts toward later eras once you open Integrated Circuits. All of it is yours to spend now.");
  await dialog.locator("[data-offline-collect]").click();
  await expect.poll(async () => (await saved(page)).gateHold?.era).toBe("ics");
  const s = await saved(page);
  expect(s.gateHold.amount).toBeGreaterThan(0);
  expect(s.lifetime).toBeGreaterThan(need + s.gateHold.amount * 0.99);
  // the held era's own gate is met: OPEN ERA is ready, and tapping it releases the hold
  await page.locator("[data-open-era='ics']").click();
  await expect.poll(async () => { const t = await saved(page); return t.eraBuild?.id === "ics" || (t.erasOpened || []).includes("ics"); }).toBe(true);
  expectClean(seen);
});

test("an era already opened before the shift: the hold goes to the next era along", async ({ page }) => {
  const seen = await open(page, "/", save({ erasOpened: ["ics"] }));
  const dialog = page.getByRole("dialog", { name: "Offline earnings" });
  await expect(dialog.locator("[data-offline-held]")).toContainText(`once you open ${BUSINESSES[indexOfBusiness("ics") + 1].name}.`);
  await dialog.locator("[data-offline-collect]").click();
  expectClean(seen);
});
