// Museum silhouettes are one flat shape (Dec 30, 2026): deep shadows close to
// the #0D0E20 ground used to let the backdrop fill run inside a piece and
// leave holes that showed its inner lines.
import { test } from "node:test";
import assert from "node:assert/strict";
import { silhouetteMask } from "../../src/lib/silhouette.js";

const SIZE = 32;
const GROUND = [0x0d, 0x0e, 0x20];
const SHADOW = [0x0d, 0x0b, 0x1e]; // the art standard's deepest shadow
const BODY = [120, 110, 90];

// A piece: a body from 6 to 25 with a 1 px dark seam from its left edge into a
// dark 6x6 recess in the middle (a slot or vent drawn in deep shadow).
function icon() {
  const px = new Uint8ClampedArray(SIZE * SIZE * 4);
  const put = (x, y, c) => {
    const i = (y * SIZE + x) * 4;
    px[i] = c[0];
    px[i + 1] = c[1];
    px[i + 2] = c[2];
    px[i + 3] = 255;
  };
  for (let y = 0; y < SIZE; y++) for (let x = 0; x < SIZE; x++) put(x, y, GROUND);
  for (let y = 6; y <= 25; y++) for (let x = 6; x <= 25; x++) put(x, y, BODY);
  for (let y = 13; y <= 18; y++) for (let x = 13; x <= 18; x++) put(x, y, SHADOW);
  for (let x = 6; x < 13; x++) put(x, 15, SHADOW);
  return px;
}
const at = (mask, x, y) => mask[y * SIZE + x];

test("the old fill (no closing) left the shadowed recess as a hole", () => {
  const mask = silhouetteMask(icon(), SIZE, { close: 0 });
  assert.equal(at(mask, 15, 15), 0, "recess open to the backdrop");
});

test("the silhouette is one solid shape: recess and seam filled", () => {
  const mask = silhouetteMask(icon(), SIZE);
  for (let y = 6; y <= 25; y++) for (let x = 6; x <= 25; x++) assert.equal(at(mask, x, y), 1, `(${x},${y}) inside the piece`);
});

test("the backdrop around the piece stays clear", () => {
  const mask = silhouetteMask(icon(), SIZE);
  for (const [x, y] of [[0, 0], [31, 31], [2, 15], [29, 15], [15, 2], [15, 29], [4, 4]]) assert.equal(at(mask, x, y), 0, `(${x},${y}) backdrop`);
});

test("a transparent backdrop works the same", () => {
  const px = icon();
  for (let p = 0; p < SIZE * SIZE; p++) {
    const x = p % SIZE;
    const y = Math.floor(p / SIZE);
    if (x < 6 || x > 25 || y < 6 || y > 25) px[p * 4 + 3] = 0;
  }
  const mask = silhouetteMask(px, SIZE);
  assert.equal(at(mask, 15, 15), 1);
  assert.equal(at(mask, 1, 1), 0);
});
