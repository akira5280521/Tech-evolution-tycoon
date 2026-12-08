// Layered HQ rooms (docs/game-rules.md, Art: dynamic room fill; owner,
// Dec 7, 2026): which prop layers B2 and 1F show for the game's state.
import { test } from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import { HQ_ROOM_LAYERS } from "../../src/lib/hqLayers.js";
import { FILL_EDGES, LEVEL_HOLD, THIRDS, heldLevel, layeredRoom, roomLayers, roomSelection, selectionKey, warehouseFill } from "../../src/lib/hqFill.js";
import { supplyCap } from "../../src/lib/empire.js";

const names = (layers) => layers.map((l) => l.src.split("/").pop().replace(".png", ""));

test("B2 and 1F are layered rooms; other floors keep their single picture", () => {
  assert.equal(layeredRoom("storage"), "b2");
  assert.equal(layeredRoom("game"), "1f");
  assert.equal(layeredRoom("boost"), null);
});

test("levels follow the edges, and hold near an edge until clearly past it", () => {
  assert.equal(heldLevel(0, FILL_EDGES), 0);
  assert.equal(heldLevel(0.3, FILL_EDGES), 1);
  assert.equal(heldLevel(0.99, FILL_EDGES), 3);
  assert.equal(heldLevel(NaN, FILL_EDGES), 0);
  // sitting just over 25% doesn't flip a shown tier 0 to 1, or back
  assert.equal(heldLevel(0.25 + LEVEL_HOLD / 2, FILL_EDGES, 0), 0);
  assert.equal(heldLevel(0.25 + LEVEL_HOLD, FILL_EDGES, 0), 1);
  assert.equal(heldLevel(0.25 - LEVEL_HOLD / 2, FILL_EDGES, 1), 1);
  assert.equal(heldLevel(0.25 - LEVEL_HOLD - 0.001, FILL_EDGES, 1), 0);
  // a big jump moves several tiers at once
  assert.equal(heldLevel(0.9, FILL_EDGES, 0), 3);
  assert.equal(heldLevel(0, FILL_EDGES, 3), 0);
  assert.equal(heldLevel(0.5, THIRDS, 7), 1, "a bad held value is ignored");
});

test("warehouse fill is stock against bins, each shelf counted up to its bin", () => {
  assert.equal(warehouseFill({}), 0);
  const s = { supply: { wood: 1e30 } };
  assert.equal(warehouseFill(s), 1);
  const half = { supply: { wood: supplyCap({ supply: { wood: 1 } }, "wood") / 2 } };
  assert.ok(Math.abs(warehouseFill(half) - 0.5) < 0.01, String(warehouseFill(half)));
});

test("every B2 tier shows its fill, plus the worker, cat, hand truck and one forklift", () => {
  const tiers = [0, 1, 2, 3].map((tier) => names(roomLayers("b2", { tier })));
  for (const t of tiers) {
    for (const always of ["worker", "cat-crate", "hand-truck", "floor-pallet"]) assert.ok(t.includes(always), always);
    assert.equal(t.filter((n) => n.startsWith("forklift")).length, 1);
  }
  assert.ok(!tiers[0].some((n) => n.startsWith("shelf")), "tier 0: empty bays");
  assert.ok(tiers[1].includes("shelf-low") && tiers[1].includes("shelf-mid") && tiers[1].includes("forklift-loaded"));
  assert.ok(tiers[2].includes("shelf-top") && tiers[2].includes("cage-stock") && !tiers[2].includes("overflow"));
  assert.ok(tiers[3].includes("overflow") && tiers[3].includes("bay-floor") && tiers[3].includes("forklift-double"));
});

test("1F: the fire, moulds, firelight and lit worker swap in only while refining", () => {
  const base = { sand: 2, coils: 2, glass: 2 };
  const idle = names(roomLayers("1f", { ...base, refining: false }));
  const hot = names(roomLayers("1f", { ...base, refining: true }));
  assert.ok(idle.includes("firebox-cold") && idle.includes("worker") && !idle.includes("moulds-glow") && !idle.includes("firelight"));
  assert.ok(hot.includes("firebox-hot") && hot.includes("worker-firelit") && hot.includes("moulds-glow") && hot.includes("firelight"));
  assert.ok(!hot.includes("worker") && !hot.includes("firebox-cold"));
  for (const list of [idle, hot]) {
    assert.deepEqual(list.filter((n) => /^(sand|coils|glass)-/.test(n)).sort(), ["coils-2", "glass-2", "sand-2"]);
  }
  assert.equal(names(roomLayers("1f", { ...base, glass: 4, refining: false })).filter((n) => n === "glass-4").length, 1);
});

test("1F stock levels read sand, copper and glass against their bins", () => {
  const capOf = (k) => supplyCap({}, k);
  const sel = roomSelection("1f", { supply: { sand: capOf("sand"), copper: 0, glass: capOf("glass") * 0.6 }, refineJob: { id: "ofcopper", amount: 10, startedAt: 0, readyAt: 1 } });
  assert.deepEqual(sel, { refining: true, sand: 3, coils: 1, glass: 3 });
  assert.equal(selectionKey(sel), "coils:1,glass:3,refining:true,sand:3");
});

test("every layer's PNG exists at its listed size and sits inside the phone crop", () => {
  for (const [room, info] of Object.entries(HQ_ROOM_LAYERS)) {
    for (const l of [{ src: info.shell, x: 0, y: 76, w: 360, h: 200 }, ...info.layers]) {
      const buf = fs.readFileSync(new URL(`../../public${l.src}`, import.meta.url));
      assert.equal(buf.readUInt32BE(16), l.w, `${l.src} width`);
      assert.equal(buf.readUInt32BE(20), l.h, `${l.src} height`);
      if (l.src === info.shell) continue;
      assert.ok(l.y >= 76 && l.y + l.h <= 168, `${room} ${l.src} rows ${l.y}-${l.y + l.h}`);
      assert.ok(l.x >= 0 && l.x + l.w <= 360, `${l.src} columns`);
    }
  }
});
