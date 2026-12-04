// Per-era room lighting for animated overlays (Dec 4, 2026).
//
// Derived from the era's own backdrop, not a fixed tint: a low-frequency
// colour map (box-blurred backdrop vs the room median) so a lamp-warm wall,
// a cool window, or a later era's palette all come through automatically.
// Future backdrops pick this up with no new entries, as long as they are
// listed by listShadeEras() (which reads the room defs).
//
// Also detects a hanging ceiling lamp, a green desk lamp, and a window-light
// shaft so flicker and dust only run when that source exists in this era.

import { BENCH_ROOM } from "./benchSlots.js";
import { SERVERS_ROOM } from "./serversRoom.js";
import { mineBase } from "./mineRoom.js";
import { STORAGE_GROUPS, storageBase } from "./storageRoom.js";

export const SHADE_BLUR = 16;
export const FLICKER_AMP = 0.035; // ±3.5%, inside the approved ±3-4%
export const DUST_COUNT = 6;

function luma(r, g, b) {
  return 0.299 * r + 0.587 * g + 0.114 * b;
}

function median(values) {
  const a = values.slice().sort((x, y) => x - y);
  const m = Math.floor(a.length / 2);
  return a.length % 2 ? a[m] : (a[m - 1] + a[m]) / 2;
}

function boxBlurRGB(data, w, h, radius) {
  // Separable box blur, 3 channels, edges clamped. Returns Float64Array of length w*h*3.
  const out = new Float64Array(w * h * 3);
  const tmp = new Float64Array(w * h * 3);
  const diam = radius * 2 + 1;
  for (let y = 0; y < h; y++) {
    let rs = 0, gs = 0, bs = 0;
    for (let k = -radius; k <= radius; k++) {
      const x = Math.max(0, Math.min(w - 1, k));
      const i = (y * w + x) * 4;
      rs += data[i]; gs += data[i + 1]; bs += data[i + 2];
    }
    for (let x = 0; x < w; x++) {
      const o = (y * w + x) * 3;
      tmp[o] = rs / diam; tmp[o + 1] = gs / diam; tmp[o + 2] = bs / diam;
      const x0 = Math.max(0, Math.min(w - 1, x - radius));
      const x1 = Math.max(0, Math.min(w - 1, x + radius + 1));
      const i0 = (y * w + x0) * 4, i1 = (y * w + x1) * 4;
      rs += data[i1] - data[i0];
      gs += data[i1 + 1] - data[i0 + 1];
      bs += data[i1 + 2] - data[i0 + 2];
    }
  }
  for (let x = 0; x < w; x++) {
    let rs = 0, gs = 0, bs = 0;
    for (let k = -radius; k <= radius; k++) {
      const y = Math.max(0, Math.min(h - 1, k));
      const i = (y * w + x) * 3;
      rs += tmp[i]; gs += tmp[i + 1]; bs += tmp[i + 2];
    }
    for (let y = 0; y < h; y++) {
      const o = (y * w + x) * 3;
      out[o] = rs / diam; out[o + 1] = gs / diam; out[o + 2] = bs / diam;
      const y0 = Math.max(0, Math.min(h - 1, y - radius));
      const y1 = Math.max(0, Math.min(h - 1, y + radius + 1));
      const i0 = (y0 * w + x) * 3, i1 = (y1 * w + x) * 3;
      rs += tmp[i1] - tmp[i0];
      gs += tmp[i1 + 1] - tmp[i0 + 1];
      bs += tmp[i1 + 2] - tmp[i0 + 2];
    }
  }
  return out;
}

export function detectHangingLamp(data, w, h) {
  // Compact warm cluster in the top 70 rows, not a wide window.
  const hits = [];
  const y1 = Math.min(70, h);
  for (let y = 0; y < y1; y++) {
    for (let x = 0; x < w; x++) {
      const i = (y * w + x) * 4;
      const r = data[i], g = data[i + 1], b = data[i + 2];
      if (r > 180 && g > 120 && r > b + 30 && r > g - 10) hits.push({ x, y, r, g, b });
    }
  }
  if (hits.length < 4 || hits.length > 400) return null;
  const xs = hits.map((p) => p.x), ys = hits.map((p) => p.y);
  const minX = Math.min(...xs), maxX = Math.max(...xs);
  const minY = Math.min(...ys), maxY = Math.max(...ys);
  if (maxX - minX > 36 || maxY - minY > 20) return null;
  const cx = xs.reduce((a, b) => a + b, 0) / xs.length;
  const cy = ys.reduce((a, b) => a + b, 0) / ys.length;
  const col = {
    r: Math.round(hits.reduce((a, p) => a + p.r, 0) / hits.length),
    g: Math.round(hits.reduce((a, p) => a + p.g, 0) / hits.length),
    b: Math.round(hits.reduce((a, p) => a + p.b, 0) / hits.length),
  };
  return { cx, cy, minX, maxX, minY, maxY, color: col, kind: "hanging" };
}

export function detectDeskLamp(data, w, h) {
  // Green glass shade, mid-left, desk height (bench banker's lamp).
  const hits = [];
  for (let y = Math.floor(h * 0.25); y < Math.floor(h * 0.7); y++) {
    for (let x = 0; x < Math.floor(w * 0.45); x++) {
      const i = (y * w + x) * 4;
      const r = data[i], g = data[i + 1], b = data[i + 2];
      if (g > r + 20 && g > b + 15 && g > 60) hits.push({ x, y, r, g, b });
    }
  }
  if (hits.length < 20 || hits.length > 800) return null;
  const xs = hits.map((p) => p.x), ys = hits.map((p) => p.y);
  const minX = Math.min(...xs), maxX = Math.max(...xs);
  const minY = Math.min(...ys), maxY = Math.max(...ys);
  if (maxX - minX > 40 || maxY - minY > 50) return null;
  const cx = xs.reduce((a, b) => a + b, 0) / xs.length;
  const cy = ys.reduce((a, b) => a + b, 0) / ys.length;
  const col = {
    r: Math.round(hits.reduce((a, p) => a + p.r, 0) / hits.length),
    g: Math.round(hits.reduce((a, p) => a + p.g, 0) / hits.length),
    b: Math.round(hits.reduce((a, p) => a + p.b, 0) / hits.length),
  };
  return { cx, cy, minX, maxX, minY, maxY, color: col, kind: "desk" };
}

export function detectShaft(data, w, h) {
  // A window-light wash: a brighter vertical band on the right (or left) third,
  // inward from a bright glass, covering a stretch of wall/desk. Returns a
  // boolean mask (Uint8Array of w*h) or null.
  const lum = new Float64Array(w * h);
  const values = [];
  for (let i = 0, p = 0; i < data.length; i += 4, p++) {
    lum[p] = luma(data[i], data[i + 1], data[i + 2]);
    values.push(lum[p]);
  }
  const med = median(values);
  // Prefer the right-hand window (bench, servers, storage).
  const x0 = Math.floor(w * 0.55);
  let bright = 0;
  const mask = new Uint8Array(w * h);
  for (let y = 20; y < h * 0.85; y++) {
    for (let x = x0; x < w; x++) {
      const p = y * w + x;
      if (lum[p] > med * 1.25 && lum[p] > 70) {
        mask[p] = 1;
        bright++;
      }
    }
  }
  if (bright < 80 || bright > (w * h) / 3) return null;
  return { mask, count: bright, side: "right", median: med };
}

export function lightingFromPixels(data, w, h) {
  const blur = boxBlurRGB(data, w, h, SHADE_BLUR);
  const lumas = [];
  for (let p = 0; p < w * h; p++) lumas.push(luma(blur[p * 3], blur[p * 3 + 1], blur[p * 3 + 2]));
  const mid = Math.max(12, median(lumas));
  const scaleR = new Float32Array(w * h);
  const scaleG = new Float32Array(w * h);
  const scaleB = new Float32Array(w * h);
  let varSum = 0;
  for (let p = 0; p < w * h; p++) {
    const sr = clamp(blur[p * 3] / mid, 0.72, 1.35);
    const sg = clamp(blur[p * 3 + 1] / mid, 0.72, 1.35);
    const sb = clamp(blur[p * 3 + 2] / mid, 0.72, 1.35);
    scaleR[p] = sr; scaleG[p] = sg; scaleB[p] = sb;
    varSum += (sr - 1) * (sr - 1);
  }
  const hangingLamp = detectHangingLamp(data, w, h);
  const deskLamp = detectDeskLamp(data, w, h);
  const shaft = detectShaft(data, w, h);
  // Palette sample for dust: mid-bright backdrop colours near the shaft, or room mid.
  const palette = samplePalette(data, w, h, shaft);
  return {
    w, h, mid,
    scaleR, scaleG, scaleB,
    variation: varSum / (w * h),
    hangingLamp, deskLamp, shaft, palette,
  };
}

function samplePalette(data, w, h, shaft) {
  const cols = [];
  const step = 7;
  for (let y = 0; y < h; y += step) {
    for (let x = 0; x < w; x += step) {
      const i = (y * w + x) * 4;
      if (shaft && !shaft.mask[y * w + x]) continue;
      cols.push([data[i], data[i + 1], data[i + 2]]);
    }
  }
  const pick = cols.length ? cols : [[180, 180, 190], [200, 190, 160], [160, 170, 180]];
  return pick.slice(0, 8);
}

function clamp(v, a, b) {
  return v < a ? a : v > b ? b : v;
}

export function shadeChannels(r, g, b, x, y, lighting) {
  const w = lighting.w;
  const xx = Math.max(0, Math.min(w - 1, Math.round(x)));
  const yy = Math.max(0, Math.min(lighting.h - 1, Math.round(y)));
  const p = yy * w + xx;
  return [
    Math.max(0, Math.min(255, Math.round(r * lighting.scaleR[p]))),
    Math.max(0, Math.min(255, Math.round(g * lighting.scaleG[p]))),
    Math.max(0, Math.min(255, Math.round(b * lighting.scaleB[p]))),
  ];
}

// Shade one frame (or a whole strip, frame by frame) in place. `dx,dy` is
// where the sprite sits on the backdrop. Alpha is preserved.
export function shadeSprite(data, sw, sh, dx, dy, lighting, { frames = 1 } = {}) {
  const fw = sw / frames;
  const out = new Uint8ClampedArray(data);
  for (let f = 0; f < frames; f++) {
    for (let y = 0; y < sh; y++) {
      for (let x = 0; x < fw; x++) {
        const i = (y * sw + f * fw + x) * 4;
        if (out[i + 3] < 8) continue;
        const [r, g, b] = shadeChannels(out[i], out[i + 1], out[i + 2], dx + x, dy + y, lighting);
        out[i] = r; out[i + 1] = g; out[i + 2] = b;
      }
    }
  }
  return out;
}

// Lift moth / dark-speck pixels toward the hanging-lamp colour by how close
// they are to the lamp (they "catch" the pool of light).
export function catchLampLight(data, sw, sh, dx, dy, lamp, flicker = 1, { frames = 1 } = {}) {
  if (!lamp) return data;
  const out = data;
  const fw = sw / frames;
  const sigma = 28;
  const twoS2 = 2 * sigma * sigma;
  const col = lamp.color;
  for (let f = 0; f < frames; f++) {
    for (let y = 0; y < sh; y++) {
      for (let x = 0; x < fw; x++) {
        const i = (y * sw + f * fw + x) * 4;
        const a = out[i + 3];
        if (a < 16) continue;
        // Skip already-bright fixture glass (the bulb itself).
        if (out[i] > 200 && out[i + 1] > 150) continue;
        const dist2 = (dx + x - lamp.cx) ** 2 + (dy + y - lamp.cy) ** 2;
        const fall = Math.exp(-dist2 / twoS2) * flicker;
        if (fall < 0.04) continue;
        const t = Math.min(0.7, fall * 0.85);
        out[i] = Math.round(out[i] + (col.r - out[i]) * t);
        out[i + 1] = Math.round(out[i + 1] + (col.g - out[i + 1]) * t);
        out[i + 2] = Math.round(out[i + 2] + (col.b - out[i + 2]) * t);
      }
    }
  }
  return out;
}

// Slow irregular flicker in ±FLICKER_AMP. Two slow sines plus a seeded
// wander, so it never reads as a strobe (period is several seconds).
export function lampFlicker(frame, seed = 1, loop = 120) {
  const t = ((frame % loop) + loop) % loop;
  const a = Math.sin((2 * Math.PI * t) / loop);
  const b = Math.sin((2 * Math.PI * t) / (loop * 0.73) + seed * 0.7);
  const c = Math.sin((2 * Math.PI * t) / (loop * 1.9) + seed * 1.3);
  const v = 0.7 * a + 0.2 * b + 0.1 * c;
  return 1 + FLICKER_AMP * v;
}

// Soft warm (or era-coloured) pool of light on the wall around a hanging lamp.
// Returns RGBA pixels the size of the room; most are transparent.
export function lampPoolPixels(lighting, flicker = 1) {
  const lamp = lighting.hangingLamp;
  const { w, h } = lighting;
  const out = new Uint8ClampedArray(w * h * 4);
  if (!lamp) return out;
  const sigma = 32;
  const twoS2 = 2 * sigma * sigma;
  const col = lamp.color;
  const amp = 0.42 * flicker;
  for (let y = 0; y < h; y++) {
    for (let x = 0; x < w; x++) {
      const dist2 = (x - lamp.cx) ** 2 + (y - lamp.cy) ** 2;
      const fall = Math.exp(-dist2 / twoS2);
      const a = fall * amp;
      if (a < 0.02) continue;
      // Don't blow out an already-bright window pixel: scale by how dim the
      // local backdrop lighting is.
      const p = y * w + x;
      const local = (lighting.scaleR[p] + lighting.scaleG[p] + lighting.scaleB[p]) / 3;
      const k = local > 1.2 ? Math.max(0, 1.6 - local) : 1;
      const i = p * 4;
      out[i] = col.r;
      out[i + 1] = col.g;
      out[i + 2] = col.b;
      out[i + 3] = Math.round(Math.min(255, a * k * 255));
    }
  }
  return out;
}

// Desk-lamp glow: a soft brightening of the existing green-shade pool
// (multiply the region around the detected lamp by the flicker).
export function deskLampGlowPixels(lighting, flicker = 1) {
  const lamp = lighting.deskLamp;
  const { w, h } = lighting;
  const out = new Uint8ClampedArray(w * h * 4);
  if (!lamp) return out;
  const sigma = 22;
  const twoS2 = 2 * sigma * sigma;
  const col = lamp.color;
  // flicker is 0.965-1.035; we want the overlay to show the delta only.
  const delta = flicker - 1; // ±0.035
  const amp = Math.abs(delta) * 2.4;
  if (amp < 0.002) return out;
  const sign = delta >= 0 ? 1 : -1;
  for (let y = Math.max(0, Math.floor(lamp.minY - 16)); y < Math.min(h, lamp.maxY + 28); y++) {
    for (let x = Math.max(0, Math.floor(lamp.minX - 16)); x < Math.min(w, lamp.maxX + 24); x++) {
      const dist2 = (x - lamp.cx) ** 2 + (y - lamp.cy) ** 2;
      const fall = Math.exp(-dist2 / twoS2);
      const a = fall * amp;
      if (a < 0.01) continue;
      const i = (y * w + x) * 4;
      if (sign > 0) {
        out[i] = Math.min(255, col.r + 40);
        out[i + 1] = Math.min(255, col.g + 40);
        out[i + 2] = Math.min(255, col.b + 20);
        out[i + 3] = Math.round(Math.min(180, a * 255));
      } else {
        out[i] = 8; out[i + 1] = 10; out[i + 2] = 8;
        out[i + 3] = Math.round(Math.min(140, a * 220));
      }
    }
  }
  return out;
}

// A few 1 px motes drifting slowly inside the window shaft only.
export function dustMotes(frame, lighting, loop = 240) {
  const shaft = lighting.shaft;
  if (!shaft) return [];
  const { w, h, palette } = lighting;
  const cells = [];
  for (let p = 0; p < shaft.mask.length; p++) if (shaft.mask[p]) cells.push(p);
  if (cells.length < 8) return [];
  const t = ((frame % loop) + loop) % loop;
  const out = [];
  for (let i = 0; i < DUST_COUNT; i++) {
    const seed = (i + 1) * 9973;
    const base = cells[(seed * 13) % cells.length];
    const bx = base % w, by = Math.floor(base / w);
    // Slow drift: a small ellipse, ~8-14 px, staying in the shaft if possible.
    const ang = (2 * Math.PI * (t + seed)) / loop + i;
    const rx = 5 + (seed % 7), ry = 8 + (seed % 9);
    let x = Math.round(bx + rx * Math.cos(ang));
    let y = Math.round(by + ry * Math.sin(ang * 0.7));
    x = Math.max(0, Math.min(w - 1, x));
    y = Math.max(0, Math.min(h - 1, y));
    if (!shaft.mask[y * w + x]) {
      // snap back to the nearest shaft cell if we drifted out
      x = bx; y = by;
    }
    const col = palette[i % palette.length] || [200, 190, 170];
    out.push({ x, y, color: col });
  }
  return out;
}

// CRT / LED glow spill onto nearby desk and wall (a few pixels, room palette).
export function glowSpill(rects, frame, lighting) {
  // rects: [{x,y,w,h,r,g,b, strength}]
  const { w, h } = lighting;
  const out = new Uint8ClampedArray(w * h * 4);
  for (const rec of rects) {
    const cx = rec.x + rec.w / 2, cy = rec.y + rec.h / 2;
    const rad = Math.max(rec.w, rec.h) * 0.9 + 8;
    const twoS2 = 2 * (rad * 0.7) ** 2;
    const pulse = rec.pulse ? 0.85 + 0.15 * Math.sin((2 * Math.PI * frame) / 48) : 1;
    for (let y = Math.max(0, Math.floor(rec.y - 8)); y < Math.min(h, Math.ceil(rec.y + rec.h + 10)); y++) {
      for (let x = Math.max(0, Math.floor(rec.x - 8)); x < Math.min(w, Math.ceil(rec.x + rec.w + 10)); x++) {
        // only paint outside the sprite itself (the spill)
        const inside = x >= rec.x && x < rec.x + rec.w && y >= rec.y && y < rec.y + rec.h;
        if (inside) continue;
        const dist2 = (x - cx) ** 2 + (y - cy) ** 2;
        const a = Math.exp(-dist2 / twoS2) * 0.22 * pulse * (rec.strength || 1);
        if (a < 0.02) continue;
        const i = (y * w + x) * 4;
        // additive-ish: keep the stronger of existing and new
        const na = Math.round(a * 255);
        if (na > out[i + 3]) {
          out[i] = rec.r; out[i + 1] = rec.g; out[i + 2] = rec.b; out[i + 3] = na;
        }
      }
    }
  }
  return out;
}

export function listShadeEras() {
  const out = [];
  if (SERVERS_ROOM.bases) {
    for (const [k, b] of Object.entries(SERVERS_ROOM.bases)) {
      out.push({ room: "servers", era: k, backdrop: b.sprite });
    }
  }
  if (BENCH_ROOM.bases) {
    for (const [k, b] of Object.entries(BENCH_ROOM.bases)) {
      out.push({ room: "bench", era: k, backdrop: b.sprite });
    }
  } else if (BENCH_ROOM.base) {
    out.push({ room: "bench", era: "den", backdrop: BENCH_ROOM.base.sprite });
  }
  for (const year of [2011, 2017, 2021]) {
    out.push({ room: "mine", era: String(year), backdrop: mineBase(year) });
  }
  for (const g of STORAGE_GROUPS) {
    out.push({ room: "storage", era: g.id, backdrop: storageBase(g) });
  }
  return out;
}
