// The museum's RECORDS wing: compute power passes real records (tokens once,
// kept forever), and the Moore's Law chart fills in with chips found.
import { test, expect } from "@playwright/test";
import { dismissOverlays, expectClean, open, saved, SAVES } from "./helpers.js";

test("compute records pay once and show in the RECORDS wing with the Moore's Law chart", async ({ page }) => {
  // Under heavy CPU throttling every browser round trip takes seconds, and
  // the default 90 s ran out while waiting to click the RECORDS wing.
  test.setTimeout(420_000);
  const late = SAVES.late;
  const save = {
    ...late,
    lastSeen: Date.now(),
    tokens: 0,
    computeRecords: [],
    facilities: { ...(late.facilities || {}), servers: { ...(late.facilities?.servers || {}), asciRed: 1 } },
  };
  const seen = await open(page, "/more#museum", save);
  // Three records pass at once on load, so the ASCI Red toast can be stacked
  // behind the others on a slow run: the save is what counts.
  // The records are noted in memory on the first tick, but localStorage only
  // gets them on the 5 s autosave (useGame.js SAVE_INTERVAL_MS), and on a slow
  // machine that write can land after this 10 s poll. Ask for the same save
  // the app writes when the page goes away (pagehide), then poll the save.
  await page.evaluate(() => window.dispatchEvent(new Event("pagehide")));
  // Reading the save is one round trip, which alone can take ~10 s when the
  // CPU is throttled 10x, so give the poll room for a few reads.
  await expect
    .poll(async () => (await saved(page)).computeRecords, { timeout: 45_000 })
    .toEqual(expect.arrayContaining(["chippewa1", "gigaflop", "asci-red"]));
  // The THE MUSEUM tip can pop up after open() and sit over the lower part of
  // the page; clear it before clicking a wing.
  await dismissOverlays(page, { tips: true });
  const s = await saved(page);
  expect(s.computeRecords).not.toContain("earth-sim");
  expect(s.tokens).toBeGreaterThanOrEqual(30);

  // Under 10x CPU throttle a pointer click here stalled after scrolling the
  // wing into view until the test timeout, so press the wing from the page.
  await page.locator("[data-wing='records']").evaluate((el) => el.click());
  await expect(page.locator("[data-records]")).toBeVisible();
  await expect(page.locator("[data-compute]")).toContainText(/FLOPS$/);
  await expect(page.locator("[data-record='asci-red']")).toHaveAttribute("data-passed", "1");
  await expect(page.locator("[data-record='summit']")).toHaveAttribute("data-passed", "0");
  await expect(page.locator("[data-compute-next]")).toHaveAttribute("data-compute-next", "earth-sim");
  // The chart: a line and a point per chip, some found in a late save.
  await expect(page.locator("[data-moore-line]")).toHaveCount(1);
  await expect(page.locator("[data-moore-point]")).toHaveCount(19);
  const found = Number(await page.locator("[data-moore-found]").getAttribute("data-moore-found"));
  await expect(page.locator("[data-moore-point][data-found='1']")).toHaveCount(found);
  // Passed again on a reload: no second payment.
  const tokens = (await saved(page)).tokens;
  await page.reload();
  await page.locator("nav[aria-label='Main navigation']").waitFor();
  await page.waitForTimeout(1500);
  expect((await saved(page)).tokens).toBeLessThanOrEqual(tokens + 6);
  expectClean(seen);
});
