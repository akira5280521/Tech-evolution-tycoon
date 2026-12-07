// Soft era cap, Design B (owner, Dec 7, 2026): time away always pays in full,
// but earnings past the next unopened era's earn gate don't count toward later
// eras' gates until the player opens that era.
import { test } from "node:test";
import assert from "node:assert/strict";
import { BUSINESSES, activeGateHold, eraEarnNeed, eraNeeds, gateEarnings, indexOfBusiness, readGateHold } from "../../src/lib/gameConfig.js";
import { blankMeta, gateHoldTarget, replayAway } from "../../src/lib/empire.js";
import { heldLine } from "../../src/lib/awayReport.js";

const OWN = { timber: 200, paper: 200, loom: 200, punchcards: 200, sand: 200, copper: 200, glass: 200, filament: 200, radios: 200, relay: 200, tubes: 200, mainframes: 200, germanium: 200, transistors: 200, silicon: 200, wafers: 200 };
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
const needIcs = eraEarnNeed(save(0), ics);
const needNext = eraEarnNeed(save(0), ics + 1);

test("the reader keeps a known era and a positive amount, and drops the rest", () => {
  assert.deepEqual(readGateHold({ era: "ics", amount: 5 }), { era: "ics", amount: 5 });
  for (const bad of [undefined, null, "x", {}, { era: "nope", amount: 5 }, { era: "ics", amount: -1 }, { era: "ics", amount: NaN }, { era: "ics" }]) {
    assert.equal(readGateHold(bad), null, JSON.stringify(bad));
  }
});

test("a long shift pays in full, and earnings past the next gate are held for that era", () => {
  const now = Date.now();
  const s = save(needIcs * 0.9);
  const free = save(needIcs * 0.9);
  const a = replayAway(s, 24 * H, now, 0.5);
  const b = replayAway(free, 24 * H, now, 0.5, { alsoManual: false });
  assert.equal(a.gain, b.gain, "pay is never slowed");
  assert.equal(s.cash, free.cash);
  assert.equal(s.lifetime, free.lifetime);
  assert.equal(s.gateHold.era, "ics");
  assert.equal(a.held.era, "ics");
  // the held era's own gate is met; the next one's isn't, however much was earned
  assert.ok(s.lifetime > needNext, "earned enough for two gates");
  assert.ok(gateEarnings(s) >= needIcs);
  assert.ok(gateEarnings(s) < needIcs * 1.0001);
  assert.equal(eraNeeds(s, ics).find((n) => n.kind === "earn").met, true);
  assert.equal(eraNeeds(s, ics + 1).find((n) => n.kind === "earn").met, false);
  assert.match(eraNeeds(s, ics + 1).find((n) => n.kind === "earn").label, /counts once you open Integrated Circuits\)$/);
});

test("opening the era (OPEN ERA, its set-up, or its first buy) releases everything at once", () => {
  const s = save(needIcs * 0.9);
  replayAway(s, 24 * H, Date.now(), 0.5);
  assert.ok(activeGateHold(s));
  for (const opened of [{ erasOpened: ["ics"] }, { eraBuild: { id: "ics", startedAt: 0, readyAt: 1 } }]) {
    const t = { ...s, ...opened };
    assert.equal(activeGateHold(t), null);
    assert.equal(gateEarnings(t), t.lifetime);
  }
  const bought = { ...s, biz: s.biz.map((b, i) => (i === ics ? { ...b, owned: 1 } : b)) };
  assert.equal(gateEarnings(bought), bought.lifetime);
});

test("a second shift before opening adds to the same era's hold; one absence clears at most one new gate", () => {
  const s = save(needIcs * 0.9);
  replayAway(s, 12 * H, Date.now(), 0.5);
  const first = s.gateHold.amount;
  assert.equal(gateHoldTarget(s).id, "ics");
  replayAway(s, 12 * H, Date.now(), 0.5);
  assert.equal(s.gateHold.era, "ics");
  assert.ok(s.gateHold.amount > first);
  assert.ok(gateEarnings(s) < needNext);
});

test("earnings while playing are never held", () => {
  const s = save(needIcs * 0.9);
  replayAway(s, 24 * H, Date.now(), 1, { alsoManual: true });
  assert.equal(s.gateHold, undefined);
  assert.equal(gateEarnings(s), s.lifetime);
});

test("a shift that stays under the gate holds nothing", () => {
  const s = save(0, { biz: BUSINESSES.map((b) => ({ id: b.id, owned: b.id === "timber" ? 20 : 0, manager: b.id === "timber", running: false, progress: 0, activeMs: 0, commissionUntil: 0 })) });
  const r = replayAway(s, 10 * 60e3, Date.now(), 0.5);
  assert.equal(r.held, null);
  assert.equal(s.gateHold, undefined);
});

test("old saves and every gate met: no hold, nothing changes", () => {
  assert.equal(gateEarnings({ lifetime: 42 }), 42);
  assert.equal(gateHoldTarget(save(1e300)), null);
  assert.doesNotThrow(() => gateHoldTarget({ biz: [] }));
});

test("the Welcome Back line", () => {
  assert.equal(heldLine(null), "");
  assert.equal(heldLine({ era: "nope", amount: 5 }), "");
  assert.match(heldLine({ era: "ics", amount: 4.1e9 }), /^\$4\.10?B of this shift counts toward later eras once you open Integrated Circuits\. All of it is yours to spend now\.$/);
});

test("prestige starts the next run with no hold (it is per run, like lifetime)", async () => {
  const { applyPrestige, freshState } = await import("../../src/lib/playState.js");
  const s = { ...freshState(1000), lifetime: 1e15, gateHold: { era: "ics", amount: 5e9 } };
  const next = applyPrestige(s, 2000);
  assert.equal((next || s).gateHold ?? null, null);
});
