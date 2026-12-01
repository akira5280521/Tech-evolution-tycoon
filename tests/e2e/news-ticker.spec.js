// Under reduced motion the ticker shows one static headline. A later CSS
// display:flex on .news-ticker-track used to override Tailwind's hidden, so
// the static line and the scrolling track both showed at once.
import { test, expect } from "@playwright/test";
import { expectClean, open, tipsOff } from "./helpers.js";

test("under reduced motion only one ticker headline is visible", async ({ page }) => {
  await page.emulateMedia({ reducedMotion: "reduce" });
  const seen = await open(page, "/", "mid");
  await tipsOff(page);
  const ticker = page.locator("[data-news]");
  await expect(ticker).toBeVisible();
  await expect(ticker.locator("p")).toBeVisible();
  await expect(ticker.locator(".news-ticker-track")).toBeHidden();
  const visible = await ticker.evaluate((el) =>
    [...el.querySelectorAll("p, span")]
      .filter((n) => n.offsetParent !== null && n.getClientRects().length > 0)
      .map((n) => (n.textContent || "").trim())
      .filter(Boolean),
  );
  expect(visible, visible.join(" | ")).toHaveLength(1);
  expectClean(seen);
});
