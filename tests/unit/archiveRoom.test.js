// B1 Archives & Museum room (owner, Dec 18, 2026).
import { test } from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import { inflateSync } from "node:zlib";
import { ARCHIVE_DECADES, archiveDecade, archiveSummary, archiveWaiting, cardDecade } from "../../src/lib/archiveRoom.js";
import { HQ_ROOM_LAYERS, LAYERED_ROOMS, MIN_STAY_MS, layeredRoom, nextRoomView, roomLayers, roomLoop, roomSelection, layerFrame } from "../../src/lib/hqFill.js";
import { normalizePrefs } from "../../src/lib/gamePrefs.js";
import { HISTORY_CARDS } from "../../src/lib/history.js";

const fresh = () => ({ museum: [], biz: [], facilities: { bench: {}, servers: {}, mine: {}, cluster: {} } });

test("B1 is a layered room on the progress floor, over the approved picture", () => {
  assert.equal(LAYERED_ROOMS.progress, "b1");
  assert.equal(layeredRoom("progress"), "b1");
  assert.equal(HQ_ROOM_LAYERS.b1.shell, "/rooms/hq/1f-archives.png");
  for (const r of ["b2", "1f", "4f"]) assert.ok(HQ_ROOM_LAYERS[r], `${r} still there`);
});

test("decades: before the 1940s shares the 1930s lamp; cards go by their era's year", () => {
  assert.equal(archiveDecade(1804), 1930);
  assert.equal(archiveDecade(1971), 1970);
  assert.equal(archiveDecade(2031), 2020);
  for (const c of HISTORY_CARDS) assert.ok(ARCHIVE_DECADES.includes(cardDecade(c)), c.id);
});

test("a fresh run: almost nothing collected, no lamp lit, tier 0", () => {
  const a = archiveSummary(fresh());
  assert.ok(a.share >= 0 && a.share < 0.25);
  assert.deepEqual(a.lit, []);
  const sel = roomSelection("b1", fresh(), null, 0, { waiting: false });
  assert.equal(sel.tier, 0);
  assert.equal(sel.waiting, 0);
  for (const d of ARCHIVE_DECADES) assert.equal(sel[`d${d}`], 0);
  assert.deepEqual(roomLayers("b1", sel), [], "tier 0, nothing lit, nothing waiting: the picture alone");
});

test("history cards count toward the boxes", () => {
  const s = fresh();
  const before = archiveSummary(s).share;
  s.museum = HISTORY_CARDS.map((c) => c.id);
  assert.ok(archiveSummary(s).share > before);
  assert.equal(archiveSummary(s).cardCount, HISTORY_CARDS.length);
});

test("the boxes step with the share, the lamps follow the lit decades, the reader only while waiting", () => {
  const sel = { tier: 0, waiting: 0, ...Object.fromEntries(ARCHIVE_DECADES.map((d) => [`d${d}`, 0])) };
  const names = (s) => roomLayers("b1", s).map((l) => l.src.split("/").pop().replace(".png", ""));
  assert.deepEqual(names({ ...sel, tier: 1 }), ["boxes-1"]);
  assert.deepEqual(names({ ...sel, tier: 2 }), ["boxes-1", "boxes-2"]);
  assert.deepEqual(names({ ...sel, tier: 3 }), ["boxes-1", "boxes-2", "boxes-3"]);
  assert.deepEqual(names({ ...sel, d1950: 1, d2020: 1 }), ["lamp-2", "lamp-9"]);
  assert.deepEqual(names({ ...sel, waiting: 1 }), ["reader", "archivist"]);
});

test("waiting: an unopened found exhibit, or cards earned since Progress was opened", () => {
  const sum = { foundExhibits: ["a", "b"], cardCount: 5 };
  assert.equal(archiveWaiting(sum, { museumViewed: ["a"], archiveSeen: 5 }), true, "exhibit b is new");
  assert.equal(archiveWaiting(sum, { museumViewed: ["a", "b"], archiveSeen: 5 }), false);
  assert.equal(archiveWaiting(sum, { museumViewed: ["a", "b"], archiveSeen: 4 }), true, "a card since Progress");
  assert.equal(archiveWaiting(sum, { museumViewed: ["a", "b"], archiveSeen: null }), false, "never set: an old save isn't flagged");
  assert.equal(normalizePrefs({}).archiveSeen, null);
  assert.equal(normalizePrefs({ archiveSeen: 7.9 }).archiveSeen, 7);
  assert.equal(normalizePrefs({ archiveSeen: -1 }).archiveSeen, null);
  assert.equal(normalizePrefs({ archiveSeen: "x" }).archiveSeen, null);
});

test("B1 holds each look 2 s, like the other HQ rooms", () => {
  let v = nextRoomView("b1", fresh(), null, 0, { waiting: false });
  v = nextRoomView("b1", fresh(), v, MIN_STAY_MS - 1, { waiting: true });
  assert.equal(v.sel.waiting, 0, "too soon");
  v = nextRoomView("b1", fresh(), v, MIN_STAY_MS, { waiting: true });
  assert.equal(v.sel.waiting, 1);
});

test("the reader strip: frame 0 is the still, the sequence fits the room loop", () => {
  const reader = HQ_ROOM_LAYERS.b1.layers.find((l) => l.src.endsWith("/reader.png"));
  assert.equal(reader.frames, 3);
  assert.equal(reader.seq[0], 0);
  assert.equal(roomLoop("b1") % reader.seq.length, 0);
  assert.ok(reader.seq.every((f) => f >= 0 && f < 3));
  for (let f = 0; f < 30; f++) assert.equal(layerFrame(reader, f, true), 0);
  assert.equal(HQ_ROOM_LAYERS.b1.layers.filter((l) => l.frames).length, 1, "only the reader moves");
});

// Minimal PNG reader (8-bit RGB/RGBA), as in roomAnimations.test.js.
function readPng(src) {
  const b = fs.readFileSync(new URL(`../../public${src}`, import.meta.url));
  const w = b.readUInt32BE(16);
  const h = b.readUInt32BE(20);
  const bpp = b[25] === 6 ? 4 : b[25] === 2 ? 3 : 0;
  assert.ok(bpp, `${src}: colour type ${b[25]}`);
  const idat = [];
  for (let o = 8; o < b.length; ) {
    const len = b.readUInt32BE(o);
    if (b.toString("ascii", o + 4, o + 8) === "IDAT") idat.push(b.subarray(o + 8, o + 8 + len));
    o += 12 + len;
  }
  const raw = inflateSync(Buffer.concat(idat));
  const stride = w * bpp;
  const out = Buffer.alloc(stride * h);
  for (let y = 0; y < h; y++) {
    const f = raw[y * (stride + 1)];
    for (let x = 0; x < stride; x++) {
      const v = raw[y * (stride + 1) + 1 + x];
      const a = x >= bpp ? out[y * stride + x - bpp] : 0;
      const up = y ? out[(y - 1) * stride + x] : 0;
      const c = x >= bpp && y ? out[(y - 1) * stride + x - bpp] : 0;
      let p = 0;
      if (f === 1) p = a;
      else if (f === 2) p = up;
      else if (f === 3) p = (a + up) >> 1;
      else if (f === 4) {
        const pp = a + up - c;
        const pa = Math.abs(pp - a), pb = Math.abs(pp - up), pc = Math.abs(pp - c);
        p = pa <= pb && pa <= pc ? a : pb <= pc ? up : c;
      }
      out[y * stride + x] = (v + p) & 255;
    }
  }
  return { w, h, px: (x, y) => Array.from(out.subarray((y * w + x) * bpp, (y * w + x) * bpp + bpp)) };
}

test("every layer: its size, inside the room, and only colours from the archive picture", () => {
  const pic = readPng(HQ_ROOM_LAYERS.b1.shell);
  assert.deepEqual([pic.w, pic.h], [360, 200]);
  const pal = new Set();
  for (let y = 0; y < 200; y++) for (let x = 0; x < 360; x++) pal.add(pic.px(x, y).slice(0, 3).join());
  for (const l of HQ_ROOM_LAYERS.b1.layers) {
    const im = readPng(l.src);
    assert.deepEqual([im.w, im.h], [l.w * (l.frames || 1), l.h], l.src);
    assert.ok(l.x >= 0 && l.x + l.w <= 360 && l.y >= 76 && l.y + l.h <= 200, `${l.src} inside, tops in the phone rows`);
    for (let y = 0; y < im.h; y++) {
      for (let x = 0; x < im.w; x++) {
        const p = im.px(x, y);
        if (p.length === 4 && p[3] === 0) continue;
        assert.ok(pal.has(p.slice(0, 3).join()), `${l.src} ${x},${y}: a colour from the picture`);
      }
    }
  }
});

// Dec 31, 2026 (Andrew): the door, bookcase and filing cabinets come down to
// the HQ house scale (about 2x the 51 px archivist, as the Lobby door). The
// shell is the approved picture (scripts/art/approved/) with rows taken out
// of those three only: every other column, the cat and the floor are the
// approved picture pixel for pixel.
test("the B1 shell is the approved picture, reshaped only at the door, bookcase and cabinets", () => {
  const shell = readPng(HQ_ROOM_LAYERS.b1.shell);
  const approved = readPng("/../scripts/art/approved/1f-archives.png");
  const reshaped = [[17, 81], [84, 118], [204, 359]];
  const inside = (x) => reshaped.some(([a, b]) => x >= a && x <= b);
  let changed = 0;
  for (let y = 0; y < 200; y++) {
    for (let x = 0; x < 360; x++) {
      const same = shell.px(x, y).join() === approved.px(x, y).join();
      if (!inside(x) || y > 176) assert.ok(same, `${x},${y} should be the approved picture`);
      else if (!same) changed++;
    }
  }
  assert.ok(changed > 1000, "the three were reshaped");
});
