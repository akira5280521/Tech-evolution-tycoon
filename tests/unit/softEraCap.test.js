// Soft era cap (owner, Dec 7, 2026): a long shift away pays in full up to the
// next unopened era's "Earn $X this run" gate, then SOFT_ERA_RATE (25%) of the
// away rate. Away time only.
import { test } from "node:test";
import assert from "node:assert/strict";
import { BUSINESSES, eraEarnNeed, indexOfBusiness } from "../../src/lib/gameConfig.js";
import { SOFT_ERA_RATE, blankMeta, replayAway, softEraTarget } from "../../src/lib/empire.js";

const OWN = { timber: 200, paper: 200, loom: 200, punchcards: 200, sand: 200, copper: 200, glass: 200, filament: 200, radios: 200, relay: 200, tubes: 200, mainframes: 200, germanium: 200, transistors: 200, silicon: 200, wafer: 200 };
function save(lifetime, over = {}) {
  return {
    ...blankMeta(), cash: 0, lifetime, investors: 0, upgrades: {}, specialties: [], erasOpened: [], stages: [],
    supply: { wood: 1e12, paper: 1e12, sand: 1e12, copper: 1e12, glass: 1e12, filament: 1e12, germanium: 1e12, silicon: 1e12, wafers: 1e12 },
    biz: BUSINESSES.map((b) => ({ id: b.id, owned: OWN[b.id] || 0, manager: !!OWN[b.id], running: false, progress: 0, activeMs: 0, commissionUntil: 0 })),
    ...over,
  };
}
const H = 3600e3;
const ics = indexOfBusiness("ics");

test("the rate is 25%", () => {
  assert.equal(SOFT_ERA_RATE, 0.25);
});

test("the target is the next unopened era whose earn gate isn't met yet", () => {
  const t = softEraTarget(save(0));
  assert.equal(t.id, "ics");
  assert.equal(t.need, eraEarnNeed(save(0), ics));
  // gate already met when leaving: the next gate along is the one this shift may reach
  assert.equal(softEraTarget(save(eraEarnNeed(save(0), ics) + 1)).id, BUSINESSES[ics + 1].id);
  // an era already opened (or being set up) is skipped
  assert.equal(softEraTarget(save(0, { erasOpened: ["ics"] })).id, BUSINESSES[ics + 1].id);
  assert.equal(softEraTarget(save(0, { eraBuild: { id: "ics", startedAt: 0, readyAt: 1 } })).id, BUSINESSES[ics + 1].id);
  // every gate met: no cap
  assert.equal(softEraTarget(save(1e300)), null);
});

test("full pay up to the gate: a shift that never reaches it is unchanged", () => {
  const now = Date.now();
  // a small early company, far from the Integrated Circuits gate
  const small = () => save(0, { biz: BUSINESSES.map((b) => ({ id: b.id, owned: b.id === "timber" ? 20 : 0, manager: b.id === "timber", running: false, progress: 0, activeMs: 0, commissionUntil: 0 })) });
  const a = replayAway(small(), 10 * 60e3, now, 0.5);
  const b = replayAway(small(), 10 * 60e3, now, 0.5, { softCap: false });
  assert.ok(a.gain > 0);
  assert.equal(a.gain, b.gain);
  assert.equal(a.soft, null);
});

test("past the gate the rest of the shift pays a quarter, and Welcome Back is told for how long", () => {
  const need = eraEarnNeed(save(0), ics);
  const now = Date.now();
  const capped = save(need * 0.999);
  const free = save(need * 0.999);
  const a = replayAway(capped, 24 * H, now, 0.5);
  const b = replayAway(free, 24 * H, now, 0.5, { softCap: false });
  assert.equal(a.soft.era, "ics");
  assert.ok(a.soft.ms > 20 * H, `slowed ${a.soft.ms}`);
  assert.ok(a.gain < b.gain * 0.4, `${a.gain} vs ${b.gain}`);
  assert.ok(a.gain > b.gain * SOFT_ERA_RATE * 0.9, "still pays at 25%");
  // the gate itself is always reached in full
  assert.ok(capped.lifetime >= need);
});

test("an active session (the pace sim's alsoManual) is never slowed", () => {
  const need = eraEarnNeed(save(0), ics);
  const now = Date.now();
  const a = replayAway(save(need * 0.999), 4 * H, now, 1, { alsoManual: true });
  const b = replayAway(save(need * 0.999), 4 * H, now, 1, { alsoManual: true, softCap: false });
  assert.equal(a.soft, null);
  assert.equal(a.gain, b.gain);
});

test("old saves without erasOpened or lifetime don't break it", () => {
  assert.doesNotThrow(() => softEraTarget({ biz: [] }));
  assert.doesNotThrow(() => softEraTarget(null));
});
