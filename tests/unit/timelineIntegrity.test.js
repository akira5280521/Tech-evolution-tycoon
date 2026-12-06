// Timeline integrity (docs/game-rules.md): items listed strictly by year, and
// nothing from past the company's current year shows its name anywhere.
// Owner, Dec 6, 2026; checked on the tester's Dec 1977 save.
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { PARTS, benchListOrder, partLock, partOpen } from "../../src/lib/facilities.js";
import { RESEARCH, RESEARCH_TABS, researchRows } from "../../src/lib/research.js";
import { playerYear } from "../../src/lib/eraYear.js";
import { techRevealed } from "../../src/lib/techFog.js";
import { exhibitStatus } from "../../src/lib/museum.js";

const TESTER = JSON.parse(readFileSync(new URL("../fixtures/tester-1977.json", import.meta.url), "utf8"));
const sorted = (years) => years.every((y, i) => i === 0 || years[i - 1] <= y);

test("the tester's save is in 1977", () => {
  assert.equal(playerYear(TESTER), 1977);
});

test("R&D: a project shows exactly when its year has been reached", () => {
  for (const entry of RESEARCH) assert.equal(techRevealed(TESTER, entry), (entry.year || 0) <= 1977, `${entry.id} ${entry.year}`);
});

test("R&D: every tab is listed strictly by year", () => {
  for (const tab of RESEARCH_TABS) assert.ok(sorted(researchRows(tab.id).map((e) => e.year)), tab.id);
});

test("rooms: every part past 1977 is closed with 'Requires YEAR'", () => {
  for (const part of PARTS.filter((p) => !p.soon && !p.starter && p.year > 1977)) {
    assert.equal(partOpen(TESTER, part), false, part.id);
    assert.equal(partLock(TESTER, part), `Requires ${part.year}`, part.id);
  }
});

test("workbench: a tab is listed strictly by year, whatever fits", () => {
  const kinds = [...new Set(PARTS.filter((p) => p.fits.includes("bench")).map((p) => p.kind))];
  for (const kind of kinds) {
    const reached = PARTS.filter((p) => p.fits.includes("bench") && p.kind === kind && p.year <= 1977);
    const { parts } = benchListOrder(reached, { showAll: true, fits: (p) => p.year % 2 === 0 });
    assert.ok(sorted(parts.map((p) => p.year)), kind);
  }
});

test("museum: every piece past 1977 is locked (silhouette and ???)", () => {
  for (const part of PARTS.filter((p) => !p.soon && p.year > 1977)) assert.equal(exhibitStatus(TESTER, part), "locked", part.id);
});
