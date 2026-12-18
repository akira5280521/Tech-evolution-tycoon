// Locked-look speck removal (Dec 17, 2026): tiny detached bits in the keyed-out
// shape turned into loose warm/cool rim specks (off the rounded corners of the
// Machine room 1980 icon, lower right of R&D TECH). dropSpecks removes them
// before the rim is drawn and keeps rows of small pieces such as chip pins.
import { test } from "node:test";
import assert from "node:assert/strict";
import { dropSpecks, RIM_MIN_PIECE } from "../../src/lib/silhouette.js";

const N = 32;
function grid() {
  return new Uint8Array(N * N);
}
function rect(s, x0, y0, x1, y1) {
  for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) s[y * N + x] = 1;
}
function count(s) {
  return s.reduce((a, b) => a + b, 0);
}

test("dropSpecks removes tiny detached bits off the corners of a body", () => {
  const s = grid();
  rect(s, 6, 6, 25, 25);
  const body = count(s);
  // 2-3 px bits just off three corners, like the Machine room 1980 icon.
  s[4 * N + 4] = 1;
  s[5 * N + 4] = 1;
  s[27 * N + 27] = 1;
  s[28 * N + 26] = 1;
  s[28 * N + 27] = 1;
  s[27 * N + 4] = 1;
  const out = dropSpecks(s, N);
  assert.equal(out, s, "works in place");
  assert.equal(count(s), body);
  for (const [x, y] of [[4, 4], [4, 5], [27, 27], [26, 28], [27, 28], [4, 27]]) assert.equal(s[y * N + x], 0);
});

test("dropSpecks keeps a row of small detached pieces (chip pins) and larger detached parts", () => {
  const s = grid();
  rect(s, 4, 4, 27, 20);
  for (let x = 6; x <= 26; x += 3) s[23 * N + x] = 1; // pin row, 1 px each
  rect(s, 29, 8, 29, 17); // detached 10 px outline strip on the right
  const before = Uint8Array.from(s);
  dropSpecks(s, N);
  assert.deepEqual(Array.from(s), Array.from(before));
});

test("dropSpecks never drops the largest piece and is deterministic", () => {
  const s = grid();
  s[10 * N + 10] = 1;
  s[10 * N + 11] = 1; // a lone 2 px shape: the largest piece stays
  dropSpecks(s, N);
  assert.equal(count(s), 2);
  const a = grid();
  rect(a, 5, 5, 20, 20);
  a[2 * N + 2] = 1;
  a[25 * N + 25] = 1;
  const b = Uint8Array.from(a);
  dropSpecks(a, N);
  dropSpecks(b, N);
  assert.deepEqual(Array.from(a), Array.from(b));
  assert.equal(a[2 * N + 2], 0);
  assert.equal(a[25 * N + 25], 0);
  assert.equal(RIM_MIN_PIECE, 4);
});

test("dropSpecks treats diagonal neighbours as connected (8-connected)", () => {
  const s = grid();
  rect(s, 5, 5, 20, 20);
  s[21 * N + 21] = 1; // touches the body corner diagonally
  dropSpecks(s, N);
  assert.equal(s[21 * N + 21], 1);
});
