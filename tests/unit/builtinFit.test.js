// The whole computers on the bench (Altair, Orchard II, Model I, Inland PC)
// take the cards, screens, disks and network parts they really could; only
// what was truly built in (case, supply, and video where they had it) is
// refused, and shown as "Included with this board".
import { test } from "node:test";
import assert from "node:assert/strict";
import { PARTS, benchIncluded, benchStock, benchTabSoon, fitPart, settleClosedParts } from "../../src/lib/facilities.js";
import { benchNotNeeded } from "../../src/lib/plantValue.js";
import { roomStatus } from "../../src/lib/roomStatus.js";
import { BUSINESSES } from "../../src/lib/gameConfig.js";

const pc = { "b-5150": 1, "c-8088": 1, "m-4164": 4 };
const fit = (counts, id) => fitPart(counts, "bench", id);
const board = (id) => PARTS.find((p) => p.id === id);

test("the Inland PC takes ISA cards in its five slots", () => {
  for (const id of ["v-mda", "v-cga", "v-herc", "v-ega", "s-adlib", "n-3c501"]) {
    assert.equal(fit(pc, id).reason, undefined, `${id} fits the Inland PC`);
  }
  // 16-bit cards still don't.
  assert.match(fit(pc, "v-vga").reason, /16-bit ISA/);
});

test("the Inland PC takes a hard disk on an ISA controller, but not IDE", () => {
  assert.equal(fit(pc, "d-st506").reason, undefined);
  const ide = PARTS.find((p) => p.kind === "drive" && p.iface === "ide");
  assert.match(fit(pc, ide.id).reason, /IDE/);
});

test("the Inland PC has no video of its own: it needs a display card", () => {
  const bare = benchStock(pc);
  assert.equal(bare.gfx, 0);
  assert.match(fit(pc, "y-5151").reason, /display card/);
  const mda = { ...pc, "v-mda": 1 };
  assert.equal(fit(mda, "y-5151").reason, undefined);
  assert.ok(benchStock(mda).perf > bare.perf);
});

test("the Inland PC's own 63.5 W supply runs short with too much in it", () => {
  const b = benchStock({ ...pc, "v-ega": 1, "d-st506": 1, "s-adlib": 1, "n-3c501": 1 });
  assert.equal(b.supply, 64);
  assert.ok(b.draw > 0);
  if (b.draw > 64) assert.ok(b.power < 1);
  else assert.equal(b.power, 1);
});

test("case and supply stay built in, shown as included rows", () => {
  for (const id of ["b-altair", "b-orchard2", "b-trs80", "b-5150"]) {
    const c = { [id]: 1 };
    assert.match(fit(c, "p-at150").reason, /own supply/, `${id} supply`);
    const k = PARTS.find((p) => p.kind === "case" && p.fits.includes("bench"));
    assert.match(fit(c, k.id).reason, /own case/, `${id} case`);
    assert.ok(benchIncluded(board(id), "psu"), `${id} shows its supply`);
    assert.ok(benchIncluded(board(id), "case"), `${id} shows its case`);
  }
  assert.ok(benchIncluded(board("b-orchard2"), "video"));
  assert.equal(benchIncluded(board("b-5150"), "video"), null);
  assert.equal(benchIncluded(board("b-z690"), "psu"), null);
});

test("the Orchard II's video is composite: TTL monitors don't plug in, it plays on a TV at no loss", () => {
  const apple = { "b-orchard2": 1, "c-6502": 1, "m-4116": 3 };
  assert.match(fit(apple, "y-5151").reason, /composite|TTL/);
  const b = benchStock(apple);
  assert.ok(b.ownScreen);
  assert.equal(b.gfx, b.cpuPerf);
  // PC cards don't fit its slots.
  assert.match(fit(apple, "v-cga").reason, /8-bit ISA/);
});

test("the Disk II and a modem still work on the Orchard II; a hard disk needs a card it doesn't have", () => {
  const apple = { "b-orchard2": 1, "c-6502": 1 };
  assert.equal(fit(apple, "r-disk2").reason, undefined);
  assert.match(fit(apple, "d-st506").reason, /ISA/);
});

test("an empty tab says COMING SOON, with how many parts later eras bring", () => {
  assert.equal(benchTabSoon(3, 9), null);
  assert.match(benchTabSoon(0, 4), /COMING SOON: 4 parts come with later eras/);
  assert.equal(benchTabSoon(0, 0), "COMING SOON");
});

test("old saves: an Inland PC with no card gets the MDA it needed, researched", () => {
  const biz = BUSINESSES.map((b, i) => ({ id: b.id, owned: i <= BUSINESSES.findIndex((x) => x.id === "workstations") ? 1 : 0 }));
  const state = { biz, techDone: ["board-5150", "cpu-8088", "mem-4164"], facilities: { bench: { ...pc } } };
  settleClosedParts(state);
  assert.equal(state.facilities.bench["v-mda"], 1);
  assert.ok(state.techDone.includes("vid-mda"));
});

test("room status memory reads in KB, never 0 B / 0 B, and says when there's no CPU", () => {
  const empty = roomStatus({ facilities: { bench: { "b-orchard2": 1 } } }, "bench").bars.find((b) => b.id === "memory");
  assert.match(empty.text, /0 KB · no CPU yet/);
  const full = roomStatus({ facilities: { bench: { "b-orchard2": 1, "c-6502": 1, "m-4116": 1 } } }, "bench").bars.find((b) => b.id === "memory");
  assert.equal(full.text, "16 KB / 16 KB");
});

test("a part that adds nothing always says why", () => {
  const state = { facilities: { bench: { ...pc, "v-cga": 1, "y-5153": 1 } } };
  for (const p of PARTS.filter((x) => x.fits.includes("bench"))) {
    const why = benchNotNeeded(p, state);
    assert.ok(why && why !== "Adds nothing right now." && why.length > 20, `${p.id}: ${why}`);
  }
  assert.match(benchNotNeeded(board("p-at150"), state), /64 W supply covers/);
});
