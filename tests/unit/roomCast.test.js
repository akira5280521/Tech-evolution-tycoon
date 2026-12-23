// One cat size in every room (Andrew, Dec 22, 2026): a sitting cat is half a
// standing figure (25 px), feet on the room's floor line, the same hand-drawn
// sprite everywhere. Checked on the real pictures and layers.
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { inflateSync } from "node:zlib";
import { CAT_LIE, CAT_SIT, CAT_SPRITES, ROOM_CATS, STANDING_FIGURE_H, catBox, catHatAt } from "../../src/lib/roomCast.js";
import { LOBBY_CAT_HAT_POS, LOBBY_CAT_HAT_SIZE } from "../../src/lib/seasonal.js";
import { BENCH_ROOM } from "../../src/lib/rooms/benchSlots.js";

// PNG reader: 8-bit RGB or RGBA, not interlaced.
function readPng(path) {
  const b = readFileSync(new URL(`../../public${path}`, import.meta.url));
  const w = b.readUInt32BE(16);
  const h = b.readUInt32BE(20);
  assert.equal(b[24], 8, `${path}: 8-bit`);
  const bpp = { 2: 3, 6: 4 }[b[25]];
  assert.ok(bpp, `${path}: RGB or RGBA`);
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
        const pa = Math.abs(pp - a);
        const pb = Math.abs(pp - up);
        const pc = Math.abs(pp - c);
        p = pa <= pb && pa <= pc ? a : pb <= pc ? up : c;
      }
      out[y * stride + x] = (v + p) & 255;
    }
  }
  const px = (x, y) => {
    const i = (y * w + x) * bpp;
    return [out[i], out[i + 1], out[i + 2], bpp === 4 ? out[i + 3] : 255];
  };
  return { w, h, px };
}

// Every opaque pixel of the sprite is in the picture at the box.
function drawnAt(pic, sprite, box) {
  let opaque = 0;
  for (let y = 0; y < sprite.h; y++) {
    for (let x = 0; x < sprite.w; x++) {
      const s = sprite.px(x, y);
      if (s[3] === 0) continue;
      opaque += 1;
      const p = pic.px(box.x + x, box.y + y);
      if (p[0] !== s[0] || p[1] !== s[1] || p[2] !== s[2]) return `differs at ${box.x + x},${box.y + y}`;
    }
  }
  return opaque > 20 ? "" : "sprite nearly empty";
}

test("the rule: a sitting cat is half a standing figure, 25 px; lying is the same drawing scale", () => {
  assert.equal(CAT_SIT.h, STANDING_FIGURE_H / 2);
  assert.equal(CAT_SIT.h, 25);
  const sit = readPng(CAT_SPRITES.sit);
  const lie = readPng(CAT_SPRITES.lie);
  assert.deepEqual([sit.w, sit.h], [CAT_SIT.w, CAT_SIT.h]);
  assert.deepEqual([lie.w, lie.h], [CAT_LIE.w, CAT_LIE.h]);
  // The sprite fills its box: ears on the top row, paws on the bottom row.
  for (const s of [sit, lie]) {
    const rows = [0, s.h - 1].map((y) => Array.from({ length: s.w }, (_, x) => s.px(x, y)[3]).some((a) => a > 0));
    assert.deepEqual(rows, [true, true]);
  }
});

test("every room's cat is the shared sprite, at its spot, feet on the floor line", () => {
  const sprites = { sit: readPng(CAT_SPRITES.sit), lie: readPng(CAT_SPRITES.lie) };
  for (const [id, spot] of Object.entries(ROOM_CATS)) {
    const box = catBox(spot);
    assert.equal(box.y + box.h - 1, spot.feet, `${id}: feet row`);
    if (spot.layer === "bench") {
      const slot = BENCH_ROOM.slots.find((s) => s.id === "cat");
      const want = spot.pose === "lie" ? "/rooms/bench/sprites/cat-start.png" : "/rooms/bench/sprites/cat.png";
      const v = slot.variants.filter((vv) => vv.sprite === want);
      assert.ok(v.length > 0, `${id}: bench variant`);
      for (const vv of v) assert.deepEqual([vv.x, vv.y, vv.w, vv.h], [box.x, box.y, box.w, box.h], `${id}: bench box`);
      const drawn = readPng(want);
      assert.equal(drawnAt({ px: (x, y) => drawn.px(x - box.x, y - box.y) }, sprites[spot.pose], box), "", `${id}: bench sprite is the shared cat`);
      continue;
    }
    const pic = readPng(spot.src);
    assert.equal(drawnAt(pic, sprites[spot.pose], box), "", `${id}: the shared cat is drawn at ${box.x},${box.y}`);
  }
});

test("the Santa hats sit on the new heads: Lobby layer spots, and the 2F and B1 overlays", () => {
  const hat = readPng(CAT_SPRITES.hat);
  const lobbyHat = readPng("/rooms/hq/xmas/xmas-lobby-cat-hat.png");
  assert.deepEqual([LOBBY_CAT_HAT_SIZE.w, LOBBY_CAT_HAT_SIZE.h], [hat.w, hat.h]);
  assert.deepEqual([lobbyHat.w, lobbyHat.h], [hat.w, hat.h]);
  for (const [decade, pos] of Object.entries(LOBBY_CAT_HAT_POS)) {
    const at = catHatAt(ROOM_CATS[`lobby-${decade}s`]);
    assert.deepEqual([pos.x, pos.y], [at.x, at.y], `${decade}s hat`);
  }
  for (const room of ["b1", "2f"]) {
    for (const f of "abcd") {
      const over = readPng(`/rooms/hq/xmas/xmas-${room}-${f}.png`);
      const at = catHatAt(ROOM_CATS[room]);
      assert.equal(drawnAt(over, hat, { ...at, w: hat.w, h: hat.h }), "", `${room}-${f}: hat on the cat`);
    }
  }
});
