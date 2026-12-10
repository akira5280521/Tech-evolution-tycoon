// Cross-checks between the data modules (Dec 9, 2026): every part, era,
// headline, history card and museum launch day points at something that
// exists, and has the fields the screens read. A dead reference would show
// as a blank row or a part that never opens.
import { test } from "node:test";
import assert from "node:assert/strict";
import { BUSINESSES } from "../../src/lib/gameConfig.js";
import { ERA_YEAR } from "../../src/lib/eraYear.js";
import { HEADLINES } from "../../src/lib/empire.js";
import { HISTORY_CARDS } from "../../src/lib/history.js";
import { PARTS } from "../../src/lib/facilities.js";
import { LAUNCH_DAYS, MUSEUM_BOARDS, PERIPHERALS } from "../../src/lib/museum.js";
import { RESEARCH } from "../../src/lib/research.js";
import { eraIndexForYear } from "../../src/lib/techFog.js";

const eraIds = new Set(BUSINESSES.map((b) => b.id));
const researchIds = new Set(RESEARCH.map((r) => r.id));

test("every era on the ladder has a year, and every year belongs to an era", () => {
  for (const b of BUSINESSES) assert.ok(Number.isFinite(ERA_YEAR[b.id]), `${b.id} has no ERA_YEAR`);
  for (const id of Object.keys(ERA_YEAR)) assert.ok(eraIds.has(id), `ERA_YEAR lists unknown era ${id}`);
});

test("every part has an id, a name, a kind, a real year and an icon, with no repeated ids", () => {
  const seen = new Set();
  for (const p of [...PARTS, ...PERIPHERALS, ...MUSEUM_BOARDS]) {
    assert.equal(typeof p.id, "string", JSON.stringify(p).slice(0, 80));
    assert.ok(!seen.has(p.id), `${p.id} is listed twice`);
    seen.add(p.id);
    assert.ok(typeof p.name === "string" && p.name.trim(), `${p.id} has no name`);
    assert.ok(typeof p.kind === "string" && p.kind, `${p.id} has no kind`);
    assert.ok(Number.isInteger(p.year) && p.year >= 1800 && p.year <= 2030, `${p.id} year ${p.year}`);
    assert.ok(typeof p.icon === "string" && p.icon.startsWith("/icons/"), `${p.id} icon ${p.icon}`);
  }
});

test("every part's research project exists", () => {
  for (const p of PARTS) {
    if (p.research == null) continue;
    assert.ok(researchIds.has(p.research), `${p.id} needs unknown research ${p.research}`);
  }
});

test("every research project's prerequisite exists", () => {
  for (const r of RESEARCH) {
    if (!r.prereq) continue;
    for (const id of [].concat(r.prereq)) assert.ok(researchIds.has(id), `${r.id} needs unknown ${id}`);
  }
});

test("headlines and history cards name real eras", () => {
  for (const h of HEADLINES) {
    assert.ok(h.era === "always" || h.era === "prestige" || eraIds.has(h.era), `headline era ${h.era}`);
    assert.ok(typeof h.text === "string" && h.text === h.text.toUpperCase(), `headline ${h.text}`);
  }
  for (const c of HISTORY_CARDS) assert.ok(eraIds.has(c.era), `${c.id} era ${c.era}`);
});

test("museum launch days point at museum pieces, with real dates in order", () => {
  const ids = new Set([...PARTS, ...PERIPHERALS, ...MUSEUM_BOARDS].map((p) => p.id));
  let last = "";
  for (const d of LAUNCH_DAYS) {
    assert.ok(ids.has(d.id), `launch day for unknown ${d.id}`);
    assert.match(d.date, /^\d{4}-\d{2}-\d{2}$/);
    assert.ok(!Number.isNaN(Date.parse(d.date)), d.date);
    assert.ok(d.date >= last, `${d.id} ${d.date} is out of date order`);
    last = d.date;
  }
});

test("eraIndexForYear stays on the ladder for any input", () => {
  for (const y of [undefined, null, NaN, "text", -5, 0, 1977, 1e9, Infinity]) {
    const i = eraIndexForYear(y);
    assert.ok(Number.isInteger(i) && i >= 0 && i < BUSINESSES.length, `${y} -> ${i}`);
  }
  assert.equal(eraIndexForYear(undefined), 0);
  assert.equal(eraIndexForYear(1e9), BUSINESSES.length - 1);
});
