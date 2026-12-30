// Top-bar labels and bottom tab labels keep every letter at 320, 360 and
// 412 px (UI R2, Dec 25, 2026). Below 340 px the labels drop one font step
// (0.45rem -> 0.4rem top bar, 0.5rem -> 0.45rem tabs); 360 and 412 px keep
// the sizes they had. The ERA row ("ERA Dec 2019") also fits: below 340 px
// its column trims padding 6 -> 4 px and gap 4 -> 2 px (Dec 25, 2026). At
// 360 px the month's box runs 0.61 px past the row: that is the glyph's
// trailing blank column on a fractional x, the "9" is drawn whole (checked
// against 412 px), and 360 px stays as it was, so the edge checks allow 1 px.
import { test, expect } from "@playwright/test";
import { expectClean, open, tipsOff } from "./helpers.js";

const SIZES = { 320: { hud: 6.4, tab: 7.2, gap: 2, pad: 4 }, 360: { hud: 7.2, tab: 8, gap: 4, pad: 6 }, 412: { hud: 7.2, tab: 8, gap: 4, pad: 6 } };

for (const [w, size] of Object.entries(SIZES)) {
  test(`header and tab labels fit at ${w} px`, async ({ page }) => {
    await page.setViewportSize({ width: Number(w), height: 640 });
    const seen = await open(page, "/", "late");
    await expect(page.locator("[data-tab-label]").first()).toBeVisible();
    const hud = await page.evaluate(() =>
      [...document.querySelectorAll("[data-hud-col] > p:first-child > span")].filter((s) => s.textContent.trim()).map((s) => {
        const p = s.parentElement.getBoundingClientRect();
        const r = s.getBoundingClientRect();
        return { text: s.textContent, fits: r.left >= p.left - 0.5 && r.right <= p.right + 1, px: parseFloat(getComputedStyle(s).fontSize) };
      }),
    );
    const points = hud.find((h) => h.text === "R&D POINTS");
    expect(points, "R&D POINTS label").toBeTruthy();
    for (const h of hud) {
      expect(h.fits, `${h.text} fits its column`).toBe(true);
      expect(h.px).toBeCloseTo(size.hud, 1);
    }
    const era = await page.evaluate(() => {
      const row = document.querySelector("[data-era-row]");
      const month = row.querySelector("[data-calendar-month]");
      const col = row.closest("[data-hud-col]");
      return {
        text: row.textContent,
        sw: row.scrollWidth,
        cw: row.clientWidth,
        over: month.getBoundingClientRect().right - row.getBoundingClientRect().right,
        gap: parseFloat(getComputedStyle(row).columnGap),
        pad: parseFloat(getComputedStyle(col).paddingLeft),
      };
    });
    expect(era.text).toMatch(/^ERA[A-Z][a-z]{2} \d{4}$/);
    expect(era.over, `ERA month right edge (${era.text})`).toBeLessThanOrEqual(1);
    expect(era.sw, "ERA row scrollWidth").toBeLessThanOrEqual(era.cw);
    expect(era.gap).toBe(size.gap);
    expect(era.pad).toBe(size.pad);
    const tabs = await page.locator("[data-tab-label]").evaluateAll((els) =>
      els.map((e) => ({ text: e.textContent, sw: e.scrollWidth, cw: e.clientWidth, h: e.scrollHeight, ch: e.clientHeight, px: parseFloat(getComputedStyle(e).fontSize) })),
    );
    expect(tabs.map((t) => t.text)).toContain("UPGRADES");
    for (const t of tabs) {
      expect(t.sw, `${t.text} width`).toBeLessThanOrEqual(t.cw);
      expect(t.h, `${t.text} height`).toBeLessThanOrEqual(t.ch);
      expect(t.px).toBeCloseTo(size.tab, 1);
    }
    await page.screenshot({ path: test.info().outputPath(`labels-${w}.png`) });
    expectClean(seen);
  });
}

// R&D LAB sub-tabs keep one font size (keepSize, Dec 26, 2026): at 320 and
// 360 px SPECIALTY and LAB PROJECTS switch to SPEC and LAB at 8 px instead
// of shrinking; 412 px keeps the full names. aria-label keeps the full names.
const RD_TABS_SHOWN = {
  320: ["QUEUE", "TECH", "SPEC", "LAB"],
  360: ["QUEUE", "TECH", "SPEC", "LAB"],
  412: ["QUEUE", "TECH", "SPECIALTY", "LAB PROJECTS"],
};
for (const [w, shown] of Object.entries(RD_TABS_SHOWN)) {
  for (const hash of ["tech", "specialty", "lab"]) {
    test(`R&D LAB sub-tabs at ${w} px on ${hash}: one size, nothing clipped`, async ({ page }) => {
      await page.setViewportSize({ width: Number(w), height: Number(w) === 412 ? 915 : 640 });
      const seen = await open(page, `/research#${hash}`, "late");
      const labels = page.locator('[data-sub-tabs="rd"] [data-tab-label]');
      await expect(labels).toHaveText(shown);
      const aria = await page.locator('[data-sub-tabs="rd"] [data-sub-tab]').evaluateAll((els) => els.map((e) => e.getAttribute("aria-label")));
      expect(aria).toEqual(["QUEUE", "TECH", "SPECIALTY", "LAB PROJECTS"]);
      await expect(page.locator(`[data-sub-tabs="rd"] [data-sub-tab="${hash}"]`)).toHaveAttribute("aria-selected", "true");
      const got = await labels.evaluateAll((els) => els.map((e) => ({ text: e.textContent, sw: e.scrollWidth, cw: e.clientWidth, px: parseFloat(getComputedStyle(e).fontSize) })));
      for (const t of got) {
        expect(t.px, `${t.text} font size`).toBe(8);
        expect(t.sw, `${t.text} width`).toBeLessThanOrEqual(t.cw);
      }
      expect(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth)).toBe(true);
      // Screenshot with the tip card and any toast out of the way.
      await tipsOff(page);
      await page.locator('[data-sub-tabs="rd"]').scrollIntoViewIfNeeded();
      await page.screenshot({ path: test.info().outputPath(`rd-${hash}-${w}.png`), style: "[data-sonner-toaster] { display: none !important; }" });
      expectClean(seen);
    });
  }
}

// NEXT ERA LOCKED lines wrap instead of clipping (fixed in #314, after the
// 0.0.40 build; guarded here, Dec 26, 2026). A 2010s save with the Quantum
// row not yet open shows the calendar, earn and research lines.
import { SAVES } from "./helpers.js";
for (const [w, h] of [[320, 640], [360, 640], [412, 915]]) {
  test(`NEXT ERA LOCKED lines wrap with nothing clipped at ${w} px`, async ({ page }) => {
    await page.setViewportSize({ width: w, height: h });
    const base = SAVES.late;
    const seen = await open(page, "/", {
      ...base, lastSeen: Date.now(), cash: 1e9, lifetime: 1e9, techDone: [],
      tutorial: { ...(base.tutorial || {}), tipsOff: true, done: true, seen: [], tips: [] },
      biz: base.biz.map((b, i) => (i === base.biz.length - 1 ? { ...b, owned: 0, manager: false } : b)),
      erasOpened: (base.erasOpened || []).slice(0, -1),
    });
    const card = page.locator("[data-locked-era]").first();
    await expect(card).toBeVisible();
    await expect(card.locator("[data-calendar]")).toContainText("history got here in");
    await expect(card.locator("[data-era-earned]")).toContainText("earned this run");
    const lines = await card.locator("p").evaluateAll((els) => els.map((e) => {
      const cs = getComputedStyle(e);
      return { text: e.textContent, sw: e.scrollWidth, cw: e.clientWidth, ellipsis: cs.textOverflow === "ellipsis", nowrap: cs.whiteSpace === "nowrap", tall: e.getBoundingClientRect().height };
    }));
    for (const l of lines) {
      expect(l.sw, l.text).toBeLessThanOrEqual(l.cw);
      expect(l.ellipsis || l.nowrap, l.text).toBe(false);
    }
    if (w === 320) expect(lines.some((l) => l.tall > 21), "a long line wraps onto 2 lines").toBe(true);
    await card.scrollIntoViewIfNeeded();
    await page.screenshot({ path: test.info().outputPath(`next-era-${w}.png`), style: "[data-sonner-toaster] { display: none !important; }" });
    expectClean(seen);
  });
}

// Factory cards: "next 2× speed at 50 (25 left)" stays on one line at 320,
// 360 and 412 px (Dec 27, 2026), on a mid and a late save.
for (const [w, h] of [[320, 640], [360, 640], [412, 915]]) {
  test(`Factory milestone lines stay on one line at ${w} px`, async ({ page }) => {
    await page.setViewportSize({ width: w, height: h });
    for (const save of ["mid", "late"]) {
      const seen = await open(page, "/", save);
      const hints = page.locator("[data-next-milestone]");
      await expect(hints.first()).toBeVisible();
      const got = await hints.evaluateAll((els) => els.map((e) => {
        const r = document.createRange();
        r.selectNodeContents(e);
        return { text: e.textContent.replace(/\u00a0/g, " "), lines: new Set([...r.getClientRects()].map((x) => Math.round(x.top))).size };
      }));
      expect(got.length).toBeGreaterThan(5);
      for (const g of got) {
        if (g.text === "all milestones earned") continue;
        expect(g.text).toMatch(/^next \d+× (speed|pay) at \d+ \(\d+ left\)$/);
        expect(g.lines, g.text).toBe(1);
      }
      if (save === "mid") {
        await tipsOff(page);
        await hints.nth(2).scrollIntoViewIfNeeded();
        await page.screenshot({ path: test.info().outputPath(`factory-${w}.png`), style: "[data-sonner-toaster] { display: none !important; }" });
      }
      expectClean(seen);
    }
  });
}

// The Android app follows the phone's font scale (WebView text zoom), so at
// 115-130% the money bar read "EARTH CA / ERADec / R&D PO" and the tab bar
// "UPGRAD" (OnePlus 15, Dec 30, 2026). Simulated here: every element's font
// grows by the scale through a stylesheet rule (as the zoom does), which
// the game's fit-to-box step may still override inline.
const scaleFonts = (page, scale) => page.evaluate((z) => {
  const els = [...document.querySelectorAll("body *")];
  const sizes = els.map((e) => parseFloat(getComputedStyle(e).fontSize));
  const rules = els.map((e, i) => {
    e.setAttribute("data-sim-font", String(i));
    return `[data-sim-font="${i}"]{font-size:${(sizes[i] * z).toFixed(2)}px}`;
  });
  const style = document.createElement("style");
  style.textContent = rules.join("\n");
  document.head.appendChild(style);
  window.dispatchEvent(new Event("resize"));
}, scale);

for (const scale of [1, 1.15, 1.3]) {
  for (const [w, h] of [[320, 640], [360, 640], [412, 915]]) {
    test(`money bar and tab bar fit at ${w} px, font scale ${scale}`, async ({ page }) => {
      await page.setViewportSize({ width: w, height: h });
      const seen = await open(page, "/", "mid");
      if (scale !== 1) await scaleFonts(page, scale);
      await page.waitForTimeout(400);
      const rows = await page.evaluate(() => {
        const out = [];
        for (const p of document.querySelectorAll("[data-hud-col] > p")) {
          if (p.matches("[data-era-name], [data-rd-points], [data-cash-rate]")) continue; // long names may ellipsize by design
          out.push({ text: p.innerText.replace(/\s+/g, " "), sw: p.scrollWidth, cw: p.clientWidth });
        }
        for (const e of document.querySelectorAll("[data-tab-label]")) out.push({ text: e.textContent, sw: e.scrollWidth, cw: e.clientWidth });
        return out;
      });
      expect(rows.map((r) => r.text)).toEqual(expect.arrayContaining(["UPGRADES", "FACTORY"]));
      for (const r of rows) expect(r.sw, `"${r.text}" at ${w} px x${1 * 1}`).toBeLessThanOrEqual(r.cw + 1);
      if (w === 360) await page.screenshot({ path: test.info().outputPath(`fontscale-${scale}-${w}.png`), clip: { x: 0, y: 0, width: w, height: 170 } });
      expectClean(seen);
    });
  }
}
