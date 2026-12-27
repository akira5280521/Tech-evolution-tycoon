// Mobile UI polish (Dec 23, 2026): era card milestone hints never leave an
// orphan "go" on its own line, the "??? — NEXT ERA LOCKED" card wraps its
// calendar / earn lines instead of clipping them with an ellipsis, and the
// DISPLAY number-format buttons (SHORT / SCIENTIFIC / FULL NAMES) keep every
// label inside its border. Checked at 360px and 320px, at every text size.
import { test, expect } from "@playwright/test";
import { expectClean, open, tipsOff, dismissOverlays } from "./helpers.js";
import { BUSINESSES } from "../../src/lib/gameConfig.js";

const WIDTHS = [360, 320];
const SIZES = [undefined, "large", "xl"];
const prefsFor = (size) => (size ? { prefs: { textSize: size } } : {});

async function settle(page) {
  for (let i = 0; i < 3 && (await page.locator("[role=dialog]").count()); i++) {
    await page.keyboard.press("Escape");
    await page.waitForTimeout(150);
  }
  await tipsOff(page);
  await dismissOverlays(page, { tips: true });
}

// Text of each visual line of an element, split where the rendered tops change.
function visualLines(el) {
  const out = {};
  const walk = (n) => {
    if (n.nodeType === 3) {
      for (let i = 0; i < n.length; i++) {
        const r = document.createRange();
        r.setStart(n, i);
        r.setEnd(n, i + 1);
        const top = Math.round(r.getBoundingClientRect().top);
        out[top] = (out[top] || "") + n.data[i];
      }
    } else n.childNodes.forEach(walk);
  };
  walk(el);
  return Object.values(out).map((s) => s.replace(/\u00a0/g, " ").trim());
}

// Supercomputers is the next era to open after Game Consoles; its earn gate
// is $90.00B, and a gate hold adds the "(+$X counts once you open ...)" note.
function lockedSupercomputersSave() {
  const at = BUSINESSES.findIndex((b) => b.id === "supercomputers");
  const owned = BUSINESSES.slice(0, at).map((b) => b.id);
  return {
    version: 20,
    cash: 1e12,
    lifetime: 1e12,
    investors: 0,
    lastSeen: Date.now(),
    restartSeen: true,
    erasPaid: BUSINESSES.map((b) => b.id),
    biz: BUSINESSES.map((_, i) => ({ owned: i < at ? 25 : i === at ? 1 : 0, manager: i < at })),
    runStartedAt: Date.now() - 3600e3 * 200,
    calendar: Object.fromEntries(owned.map((id) => [id, null])),
    gateHold: { era: "workstations", amount: 4e10 },
  };
}

for (const width of WIDTHS) {
  for (const size of SIZES) {
    const label = `${width}px, text ${size || "normal"}`;

    test(`era card milestone hint fits on one line, "(N left)" never split (${label})`, async ({ page }) => {
      await page.setViewportSize({ width, height: 800 });
      const seen = await open(page, "/", "mid", prefsFor(size));
      await settle(page);
      const hints = page.locator("[data-next-milestone]");
      expect(await hints.count()).toBeGreaterThan(5);
      const names = await page.locator("[data-row='consoles'], [data-row='supercomputers']").count();
      expect(names).toBe(2);
      for (const hint of await hints.all()) {
        const lines = await hint.evaluate(visualLines);
        const text = (await hint.textContent()).replace(/\u00a0/g, " ");
        // "next 2× speed at 50 (25 left)" stays on one line (Dec 27, 2026).
        if (text === "all milestones earned") continue;
        expect(text).toMatch(/^next \d+× (speed|pay) at \d+ \(\d+ left\)$/);
        // Normal text: one line. Large text may wrap, but "(N left)" stays
        // together on the last line.
        if (!size) expect(lines, `"${text}" wrapped as ${JSON.stringify(lines)}`).toHaveLength(1);
        else expect(lines[lines.length - 1], `"${text}" wrapped as ${JSON.stringify(lines)}`).toMatch(/\(\d+ left\)$/);
      }
      expectClean(seen);
    });

    test(`locked next era card lines wrap instead of clipping (${label})`, async ({ page }) => {
      await page.setViewportSize({ width, height: 800 });
      const seen = await open(page, "/", lockedSupercomputersSave(), prefsFor(size));
      await settle(page);
      const row = page.locator("[data-locked-era]").first();
      await row.scrollIntoViewIfNeeded();
      await expect(row).toContainText("NEXT ERA LOCKED");
      await expect(row.locator("[data-calendar]")).toContainText(/history got here in \d{4}/);
      await expect(row).toContainText("Earn $90.00B this run (+$40.00B counts once you open Workstations)");
      await expect(row.locator("[data-era-earned]")).toHaveText("$90.00B of $90.00B earned this run");
      const clipped = await row.locator("p").evaluateAll((ps) =>
        ps
          .filter((p) => p.scrollWidth > p.clientWidth + 1 || p.scrollHeight > p.clientHeight + 1)
          .map((p) => p.textContent),
      );
      expect(clipped, "locked era lines with hidden overflow").toEqual([]);
      const truncated = await row.locator("p").evaluateAll((ps) =>
        ps.filter((p) => getComputedStyle(p).textOverflow === "ellipsis" && getComputedStyle(p).whiteSpace === "nowrap").map((p) => p.textContent),
      );
      expect(truncated).toEqual([]);
      expectClean(seen);
    });

    test(`DISPLAY number-format buttons keep labels inside their borders (${label})`, async ({ page }) => {
      await page.setViewportSize({ width, height: 800 });
      const seen = await open(page, "/more#settings", "mid", prefsFor(size));
      await settle(page);
      const buttons = page.locator("[data-format-row] [data-format]");
      await expect(buttons).toHaveCount(3);
      await buttons.first().scrollIntoViewIfNeeded();
      const boxes = [];
      for (const btn of await buttons.all()) {
        const m = await btn.evaluate((b) => {
          const r = b.getBoundingClientRect();
          const range = document.createRange();
          range.selectNodeContents(b);
          const rects = [...range.getClientRects()];
          return {
            label: b.textContent.trim(),
            scrollWidth: b.scrollWidth,
            clientWidth: b.clientWidth,
            left: r.left,
            right: r.right,
            textLeft: Math.min(...rects.map((x) => x.left)),
            textRight: Math.max(...rects.map((x) => x.right)),
            border: parseFloat(getComputedStyle(b).borderLeftWidth) || 0,
          };
        });
        expect(m.scrollWidth, `${m.label} scrollWidth <= clientWidth`).toBeLessThanOrEqual(m.clientWidth);
        expect(m.textLeft, `${m.label} text starts inside left border`).toBeGreaterThanOrEqual(m.left + m.border - 0.5);
        expect(m.textRight, `${m.label} text ends inside right border`).toBeLessThanOrEqual(m.right - m.border + 0.5);
        boxes.push(m);
      }
      for (let i = 1; i < boxes.length; i++) {
        expect(boxes[i].left, `${boxes[i].label} does not overlap ${boxes[i - 1].label}`).toBeGreaterThanOrEqual(boxes[i - 1].right);
      }
      expectClean(seen);
    });
  }
}
