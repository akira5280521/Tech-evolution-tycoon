// Layered HQ rooms (docs/game-rules.md, Art: dynamic room fill; owner,
// Dec 7, 2026): which prop layers B2 and 1F show for the game's state.
import { test } from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import { HQ_ROOM_LAYERS } from "../../src/lib/hqLayers.js";
import { FILL_EDGES, LEVEL_HOLD, MIN_STAY_MS, REFINE_COOL_MS, SHORT_CLEAR, THIRDS, heldLevel, layerFrame, layeredRoom, nextRoomView, refiningNow, roomLoop, machineDensity, machineFamily, machineLamps, roomLayers, roomSelection, selectionKey, warehouseFill } from "../../src/lib/hqFill.js";
import { PARTS } from "../../src/lib/facilities.js";
import { supplyCap } from "../../src/lib/empire.js";

const names = (layers) => layers.map((l) => l.src.split("/").pop().replace(".png", ""));

test("the HQ floors are layered rooms; the workbench keeps its facility room", () => {
  assert.equal(layeredRoom("storage"), "b2");
  assert.equal(layeredRoom("game"), "1f");
  assert.equal(layeredRoom("plants"), "4f");
  assert.equal(layeredRoom("progress"), "b1");
  assert.equal(layeredRoom("rd"), "2f");
  assert.equal(layeredRoom("boost"), "5f");
  assert.equal(layeredRoom("bench"), null);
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
    assert.equal(t.filter((n) => n.startsWith("forklift") && n !== "forklift-beacon").length, 1);
    assert.ok(t.filter((n) => n.startsWith("cage-stock-")).length <= 1, "one cage fill at a time");
  }
  // Each tier steps racks, cage, forklift and overflow together (Dec 17, 2026).
  assert.ok(!tiers[0].some((n) => n.startsWith("shelf") || n.startsWith("cage-stock") || n.startsWith("overflow")), "tier 0: empty");
  assert.ok(tiers[0].includes("forklift") && !tiers[0].includes("forklift-beacon"), "the lamp blinks only while loaded");
  assert.deepEqual(tiers[1].filter((n) => /^(shelf|cage-stock|overflow|forklift-)/.test(n)).sort(), ["cage-stock-1", "forklift-beacon", "forklift-loaded", "shelf-low"]);
  assert.deepEqual(tiers[2].filter((n) => /^(shelf|cage-stock|overflow|forklift-)/.test(n)).sort(), ["cage-stock-2", "forklift-beacon", "forklift-double", "overflow-small", "shelf-low", "shelf-mid"]);
  for (const n of ["shelf-low", "shelf-mid", "shelf-top", "bay-floor", "cage-stock-3", "cage-pallets", "forklift-full", "forklift-beacon", "overflow"]) assert.ok(tiers[3].includes(n), n);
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
  const sel = roomSelection("1f", { supply: { sand: capOf("sand"), copper: 0, glass: capOf("glass") * 0.6 }, refineJob: { id: "ofcopper", amount: 10, startedAt: 0, readyAt: 1e15 } }, null, 1000);
  assert.deepEqual(sel, { refining: true, sand: 3, coils: 1, glass: 3 });
  assert.equal(selectionKey(sel), "coils:1,glass:3,refining:true,sand:3");
});

test("every layer's PNG exists at its listed size and sits inside the phone crop", () => {
  for (const [room, info] of Object.entries(HQ_ROOM_LAYERS)) {
    for (const l of [{ src: info.shell, x: 0, y: 76, w: 360, h: 200 }, ...info.layers]) {
      const buf = fs.readFileSync(new URL(`../../public${l.src}`, import.meta.url));
      assert.equal(buf.readUInt32BE(16), l.w * (l.frames || 1), `${l.src} width (frames side by side)`);
      assert.equal(buf.readUInt32BE(20), l.h, `${l.src} height`);
      if (l.src === info.shell) continue;
      assert.ok(l.y >= 76 && l.y + l.h <= 168, `${room} ${l.src} rows ${l.y}-${l.y + l.h}`);
      assert.ok(l.x >= 0 && l.x + l.w <= 360, `${l.src} columns`);
    }
  }
});

const servers = (f) => ({ facilities: { servers: f, bench: {}, mine: {}, cluster: {} }, biz: [], techDone: [] });

test("4F picks its look by the newest machine's year, not its group", () => {
  assert.equal(machineFamily(0), "tab");
  assert.equal(machineFamily(1931), "tab");
  assert.equal(machineFamily(1951), "room");
  assert.equal(machineFamily(1988), "room");
  assert.equal(machineFamily(1989), "rack");
  // a 2020s supercomputer is in the "room" group but shows the rack era
  const ex = PARTS.find((p) => p.id === "crayex");
  assert.equal(ex.group, "room");
  assert.equal(roomSelection("4f", servers({ tab601: 6, crayex: 1 })).family, "rack");
  assert.equal(roomSelection("4f", servers({ tab601: 6, mark1: 1 })).family, "room");
  assert.equal(roomSelection("4f", servers({ tab601: 2 })).family, "tab");
});

test("4F density: none, one, two, a few (3-7), many (8+)", () => {
  assert.deepEqual([0, 1, 2, 3, 7, 8, 40].map(machineDensity), [0, 1, 2, 3, 3, 4, 4]);
  assert.equal(roomSelection("4f", servers({})).tier, 0);
  assert.equal(roomSelection("4f", servers({ tab601: 6, mark1: 2 })).tier, 4);
});

test("4F lamps: green while running, amber while power or cooling is short, held until clear", () => {
  assert.equal(roomSelection("4f", servers({})).led, "off");
  assert.equal(roomSelection("4f", servers({ tab601: 3 })).led, "green", "tabulators need no power and always run");
  assert.equal(roomSelection("4f", servers({ mark1: 1 })).led, "amber", "a mainframe with no generator is short");
  const fake = (made) => ({ bars: [{ id: "compute", made: 1, need: 1 }, { id: "power", made, need: 100 }, { id: "cooling", made: 200, need: 100 }] });
  const room = { n: 2, tabs: 0 };
  const lamps = (made, prev) => machineLamps(servers({}), room, prev, fake(made));
  assert.equal(lamps(99, "green"), "amber");
  assert.equal(lamps(101, "amber"), "amber", "just over the need keeps amber");
  assert.equal(lamps(100 * SHORT_CLEAR, "amber"), "green");
  assert.equal(lamps(101, "green"), "green");
});

test("every 4F family draws 1, 2, 5 and 8 machines for its tiers, each with green and amber lamps", () => {
  for (const family of ["tab", "room", "rack"]) {
    for (const [tier, units] of [[0, 0], [1, 1], [2, 2], [3, 5], [4, 8]]) {
      for (const led of ["off", "green", "amber"]) {
        const list = names(roomLayers("4f", { family, tier, led }));
        const base = list.filter((n) => n.startsWith(`${family}-`) && !/-(green|amber)$/.test(n));
        assert.equal(base.length, units, `${family} tier ${tier}`);
        assert.equal(list.filter((n) => n.endsWith(`-${led}`)).length, led === "off" ? 0 : units);
        assert.ok(list.includes("operator"));
        assert.ok(!list.some((n) => /^(tab|room|rack)-/.test(n) && !n.startsWith(`${family}-`)), "one family at a time");
      }
    }
  }
});

test("a refining batch counts only until its finish time", () => {
  assert.equal(refiningNow({}, 5), false);
  assert.equal(refiningNow({ refineJob: { readyAt: 10 } }, 5), true);
  assert.equal(refiningNow({ refineJob: { readyAt: 10 } }, 10), false, "done, waiting to be collected");
  assert.equal(refiningNow({ refineJob: { id: "x" } }, 5), true, "an old job with no readyAt still shows lit");
});

test("B2, 1F and 4F hold each look at least 2 s", () => {
  const capOf = (k) => supplyCap({}, k);
  const empty = { supply: {} };
  const full = { supply: { wood: 1e30, paper: 1e30 } };
  let v = nextRoomView("b2", empty, null, 0);
  assert.equal(v.sel.tier, 0);
  v = nextRoomView("b2", full, v, MIN_STAY_MS - 1);
  assert.equal(v.sel.tier, 0, "too soon: the empty room stays");
  v = nextRoomView("b2", full, v, MIN_STAY_MS);
  assert.equal(v.sel.tier, 3);
  const same = nextRoomView("b2", full, v, MIN_STAY_MS + 250);
  assert.equal(same, v, "nothing changed: same view object");
  // a bin bobbing round an edge inside the hold and the 3% band never flips
  const near = (r) => ({ supply: { wood: capOf("wood") * r } });
  let w = nextRoomView("b2", near(0.26), null, 0);
  for (let t = 0; t < 20_000; t += 250) w = nextRoomView("b2", near(t % 500 ? 0.24 : 0.27), w, t);
  assert.equal(w.sel.tier, 1);
  // 4F is held too (owner, Dec 17, 2026; it changed at once before)
  const four = nextRoomView("4f", servers({}), null, 0);
  assert.equal(nextRoomView("4f", servers({}), four, 10), four);
  const one = servers({ tab601: 1 });
  assert.equal(nextRoomView("4f", one, four, MIN_STAY_MS - 1).sel.tier, 0, "too soon: the empty room stays");
  assert.equal(nextRoomView("4f", one, four, MIN_STAY_MS).sel.tier, 1);
});

test("1F stays lit 1.5 s after a batch, so back-to-back batches never go cold", () => {
  const job = (readyAt) => ({ supply: {}, refineJob: { id: "ofcopper", amount: 1, startedAt: 0, readyAt } });
  let v = nextRoomView("1f", job(10_000), null, 0);
  assert.equal(v.sel.refining, true);
  v = nextRoomView("1f", job(10_000), v, 9_750);
  // batch ends; the next starts 1 s later: the fire never goes out
  v = nextRoomView("1f", { supply: {} }, v, 10_250);
  assert.equal(v.sel.refining, true);
  v = nextRoomView("1f", job(20_000), v, 11_000);
  assert.equal(v.sel.refining, true);
  // and a real stop goes cold once the cool-down (and the 2 s stay) pass
  v = nextRoomView("1f", job(20_000), v, 19_750);
  v = nextRoomView("1f", { supply: {} }, v, 20_100);
  assert.equal(v.sel.refining, true, "still inside the cool-down");
  v = nextRoomView("1f", { supply: {} }, v, 19_750 + REFINE_COOL_MS + 1);
  assert.equal(v.sel.refining, false);
});

test("strip layers: frame 0 is the still, sequences stay in range, one loop fits all", () => {
  for (const room of ["b2", "1f"]) {
    const strips = HQ_ROOM_LAYERS[room].layers.filter((l) => l.frames);
    assert.ok(strips.length >= 3, `${room} has moving layers`);
    const loop = roomLoop(room);
    for (const l of strips) {
      assert.ok(l.frames >= 2 && l.seq.length > 0, l.src);
      assert.equal(l.seq[0], 0, `${l.src} starts on the still`);
      assert.ok(l.seq.every((f) => Number.isInteger(f) && f >= 0 && f < l.frames), `${l.src} seq in range`);
      assert.equal(loop % l.seq.length, 0, `${l.src} divides the room loop`);
      assert.equal(layerFrame(l, 12345, true), 0, "reduced motion holds frame 0");
      assert.ok(new Set(l.seq).size > 1, `${l.src} actually moves`);
    }
  }
  assert.equal(layerFrame({ src: "x" }, 5), 0, "a still layer");
  // B2: the lamp only shows with a load; 1F: everything that moves needs a batch
  const beacon = HQ_ROOM_LAYERS.b2.layers.find((l) => l.src.endsWith("forklift-beacon.png"));
  assert.deepEqual(beacon.tiers, [1, 2, 3]);
  for (const l of HQ_ROOM_LAYERS["1f"].layers.filter((x) => x.frames)) assert.equal(l.state?.refining, true, l.src);
});

test("4F motion: green and amber lamps are strips, the dark machines and cables are still", () => {
  const four = HQ_ROOM_LAYERS["4f"].layers;
  const loop = roomLoop("4f");
  for (const l of four) {
    const led = l.state?.led;
    if (led === "green" || led === "amber") {
      assert.equal(l.frames, led === "green" ? 4 : 2, l.src);
      assert.equal(l.seq[0], 0, `${l.src} starts on the still`);
      assert.ok(l.seq.every((f) => Number.isInteger(f) && f >= 0 && f < l.frames), `${l.src} seq in range`);
      assert.ok(new Set(l.seq).size > 1, `${l.src} moves`);
      assert.equal(loop % l.seq.length, 0, `${l.src} divides the room loop`);
      // amber pulses about every 1.7 s on the 70 ms room clock
      if (led === "amber") assert.equal(l.seq.length * 70, 1680);
      assert.equal(layerFrame(l, 7, true), 0, "reduced motion holds frame 0");
    } else if (l.src.endsWith("/cat/cat-sit-blink-strip.png")) {
      // the sitting cat (roomCast.js 0.5x rule, Dec 23, 2026) blinks on the lobby cat's timing
      assert.equal(l.frames, 2);
      assert.equal(l.seq[0], 0, "starts on the still");
      assert.ok(l.seq.every((f) => f === 0 || f === 1));
      assert.equal(l.seq.length, 120);
      assert.equal(loop % l.seq.length, 0, "divides the room loop");
      assert.equal(layerFrame(l, 7, true), 0, "reduced motion holds frame 0");
    } else {
      assert.ok(!l.frames, `${l.src} is still`);
    }
  }
  // lamps off: only the cat blinks; the machines start no motion
  for (const family of ["tab", "room", "rack"]) {
    for (const tier of [0, 1, 4]) {
      assert.deepEqual(roomLayers("4f", { family, tier, led: "off" }).filter((l) => l.frames > 1).map((l) => l.src),
        ["/rooms/hq/cat/cat-sit-blink-strip.png"], `${family} ${tier} off: only the cat blinks`);
    }
    assert.ok(roomLayers("4f", { family, tier: 4, led: "green" }).some((l) => l.frames > 1), `${family} green moves`);
  }
});

// Dec 31, 2026 (Andrew): 1F embers rise while refining and B2 has a turning
// wall beacon, both added by scripts/art/room_motion.py (it only inserts
// lines, so the Dec 23 cat edits stay).
test("1F embers and the B2 wall beacon: strips that start on the still and hold it under reduced motion", () => {
  const embers = HQ_ROOM_LAYERS["1f"].layers.find((l) => l.src.endsWith("/1f/embers.png"));
  const beacon = HQ_ROOM_LAYERS.b2.layers.find((l) => l.src.endsWith("/b2/wall-beacon.png"));
  assert.deepEqual(embers.state, { refining: true });
  assert.deepEqual(beacon.tiers, [0, 1, 2, 3]);
  const list = HQ_ROOM_LAYERS["1f"].layers.map((l) => l.src.split("/").pop());
  assert.equal(list.indexOf("embers.png"), list.indexOf("firebox-hot.png") + 1, "over the flames, under the worker");
  for (const [room, l] of [["1f", embers], ["b2", beacon]]) {
    assert.equal(l.frames, 4);
    assert.equal(l.seq[0], 0);
    assert.equal(roomLoop(room) % l.seq.length, 0, `${l.src} divides the room loop`);
    for (let f = 0; f < 100; f++) assert.equal(layerFrame(l, f, true), 0);
  }
  // the cats edited by hand on Dec 23 are still there
  assert.ok(HQ_ROOM_LAYERS["4f"].layers.some((l) => l.src.endsWith("/cat/cat-sit-blink-strip.png")));
  assert.ok(HQ_ROOM_LAYERS.b2.layers.some((l) => l.src.endsWith("/b2/cat-crate.png")));
});
