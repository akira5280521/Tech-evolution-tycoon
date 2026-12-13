// The small seeded mark a research row shows when it has no picture (no
// opened part icon and no research icon of its own). Pure, so node tests can
// check it.
//
// Until Dec 13, 2026 the mark stepped a power-of-two LCG and kept a cell when
// its low 3 bits were 0. Those bits repeat every 8 steps and each row is 16
// steps, so every mark came out as 1-2 lit vertical stripes. Each cell now
// hashes (id, x, y) on its own and tests the HIGH bits, so the same id always
// gives the same speckle and there are no stripes.

function mix32(n) {
  n = Math.imul(n ^ (n >>> 16), 0x7feb352d);
  n = Math.imul(n ^ (n >>> 15), 0x846ca68b);
  return (n ^ (n >>> 16)) >>> 0;
}

function seedOf(id) {
  let h = 2166136261; // FNV-1a
  const s = String(id);
  for (let i = 0; i < s.length; i++) h = Math.imul(h ^ s.charCodeAt(i), 16777619) >>> 0;
  return h;
}

export const PIXEL_MARK_SIZE = 16;

// Lit cells inside the 1 px frame: { x, y, hue, light }. About 1 in 8 cells.
export function pixelMarkCells(id) {
  const s = String(id || "");
  const seed = seedOf(s);
  const hue = 30 + ((s.charCodeAt(0) || 0) % 50);
  const cells = [];
  for (let y = 1; y < PIXEL_MARK_SIZE - 1; y++) {
    for (let x = 1; x < PIXEL_MARK_SIZE - 1; x++) {
      const n = mix32(seed ^ mix32(y * PIXEL_MARK_SIZE + x + 1));
      if (n >>> 29 !== 0) continue;
      cells.push({ x, y, hue, light: 40 + ((n >>> 8) % 30) });
    }
  }
  return cells;
}
