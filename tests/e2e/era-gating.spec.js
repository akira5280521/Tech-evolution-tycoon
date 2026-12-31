// Era gating on a fresh 1800s save (OnePlus 15 playtest, Dec 30, 2026):
// PROGRESS > STATS > BY BUSINESS names only businesses whose era is open
// ("??? · unlocks later" for the rest, one line each); the Museum counts only
// decades reached, later decades read LATER, the counts say "pieces" /
// "cards", and the wing chips fit. Also: the B2 shelf shows the same bins as
// the material sheet after BIGGER BINS.
import { test, expect } from "@playwright/test";
import { SAVES, expectClean, open, tipsOff } from "./helpers.js";

const SIZES = [[320, 640], [360, 640], [412, 915]];
const fresh = () => ({ ...SAVES.newrich, lastSeen: Date.now(), tutorial: { seen: [], done: true, skipped: false, tips: [], tipsOff: true } });
// One line: the row is no taller than one line of its text.
const lineCount = (els) => els.map((e) => {
  const lh = parseFloat(getComputedStyle(e).lineHeight) || 24;
  return { text: e.innerText.replace(/\s*\n\s*/g, " "), lines: Math.round(e.getBoundingClientRect().height / lh), sw: e.scrollWidth, cw: e.clientWidth };
});

for (const [w, h] of SIZES) {
  test(`BY BUSINESS hides later eras, one line per row, at ${w} px`, async ({ page }) => {
    await page.setViewportSize({ width: w, height: h });
    const seen = await open(page, "/progress#stats", fresh());
    await tipsOff(page);
    const rows = page.locator("[data-stats-biz]");
    await expect(rows.first()).toBeVisible();
    const all = await rows.evaluateAll(lineCount);
    expect(all.length).toBeGreaterThan(10);
    const named = all.filter((r) => !r.text.startsWith("???"));
    expect(named.map((r) => r.text.split(":")[0])).toEqual(["Timber Camp"]);
    for (const r of all.filter((x) => x.text.startsWith("???"))) expect(r.text).toBe("??? · unlocks later");
    const body = await page.locator("main").innerText();
    for (const later of ["Laptops", "Smartphones", "RGB Battlestations", "AI Accelerators", "Quantum Servers", "VR Headsets", "Chatbots", "AI Superclusters"]) {
      expect(body, `${later} named in the 1800s`).not.toContain(later);
    }
    for (const r of all) {
      expect(r.lines, `"${r.text}" on one line`).toBe(1);
      expect(r.sw, `"${r.text}" fits`).toBeLessThanOrEqual(r.cw + 1);
    }
    await page.locator("[data-stats-biz]").first().scrollIntoViewIfNeeded();
    await page.screenshot({ path: test.info().outputPath(`by-business-${w}.png`) });
    expectClean(seen);
  });

  test(`Museum: later decades read LATER, counts say pieces and cards, wing chips fit, at ${w} px`, async ({ page }) => {
    await page.setViewportSize({ width: w, height: h });
    const seen = await open(page, "/progress#museum", fresh());
    await tipsOff(page);
    // Nothing in the Museum is from the 1800s yet: ALL reads LATER.
    await expect(page.locator("[data-decade='all']")).toContainText(/LATER|\d+\/\d+ pieces/);
    const chips = await page.locator("[data-decade]:not([data-decade='all'])").evaluateAll((els) => els.map((e) => ({ d: Number(e.getAttribute("data-decade")), text: e.innerText.replace(/\s+/g, " "), later: e.hasAttribute("data-decade-later"), empty: e.hasAttribute("data-decade-empty") })));
    for (const c of chips) {
      if (c.empty) continue;
      if (c.d >= 1900) {
        expect(c.later, `${c.d}s is later`).toBe(true);
        expect(c.text, `${c.d}s shows no count`).toBe(`${c.d}s LATER`);
      } else expect(c.text).toMatch(/^\d{4}s \d+\/\d+$/);
    }
    // No count anywhere tells how many pieces later decades hold.
    const counts = await page.locator("[data-decade='all'], [data-wing] [data-wing-count], [data-room]").evaluateAll((els) => els.map((e) => e.innerText.replace(/\s+/g, " ")));
    for (const t of counts) expect(t, t).not.toMatch(/\/[1-9]\d* pieces|^(COMP\.|PARTS|PERIPH\.) 0\/[1-9]/);
    await expect(page.locator("[data-room-empty]")).toHaveCount(0);
    // HISTORY counts cards; RECORDS has no count of its own.
    await expect(page.locator("[data-wing='history'] [data-wing-count]")).toHaveText(/^\d+\/\d+ cards$/);
    await expect(page.locator("[data-wing='records'] [data-wing-count]")).toHaveText("");
    const wings = await page.locator("[data-wing] [data-wing-text]").evaluateAll((els) => els.map((e) => ({ id: e.closest("[data-wing]").getAttribute("data-wing"), sw: e.scrollWidth, cw: e.clientWidth })));
    for (const wing of wings) expect(wing.sw, `${wing.id} chip fits`).toBeLessThanOrEqual(wing.cw + 1);
    await page.screenshot({ path: test.info().outputPath(`museum-${w}.png`) });
    // A later decade stays tappable, its pieces all silhouettes.
    await page.click("[data-decade='1990']");
    await page.click("[data-wing='parts']");
    const icons = page.locator("[data-hw-museum] img.museum-sil");
    await expect(icons.first()).toBeVisible();
    await expect(page.locator("[data-hw-museum] img:not(.museum-sil):not([data-title-icon])")).toHaveCount(0);
    await expect.poll(() => icons.evaluateAll((els) => els.every((e) => e.getAttribute("data-sil") === "ready")), { timeout: 8000 }).toBe(true);
    // ... and picking it doesn't give the count away either.
    // (HISTORY's card count is history, not hardware, and stays.)
    for (const t of await page.locator("[data-wing]:not([data-wing='history']) [data-wing-count], [data-room]").evaluateAll((els) => els.map((e) => e.innerText.replace(/\s+/g, " ")))) {
      expect(t, t).not.toMatch(/\b0\/[1-9]/);
    }
    await page.screenshot({ path: test.info().outputPath(`museum-1990s-${w}.png`) });
    expectClean(seen);
  });
}

test("the B2 shelf shows the same bins as the material sheet after BIGGER BINS", async ({ page }) => {
  const base = SAVES.mid;
  const seen = await open(page, "/", { ...base, cash: 1e15, lastSeen: Date.now(), biz: base.biz.map((b) => ({ ...b, manager: false, running: false })) });
  await tipsOff(page);
  await page.locator("[data-material='wood']").click();
  const sheet = page.locator("[data-storage-sheet='wood']");
  await expect(sheet).toBeVisible();
  const before = await sheet.locator("[data-storage-count]").innerText();
  await sheet.locator("[data-storage-upgrade]").click();
  await expect(sheet.locator("[data-storage-count]")).not.toHaveText(before);
  const after = (await sheet.locator("[data-storage-count]").innerText()).trim();
  await page.goto("/warehouse");
  const shelf = page.locator("[data-shelf='wood'] [data-shelf-count]");
  await expect(shelf).toBeVisible();
  expect((await shelf.innerText()).trim().split("/")[1].trim()).toBe(after.split("/")[1].trim());
  expectClean(seen);
});
