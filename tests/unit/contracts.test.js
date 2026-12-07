// Contracts that take older materials from the warehouse (HQ slice 2, owner,
// Dec 7, 2026): early resources stay useful in later decades.
import { test } from "node:test";
import assert from "node:assert/strict";
import { BUSINESSES, SUPPLY_KEYS, indexOfBusiness } from "../../src/lib/gameConfig.js";
import { CONTRACTS, acceptContract, contractMaterials, finishContract, materialsReady, offerNextContract, readContract, tickContracts } from "../../src/lib/contracts.js";

const NEW = ["airline", "bankpcs", "y2k", "renderfarm"];
const upTo = (id) => {
  const last = BUSINESSES.findIndex((b) => b.id === id);
  return BUSINESSES.map((b, i) => ({ id: b.id, owned: i <= last ? 5 : 0 }));
};
const early = ["census", "codebreak", "ballistics"];

test("the new contracts come after the first three, in history's order, each in a later era", () => {
  assert.deepEqual(CONTRACTS.map((c) => c.id), [...early, ...NEW]);
  const at = CONTRACTS.map((c) => indexOfBusiness(c.era));
  assert.ok(at.every((i) => i >= 0));
  assert.deepEqual([...at].sort((a, b) => a - b), at);
});

test("each new contract asks for materials made in earlier eras, with the agreed pay", () => {
  for (const c of CONTRACTS.filter((row) => NEW.includes(row.id))) {
    assert.ok(c.materials?.length, c.id);
    for (const m of c.materials) {
      assert.ok(SUPPLY_KEYS.includes(m.key), `${c.id} ${m.key}`);
      const maker = BUSINESSES.findIndex((b) => b.makes?.[m.key]);
      assert.ok(maker >= 0 && maker < indexOfBusiness(c.era), `${c.id}: ${m.key} is an older material`);
      assert.ok(m.amount > 0 && m.amount <= 1000, `${c.id} ${m.key}`);
      assert.notEqual(m.key, "paper", "paper: looms and punch cards use every sheet");
    }
    assert.ok(c.reward.tokens >= 2 && c.reward.tokens <= 4, c.id);
    assert.ok(c.reward.cash >= 120 && c.reward.cash <= 300, c.id);
  }
});

function runningAirline(supply) {
  const s = { biz: upTo("mainframes"), contractsDone: [...early], supply, tokens: 0 };
  offerNextContract(s, 1000);
  assert.equal(s.contract.id, "airline");
  acceptContract(s, 1000);
  s.contract = { ...s.contract, progress: 150 };
  return s;
}

test("materials are not taken on accept, and the contract waits for them (the clock stops)", () => {
  const s = runningAirline({ copper: 100, glass: 500 });
  assert.equal(s.supply.copper, 100);
  assert.equal(materialsReady(s, CONTRACTS.find((c) => c.id === "airline")), false);
  // Long past the 10-minute deadline: still waiting, not failed.
  const notes = tickContracts(s, 1000 + 60 * 60e3);
  assert.deepEqual(notes, []);
  assert.equal(readContract(s.contract).status, "active");
  assert.equal(finishContract(s), null);
  assert.equal(s.supply.copper, 100);
});

test("handed in once the shelves hold enough: materials taken, tokens paid, done", () => {
  const s = runningAirline({ copper: 450, glass: 200, wood: 9 });
  const notes = tickContracts(s, 2000);
  assert.equal(notes[0]?.type, "contract-done");
  const spec = finishContract(s);
  assert.equal(spec.id, "airline");
  assert.deepEqual(s.supply, { copper: 50, glass: 0, wood: 9 });
  assert.equal(s.tokens, 3);
  assert.ok(s.contractsDone.includes("airline"));
});

test("runs not done by the deadline: fails, and nothing is taken", () => {
  const s = runningAirline({ copper: 999, glass: 999 });
  s.contract = { ...s.contract, progress: 10 };
  const notes = tickContracts(s, 1000 + 11 * 60e3);
  assert.equal(notes[0]?.type, "contract-fail");
  assert.equal(s.supply.copper, 999);
});

test("what the card lists: each material with what the warehouse holds", () => {
  const spec = CONTRACTS.find((c) => c.id === "bankpcs");
  assert.deepEqual(contractMaterials({ supply: { glass: 12.7 } }, spec).map((m) => [m.key, m.amount, m.have]), [["glass", 300, 12], ["copper", 200, 0], ["wood", 200, 0]]);
  assert.deepEqual(contractMaterials({}, CONTRACTS[0]), []);
});

test("an old save that finished the first three is offered the airline next, once Mainframes is reached", () => {
  const before = { biz: upTo("tubes"), contractsDone: [...early] };
  assert.equal(offerNextContract(before, 0), false);
  const after = { biz: upTo("homepc"), contractsDone: [...early] };
  offerNextContract(after, 0);
  assert.equal(after.contract.id, "airline");
});
