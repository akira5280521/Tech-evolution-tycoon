// Museum silhouettes (T4 item 21). The part and computer icons are opaque
// pixel art on a dark backdrop, so their alpha cannot be the mask. This keys
// out the backdrop once per icon: a flood fill from the border removes pixels
// close to the corner color, and what is left is the piece's shape. The CSS
// filter (.museum-sil / .museum-shadow) then paints that shape one dark shade.
const cache = new Map();
const rimCache = new Map();
const SIZE = 96;
const TOL = 48;

// The shape of a piece on a flat backdrop, as a solid mask (1 = shape),
// from RGBA pixels. Pure, so it is unit-tested (tests/unit/silhouette.test.js).
// 1. Flood-fill from the border over pixels close to the corner colour: that
//    is the backdrop.
// 2. The deep shadows the art standard asks for (#0d0b1e) sit within a few
//    points of the #0D0E20 ground, so where they touch the edge of the shape
//    the fill ran inside and left holes that showed the piece's inner lines
//    (Museum PARTS / COMP. / PERIPH. in the 1800s, Dec 30, 2026). So the shape
//    is closed (grown, then shrunk, by `close` pixels) to seal those gaps, and
//    anything the backdrop no longer reaches from the border is filled in.
// The result is one flat shape: no inner outline gives a future piece away.
export function silhouetteMask(px, size, { tol = TOL, close = 2 } = {}) {
  const n = size * size;
  const at = (x, y) => (y * size + x) * 4;
  const corners = [at(0, 0), at(size - 1, 0), at(0, size - 1), at(size - 1, size - 1)];
  const bg = [0, 1, 2].map((k) => corners.reduce((sum, i) => sum + px[i + k], 0) / 4);
  const near = (i) => px[i + 3] < 128 || Math.abs(px[i] - bg[0]) + Math.abs(px[i + 1] - bg[1]) + Math.abs(px[i + 2] - bg[2]) < tol;
  const flood = (open) => {
    const seen = new Uint8Array(n);
    const stack = [];
    for (let k = 0; k < size; k++) stack.push(k, 0, k, size - 1, 0, k, size - 1, k);
    while (stack.length) {
      const y = stack.pop();
      const x = stack.pop();
      if (x < 0 || y < 0 || x >= size || y >= size) continue;
      const p = y * size + x;
      if (seen[p] || !open(p)) continue;
      seen[p] = 1;
      stack.push(x + 1, y, x - 1, y, x, y + 1, x, y - 1);
    }
    return seen;
  };
  const backdrop = flood((p) => near(p * 4));
  let shape = new Uint8Array(n);
  for (let p = 0; p < n; p++) shape[p] = backdrop[p] ? 0 : 1;
  // Grow by `close`, then shrink by `close` (a square neighbourhood).
  const morph = (src, grow) => {
    const out = new Uint8Array(n);
    for (let y = 0; y < size; y++) {
      for (let x = 0; x < size; x++) {
        let hit = grow ? 0 : 1;
        for (let dy = -close; dy <= close && hit === (grow ? 0 : 1); dy++) {
          for (let dx = -close; dx <= close; dx++) {
            const xx = x + dx;
            const yy = y + dy;
            const v = xx < 0 || yy < 0 || xx >= size || yy >= size ? 0 : src[yy * size + xx];
            if (grow && v) { hit = 1; break; }
            if (!grow && !v) { hit = 0; break; }
          }
        }
        out[y * size + x] = hit;
      }
    }
    return out;
  };
  if (close > 0) shape = morph(morph(shape, true), false);
  // Fill every hole: what the outside can't reach from the border is shape.
  const outside = flood((p) => !shape[p]);
  const solid = new Uint8Array(n);
  for (let p = 0; p < n; p++) solid[p] = outside[p] ? 0 : 1;
  return solid;
}

function maskOf(img) {
  const c = document.createElement("canvas");
  c.width = SIZE;
  c.height = SIZE;
  const g = c.getContext("2d", { willReadFrequently: true });
  g.imageSmoothingEnabled = false;
  g.drawImage(img, 0, 0, SIZE, SIZE);
  const d = g.getImageData(0, 0, SIZE, SIZE);
  const px = d.data;
  const solid = silhouetteMask(px, SIZE);
  for (let p = 0; p < SIZE * SIZE; p++) {
    const i = p * 4;
    if (!solid[p]) px[i + 3] = 0;
    else {
      px[i] = px[i + 1] = px[i + 2] = 255;
      px[i + 3] = 255;
    }
  }
  g.putImageData(d, 0, 0);
  return c.toDataURL("image/png");
}

/** Promise of a data URL: the icon's shape, white, on a clear backdrop. */
export function silhouetteOf(src) {
  if (!src || typeof document === "undefined") return Promise.resolve(src);
  if (!cache.has(src)) {
    cache.set(
      src,
      new Promise((resolve) => {
        const img = new Image();
        img.onload = () => {
          try {
            resolve(maskOf(img));
          } catch {
            resolve(src);
          }
        };
        img.onerror = () => resolve(src);
        img.src = src;
      }),
    );
  }
  return cache.get(src);
}

// Locked-item look (owner, Dec 17, 2026): a dark silhouette with a crisp 1 px
// rim light, warm on the top-left edges and cool on the lower-right edges.
// Built per pixel from the same keyed-out shape, so every edge is hard and
// nothing is blurred. Done in code; no PNG is edited.
export const RIM_BODY = [0x24, 0x20, 0x3c];
export const RIM_WARM = [0xc9, 0x94, 0x4a];
export const RIM_COOL = [0x4f, 0x6f, 0xa8];

// Speck removal (locked look, Dec 17, 2026): the keyed-out shape can keep tiny
// bits of an icon's outer outline or shadow that sit apart from the body (for
// example off the rounded corners of a chip package). As a flat dark museum
// silhouette they barely showed; rim-lit, each one turns into a loose warm or
// cool speck. Before the rim is drawn, drop every detached 8-connected piece
// under RIM_MIN_PIECE pixels, unless it belongs to a row or column of three or
// more such small pieces (chip pins, a dashed edge), which is part of the shape.
// The largest piece is never dropped. Deterministic; the museum silhouette is
// not changed.
export const RIM_MIN_PIECE = 4;
const RIM_ROW_KEEP = 3;
const RIM_ROW_GAP = 6;

export function dropSpecks(shape, size = SIZE) {
  const label = new Int32Array(size * size);
  const pieces = [];
  const stack = [];
  for (let start = 0; start < size * size; start++) {
    if (!shape[start] || label[start]) continue;
    const id = pieces.length + 1;
    const piece = { size: 0, x0: size, y0: size, x1: -1, y1: -1 };
    label[start] = id;
    stack.push(start);
    while (stack.length) {
      const p = stack.pop();
      const x = p % size;
      const y = (p - x) / size;
      piece.size++;
      if (x < piece.x0) piece.x0 = x;
      if (x > piece.x1) piece.x1 = x;
      if (y < piece.y0) piece.y0 = y;
      if (y > piece.y1) piece.y1 = y;
      for (let dy = -1; dy <= 1; dy++) {
        for (let dx = -1; dx <= 1; dx++) {
          const nx = x + dx;
          const ny = y + dy;
          if (nx < 0 || ny < 0 || nx >= size || ny >= size) continue;
          const q = ny * size + nx;
          if (shape[q] && !label[q]) {
            label[q] = id;
            stack.push(q);
          }
        }
      }
    }
    pieces.push(piece);
  }
  if (pieces.length < 2) return shape;
  let largest = 0;
  for (let i = 1; i < pieces.length; i++) if (pieces[i].size > pieces[largest].size) largest = i;
  const gap = (a0, a1, b0, b1) => (b0 > a1 ? b0 - a1 - 1 : a0 > b1 ? a0 - b1 - 1 : 0);
  const drop = new Uint8Array(pieces.length + 1);
  pieces.forEach((piece, i) => {
    if (i === largest || piece.size >= RIM_MIN_PIECE) return;
    let row = 1;
    let col = 1;
    pieces.forEach((other, j) => {
      if (j === i || j === largest || other.size >= RIM_MIN_PIECE) return;
      if (other.y0 <= piece.y1 && piece.y0 <= other.y1 && gap(piece.x0, piece.x1, other.x0, other.x1) <= RIM_ROW_GAP) row++;
      if (other.x0 <= piece.x1 && piece.x0 <= other.x1 && gap(piece.y0, piece.y1, other.y0, other.y1) <= RIM_ROW_GAP) col++;
    });
    if (row < RIM_ROW_KEEP && col < RIM_ROW_KEEP) drop[i + 1] = 1;
  });
  for (let p = 0; p < size * size; p++) if (drop[label[p]]) shape[p] = 0;
  return shape;
}

function rimOf(maskUrl) {
  return new Promise((resolve) => {
    const img = new Image();
    img.onload = () => {
      try {
        const c = document.createElement("canvas");
        c.width = SIZE;
        c.height = SIZE;
        const g = c.getContext("2d", { willReadFrequently: true });
        g.imageSmoothingEnabled = false;
        g.drawImage(img, 0, 0);
        const d = g.getImageData(0, 0, SIZE, SIZE);
        const px = d.data;
        const shape = new Uint8Array(SIZE * SIZE);
        for (let q = 0; q < SIZE * SIZE; q++) shape[q] = px[q * 4 + 3] >= 128 ? 1 : 0;
        dropSpecks(shape);
        const solid = (x, y) => x >= 0 && y >= 0 && x < SIZE && y < SIZE && shape[y * SIZE + x] === 1;
        for (let y = 0; y < SIZE; y++) {
          for (let x = 0; x < SIZE; x++) {
            const i = (y * SIZE + x) * 4;
            if (!shape[y * SIZE + x]) {
              px[i + 3] = 0;
              continue;
            }
            // Lit side: the pixel above, left, or above-left is outside the shape.
            const lit = !solid(x, y - 1) || !solid(x - 1, y) || !solid(x - 1, y - 1);
            // Shadow side: the pixel below, right, or below-right is outside.
            const shade = !solid(x, y + 1) || !solid(x + 1, y) || !solid(x + 1, y + 1);
            const col = lit ? RIM_WARM : shade ? RIM_COOL : RIM_BODY;
            px[i] = col[0];
            px[i + 1] = col[1];
            px[i + 2] = col[2];
            px[i + 3] = 255;
          }
        }
        g.putImageData(d, 0, 0);
        resolve(c.toDataURL("image/png"));
      } catch {
        resolve(maskUrl);
      }
    };
    img.onerror = () => resolve(maskUrl);
    img.src = maskUrl;
  });
}

/** Promise of a data URL: the icon's shape as a dark, rim-lit silhouette. */
export function rimSilhouetteOf(src) {
  if (!src || typeof document === "undefined") return Promise.resolve(src);
  if (!rimCache.has(src)) rimCache.set(src, silhouetteOf(src).then(rimOf));
  return rimCache.get(src);
}
