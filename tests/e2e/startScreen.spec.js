// Start Screen Option A (v5 SotN auto-advancing loading/title screen):
// verifies auto-advance with no extra tap gate, ?start=hold preview mode,
// 120-frame ambient motion + reduced motion / Room animations off holding frame 0,
// subtle real version footer, and all 8 seasonal overlays.
import { test, expect } from "@playwright/test";
import { seed, watch, expectClean, PREFS_KEY, VERSION_CODE } from "./helpers.js";
import { WEB_VERSION_NAME } from "../../src/lib/appVersion.js";
import { ALL_HOLIDAYS } from "../../src/lib/seasonal.js";

test("auto-advances into the game with no extra tap gate", async ({ page }) => {
  const errs = await watch(page);
  await seed(page, "early", { prefs: { christmas: "off" } });
  await page.goto("/");
  // Should enter the game automatically without requiring a tap on the start screen
  await expect(page.locator("[data-row]").first()).toBeVisible({ timeout: 10_000 });
  await expect(page.locator("[data-start-screen]")).toHaveCount(0);
  expectClean(errs);
});

test("?start=hold renders 320x200 SotN stage, 8px logo, real version footer, and animates", async ({ page }) => {
  const errs = await watch(page);
  await seed(page, "early", { prefs: { christmas: "off", roomAnim: true } });
  await page.goto("/?start=hold");

  const screen = page.locator("[data-start-screen]");
  await expect(screen).toBeVisible();
  await expect(screen.locator("img[src='/start-screen/base.png']")).toBeVisible();
  await expect(screen.locator("img[src='/start-screen/logo.png']")).toBeVisible();
  await expect(screen.locator("[data-start-strip]")).toHaveCount(4);

  // Subtle version footer uses the real appVersion values
  await expect(screen.locator("[data-start-version]")).toContainText(`v${WEB_VERSION_NAME} (build ${VERSION_CODE})`);

  // Ambient motion advances past frame 0 when animations are enabled
  await expect
    .poll(async () => Number(await screen.getAttribute("data-start-frame")), { timeout: 3000 })
    .toBeGreaterThan(0);

  expectClean(errs);
});

test("prefers-reduced-motion and Room animations off hold frame 0 cleanly", async ({ page }) => {
  const errs = await watch(page);
  await page.emulateMedia({ reducedMotion: "reduce" });
  await seed(page, "early", { prefs: { christmas: "off", roomAnim: true } });
  await page.goto("/?start=hold");

  const screen = page.locator("[data-start-screen]");
  await expect(screen).toBeVisible();
  await expect(screen).toHaveAttribute("data-start-reduced", "1");
  await page.waitForTimeout(350);
  await expect(screen).toHaveAttribute("data-start-frame", "0");

  // Also test Room animations off with normal OS motion
  await page.emulateMedia({ reducedMotion: "no-preference" });
  await page.evaluate((key) => {
    const cur = JSON.parse(localStorage.getItem(key) || "{}");
    localStorage.setItem(key, JSON.stringify({ ...cur, roomAnim: false }));
  }, PREFS_KEY);
  await page.goto("/?start=hold");
  await expect(screen).toHaveAttribute("data-start-reduced", "1");
  await page.waitForTimeout(350);
  await expect(screen).toHaveAttribute("data-start-frame", "0");

  expectClean(errs);
});

test("all 8 seasonal overlays and Settings Holiday decorations On/Off work on Start Screen", async ({ page }) => {
  const errs = await watch(page);
  await seed(page, "early", { prefs: { christmas: "auto", roomAnim: false } });

  for (const hol of ALL_HOLIDAYS) {
    await page.goto(`/?start=hold&holiday=${hol}`);
    const screen = page.locator("[data-start-screen]");
    await expect(screen).toHaveAttribute("data-start-holiday", hol);
    const ov = screen.locator(`[data-start-seasonal='${hol}']`);
    await expect(ov).toBeVisible();
    const dims = await ov.evaluate((el) => ({ w: el.naturalWidth, h: el.naturalHeight }));
    expect(dims).toEqual({ w: 320, h: 200 });
  }

  // Settings Holiday decorations: On pins Christmas; Off hides overlays
  await page.evaluate((key) => {
    const cur = JSON.parse(localStorage.getItem(key) || "{}");
    localStorage.setItem(key, JSON.stringify({ ...cur, christmas: "on" }));
  }, PREFS_KEY);
  await page.goto("/?start=hold");
  await expect(page.locator("[data-start-screen]")).toHaveAttribute("data-start-holiday", "christmas");

  await page.evaluate((key) => {
    const cur = JSON.parse(localStorage.getItem(key) || "{}");
    localStorage.setItem(key, JSON.stringify({ ...cur, christmas: "off" }));
  }, PREFS_KEY);
  await page.goto("/?start=hold");
  await expect(page.locator("[data-start-screen]")).toHaveAttribute("data-start-holiday", "none");
  await expect(page.locator("[data-start-seasonal]")).toHaveCount(0);

  expectClean(errs);
});
