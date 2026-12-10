// PR 2 (Dec 8, 2026): the opt-in servers-on pace bot. The legacy starter-only
// profiles must not change; servers on must research and buy real machines.
import { test } from "node:test";
import assert from "node:assert/strict";
import { PARTS, partMax } from "../../src/lib/facilities.js";
import { machineDensity, machineRoom } from "../../src/lib/hqFill.js";
import { SIM_START, bundleValue, densityTier, machineCounts, machineFamilyOf, machineLines, nextServerResearch, runProfile } from "../../src/lib/paceSim.js";

const SPAN = 100 * 60 * 1000; // past Mainframes (about 47 min) and the first Mark 1
const on = runProfile("active", { start: SIM_START, maxElapsed: SPAN, servers: true });

test("servers on opens and buys research machines after Mainframes", () => {
  assert.ok(on.eras.mainframes != null, "Mainframes arrived");
  const done = on.state.techDone || [];
  for (const id of ["srv-mark1", "pwr-mgset", "cool-roomac"]) assert.ok(done.includes(id), `${id} researched`);
  const m = machineCounts(on.state);
  assert.ok(m.room > 0, "at least one machine-room computer installed");
  assert.ok(m.power > 0 && m.cool > 0, "it has power and cooling");
  assert.ok(on.machines.firsts.mark1 > on.eras.mainframes, "the first Mark 1 comes after Mainframes");
  assert.ok((on.serverStats.buys.machine?.n || 0) > 0);
});

test("servers on never buys past a part's cap", () => {
  const counts = on.state.facilities?.servers || {};
  for (const [id, n] of Object.entries(counts)) {
    const part = PARTS.find((p) => p.id === id);
    assert.ok(n <= partMax(part, "servers", counts), `${id} x${n} within its cap`);
  }
});

test("servers on is deterministic", () => {
  const again = runProfile("active", { start: SIM_START, maxElapsed: SPAN, servers: true });
  assert.deepEqual(again.state.facilities.servers, on.state.facilities.servers);
  assert.deepEqual(again.serverStats, on.serverStats);
  assert.deepEqual(again.eraOrder, on.eraOrder);
  assert.deepEqual(machineLines(again), machineLines(on));
});

test("machine counts per era only grow within one run", () => {
  assert.equal(on.firstPrestige, null, "no prestige inside the span");
  let last = -1;
  for (const row of on.eraOrder) {
    const at = on.machines.atArrival[row.id];
    assert.ok(at, `${row.id} has a count`);
    assert.ok(Number.isInteger(at.total), "exact count, not a band");
    assert.ok(at.total >= last, `${row.id}: ${at.total} >= ${last}`);
    assert.equal(at.total, at.tab + at.room + at.rack);
    last = at.total;
  }
  assert.equal(machineLines(on).length, on.eraOrder.length, "one line per era");
});

test("machine counts and tiers match the 4F room's own rules (hqFill.js)", () => {
  const m = machineCounts(on.state);
  const room = machineRoom(on.state);
  assert.equal(m.total, room.n);
  assert.equal(m.tab, room.tabs);
  assert.equal(m.newest, room.newest);
  for (let n = 0; n <= 12; n++) assert.equal(densityTier(n), machineDensity(n), `tier for ${n}`);
  assert.equal(machineFamilyOf(1931), "tab");
  assert.equal(machineFamilyOf(1951), "room");
  assert.equal(machineFamilyOf(1989), "rack");
});

test("the legacy starter-only profile is unchanged by the servers option", () => {
  const span = 60 * 60 * 1000;
  const plain = runProfile("active", { start: SIM_START, maxElapsed: span });
  const off = runProfile("active", { start: SIM_START, maxElapsed: span, servers: false });
  assert.deepEqual(off.eraOrder, plain.eraOrder);
  assert.equal(off.steps, plain.steps);
  assert.equal(off.state.cash, plain.state.cash);
  assert.equal(plain.machines, undefined, "legacy result has no servers fields");
  assert.deepEqual(plain.state.facilities.servers, { tab601: 6 }, "legacy bot stops at six starters");
});

test("a machine is valued with the power, cooling and disk it needs", () => {
  const v = bundleValue(on.state, "mark1", SIM_START + on.elapsed);
  assert.ok(v, "a Mark 1 can go in");
  assert.ok(v.added > 0, "it adds R&D once it runs");
  const mark1 = PARTS.find((p) => p.id === "mark1");
  assert.ok(v.cost > mark1.cost, "the bundle costs more than the machine alone");
  const before = JSON.stringify(on.state.facilities.servers);
  bundleValue(on.state, "mark1", SIM_START + on.elapsed);
  assert.equal(JSON.stringify(on.state.facilities.servers), before, "valuing doesn't touch the save");
});

test("at Mainframes the first machine project is a startable server, power or cooling project", () => {
  const r = runProfile("active", { start: SIM_START, maxElapsed: 50 * 60 * 1000 });
  const next = nextServerResearch(r.state, SIM_START + r.elapsed);
  assert.ok(next, "there is a machine project to start");
  assert.match(next.id, /^(srv|pwr|cool|store|net)-/);
});
