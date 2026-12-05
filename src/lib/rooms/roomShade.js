// Per-era room lighting for animated overlays (Dec 4, 2026).
//
// Derived from the era's own backdrop, not a fixed tint: a low-frequency
// colour map (box-blurred backdrop vs the room median) so a lamp-warm wall,
// a cool window, or a later era's palette all come through automatically.
// Future backdrops pick this up with no new entries, as long as they are
// listed by listShadeEras() (which reads the room defs).
//
// Light SOURCES (a hanging lamp, a desk lamp, a window) are registered per
// backdrop in LIGHT_SOURCES below, not guessed from pixels: guessing matched
// the BitBark coin, the wooden doors and the window glass (Dec 4 audit).
// A test checks every registered source against the backdrop's pixels and
// that every era has an entry, so a new era cannot ship without one.

import { BENCH_ROOM } from "./benchSlots.js";
import { SERVERS_ROOM } from "./serversRoom.js";
import { mineBase } from "./mineRoom.js";
import { STORAGE_GROUPS, storageBase } from "./storageRoom.js";

export const SHADE_BLUR = 16;
export const FLICKER_AMP = 0.035; // ±3.5%, inside the approved ±3-4%
export const DUST_COUNT = 6;
export const DUST_LOOP = 120; // same period as lamp flicker / LED, so a 120-frame GIF closes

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


// ---- registered light sources ----------------------------------------------
// (The 1950s+ machine room's window is a night window with blinds: no sunlight
// shaft, so it has no window entry and no dust.)
const SERVER_LAMP = { x: 152, y: 35, color: [240, 200, 115], radius: 70 };
const STORAGE_WINDOW = { frame: [110, 30, 180, 84] };
export const LIGHT_SOURCES = {
  "/rooms/servers/base-1930s.png": { window: { frame: [265, 28, 347, 108] } },
  "/rooms/servers/base-1950s.png": { hanging: SERVER_LAMP },
  "/rooms/servers/base-raised.png": { hanging: SERVER_LAMP },
  "/rooms/servers/base-datacenter.png": { hanging: SERVER_LAMP },
  "/rooms/bench/base.png": {
    desk: { x: 60, y: 79, color: [232, 204, 128], radius: 40 },
    window: { frame: [262, 27, 345, 105] },
  },
  "/rooms/servers-storage/base-g1.png": { window: STORAGE_WINDOW },
  "/rooms/servers-storage/base-g2.png": { window: STORAGE_WINDOW },
  "/rooms/servers-storage/base-g3.png": { window: STORAGE_WINDOW },
  "/rooms/servers-storage/base-g4.png": { window: STORAGE_WINDOW },
  // A bare bulb on a cord; the 2017 and 2021 rooms are lit by fluorescent tubes
  // and have no window, so they have no pool, flicker or dust.
  "/rooms/mine/base-2011.png": { hanging: { x: 190, y: 31, color: [255, 232, 160], radius: 46, strength: 0.7 } },
  "/rooms/mine/base-2017.png": {},
  "/rooms/mine/base-2021.png": {},
};
export function lightSourcesFor(backdrop) {
  return LIGHT_SOURCES[backdrop] || null;
}

function windowGlassColor(data, w, win) {
  const [x0, y0, x1, y1] = win.frame;
  let r = 0, g = 0, b = 0, n = 0;
  for (let y = y0 + 6; y < y1 - 6; y += 2) {
    for (let x = x0 + 6; x < x1 - 6; x += 2) {
      const i = (y * w + x) * 4;
      if (luma(data[i], data[i + 1], data[i + 2]) < 90) continue;
      r += data[i]; g += data[i + 1]; b += data[i + 2]; n++;
    }
  }
  return n ? [Math.round(r / n), Math.round(g / n), Math.round(b / n)] : [200, 190, 160];
}

// Cells where dust can drift: the lit air around a window, never the glass or
// its frame (motes inside the glass read as stars or dead pixels).
export function windowDustZone(win, w, h) {
  const [x0, y0, x1, y1] = win.frame;
  const mask = new Uint8Array(w * h);
  const E = 26;
  let count = 0;
  for (let y = Math.max(0, y0 - 4); y < Math.min(h, y1 + E); y++) {
    for (let x = Math.max(0, x0 - E); x < Math.min(w, x1 + E); x++) {
      const inFrame = x >= x0 - 3 && x <= x1 + 3 && y >= y0 - 3 && y <= y1 + 3;
      if (inFrame) continue;
      mask[y * w + x] = 1;
      count++;
    }
  }
  return { mask, count, frame: win.frame };
}

export function lightingFromPixels(data, w, h, sources = null) {
  const blur = boxBlurRGB(data, w, h, SHADE_BLUR);
  const lumas = [];
  for (let p = 0; p < w * h; p++) lumas.push(luma(blur[p * 3], blur[p * 3 + 1], blur[p * 3 + 2]));
  const mid = Math.max(12, median(lumas));
  const scaleR = new Float32Array(w * h);
  const scaleG = new Float32Array(w * h);
  const scaleB = new Float32Array(w * h);
  const lum = new Float32Array(w * h);
  let varSum = 0;
  for (let p = 0; p < w * h; p++) {
    const sr = clamp(blur[p * 3] / mid, 0.72, 1.35);
    const sg = clamp(blur[p * 3 + 1] / mid, 0.72, 1.35);
    const sb = clamp(blur[p * 3 + 2] / mid, 0.72, 1.35);
    scaleR[p] = sr; scaleG[p] = sg; scaleB[p] = sb;
    lum[p] = lumas[p]; // blurred, so lamp/pool alpha never follows single-pixel noise
    varSum += (sr - 1) * (sr - 1);
  }
  const src = sources || {};
  const win = src.window || null;
  const shaft = win ? { ...windowDustZone(win, w, h), color: windowGlassColor(data, w, win), data } : null;
  return {
    w, h, mid,
    scaleR, scaleG, scaleB, lum,
    variation: varSum / (w * h),
    hangingLamp: src.hanging ? { ...src.hanging, cx: src.hanging.x, cy: src.hanging.y } : null,
    deskLamp: src.desk ? { ...src.desk, cx: src.desk.x, cy: src.desk.y } : null,
    shaft,
  };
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

// The moths keep their own shape and darkness; near the lamp they pick up a
// little of its colour, and their 1 px glint takes the lamp colour outright.
// (A first pass blended them 70% to the lamp colour and they read as flat
// beige squares.)
export function catchLampLight(data, sw, sh, dx, dy, lamp, flicker = 1, { frames = 1 } = {}) {
  if (!lamp) return data;
  const fw = sw / frames;
  const sigma = 30;
  const twoS2 = 2 * sigma * sigma;
  const col = lamp.color;
  const [lr, lg, lb] = Array.isArray(col) ? col : [col.r, col.g, col.b];
  for (let f = 0; f < frames; f++) {
    for (let y = 0; y < sh; y++) {
      for (let x = 0; x < fw; x++) {
        const i = (y * sw + f * fw + x) * 4;
        if (data[i + 3] < 16) continue;
        const dist2 = (dx + x - lamp.cx) ** 2 + (dy + y - lamp.cy) ** 2;
        const fall = Math.exp(-dist2 / twoS2) * flicker;
        if (fall < 0.05) continue;
        const bright = data[i] > 140 || data[i + 1] > 130;
        if (bright && data[i] > 200 && data[i + 1] > 150) continue; // the lamp's own glint cells
        const t = bright ? Math.min(0.8, fall) : Math.min(0.14, fall * 0.18);
        data[i] = Math.round(data[i] + (lr - data[i]) * t);
        data[i + 1] = Math.round(data[i + 1] + (lg - data[i + 1]) * t);
        data[i + 2] = Math.round(data[i + 2] + (lb - data[i + 2]) * t);
      }
    }
  }
  return data;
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

// Soft pool of light around a registered hanging lamp, on the wall below it
// and a little above it. It is lighten-only, fades to zero at its radius (no
// clipped edge) and eases off on pixels that are already bright.
export function lampPoolPixels(lighting, flicker = 1) {
  const lamp = lighting.hangingLamp;
  const { w, h } = lighting;
  const out = new Uint8ClampedArray(w * h * 4);
  if (!lamp) return out;
  const R = lamp.radius || 60;
  const col = lamp.color;
  const amp = 0.4 * (lamp.strength || 1) * (1 + (flicker - 1) * 0.6);
  const x0 = Math.max(0, Math.floor(lamp.cx - R)), x1 = Math.min(w, Math.ceil(lamp.cx + R));
  const y0 = Math.max(0, Math.floor(lamp.cy - R * 0.5)), y1 = Math.min(h, Math.ceil(lamp.cy + R));
  for (let y = y0; y < y1; y++) {
    for (let x = x0; x < x1; x++) {
      const dx = x - lamp.cx;
      let dy = y - lamp.cy;
      if (dy < 0) dy *= 2; // lamp light does not climb the ceiling as far as it falls
      const d = Math.sqrt(dx * dx + dy * dy) / R;
      if (d >= 1) continue;
      const fall = (1 - d) * (1 - d);
      const p = y * w + x;
      const bright = clamp(1.5 - lighting.lum[p] / 150, 0.2, 1);
      const a = fall * amp * bright;
      if (a < 0.015) continue;
      const i = p * 4;
      out[i] = col[0]; out[i + 1] = col[1]; out[i + 2] = col[2];
      out[i + 3] = Math.round(Math.min(255, a * 255));
    }
  }
  return out;
}

// Desk-lamp flicker: only the *change* in the lamp's light is drawn (the
// steady light is in the art). A smooth round falloff to zero at its radius, so
// there is no rectangular edge; brighter frames add warm light, dimmer frames add
// a little shade.
export function deskLampGlowPixels(lighting, flicker = 1) {
  const lamp = lighting.deskLamp;
  const { w, h } = lighting;
  const out = new Uint8ClampedArray(w * h * 4);
  if (!lamp) return out;
  const delta = (flicker - 1) / FLICKER_AMP; // -1..1
  const amp = Math.abs(delta) * 0.11;
  if (amp < 0.004) return out;
  const R = lamp.radius || 40;
  const col = lamp.color;
  const x0 = Math.max(0, Math.floor(lamp.cx - R)), x1 = Math.min(w, Math.ceil(lamp.cx + R));
  const y0 = Math.max(0, Math.floor(lamp.cy - R)), y1 = Math.min(h, Math.ceil(lamp.cy + R));
  for (let y = y0; y < y1; y++) {
    for (let x = x0; x < x1; x++) {
      const d = Math.hypot(x - lamp.cx, (y - lamp.cy) * 1.1) / R;
      if (d >= 1) continue;
      const a = (1 - d) * (1 - d) * amp;
      if (a < 0.006) continue;
      const i = (y * w + x) * 4;
      if (delta >= 0) { out[i] = col[0]; out[i + 1] = col[1]; out[i + 2] = col[2]; }
      else { out[i] = 10; out[i + 1] = 8; out[i + 2] = 6; }
      out[i + 3] = Math.round(Math.min(255, a * 255));
    }
  }
  return out;
}

// A few 1 px motes drifting slowly in the lit air beside a window. They stay
// out of the glass and frame, take their colour from the wall they cross
// warmed toward the window light, and never leave the zone.
export function dustMotes(frame, lighting, loop = DUST_LOOP) {
  const shaft = lighting.shaft;
  if (!shaft) return [];
  const { w } = lighting;
  const h = lighting.h;
  const mask = shaft.mask;
  // Prefer cells a few pixels inside the zone so a small orbit stays put.
  const cells = [];
  for (let p = 0; p < mask.length; p++) {
    if (!mask[p]) continue;
    const x = p % w, y = (p / w) | 0;
    if (x < 1 || y < 1 || x >= w - 1 || y >= h - 1) continue;
    if (mask[p - 1] && mask[p + 1] && mask[p - w] && mask[p + w]) cells.push(p);
  }
  if (cells.length < 8) {
    for (let p = 0; p < mask.length; p++) if (mask[p]) cells.push(p);
  }
  if (cells.length < 8) return [];
  const t = ((frame % loop) + loop) % loop;
  const out = [];
  for (let i = 0; i < DUST_COUNT; i++) {
    const seed = (i + 1) * 9973;
    const base = cells[(seed * 13) % cells.length];
    const bx = base % w, by = (base / w) | 0;
    // Integer harmonics only, staggered phases: last frame flows into the first.
    const phase = (2 * Math.PI * (i * 2 + 1)) / (DUST_COUNT * 2);
    const a1 = (2 * Math.PI * t) / loop + phase;
    const a2 = (2 * Math.PI * 2 * t) / loop + phase * 1.7;
    const rx = 4 + (seed % 6), ry = 6 + (seed % 7);
    let x = Math.round(bx + rx * Math.cos(a1) + 1.2 * Math.cos(a2));
    let y = Math.round(by + ry * Math.sin(a1) + 1.2 * Math.sin(a2));
    let alpha = 1;
    if (x < 0 || y < 0 || x >= w || y >= h || !mask[y * w + x]) {
      alpha = 0;
      x = bx;
      y = by;
    } else {
      // Fade at the zone edge so a mote never pops in or out.
      let edge = 3;
      for (let d = 0; d <= 2; d++) {
        let hit = false;
        for (let dy = -d; dy <= d && !hit; dy++) {
          for (let dx = -d; dx <= d; dx++) {
            const xx = x + dx, yy = y + dy;
            if (xx < 0 || yy < 0 || xx >= w || yy >= h || !mask[yy * w + xx]) { hit = true; break; }
          }
        }
        if (hit) { edge = d; break; }
      }
      alpha = Math.min(1, edge / 2);
    }
    const j = (y * w + x) * 4;
    const gc = shaft.color;
    const lr = shaft.data[j], lg = shaft.data[j + 1], lb = shaft.data[j + 2];
    const k = 0.5;
    out.push({
      x, y, alpha,
      color: [
        Math.min(255, Math.round(lr + (gc[0] - lr) * k + 18)),
        Math.min(255, Math.round(lg + (gc[1] - lg) * k + 14)),
        Math.min(255, Math.round(lb + (gc[2] - lb) * k + 8)),
      ],
    });
  }
  return out;
}

// CRT / LED glow spill onto the desk and wall right around a screen: a soft
// round falloff measured from the screen's own rectangle, zero at SPILL_REACH
// px (a first pass clipped an exponential at a bounding box and left a
// visible rectangle).
export const SPILL_REACH = 14;
export function glowSpill(rects, frame, lighting) {
  const { w, h } = lighting;
  const out = new Uint8ClampedArray(w * h * 4);
  for (const rec of rects) {
    const pulse = rec.pulse ? 0.85 + 0.15 * Math.sin((2 * Math.PI * frame) / 60) : 1;
    const x0 = Math.max(0, Math.floor(rec.x - SPILL_REACH)), x1 = Math.min(w, Math.ceil(rec.x + rec.w + SPILL_REACH));
    const y0 = Math.max(0, Math.floor(rec.y - SPILL_REACH)), y1 = Math.min(h, Math.ceil(rec.y + rec.h + SPILL_REACH));
    for (let y = y0; y < y1; y++) {
      for (let x = x0; x < x1; x++) {
        const dx = x < rec.x ? rec.x - x : x >= rec.x + rec.w ? x - (rec.x + rec.w - 1) : 0;
        const dy = y < rec.y ? rec.y - y : y >= rec.y + rec.h ? y - (rec.y + rec.h - 1) : 0;
        const d = Math.hypot(dx, dy) / SPILL_REACH;
        if (d >= 1 || (dx === 0 && dy === 0)) continue;
        const a = (1 - d) * (1 - d) * 0.2 * pulse * (rec.strength || 1);
        if (a < 0.012) continue;
        const i = (y * w + x) * 4;
        const na = Math.round(a * 255);
        if (na > out[i + 3]) { out[i] = rec.r; out[i + 1] = rec.g; out[i + 2] = rec.b; out[i + 3] = na; }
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

// Source-over composite of straight-alpha RGBA layers (each w*h*4), bottom first.
export function compositeLayers(layers, w, h) {
  const out = new Uint8ClampedArray(w * h * 4);
  for (const layer of layers) {
    if (!layer) continue;
    for (let i = 0; i < out.length; i += 4) {
      const a = layer[i + 3] / 255;
      if (a <= 0) continue;
      const pa = out[i + 3] / 255;
      const outA = a + pa * (1 - a);
      out[i] = Math.round((layer[i] * a + out[i] * pa * (1 - a)) / outA);
      out[i + 1] = Math.round((layer[i + 1] * a + out[i + 1] * pa * (1 - a)) / outA);
      out[i + 2] = Math.round((layer[i + 2] * a + out[i + 2] * pa * (1 - a)) / outA);
      out[i + 3] = Math.round(outA * 255);
    }
  }
  return out;
}
