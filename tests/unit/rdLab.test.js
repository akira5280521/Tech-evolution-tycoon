// 2F R&D Lab room (owner, Dec 18, 2026).
import { test } from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import { inflateSync } from "node:zlib";
import { HQ_ROOM_LAYERS, LAYERED_ROOMS, MIN_STAY_MS, layerFrame, layeredRoom, nextRoomView, researchRunning, researchShare, roomLayers, roomLoop, roomSelection } from "../../src/lib/hqFill.js";
import { RESEARCH } from "../../src/lib/research.js";

const TECH = RESEARCH.filter((r) => !r.soon).map((r) => r.id);
const job = { id: TECH[0], progressMs: 0, durationMs: 1000 };
const names = (sel) => roomLayers("2f", sel).map((l) => l.src.split("/").pop().replace(".png", ""));

test("2F is a layered room on the R&D floor, over the approved picture", () => {
  assert.equal(LAYERED_ROOMS.rd, "2f");
  assert.equal(layeredRoom("rd"), "2f");
  assert.equal(HQ_ROOM_LAYERS["2f"].shell, "/rooms/hq/3f-rd-lab.png");
  for (const r of ["b2", "1f", "4f", "b1"]) assert.ok(HQ_ROOM_LAYERS[r], `${r} still there`);
});

test("tiers count tech research only, in quarters", () => {
  assert.equal(researchShare({}), 0);
  assert.equal(researchShare({ techDone: ["not-a-tech", "specialty:x"] }), 0, "only tech research counts");
  assert.equal(researchShare({ techDone: TECH }), 1);
  const at = (share) => ({ techDone: TECH.slice(0, Math.round(TECH.length * share)) });
  assert.equal(roomSelection("2f", at(0.1)).tier, 0);
  assert.equal(roomSelection("2f", at(0.3)).tier, 1);
  assert.equal(roomSelection("2f", at(0.6)).tier, 2);
  assert.equal(roomSelection("2f", at(0.9)).tier, 3);
});

test("running: a tech job (either slot) that hasn't finished; idle otherwise", () => {
  assert.equal(researchRunning({}), false);
  assert.equal(researchRunning({ techJob: job }), true);
  assert.equal(researchRunning({ techJob2: job }), true);
  assert.equal(researchRunning({ techJob: { ...job, progressMs: 1000 } }), false, "done, waiting to finish");
});

test("what shows: tier props step up; scopes, lit lamp and scientist only while running", () => {
  assert.deepEqual(names({ tier: 0, running: 0 }), [], "tier 0 idle: the picture alone");
  // Dec 31, 2026: the terminal types while research runs
  assert.deepEqual(names({ tier: 0, running: 1 }), ["scope-1", "scope-2", "crt", "scientist"]);
  assert.deepEqual(names({ tier: 1, running: 0 }), ["multimeter", "lamp-off"]);
  assert.deepEqual(names({ tier: 1, running: 1 }), ["multimeter", "lamp-on", "scope-1", "scope-2", "crt", "scientist"]);
  assert.deepEqual(names({ tier: 2, running: 0 }), ["cabinet", "breadboard", "multimeter", "lamp-off"]);
  assert.deepEqual(names({ tier: 3, running: 0 }), ["shelf", "crates", "cabinet", "breadboard", "multimeter", "lamp-off"]);
  for (const t of [0, 1, 2, 3]) assert.ok(!roomLayers("2f", { tier: t, running: 0 }).some((l) => l.frames > 1), "idle: nothing moves, no timer");
});

test("2F holds each look 2 s", () => {
  let v = nextRoomView("2f", {}, null, 0);
  v = nextRoomView("2f", { techJob: job }, v, MIN_STAY_MS - 1);
  assert.equal(v.sel.running, 0);
  v = nextRoomView("2f", { techJob: job }, v, MIN_STAY_MS);
  assert.equal(v.sel.running, 1);
});

test("strips: frame 0 the still, sequences in range, one loop fits all", () => {
  const strips = HQ_ROOM_LAYERS["2f"].layers.filter((l) => l.frames);
  assert.deepEqual(strips.map((l) => l.src.split("/").pop()), ["scope-1.png", "scope-2.png", "crt.png", "scientist.png"]);
  const crt = strips.find((l) => l.src.endsWith("/crt.png"));
  assert.deepEqual(crt.state, { running: 1 }, "the terminal types only while research runs");
  const shell = readPng(HQ_ROOM_LAYERS["2f"].shell), im = readPng(crt.src);
  for (let y = 0; y < crt.h; y++) for (let x = 0; x < crt.w; x++) {
    assert.deepEqual(im.px(x, y).slice(0, 3), shell.px(crt.x + x, crt.y + y).slice(0, 3), `crt frame 0 is the picture at ${x},${y}`);
  }
  const loop = roomLoop("2f");
  for (const l of strips) {
    assert.equal(l.seq[0], 0);
    assert.ok(l.seq.every((f) => f >= 0 && f < l.frames));
    assert.equal(loop % l.seq.length, 0);
    for (let f = 0; f < 40; f++) assert.equal(layerFrame(l, f, true), 0);
  }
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

test("every layer: its size, inside the room, tops in the phone rows, only the lab picture's colours", () => {
  const pic = readPng(HQ_ROOM_LAYERS["2f"].shell);
  assert.deepEqual([pic.w, pic.h], [360, 200]);
  const pal = new Set();
  for (let y = 0; y < 200; y++) for (let x = 0; x < 360; x++) pal.add(pic.px(x, y).slice(0, 3).join());
  for (const l of HQ_ROOM_LAYERS["2f"].layers) {
    const im = readPng(l.src);
    assert.deepEqual([im.w, im.h], [l.w * (l.frames || 1), l.h], l.src);
    assert.ok(l.x >= 0 && l.x + l.w <= 360 && l.y >= 76 && l.y + l.h <= 200, `${l.src} placement`);
    for (let y = 0; y < im.h; y++) {
      for (let x = 0; x < im.w; x++) {
        const p = im.px(x, y);
        if (p.length === 4 && p[3] === 0) continue;
        assert.ok(pal.has(p.slice(0, 3).join()), `${l.src} ${x},${y}`);
      }
    }
  }
});

// Dec 31, 2026 (Andrew): the door comes down to the house scale (82 -> 65 px
// next to the 49 px scientist). Only the door's columns change; the rest of
// the shell, the cat and the floor are the approved picture pixel for pixel.
test("the 2F shell is the approved picture with only the door reshaped", () => {
  const shell = readPng(HQ_ROOM_LAYERS["2f"].shell);
  const approved = readPng("/../scripts/art/approved/3f-rd-lab.png");
  let changed = 0;
  for (let y = 0; y < 200; y++) {
    for (let x = 0; x < 360; x++) {
      const same = shell.px(x, y).join() === approved.px(x, y).join();
      if (x < 18 || x > 57 || y > 140) assert.ok(same, `${x},${y} should be the approved picture`);
      else if (!same) changed++;
    }
  }
  assert.ok(changed > 300, "the door was reshaped");
  // The door's top edge (its darkest frame row) sits 17 rows lower: 65 px.
  const doorTop = (pic) => { for (let y = 40; y < 140; y++) if (pic.px(22, y).join() === "163,121,81") return y; return -1; };
  assert.equal(doorTop(approved), 59);
  assert.equal(doorTop(shell), 76);
});
