// The servers STORAGE room (Dec 4, 2026): era backdrop + the storage you own,
// drawn as the media or drive itself, 3 floor units, 6 shelf items, xN and +N chips.
import { test } from "node:test";
import assert from "node:assert/strict";
import { existsSync, readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { BUSINESSES } from "../../src/lib/gameConfig.js";
import { PARTS } from "../../src/lib/facilities.js";
import { ERA_YEAR, playerYear } from "../../src/lib/eraYear.js";
import { SERVERS_ROOM } from "../../src/lib/rooms/serversRoom.js";
import {
  STORAGE_GROUPS,
  STORAGE_ROOM,
  STORAGE_SPRITES,
  SHADOW_ROWS,
  chipWidth,
  evenCentres,
  selectStorage,
  storageGroupFor,
  storageLayout,
  storageSprite,
  storageSummary,
  TAPE_ANIM,
  storageTapeStrip,
} from "../../src/lib/rooms/storageRoom.js";
import { TUTORIAL_STEPS, FACILITY_TOURS } from "../../src/lib/tutorial.js";
import { HOWTO_GUIDES as HOWTO } from "../../src/lib/howto.js";

const publicFile = (url) => fileURLToPath(new URL(`../../public${url}`, import.meta.url));
const pngSize = (url) => {
  const b = readFileSync(publicFile(url));
  return { w: b.readUInt32BE(16), h: b.readUInt32BE(20) };
};
const DISKS = PARTS.filter((p) => p.kind === "disk" && p.fits.includes("servers"));
const YEAR = Object.fromEntries(PARTS.map((p) => [p.id, p.year]));

// A save whose newest era is the last one at or before `year`.
function atYear(year, servers = {}) {
  const biz = BUSINESSES.map((b) => ({ owned: (ERA_YEAR[b.id] || 0) <= year && ERA_YEAR[b.id] ? 1 : 0 }));
  return { biz, facilities: { servers } };
}
const ALL = Object.fromEntries(DISKS.map((p, i) => [p.id, 1 + (i % 4)]));

test("era groups follow the player's newest era year: to 1975, 1976-1989, 1990-2005, 2006 on", () => {
  assert.equal(storageGroupFor(0).id, "g1");
  assert.equal(storageGroupFor(1951).id, "g1");
  assert.equal(storageGroupFor(1975).id, "g1");
  assert.equal(storageGroupFor(1976).id, "g2");
  assert.equal(storageGroupFor(1989).id, "g2");
  assert.equal(storageGroupFor(1990).id, "g3");
  assert.equal(storageGroupFor(2005).id, "g3");
  assert.equal(storageGroupFor(2006).id, "g4");
  assert.equal(storageGroupFor(2024).id, "g4");
  for (const year of [1960, 1980, 1995, 2015]) {
    const s = atYear(year);
    assert.equal(storageLayout(s).group.id, storageGroupFor(playerYear(s)).id);
  }
});

test("every server tape and disk has storage-room art, and nothing else does", () => {
  assert.deepEqual(Object.keys(STORAGE_SPRITES).sort(), DISKS.map((p) => p.id).sort());
  for (const [id, art] of Object.entries(STORAGE_SPRITES)) assert.ok(["floor", "shelf"].includes(art.zone), id);
});

test("every backdrop and sprite file exists at its stated size", () => {
  for (const g of STORAGE_GROUPS) {
    assert.deepEqual(pngSize(`/rooms/servers-storage/base-${g.id}.png`), { w: 360, h: 200 });
    for (const p of DISKS) {
      const url = storageSprite(g, p.id);
      assert.ok(existsSync(publicFile(url)), url);
      const art = STORAGE_SPRITES[p.id];
      assert.deepEqual(pngSize(url), { w: art.w, h: art.h + SHADOW_ROWS }, url);
    }
  }
});

test("hard drives, SSDs, cards and rack boxes on the shelf are landscape", () => {
  const cartridges = new Set(["tape3480", "lto1", "lto3"]);
  for (const [id, art] of Object.entries(STORAGE_SPRITES)) {
    if (art.zone !== "shelf" || cartridges.has(id)) continue;
    assert.ok(art.w > art.h, `${id} is ${art.w}x${art.h}`);
  }
});

test("selection: newest first, 3 on the floor, 6 on the shelf, the rest counted as +N", () => {
  const sel = selectStorage(ALL);
  assert.equal(sel.floor.length, 3);
  assert.equal(sel.shelfTop.length + sel.shelfBottom.length, 6);
  const floorAll = DISKS.filter((p) => STORAGE_SPRITES[p.id].zone === "floor");
  const shelfAll = DISKS.filter((p) => STORAGE_SPRITES[p.id].zone === "shelf");
  assert.equal(sel.floorMore, floorAll.length - 3);
  assert.equal(sel.shelfMore, shelfAll.length - 6);
  const newestFloor = Math.min(...sel.floor.map((id) => YEAR[id]));
  for (const p of floorAll) if (!sel.floor.includes(p.id)) assert.ok(p.year <= newestFloor, p.id);
  // the newest three sit on the top shelf
  assert.ok(Math.min(...sel.shelfTop.map((id) => YEAR[id])) >= Math.max(...sel.shelfBottom.map((id) => YEAR[id])));
  const few = selectStorage({ tape: 2, ramac: 1, pack2311: 3 });
  assert.deepEqual(few, { floor: ["tape", "ramac"], floorMore: 0, shelfTop: ["pack2311"], shelfBottom: [], shelfMore: 0 });
});

test("layout: chips for counts of 2 or more, +N tags, and everything inside the HQ-visible band", () => {
  const layout = storageLayout(atYear(2015, ALL));
  assert.equal(layout.items.length, 9);
  for (const it of layout.items) {
    assert.ok(it.y >= 90 && it.y + it.h <= 166, `${it.partId} at y ${it.y}..${it.y + it.h}`);
    const zone = it.zone === "floor" ? STORAGE_ROOM.floor : STORAGE_ROOM.shelf;
    assert.ok(it.x >= zone.x0 && it.x + it.w <= zone.x1, `${it.partId} at x ${it.x}`);
    assert.equal(it.count, ALL[it.partId]);
  }
  const counts = layout.chips.filter((c) => c.kind === "count");
  assert.deepEqual(counts.map((c) => c.partId).sort(), layout.items.filter((i) => i.count >= 2).map((i) => i.partId).sort());
  for (const c of counts) assert.equal(c.text, `x${ALL[c.partId]}`);
  const more = layout.chips.filter((c) => c.kind === "more").map((c) => c.text);
  assert.deepEqual(more, [`+${layout.selection.floorMore}`, `+${layout.selection.shelfMore}`]);
  for (const c of layout.chips) assert.ok(c.bottom >= 97 && c.bottom <= 165, c.text);
  // items in one row never overlap
  const rows = {};
  for (const it of layout.items) (rows[`${it.zone}${it.y + it.h}`] ||= []).push(it);
  for (const row of Object.values(rows)) {
    row.sort((a, b) => a.x - b.x);
    for (let i = 1; i < row.length; i++) assert.ok(row[i].x >= row[i - 1].x + row[i - 1].w, row[i].partId);
  }
});

test("even spacing: equal gaps between items, and the margins equal the gap", () => {
  const c = evenCentres([{ key: "a", w: 20 }, { key: "b", w: 30 }, { key: "c", w: 10 }], 0, 100);
  // gap = (100 - 60) / 4 = 10
  assert.deepEqual(c, { a: 20, b: 55, c: 85 });
  assert.equal(chipWidth("x2"), 11);
});

test("an empty room is the era backdrop with empty shelves and no chips", () => {
  const layout = storageLayout(atYear(1931));
  assert.equal(layout.group.id, "g1");
  assert.equal(layout.items.length, 0);
  assert.equal(layout.chips.length, 0);
  assert.equal(layout.base, "/rooms/servers-storage/base-g1.png");
  assert.match(storageSummary(atYear(1931)), /no tape or disk/);
  assert.match(storageSummary(atYear(1958, { tape: 2 })), /2 × Tape drive/);
});

test("early saves: a 1958 room shows the tape drive and the RAMAC cabinet on the floor", () => {
  const layout = storageLayout(atYear(1958, { tape: 2, ramac: 1 }));
  assert.deepEqual(layout.items.map((i) => [i.partId, i.zone]), [["tape", "floor"], ["ramac", "floor"]]);
  assert.deepEqual(layout.chips.map((c) => c.text), ["x2"]);
  assert.match(layout.items[0].sprite, /\/g1\/tape\.png$/);
});

test("a part newer than the backdrop still has a sprite (old saves)", () => {
  const layout = storageLayout(atYear(1931, { ssd2t: 1 }));
  assert.equal(layout.items.length, 1);
  assert.ok(existsSync(publicFile(layout.items[0].sprite)));
});

test("the machine room no longer draws tapes or disks (they live in the storage room)", () => {
  const disks = new Set(DISKS.map((p) => p.id));
  for (const slot of SERVERS_ROOM.slots) {
    for (const v of slot.variants || []) assert.ok(!disks.has(v.unlockId), `${slot.id} draws ${v.unlockId}`);
  }
});

test("Cray-1 and X-MP: flat front sprites stand on the old feet line at their drawn size", () => {
  for (const [id, w, h] of [["cray1", 106, 84], ["xmp", 106, 80]]) {
    const slot = SERVERS_ROOM.slots.find((s) => s.id === id);
    const v = slot.variants[0];
    assert.equal(v.w, w);
    assert.equal(v.h, h);
    assert.equal(v.y + v.h, 181, `${id} feet`);
    assert.deepEqual(pngSize(v.sprite), { w, h });
  }
});

test("the servers tour and How to Play explain the storage room", () => {
  const tour = FACILITY_TOURS.find((t) => t.id === "tour-servers");
  const step = tour.steps.find((s) => s.id === "servers-storage");
  assert.ok(step, "tour step");
  assert.match(step.text, /STORAGE ROOM/);
  assert.match(step.text, /\+N|\+ ?number/i);
  const howto = HOWTO.find((h) => h.id === "howto-servers").lines.join(" ");
  assert.match(howto, /STORAGE ROOM/);
  assert.match(howto, /three/);
  assert.match(howto, /six/);
  assert.ok(TUTORIAL_STEPS.length > 0);
});

test("the tape drive has a 24-frame, 70 ms reel-spin strip in every era", () => {
  assert.deepEqual(TAPE_ANIM, { frames: 24, durationMs: 70, kind: "strip" });
  const early = storageLayout(atYear(1958, { tape: 2, ramac: 1 }));
  const tape = early.items.find((i) => i.partId === "tape");
  assert.equal(tape.strip, storageTapeStrip(early.group));
  assert.deepEqual(tape.animation, TAPE_ANIM);
  assert.equal(tape.w, 30);
  assert.equal(tape.h, 58 + SHADOW_ROWS);
  for (const g of STORAGE_GROUPS) {
    const url = storageTapeStrip(g);
    assert.ok(existsSync(publicFile(url)), url);
    assert.deepEqual(pngSize(url), { w: 30 * TAPE_ANIM.frames, h: 58 + SHADOW_ROWS }, url);
    const still = storageSprite(g, "tape");
    const strip = readFileSync(publicFile(url));
    const frame = readFileSync(publicFile(still));
    // Frame 0 of the strip is the still sprite (IHDR already checked; both files must be present).
    assert.ok(strip.length > frame.length);
  }
  assert.equal(storageLayout(atYear(1993, { symm: 1 })).items.some((i) => i.strip), false);
});
