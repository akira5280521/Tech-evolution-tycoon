// Draft PR B: looping strips for the five machine-room cooling / power sprites
// that stood still (rack fan, motor-generator set, room air conditioner tall and
// floor-standing, Freon unit). Art: scripts/art/cooling_power_strips.py.
import { test } from "node:test";
import assert from "node:assert/strict";
import { existsSync, readFileSync } from "node:fs";
import { inflateSync } from "node:zlib";
import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";
import path from "node:path";
import { ROOM_FRAMES, stripFrame } from "../../src/lib/roomClock.js";
import { COOLING_POWER_STRIPS, coolingPowerStrip, spriteStrip, fanStrip, coolantStrip } from "../../src/lib/rooms/roomAnim.js";
import { SERVERS_ROOM } from "../../src/lib/rooms/index.js";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../..");
const pub = (u) => path.join(root, "public", u);

function readPng(file) {
  const b = readFileSync(file);
  const w = b.readUInt32BE(16);
  const h = b.readUInt32BE(20);
  const type = b[25];
  const bpp = type === 6 ? 4 : type === 2 ? 3 : 0;
  assert.ok(bpp, file + ": colour type " + type);
  const idat = [];
  for (let o = 8; o < b.length; ) {
    const len = b.readUInt32BE(o);
    if (b.toString("ascii", o + 4, o + 8) === "IDAT") idat.push(b.subarray(o + 8, o + 8 + len));
    o += 12 + len;
  }
  const raw = inflateSync(Buffer.concat(idat));
  const stride = w * bpp;
  const out = Buffer.alloc(stride * h);
  const paeth = (a, c, d) => {
    const p = a + c - d, pa = Math.abs(p - a), pb = Math.abs(p - c), pc = Math.abs(p - d);
    return pa <= pb && pa <= pc ? a : pb <= pc ? c : d;
  };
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
      else if (f === 4) p = paeth(a, up, c);
      out[y * stride + x] = (v + p) & 255;
    }
  }
  return { w, h, bpp, data: out };
}

function px(p, x, y) {
  const i = (y * p.w + x) * p.bpp;
  return [p.data[i], p.data[i + 1], p.data[i + 2], p.bpp === 4 ? p.data[i + 3] : 255];
}
function frame(strip, i, fw) {
  const out = [];
  for (let y = 0; y < strip.h; y++) for (let x = 0; x < fw; x++) out.push(px(strip, i * fw + x, y));
  return out;
}
const same = (a, b) => a[0] === b[0] && a[1] === b[1] && a[2] === b[2] && a[3] === b[3];
const diff = (a, b) => a.reduce((n, p, i) => n + (same(p, b[i]) ? 0 : 1), 0);

const FIVE = {
  labfan: { w: 36, h: 33 },
  mgset: { w: 65, h: 34 },
  roomac: { w: 52, h: 78 },
  "roomac-floor": { w: 52, h: 64 },
  freon: { w: 48, h: 36 },
};

// Where each loop may change pixels (sprite coordinates, inclusive boxes).
const ALLOWED = {
  labfan: [[8, 4, 28, 24]],
  mgset: [[19, 2, 19, 2], [43, 2, 43, 2]],
  roomac: [[16, 36, 35, 54]],
  "roomac-floor": [[16, 36, 35, 54]],
  freon: [[8, 9, 39, 9], [8, 13, 39, 13], [8, 17, 39, 17], [8, 21, 39, 21]],
};
const inBoxes = (boxes, x, y) => boxes.some(([x0, y0, x1, y1]) => x >= x0 && x <= x1 && y >= y0 && y <= y1);

function load(n) {
  const still = readPng(pub("/rooms/servers/sprites/" + n + ".png"));
  const strip = readPng(pub("/rooms/servers/sprites/" + n + "-strip.png"));
  const fw = still.w;
  const frames = Array.from({ length: ROOM_FRAMES }, (_, i) => frame(strip, i, fw));
  const base = [];
  for (let y = 0; y < still.h; y++) for (let x = 0; x < still.w; x++) base.push(px(still, x, y));
  return { still, strip, fw, frames, base };
}

test("the five static cooling / power sprites each get a 24-frame strip on the shared clock", () => {
  assert.deepEqual(Object.keys(COOLING_POWER_STRIPS).sort(), Object.keys(FIVE).map((n) => "/rooms/servers/sprites/" + n + ".png").sort());
  const placed = new Set();
  for (const slot of SERVERS_ROOM.slots || []) for (const v of slot.variants || []) if (v.sprite) placed.add(v.sprite);
  for (const n of Object.keys(FIVE)) {
    const url = "/rooms/servers/sprites/" + n + ".png";
    assert.equal(spriteStrip(url), "/rooms/servers/sprites/" + n + "-strip.png", n + " is wired through spriteStrip");
    assert.equal(coolingPowerStrip(url), "/rooms/servers/sprites/" + n + "-strip.png");
    assert.ok(existsSync(pub(spriteStrip(url))), n + " strip exists");
    assert.ok(placed.has(url), n + " is placed in the servers room");
    const { still, strip } = load(n);
    assert.equal(still.w, FIVE[n].w);
    assert.equal(still.h, FIVE[n].h);
    assert.equal(strip.w, still.w * ROOM_FRAMES, n + ": 24 frames side by side");
    assert.equal(strip.h, still.h);
  }
  assert.equal(fanStrip("/rooms/servers/sprites/labfan.png"), null, "the lab fan is not a PSU fan");
  assert.equal(coolantStrip("/rooms/servers/sprites/freon.png"), null, "Freon draws no pipe");
  assert.equal(spriteStrip("/rooms/servers/sprites/psu400.png"), "/rooms/servers/sprites/psu400-strip.png");
  assert.equal(spriteStrip("/rooms/servers/sprites/chiller.png"), "/rooms/servers/sprites/chiller-strip.png");
});

test("every loop moves, closes seamlessly, and never changes the silhouette", () => {
  for (const n of Object.keys(FIVE)) {
    const { frames, base } = load(n);
    assert.ok(new Set(frames.map((f) => JSON.stringify(f))).size >= 4, n + ": the loop has motion");
    const steps = frames.map((f, i) => diff(f, frames[(i + 1) % ROOM_FRAMES]));
    const typical = Math.max(...steps.slice(0, ROOM_FRAMES - 1));
    assert.ok(steps[ROOM_FRAMES - 1] <= typical + 2, n + ": last->first step " + steps[ROOM_FRAMES - 1] + " > typical " + typical);
    for (const f of frames) for (let i = 0; i < f.length; i++) assert.equal(f[i][3], base[i][3], n + ": alpha changed");
  }
});

test("motion stays in anchored slots: only the fan discs, run lamps and louvre slots change", () => {
  for (const n of Object.keys(FIVE)) {
    const { fw, frames, base } = load(n);
    const moving = new Set();
    for (const f of frames) f.forEach((p, i) => { if (!same(p, base[i])) moving.add(i); });
    assert.ok(moving.size > 0, n + ": nothing moves");
    for (const i of moving) {
      const x = i % fw, y = Math.floor(i / fw);
      assert.ok(inBoxes(ALLOWED[n], x, y), n + ": pixel " + x + "," + y + " outside the anchored slots changed");
    }
    if (n === "labfan") {
      for (let i = 0; i < base.length; i++) {
        const [r, g, b] = base[i];
        if (r === 0x78 && g === 0x7c && b === 0x80) for (const f of frames) assert.ok(same(f[i], base[i]), "labfan guard moved at " + (i % fw) + "," + Math.floor(i / fw));
      }
    }
  }
});

test("no marquee: a frame is never another frame shifted sideways or vertically", () => {
  for (const n of Object.keys(FIVE)) {
    const { fw, frames, still } = load(n);
    const h = still.h;
    for (let i = 0; i < ROOM_FRAMES; i++) {
      for (let j = 0; j < ROOM_FRAMES; j++) {
        if (i === j || diff(frames[i], frames[j]) === 0) continue;
        for (const [dx, dy] of [[1, 0], [-1, 0], [2, 0], [-2, 0], [0, 1], [0, -1]]) {
          let eq = true;
          for (let y = 0; y < h && eq; y++) for (let x = 0; x < fw; x++) {
            const sx = x + dx, sy = y + dy;
            if (sx < 0 || sy < 0 || sx >= fw || sy >= h) continue;
            if (!same(frames[j][y * fw + x], frames[i][sy * fw + sx])) { eq = false; break; }
          }
          assert.ok(!eq, n + ": frame " + j + " is frame " + i + " panned by " + dx + "," + dy);
        }
      }
    }
  }
});

test("reduced motion holds frame 0, the resting pose (mgset and freon: the still itself)", () => {
  for (let clock = 0; clock < 240; clock++) assert.equal(stripFrame(clock, ROOM_FRAMES, true), 0);
  for (const n of ["mgset", "freon"]) {
    const { frames, base } = load(n);
    assert.equal(diff(frames[0], base), 0, n + ": frame 0 is the still");
  }
  for (const n of ["labfan", "roomac", "roomac-floor"]) {
    const { fw, frames, base } = load(n);
    frames[0].forEach((p, i) => {
      if (!same(p, base[i])) assert.ok(inBoxes(ALLOWED[n], i % fw, Math.floor(i / fw)), n + ": frame 0 differs from the still outside the fan");
    });
  }
});

test("the generator is deterministic and matches the committed strips", () => {
  const r = spawnSync("python3", ["scripts/art/cooling_power_strips.py", "--check"], { cwd: root, encoding: "utf8" });
  if (r.error) return;
  assert.equal(r.status, 0, r.stdout + r.stderr);
});
