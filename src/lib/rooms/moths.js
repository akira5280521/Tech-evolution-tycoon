// The two moths round the hanging lamp in the servers room (1951 onward),
// drawn by code on the room clock instead of being painted into the 24-frame
// lamp-motes strip (Dec 15, 2026).
//
// Why: in a 24-frame strip (1.68 s) each moth flew a whole lap per loop, so
// it jumped 1-5 px a frame in bursts. Here one loop is MOTH_LOOP = 120 frames
// (8.4 s at 70 ms, the same period as LED_FRAMES, the lamp flicker and the
// dust), and each path is re-timed by distance flown, so a moth moves the
// same small amount every frame (never more than 2 px).
//
// Everything is a pure function of `frame % MOTH_LOOP`: position, heading and
// wing pose all come back exactly at frame 120, so the loop has no seam, and
// a skipped or repeated frame (a slow phone, a hidden tab) can never make a
// moth jump further than one normal step's worth per frame.
//
// Coordinates are the lamp-motes slot's own pixels (206x68, placed at 136,30
// in the room). The moths stay in x 0..79, y 5..67: below the lamp glints
// (rows 0-4) and left of the window motes, as in the old strip.

export const MOTH_LOOP = 120;
export const MOTH_W = 7;
export const MOTH_H = 5;
export const MOTH_AREA = { x0: 0, y0: 5, x1: 80, y1: 68 }; // top-left inclusive, bottom-right exclusive

export const MOTH_COLORS = {
  W: [206, 180, 138, 255], // wing
  w: [150, 124, 94, 255], // wing shadow
  B: [78, 58, 44, 255], // body
};

// Same three poses as the approved strip moths (scripts/art/room_anim2.py).
export const MOTH_POSES = {
  up: ["w.....w", "wW...Ww", ".wWBWw.", "..wBw..", "......."],
  flat: [".......", ".wW.Ww.", "wWWBWWw", ".wWBWw.", "..wBw.."],
  down: [".......", "..wBw..", ".wWBWw.", "wWW.WWw", "w.....w"],
};
export const FLAP = ["up", "flat", "down", "flat"]; // 120 % 4 === 0, so the flap closes too

// Closed curves, t in [0, 1). Same shapes as before: a wobbly circle round
// the lamp, and a lower figure eight the other way round.
const CURVES = [
  { laps: 2, at: (t) => { const th = 2 * Math.PI * t; return [16 + 12 * Math.cos(th) + Math.sin(3 * th), 10 + 3.4 * Math.sin(th)]; } },
  { laps: 1, at: (t) => { const th = 2 * Math.PI * t; return [16 - 9 * Math.sin(2 * th + 1.0), 17 + 4 * Math.sin(th + 0.6)]; } },
];

// Re-time a closed curve by arc length: frame f sits (f / n) of the way round
// by distance, so the speed is even. Built once per curve.
function evenPath(at, laps, n) {
  const S = 2400;
  const pts = [];
  const len = [0];
  for (let i = 0; i <= S; i++) pts.push(at(i / S));
  for (let i = 1; i <= S; i++) len.push(len[i - 1] + Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]));
  const total = len[S];
  const out = [];
  let j = 0;
  for (let f = 0; f < n; f++) {
    const want = ((f * laps) % n) / n * total;
    if (want < len[j]) j = 0;
    while (j < S && len[j + 1] < want) j++;
    const seg = len[j + 1] - len[j] || 1;
    const u = (want - len[j]) / seg;
    const x = pts[j][0] + (pts[j + 1][0] - pts[j][0]) * u;
    const y = pts[j][1] + (pts[j + 1][1] - pts[j][1]) * u;
    out.push([Math.round(x), Math.round(y)]);
  }
  return out;
}

const clamp = (v, lo, hi) => Math.max(lo, Math.min(hi, v));
const PATHS = CURVES.map((c) => evenPath(c.at, c.laps, MOTH_LOOP).map(([cx, cy]) => [
  clamp(cx - (MOTH_W >> 1), MOTH_AREA.x0, MOTH_AREA.x1 - MOTH_W),
  clamp(cy - (MOTH_H >> 1), MOTH_AREA.y0, MOTH_AREA.y1 - MOTH_H),
]));

export function mothPhase(frame) {
  const f = Math.floor(Number(frame) || 0);
  return ((f % MOTH_LOOP) + MOTH_LOOP) % MOTH_LOOP;
}

// Where the moths are on `frame`: [{ x, y, pose }] with x, y the top-left
// pixel of each 7x5 moth in slot coordinates.
export function mothsAt(frame) {
  const p = mothPhase(frame);
  return PATHS.map((path, k) => ({ x: path[p][0], y: path[p][1], pose: FLAP[(p + 2 * k) % FLAP.length] }));
}

// The opaque pixels of one moth: [{ dx, dy, rgba }].
export function mothPixels(pose) {
  const rows = MOTH_POSES[pose] || MOTH_POSES.flat;
  const out = [];
  rows.forEach((row, dy) => {
    for (let dx = 0; dx < row.length; dx++) {
      const c = MOTH_COLORS[row[dx]];
      if (c) out.push({ dx, dy, rgba: c });
    }
  });
  return out;
}

// Paint the moths for `frame` into an RGBA buffer `w` x `h` (cleared first).
export function paintMoths(data, w, h, frame) {
  data.fill(0);
  for (const m of mothsAt(frame)) {
    for (const { dx, dy, rgba } of mothPixels(m.pose)) {
      const x = m.x + dx;
      const y = m.y + dy;
      if (x < 0 || y < 0 || x >= w || y >= h) continue;
      data.set(rgba, (y * w + x) * 4);
    }
  }
  return data;
}
