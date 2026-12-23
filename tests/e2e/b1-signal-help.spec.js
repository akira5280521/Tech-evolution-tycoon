// B1's reader and archivist are a "new things waiting" signal (Andrew,
// Dec 22, 2026, decision D): How to Play says so, so their leaving after
// B1 is opened isn't taken for a bug.
import { test, expect } from "@playwright/test";
import { expectClean, open, tipsOff } from "./helpers.js";

test("How to Play explains that B1's reader and archivist show only while something new waits", async ({ page }) => {
  const seen = await open(page, "/more#howto", "mid");
  await tipsOff(page);
  const guide = page.locator("[data-howto='howto-museum']");
  await guide.scrollIntoViewIfNeeded();
  await guide.locator("summary").click();
  await expect(guide).toContainText("a reader and an archivist come in to look at it");
  await expect(guide).toContainText("Opening B1 (PROGRESS) marks it all seen");
  expectClean(seen);
});
