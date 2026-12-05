// Balance and soft-lock fixes from the 0.0.33 audit (Dec 5, 2026): parts left
// on the bench after a board swap, swap arbitrage, refinery overfill.
import { test } from "node:test";
import assert from "node:assert/strict";
import { PARTS, fitPart } from "../../src/lib/facilities.js";
import { REFINE_MS, REFINED, SUPPLY_KEYS } from "../../src/lib/gameConfig.js";
import { SWAP_FEE, finishTimedWork, materialPrice, supplyCap, swapQuote } from "../../src/lib/empire.js";

const H = 3600e3;
const BOARDS = PARTS.filter((p) => p.kind === "board" && p.fits.includes("bench"));
const of = (kind) => PARTS.filter((p) => p.kind === kind && p.fits.includes("bench"));

// Put `ids` on board `board` one by one; null if any is refused.
function build(board, ids) {
  let counts = { [board.id]: 1 };
  for (const id of ids) {
    const r = fitPart(counts, "bench", id);
    if (!r.counts) return null;
    counts = r.counts;
  }
  return counts;
}

// Every swap from a bench holding `ids` to another board: [{ from, to, before, r }].
function swaps(ids, filter = () => true) {
  const out = [];
  for (const from of BOARDS) {
    const before = build(from, ids);
    if (!before) continue;
    for (const to of BOARDS) {
      if (to === from || !filter(from, to)) continue;
      const r = fitPart(before, "bench", to.id);
      if (r.counts) out.push({ from, to, before, r });
    }
  }
  return out;
}

// --- Fix 5: what the new board can't take comes out, sold back ---

function checkKind(kind, { min = 1 } = {}) {
  let removed = 0;
  let kept = 0;
  for (const part of of(kind)) {
    for (const { before, r } of swaps([part.id]).slice(0, 60)) {
      if (!(before[part.id] > 0)) continue;
      if (r.counts[part.id] > 0) {
        kept += 1;
        continue;
      }
      removed += 1;
      assert.ok(r.refund > 0, `${part.name} is sold back`);
      assert.match(r.note || "", new RegExp(`takes out the ${part.name.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")}`));
    }
    if (removed >= min && kept >= min) break;
  }
  assert.ok(removed >= min, `some ${kind} came out on a swap (${removed})`);
  assert.ok(kept >= min, `some ${kind} stayed when the new board takes it (${kept})`);
}

test("a disk with no port on the new board comes out, sold back", () => checkKind("drive"));
test("a removable drive with no port on the new board comes out", () => checkKind("media"));
test("a network card or modem with no port on the new board comes out", () => {
  checkKind("net");
});
test("an add-in card with no slot on the new board comes out", () => checkKind("addin"));
test("a cache card comes out when the new board has no COAST or aux slot", () => checkKind("cache"));

test("the named example: an M.2 drive leaves when the board has no M.2 slot", () => {
  const z97 = BOARDS.find((b) => b.name === "Chipwright Z97 board");
  const p965 = BOARDS.find((b) => b.name === "Chipwright P965 board");
  const drive = of("drive").find((d) => d.iface === "nvme" && build(z97, [d.id]));
  const before = build(z97, [drive.id]);
  const r = fitPart(before, "bench", p965.id);
  assert.equal(r.counts[drive.id] || 0, 0);
  assert.ok(r.refund > 0);
  assert.match(r.note, /no port for it/);
});

test("a monitor with no port to plug into comes out; one that still fits stays", () => {
  let removed = 0;
  let kept = 0;
  for (const mon of of("monitor")) {
    for (const { before, r } of swaps([mon.id])) {
      if (r.counts[mon.id] > 0) kept += 1;
      else {
        removed += 1;
        assert.ok(r.refund > 0);
        assert.match(r.note || "", /no port for it/);
      }
    }
    if (removed && kept) break;
  }
  assert.ok(removed > 0 && kept > 0, `removed ${removed}, kept ${kept}`);
});

test("a second card and its bridge come out on a board that can't run two", () => {
  let checked = 0;
  for (const card of of("video").filter((c) => c.multi && c.multi !== "xdma")) {
    const bridge = of("bridge").find((b) => b.links.includes(card.multi));
    if (!bridge) continue;
    const family = card.multi === "nvlink" ? "sli" : card.multi;
    const runsTwo = (b) => (b.multi || []).includes(family);
    for (const { to, before, r } of swaps([card.id, card.id, bridge.id], (from, to) => runsTwo(from) && !runsTwo(to))) {
      if (!(before[card.id] === 2 && before[bridge.id] === 1)) continue;
      if (!(r.counts[card.id] > 0)) continue; // the card itself had no slot: covered elsewhere
      assert.equal(r.counts[card.id], 1, `${to.name} keeps one ${card.name}`);
      assert.equal(r.counts[bridge.id] || 0, 0, "the bridge goes");
      assert.match(r.note, /sells back the second/);
      assert.match(r.note, /no pair of cards to join/);
      assert.ok(r.refund > 0);
      checked += 1;
      break;
    }
    if (checked) break;
  }
  assert.ok(checked > 0, "found a pair-and-bridge swap to check");
});

test("a swap that fits everything takes nothing out", () => {
  // A drive and a monitor moved between two boards that both take them.
  let checked = 0;
  for (const drive of of("drive")) {
    for (const { before, r } of swaps([drive.id])) {
      if (!(r.counts[drive.id] > 0)) continue;
      assert.doesNotMatch(r.note || "", new RegExp(`takes out the ${drive.name.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")}`));
      assert.ok(before[drive.id] === r.counts[drive.id]);
      checked += 1;
      if (checked > 20) break;
    }
    if (checked > 20) break;
  }
  assert.ok(checked > 0);
});

// --- Fix 6: a swap there and back can never gain ---

test("every material drifts in step, so a swap's rate is the same all day", () => {
  const rateAt = (a, b, t) => materialPrice(a, t) / materialPrice(b, t);
  for (const t of [0, 1.3 * H, 2.9 * H, 4.4 * H]) {
    assert.ok(Math.abs(rateAt("filament", "copper", t) / rateAt("filament", "copper", 0) - 1) < 1e-9);
  }
});

test("no round trip between two materials comes out ahead, at any two times", () => {
  let best = 0;
  for (const a of SUPPLY_KEYS) {
    for (const b of SUPPLY_KEYS) {
      if (a === b || !(materialPrice(a, 0) > 0) || !(materialPrice(b, 0) > 0)) continue;
      const r = [];
      for (let t = 0; t < 6 * H; t += 15 * 60e3) r.push(materialPrice(a, t) / materialPrice(b, t));
      best = Math.max(best, (Math.max(...r) / Math.min(...r)) * (1 - SWAP_FEE) ** 2);
    }
  }
  assert.ok(best <= (1 - SWAP_FEE) ** 2 + 1e-9, `best round trip ${best}`);
  // The old filament <-> copper loop, run through the real swap: 10,000
  // filament out and back returns less than it started with.
  const state = { supply: { filament: 10000, copper: 0 }, biz: [], storage: { copper: 12, filament: 12 } };
  const out = swapQuote(state, "filament", "copper", 10000, 0.75 * H);
  const back = swapQuote({ ...state, supply: { filament: 0, copper: out.get } }, "copper", "filament", out.get, 3.75 * H);
  assert.ok(back.get < 10000 * 0.82, `got back ${back.get}`);
});

test("drift still moves prices about ±15% over six hours", () => {
  const p = Array.from({ length: 48 }, (_, i) => materialPrice("copper", (i * 6 * H) / 48));
  const base = (Math.max(...p) + Math.min(...p)) / 2;
  assert.ok(Math.max(...p) / base > 1.14 && Math.min(...p) / base < 0.86);
});

// --- Fix 7: a finished refinery batch stops at the bins' cap ---

test("a refinery batch that finishes into full bins does not overfill them", () => {
  const key = Object.keys(REFINED)[0];
  const state = { supply: {}, biz: [], storage: {}, refineJob: { id: key, amount: 500, startedAt: 1e12, readyAt: 1e12 + REFINE_MS } };
  const cap = supplyCap(state, key);
  state.supply = { [key]: cap - 100 };
  const notes = finishTimedWork(state, 1e12 + REFINE_MS + 1);
  assert.equal(state.supply[key], cap, "filled to the cap, not past it");
  assert.equal(state.refineJob, null);
  const note = notes.find((n) => n.type === "refined");
  assert.equal(note.amount, 100, "the toast counts what went in");
  assert.equal(state.materialsMade[key], 100);
});

test("a refinery batch with room goes in whole, and stock already over the cap is kept", () => {
  const key = Object.keys(REFINED)[0];
  const job = () => ({ id: key, amount: 50, startedAt: 1e12, readyAt: 1e12 + REFINE_MS });
  const room = { supply: { [key]: 10 }, biz: [], storage: {}, refineJob: job() };
  finishTimedWork(room, 1e12 + REFINE_MS + 1);
  assert.equal(room.supply[key], 60);
  const over = { supply: {}, biz: [], storage: {}, refineJob: job() };
  const cap = supplyCap(over, key);
  over.supply = { [key]: cap + 5 };
  finishTimedWork(over, 1e12 + REFINE_MS + 1);
  assert.equal(over.supply[key], cap + 5, "nothing stored is thrown away");
});
