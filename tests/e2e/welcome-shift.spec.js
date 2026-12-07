// End-of-shift briefing and the soft era cap on Welcome Back (owner, Dec 7, 2026).
import { test, expect } from "@playwright/test";
import { expectClean, open } from "./helpers.js";
import { BUSINESSES, eraEarnNeed, indexOfBusiness } from "../../src/lib/gameConfig.js";
import { SHIFT_BRIEFINGS } from "../../src/lib/awayReport.js";

const H = 3600e3;
const far = () => Date.now() + 9e9;
const OWN = { timber: 200, paper: 200, loom: 200, punchcards: 200, sand: 200, copper: 200, glass: 200, filament: 200, radios: 200, relay: 200, tubes: 200, mainframes: 200 };
const save = (awayMs, lifetime, counts = OWN) => ({
  version: 12, cash: 0, lifetime, investors: 0, lastSeen: Date.now() - awayMs, restartSeen: true, sawPit: true, starterGranted: true, hubSeen: true,
  tutorial: { seen: [], tips: [], tipsOff: true, done: true }, nextWindfallAt: far(), nextDilemmaAt: far(), nextBubbleAt: far(), nextShortageAt: far(),
  supply: { wood: 1e9, paper: 1e9, sand: 1e9, copper: 1e9, glass: 1e9, filament: 1e9 },
  biz: BUSINESSES.map((b) => ({ id: b.id, owned: counts[b.id] || 0, manager: !!counts[b.id] })),
});

test("back from a 9 h shift: the decade's full-shift line, and no slowdown line short of the gate", async ({ page }) => {
  const seen = await open(page, "/", save(9 * H, 0, { timber: 20, paper: 10, loom: 10, punchcards: 10 }));
  const dialog = page.getByRole("dialog", { name: "Offline earnings" });
  await expect(dialog.locator("[data-offline-briefing]")).toHaveText(SHIFT_BRIEFINGS[1930].shift);
  await expect(dialog.locator("[data-offline-soft]")).toHaveCount(0);
  await dialog.locator("[data-offline-collect]").click();
  expectClean(seen);
});

test("back from 30 h past the Integrated Circuits gate: the long-haul line and how long pay was slowed", async ({ page }) => {
  const need = eraEarnNeed({ investors: 0 }, indexOfBusiness("ics"));
  const seen = await open(page, "/", save(30 * H, need * 0.999));
  const dialog = page.getByRole("dialog", { name: "Offline earnings" });
  await expect(dialog.locator("[data-offline-briefing]")).toHaveText(SHIFT_BRIEFINGS[1950].long);
  await expect(dialog.locator("[data-offline-soft]")).toContainText(/Away pay ran at 25% for \d+h \d+m once you had earned enough for Integrated Circuits/);
  await dialog.locator("[data-offline-collect]").click();
  expectClean(seen);
});

test("under an hour away: no briefing line", async ({ page }) => {
  const seen = await open(page, "/", save(23 * 60e3, 0, { timber: 20 }));
  const dialog = page.getByRole("dialog", { name: "Offline earnings" });
  await expect(dialog).toBeVisible();
  await expect(dialog.locator("[data-offline-briefing]")).toHaveCount(0);
  await dialog.locator("[data-offline-collect]").click();
  expectClean(seen);
});
