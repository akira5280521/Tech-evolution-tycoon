// Machine room fixes from the Dec 6, 2026 tester screenshots, on the tester's
// own Dec 1977 save: bar order, COOLING and HEAT, the compute reason, the
// strict year order, silhouettes for future parts and the support readouts.
import { readFileSync } from "node:fs";
import { test, expect } from "@playwright/test";
import { expectClean, open, tipsOff } from "./helpers.js";

const TESTER = JSON.parse(readFileSync(new URL("../fixtures/tester-1977.json", import.meta.url), "utf8"));

async function machineRoom(browser) {
  const page = await (await browser.newContext({ viewport: { width: 412, height: 915 } })).newPage();
  const seen = await open(page, "/facilities/servers", { ...TESTER, lastSeen: Date.now() });
  await tipsOff(page);
  return { page, seen };
}

test("status bars: COMPUTE, MEMORY, STORAGE, POWER, COOLING, HEAT, and compute says why it is short", async ({ browser }) => {
  const { page, seen } = await machineRoom(browser);
  const panel = page.locator("[data-room-status='servers']");
  await expect(panel.locator("[data-status-bar]")).toHaveCount(6);
  const order = await panel.locator("[data-status-bar]").evaluateAll((els) => els.map((e) => e.getAttribute("data-status-bar")));
  expect(order).toEqual(["compute", "memory", "storage", "power", "cooling", "heat"]);
  await expect(panel.locator("[data-status-bar='power'] [data-status-value]")).toHaveText("172 kW / 286 kW");
  await expect(panel.locator("[data-status-bar='compute'] [data-status-hint]")).toContainText("Running at 31%: power and cooling short");
  await expect(panel.locator("[data-status-bar='cooling']")).toHaveAttribute("data-bad", "");
  await expect(panel.locator("[data-status-bar='cooling'] [data-status-alert]")).toContainText("Air cooling short");
  // HEAT is the by-product: no marker, never red.
  await expect(panel.locator("[data-status-bar='heat'] [data-status-mark]")).toHaveCount(0);
  await expect(panel.locator("[data-status-bar='heat']")).not.toHaveAttribute("data-bad", "");
  // Markers sit in different places now.
  const marks = await panel.locator("[data-status-bar]").evaluateAll((els) => els.map((e) => e.getAttribute("data-mark")).filter((m) => Number(m) > 0));
  expect(new Set(marks).size).toBeGreaterThanOrEqual(4);
  expectClean(seen);
});

test("every machine-room tab lists parts oldest first; future parts are silhouettes", async ({ browser }) => {
  const { page, seen } = await machineRoom(browser);
  const tabs = page.locator("[data-server-tabs] button, [data-server-tabs] [role='tab']");
  const count = await tabs.count();
  let checked = 0;
  for (let i = 0; i < count; i++) {
    await tabs.nth(i).click();
    const years = await page.locator("[data-facility='servers'] [data-part]").evaluateAll((els) =>
      els.map((e) => {
        const text = e.textContent || "";
        const m = text.match(/(\d{4}):/);
        return m ? Number(m[1]) : null;
      }),
    );
    const known = years.filter((y) => y !== null);
    if (!known.length) continue;
    checked++;
    expect(known, `tab ${i}`).toEqual([...known].sort((a, b) => a - b));
  }
  expect(checked).toBeGreaterThan(0);
  // Room tab: Token Ring MAU (1985) and the rear-door exchanger (2005) are mysteries in 1977.
  await tabs.filter({ hasText: /ROOM/ }).first().click();
  for (const id of ["l-tokenring", "rdhx"]) {
    const row = page.locator(`[data-part="${id}"]`);
    await expect(row).toHaveCount(1);
    await expect(row).toHaveAttribute("data-part-future");
    await expect(row).toContainText("???");
    await expect(row.locator("[data-part-lock]")).toContainText(/Requires (1985|2005)/);
    await expect(row.locator("img")).toHaveClass(/museum-sil/);
    await expect(row).not.toContainText("Token Ring");
    await expect(row).not.toContainText("chilled-water rack door");
  }
  // Power and cooling cards say what one gives.
  await expect(page.locator("[data-part='mgset'] [data-part-output]")).toContainText("Powers 1 machine-room computer");
  await expect(page.locator("[data-part='crac'] [data-part-output]")).toContainText("Cools 3 machine-room computers");
  // A $13.5K unit is judged on its own, not the whole room's bundle.
  await expect(page.locator("[data-part='roomac'] [data-part-value]")).toContainText("for one more");
  await expect(page.locator("[data-part='roomac'] [data-part-value]")).not.toContainText(" with ");
  expectClean(seen);
});
