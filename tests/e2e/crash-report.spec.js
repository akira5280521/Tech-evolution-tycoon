// In-game crash reporter (Andrew, Dec 21, 2026): MORE > SETTINGS > ABOUT shows
// the crashes kept on this phone (none: no row), and a screen that breaks
// shows the crash screen with COPY CRASH REPORT and RELOAD.
import { test, expect } from "@playwright/test";
import { expectClean, open } from "./helpers.js";

const CRASH_KEY = "pc-tycoon-crashes-v1";
const crash = (message, extra = {}) => ({ at: Date.UTC(2026, 11, 21, 12), version: "0.0.39", route: "/rigs", world: "earth", message, stack: "Error: x\nat a (app.js:1:2)", screen: "412x915", source: "error", count: 1, ...extra });

async function clipboard(page) {
  return page.evaluate(() => navigator.clipboard.readText());
}

test.beforeEach(async ({ context }) => {
  await context.grantPermissions(["clipboard-read", "clipboard-write"]);
});

test("no crashes: no CRASH REPORTS row under FEEDBACK", async ({ page }) => {
  const errs = await open(page, "/more#settings", "mid");
  await expect(page.locator("[data-settings-group='about'] [data-feedback]")).toBeVisible();
  await expect(page.locator("[data-crash-reports]")).toHaveCount(0);
  expectClean(errs);
});

test("saved crashes: the row sits under FEEDBACK, COPY LATEST copies it, CLEAR hides it", async ({ page }) => {
  const list = [crash("first"), crash("Cannot read properties of undefined (reading 'biz')", { world: "space", count: 3 })];
  const errs = await open(page, "/more#settings", "mid", { extra: { [CRASH_KEY]: JSON.stringify(list) } });
  const row = page.locator("[data-settings-group='about'] [data-crash-reports]");
  await expect(row).toBeVisible();
  await expect(row).toHaveAttribute("data-crash-reports", "2");
  await expect(page.locator("[data-crash-count]")).toHaveText("2");
  await expect(page.locator("[data-crash-latest]")).toContainText("(x3)");
  // Right under FEEDBACK.
  const order = await page.locator("[data-settings-group='about'] > *").evaluateAll((els) => els.map((e) => (e.querySelector("[data-feedback]") ? "feedback" : e.querySelector("[data-crash-reports]") ? "crash" : "other")));
  expect(order.indexOf("crash")).toBe(order.indexOf("feedback") + 1);
  await page.locator("[data-crash-copy-latest]").click();
  await expect(page.getByText("Copied — paste into Stoat")).toBeVisible();
  const text = await clipboard(page);
  expect(text).toContain("**Tech Evolution Tycoon crash report**");
  expect(text).toContain("- World: SPACE");
  expect(text).toContain("- Times: 3");
  expect(text).toContain("reading 'biz'");
  await page.locator("[data-crash-clear]").click();
  await expect(page.locator("[data-crash-reports]")).toHaveCount(0);
  expect(await page.evaluate((k) => localStorage.getItem(k), CRASH_KEY)).toBeNull();
  expectClean(errs);
});

test("an uncaught error is kept as a crash, with no save data in it", async ({ page }) => {
  await open(page, "/", "mid");
  await page.evaluate(() => {
    setTimeout(() => {
      throw new Error("e2e uncaught boom");
    }, 0);
    Promise.reject(new Error("e2e rejected boom"));
  });
  await expect.poll(async () => (await page.evaluate((k) => JSON.parse(localStorage.getItem(k) || "[]"), CRASH_KEY)).map((e) => e.message).sort()).toEqual(["e2e rejected boom", "e2e uncaught boom"]);
  const raw = await page.evaluate((k) => localStorage.getItem(k), CRASH_KEY);
  expect(raw).not.toContain("companyName");
  expect(raw).not.toContain("biz");
  const list = JSON.parse(raw);
  expect(list[0].world).toBe("earth");
  expect(list[0].screen).toMatch(/^\d+x\d+$/);
});

test("a screen that breaks shows the crash screen: COPY CRASH REPORT and RELOAD", async ({ page }) => {
  await open(page, "/", "mid");
  // The MORE screen's code fails to load: the router shows the crash screen.
  await page.route(/\/assets\/more-[\w-]+\.js$/, (route) => route.fulfill({ status: 200, contentType: "text/javascript", body: "throw new Error('e2e screen crash');" }));
  await page.route(/\/assets\/MorePage-[\w-]+\.js$/, (route) => route.fulfill({ status: 200, contentType: "text/javascript", body: "throw new Error('e2e screen crash');" }));
  await page.locator("nav[aria-label='Main navigation'] [data-tab='more']").click();
  const screen = page.locator("[data-crash-screen]");
  await expect(screen).toBeVisible({ timeout: 10000 });
  await expect(page.locator("[data-crash-message]")).toContainText("e2e screen crash");
  await expect(page.locator("[data-crash-reload]")).toBeVisible();
  await page.locator("[data-crash-copy]").click();
  await expect(page.locator("[data-crash-copied]")).toHaveText("Copied — paste into Stoat");
  const text = await clipboard(page);
  expect(text).toContain("**Tech Evolution Tycoon crash report**");
  expect(text).toContain("e2e screen crash");
  expect(text).toContain("- Screen: /more");
  const stored = await page.evaluate((k) => JSON.parse(localStorage.getItem(k) || "[]"), CRASH_KEY);
  expect(stored.some((e) => e.message.includes("e2e screen crash") && e.source === "screen")).toBe(true);
  await page.unroute(/\/assets\/more-[\w-]+\.js$/);
  await page.unroute(/\/assets\/MorePage-[\w-]+\.js$/);
  await page.locator("[data-crash-reload]").click();
  await page.locator("nav[aria-label='Main navigation']").waitFor();
  await expect(page.locator("[data-crash-screen]")).toHaveCount(0);
});
