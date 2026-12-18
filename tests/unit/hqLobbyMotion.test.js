// HQ lobby motion (owner, Dec 18, 2026): strips over each decade's lobby.
import { test } from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import { inflateSync } from "node:zlib";
import { LOBBY_DECADES } from "../../src/lib/hqLobby.js";
import { LOBBY_LOOP, LOBBY_MOTION, LOBBY_SEQ, lobbyFrame, lobbyMotionLayers } from "../../src/lib/hqLobbyMotion.js";

const pngSize = (src) => {
  const buf = fs.readFileSync(new URL(`../../public${src}`, import.meta.url));
  return [buf.readUInt32BE(16), buf.readUInt32BE(20)];
};

test("every decade has its layers; 30 strips in all, as approved", () => {
  assert.deepEqual(Object.keys(LOBBY_MOTION).map(Number), LOBBY_DECADES);
  const all = LOBBY_DECADES.flatMap((d) => lobbyMotionLayers(d));
  assert.equal(all.length, 30);
  for (const d of LOBBY_DECADES) assert.ok(lobbyMotionLayers(d).some((l) => l.name === "cat"), `${d} cat blinks`);
  // doors: still in the 1930s, 1940s, 1960s (owner) and the solid 1970s door
  for (const d of [1930, 1940, 1960, 1970]) assert.ok(!lobbyMotionLayers(d).some((l) => l.name === "door"), `${d} door still`);
  for (const d of [1950, 1980, 1990, 2000, 2010, 2020]) assert.ok(lobbyMotionLayers(d).some((l) => l.name === "door"), `${d} door light`);
  // clocks only where the picture has one
  assert.deepEqual(LOBBY_DECADES.filter((d) => lobbyMotionLayers(d).some((l) => l.name === "clock")), [1940, 1950]);
});

test("each strip matches its size, sits in the picture and inside the rows shown at rest", () => {
  for (const d of LOBBY_DECADES) {
    for (const l of lobbyMotionLayers(d)) {
      assert.deepEqual(pngSize(l.src), [l.w * l.frames, l.h], l.src);
      assert.ok(l.x >= 0 && l.x + l.w <= 360, `${l.src} inside 360`);
      assert.ok(l.y >= 40 && l.y + l.h <= 240, `${l.src} inside rows 40-239 (shown at rest and open)`);
    }
  }
});

test("sequences start on the still, stay in range and divide the loop", () => {
  for (const [kind, seq] of Object.entries(LOBBY_SEQ)) {
    assert.equal(seq[0], 0, `${kind} starts on frame 0`);
    assert.equal(LOBBY_LOOP % seq.length, 0, `${kind} divides the loop`);
    assert.ok(new Set(seq).size > 1, `${kind} moves`);
  }
  for (const d of LOBBY_DECADES) {
    for (const l of lobbyMotionLayers(d)) {
      const seq = LOBBY_SEQ[l.seq];
      assert.ok(seq.every((f) => f >= 0 && f < l.frames), `${l.src} seq in range`);
      assert.equal(lobbyFrame(l, 0), 0);
      for (let f = 0; f < LOBBY_LOOP; f++) assert.equal(lobbyFrame(l, f, true), 0, "reduced motion holds frame 0");
    }
  }
  assert.equal(lobbyFrame({ seq: "nope", frames: 3 }, 5), 0);
});

// Minimal PNG reader (8-bit RGB or RGBA, not interlaced), as in roomAnimations.test.js.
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
  const at = (x, y) => Array.from(out.subarray((y * w + x) * bpp, (y * w + x) * bpp + 3));
  return { w, h, at };
}

test("frame 0 of every strip is the lobby picture itself, and every frame uses only its colours", () => {
  for (const d of LOBBY_DECADES) {
    const pic = readPng(`/rooms/hq/lobby/lobby-${d}s.png`);
    assert.deepEqual([pic.w, pic.h], [360, 240]);
    const palette = new Set();
    for (let y = 0; y < 240; y++) for (let x = 0; x < 360; x++) palette.add(pic.at(x, y).join());
    for (const l of lobbyMotionLayers(d)) {
      const st = readPng(l.src);
      for (let y = 0; y < l.h; y++) {
        for (let x = 0; x < l.w; x++) {
          assert.deepEqual(st.at(x, y), pic.at(l.x + x, l.y + y), `${l.src} frame 0 at ${x},${y}`);
          for (let f = 1; f < l.frames; f++) assert.ok(palette.has(st.at(f * l.w + x, y).join()), `${l.src} frame ${f}: a colour from the picture`);
        }
      }
    }
  }
});
