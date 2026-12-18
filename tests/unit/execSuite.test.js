// 5F Executive Suite room (owner, Dec 18, 2026).
import { test } from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import { inflateSync } from "node:zlib";
import { HQ_ROOM_LAYERS, LAYERED_ROOMS, MIN_STAY_MS, boostingNow, layerFrame, layeredRoom, nextRoomView, roomLayers, roomLoop, roomSelection } from "../../src/lib/hqFill.js";

const names = (sel) => roomLayers("5f", sel).map((l) => l.src.split("/").pop().replace(".png", ""));

test("5F is a layered room on the boost floor, over the approved boardroom", () => {
  assert.equal(LAYERED_ROOMS.boost, "5f");
  assert.equal(layeredRoom("boost"), "5f");
  assert.equal(HQ_ROOM_LAYERS["5f"].shell, "/rooms/hq/4f-boardroom.png");
  for (const r of ["b2", "1f", "4f", "b1", "2f"]) assert.ok(HQ_ROOM_LAYERS[r], `${r} still there`);
});

test("boosting: boostUntil still ahead of now; display only", () => {
  assert.equal(boostingNow({}, 1000), false);
  assert.equal(boostingNow({ boostUntil: 2000 }, 1000), true);
  assert.equal(boostingNow({ boostUntil: 1000 }, 1000), false);
  assert.equal(boostingNow({ boostUntil: "x" }, 1000), false);
  const s = { boostUntil: 5000 };
  roomSelection("5f", s, null, 1000);
  assert.deepEqual(s, { boostUntil: 5000 }, "never changes the state");
});

test("idle: the lamp off and nothing moving; boost: ticker rolls, lamp lit with its pool", () => {
  assert.deepEqual(names({ boosting: 0 }), ["lamp-off"]);
  assert.deepEqual(names({ boosting: 1 }), ["ticker", "lamp-pool", "lamp-on"]);
  assert.ok(!roomLayers("5f", { boosting: 0 }).some((l) => l.frames > 1), "idle: no timer");
});

test("5F holds each look 2 s", () => {
  let v = nextRoomView("5f", {}, null, 0);
  v = nextRoomView("5f", { boostUntil: 1e9 }, v, MIN_STAY_MS - 1);
  assert.equal(v.sel.boosting, 0);
  v = nextRoomView("5f", { boostUntil: 1e9 }, v, MIN_STAY_MS);
  assert.equal(v.sel.boosting, 1);
});

test("the ticker strip: 8 frames, frame 0 the still, sequence fits the loop", () => {
  const t = HQ_ROOM_LAYERS["5f"].layers.find((l) => l.src.endsWith("/ticker.png"));
  assert.equal(t.frames, 8);
  assert.equal(t.seq[0], 0);
  assert.ok(t.seq.every((f) => f >= 0 && f < 8));
  assert.equal(roomLoop("5f") % t.seq.length, 0);
  for (let f = 0; f < 30; f++) assert.equal(layerFrame(t, f, true), 0);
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

test("every layer: size, placement, only the boardroom's colours; ticker frame 0 is the picture", () => {
  const pic = readPng(HQ_ROOM_LAYERS["5f"].shell);
  const pal = new Set();
  for (let y = 0; y < 200; y++) for (let x = 0; x < 360; x++) pal.add(pic.px(x, y).slice(0, 3).join());
  for (const l of HQ_ROOM_LAYERS["5f"].layers) {
    const im = readPng(l.src);
    assert.deepEqual([im.w, im.h], [l.w * (l.frames || 1), l.h], l.src);
    assert.ok(l.x >= 0 && l.x + l.w <= 360 && l.y >= 70 && l.y + l.h <= 168, `${l.src} inside the card rows`);
    for (let y = 0; y < im.h; y++) {
      for (let x = 0; x < im.w; x++) {
        const p = im.px(x, y);
        if (p.length === 4 && p[3] === 0) continue;
        assert.ok(pal.has(p.slice(0, 3).join()), `${l.src} ${x},${y}`);
        if (l.frames && x < l.w) assert.deepEqual(p.slice(0, 3), pic.px(l.x + x, l.y + y).slice(0, 3), `${l.src} frame 0 at ${x},${y}`);
      }
    }
  }
});
