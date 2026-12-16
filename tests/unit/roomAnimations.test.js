// Room animations (Dec 4, 2026): the shared clock (24 frames, 70 ms, paused when
// hidden / off-screen, held still with reduced motion), the blinking rack, case and
// Cray lights, the mine card fans, the case fans and the CRT roll.
import { test } from "node:test";
import assert from "node:assert/strict";
import { existsSync, readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { inflateSync } from "node:zlib";
import { MOTH_AREA, MOTH_H, MOTH_LOOP, MOTH_W, mothPixels, mothsAt, paintMoths } from "../../src/lib/rooms/moths.js";
import {
  ROOM_FRAMES,
  ROOM_FRAME_MS,
  ROOM_LOOP_MS,
  LED_FRAMES,
  clockActive,
  startRoomClock,
  stripFrame,
  setRoomCovered,
  isRoomCovered,
  isRoomClockIdle,
} from "../../src/lib/roomClock.js";
import {
  LED_SITES,
  LED_KINDS,
  FAN_STRIPS,
  COOLANT_STRIPS,
  coolantStrip,
  spriteStrip,
  TAIL_FAN_CARDS,
  TAIL_BLOWER_CARDS,
  wallFanFor,
  fanStrip,
  NO_BAKED_SHADOW,
  hasLeds,
  ledOn,
  ledPattern,
  ledsFor,
  screenStrip,
  tailStrip,
} from "../../src/lib/rooms/roomAnim.js";
import {
  lightingFromPixels,
  LIGHT_SOURCES,
  lightSourcesFor,
  lampPoolPixels,
  deskLampGlowPixels,
  glowSpill,
  SPILL_REACH,
  windowDustZone,
  catchLampLight,
  lampFlicker,
  FLICKER_AMP,
  dustMotes,
  DUST_COUNT,
  DUST_LOOP,
  listShadeEras,
  shadeChannels,
} from "../../src/lib/rooms/roomShade.js";
import { BENCH_ROOM, SERVERS_ROOM } from "../../src/lib/rooms/index.js";
import { PARTS } from "../../src/lib/facilities.js";
import { normalizePrefs } from "../../src/lib/gamePrefs.js";
import { TAPE_ANIM, PACK_ANIM, PACK_STRIP_PARTS, STORAGE_STRIP_PARTS, storageLayout, storageLoopFrames } from "../../src/lib/rooms/storageRoom.js";
import { mineLayout } from "../../src/lib/rooms/mineRoom.js";
import { monitorFlickerKind } from "../../src/lib/rooms/roomConditions.js";
import { HOWTO_GUIDES } from "../../src/lib/howto.js";

const publicFile = (url) => fileURLToPath(new URL(`../../public${url}`, import.meta.url));
const src = (p) => readFileSync(fileURLToPath(new URL(`../../${p}`, import.meta.url)), "utf8");
const pngSize = (url) => {
  const b = readFileSync(publicFile(url));
  return { w: b.readUInt32BE(16), h: b.readUInt32BE(20) };
};

// Minimal PNG reader (8-bit RGBA or RGB, not interlaced) for the strip checks.
function readPng(url) {
  const b = readFileSync(publicFile(url));
  const w = b.readUInt32BE(16);
  const h = b.readUInt32BE(20);
  const type = b[25];
  const bpp = type === 6 ? 4 : type === 2 ? 3 : 0;
  assert.ok(bpp, `${url}: colour type ${type}`);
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
  return { w, h, bpp, data: out };
}
const frameLuma = (png, frame, fw) => {
  let sum = 0;
  let n = 0;
  for (let y = 0; y < png.h; y++) {
    for (let x = frame * fw; x < (frame + 1) * fw; x++) {
      const o = (y * png.w + x) * png.bpp;
      if (png.bpp === 4 && png.data[o + 3] === 0) continue;
      sum += 0.299 * png.data[o] + 0.587 * png.data[o + 1] + 0.114 * png.data[o + 2];
      n++;
    }
  }
  return sum / n;
};

// ---- the clock ----------------------------------------------------------

function fakeTimers() {
  let now = 0;
  let next = 1;
  const pending = new Map();
  return {
    set(fn, ms) {
      const id = next++;
      pending.set(id, { at: now + ms, fn });
      return id;
    },
    clear(id) {
      pending.delete(id);
    },
    advance(ms) {
      const end = now + ms;
      for (;;) {
        const due = [...pending.entries()].filter(([, t]) => t.at <= end).sort((a, b) => a[1].at - b[1].at)[0];
        if (!due) break;
        now = due[1].at;
        pending.delete(due[0]);
        due[1].fn();
      }
      now = end;
    },
    get count() {
      return pending.size;
    },
  };
}
function fakeDoc() {
  const subs = new Set();
  return {
    hidden: false,
    addEventListener(_t, fn) { subs.add(fn); },
    removeEventListener(_t, fn) { subs.delete(fn); },
    fire() { subs.forEach((fn) => fn()); },
    get listeners() { return subs.size; },
  };
}

test("the room loop is the approved reel loop: 24 frames of 70 ms", () => {
  assert.equal(ROOM_FRAMES, 24);
  assert.equal(ROOM_FRAME_MS, 70);
  assert.equal(ROOM_LOOP_MS, 1680);
  assert.equal(TAPE_ANIM.frames, ROOM_FRAMES);
  assert.equal(TAPE_ANIM.durationMs, ROOM_FRAME_MS);
  assert.equal(LED_FRAMES % ROOM_FRAMES, 0, "the light pattern wraps on a whole reel turn");
});

test("the clock steps one frame every 70 ms and wraps after 24", () => {
  const t = fakeTimers();
  const seen = [];
  const clock = startRoomClock({ frames: ROOM_FRAMES, durationMs: ROOM_FRAME_MS, onFrame: (f) => seen.push(f), isHidden: () => false, visibility: null, timers: t });
  t.advance(69);
  assert.deepEqual(seen, []);
  t.advance(1);
  assert.deepEqual(seen, [1]);
  t.advance(70 * 22);
  assert.equal(seen.length, 23);
  assert.equal(seen[22], 23);
  t.advance(70);
  assert.equal(seen[23], 0, "frame 23 wraps to 0");
  t.advance(ROOM_LOOP_MS);
  assert.equal(seen.length, 24 + 24);
  clock.stop();
  t.advance(1000);
  assert.equal(seen.length, 48, "no frames after stop");
  assert.equal(t.count, 0, "stop leaves no timer behind");
});

test("the clock pauses while the page is hidden and resumes when it is back", () => {
  const t = fakeTimers();
  const doc = fakeDoc();
  const seen = [];
  const clock = startRoomClock({ frames: 24, durationMs: 70, onFrame: (f) => seen.push(f), isHidden: () => doc.hidden, visibility: doc, timers: t });
  t.advance(140);
  assert.deepEqual(seen, [1, 2]);
  doc.hidden = true;
  t.advance(70);              // the pending step sees the hidden page and stops
  assert.equal(t.count, 0, "no timer runs while hidden");
  const before = seen.length;
  t.advance(5000);
  assert.equal(seen.length, before, "nothing advances while hidden");
  doc.hidden = false;
  doc.fire();
  t.advance(70);
  assert.equal(seen.length, before + 1, "resumes after visibilitychange");
  doc.fire();                 // a second event must not start a second timer
  assert.equal(t.count, 1);
  clock.stop();
  assert.equal(doc.listeners, 0);
});

test("reduced motion, an off-screen room or nothing to animate never starts the clock", () => {
  assert.equal(clockActive({ animate: true, reduce: false, onScreen: true, frames: 24 }), true);
  assert.equal(clockActive({ animate: true, reduce: true, onScreen: true, frames: 24 }), false, "reduced motion");
  assert.equal(clockActive({ animate: true, reduce: false, onScreen: false, frames: 24 }), false, "off-screen");
  assert.equal(clockActive({ animate: false, reduce: false, onScreen: true, frames: 24 }), false, "nothing to animate");
  assert.equal(clockActive({ animate: true, reduce: false, onScreen: true, frames: 1 }), false);
  // Reduced motion holds frame 0 of every strip, whatever the clock says.
  for (const f of [0, 5, 23, 99]) assert.equal(stripFrame(f, 24, true), 0);
  assert.equal(stripFrame(30, 24, false), 6);
  assert.equal(stripFrame(24, 24, false), 0);
  const hook = src("src/components/game/roomFrame.js");
  assert.match(hook, /clockActive\(/);
  assert.match(hook, /startRoomClock\(/);
  assert.match(hook, /useReducedMotion\(\)/);
  assert.match(hook, /IntersectionObserver/);
  assert.match(hook, /isRoomClockIdle/);
  assert.match(hook, /readPrefs/);
});

test("the clock ticks at the strip frame rate, never at the display refresh", () => {
  // 70 ms is the approved reel (~14 fps). A 144 Hz phone must not be billed 144 times a second.
  assert.equal(ROOM_FRAME_MS, 70);
  const clock = src("src/lib/roomClock.js");
  const hook = src("src/components/game/roomFrame.js");
  const strip = src("src/components/game/RoomStrip.jsx");
  const ambient = src("src/components/game/RoomAmbient.jsx");
  for (const [name, body] of [["roomClock", clock], ["roomFrame", hook], ["RoomStrip", strip], ["RoomAmbient", ambient]]) {
    assert.doesNotMatch(body, /requestAnimationFrame\s*\(/, `${name} must not use rAF`);
  }
  assert.match(clock, /timers\.set\(step, durationMs\)/);
  const t = fakeTimers();
  const seen = [];
  const c = startRoomClock({ frames: 24, durationMs: ROOM_FRAME_MS, onFrame: (f) => seen.push(f), isHidden: () => false, visibility: null, timers: t });
  t.advance(ROOM_FRAME_MS * 10);
  assert.equal(seen.length, 10, "one onFrame per durationMs, no extras");
  c.stop();
});

test("a panel over the room stops the clock and resumes when it closes", () => {
  setRoomCovered(false);
  const t = fakeTimers();
  const doc = fakeDoc();
  const seen = [];
  const clock = startRoomClock({ frames: 24, durationMs: 70, onFrame: (f) => seen.push(f), isHidden: () => isRoomClockIdle() || doc.hidden, visibility: doc, timers: t });
  t.advance(140);
  const before = seen.length;
  assert.ok(before >= 1);
  setRoomCovered(true);
  assert.equal(isRoomCovered(), true);
  doc.fire();
  t.advance(70);
  assert.equal(t.count, 0, "no timer runs while a panel covers the room");
  const mid = seen.length;
  t.advance(2000);
  assert.equal(seen.length, mid, "nothing advances under a panel");
  setRoomCovered(false);
  doc.fire();
  t.advance(70);
  assert.equal(seen.length, mid + 1, "resumes when the panel closes");
  clock.stop();
  setRoomCovered(false);
});

// ---- the lights ---------------------------------------------------------

function runs(p) {
  const out = [];
  let i = 0;
  while (i < p.length) {
    let j = i;
    while (j < p.length && p[j] === p[i]) j++;
    out.push({ v: p[i], len: j - i, first: i === 0, last: j === p.length });
    i = j;
  }
  return out;
}

test("every blink pattern is a fixed loop of whole reel turns, the same on every phone", () => {
  const a = ledPattern("D", 12345);
  assert.equal(a.length, LED_FRAMES);
  assert.deepEqual([...a], [...ledPattern("D", 12345)]);
  assert.equal(ledOn("D", 12345, 3), ledOn("D", 12345, 3 + LED_FRAMES));
  assert.equal(ledOn("D", 12345, 3), ledOn("D", 12345, 3 - LED_FRAMES));
});

test("no light flashes faster than about 3 times a second (an on run is 2+ frames, a whole blink 5+)", () => {
  for (const kind of LED_KINDS) {
    for (let seed = 1; seed <= 300; seed++) {
      const rs = runs(ledPattern(kind, seed));
      for (let i = 1; i < rs.length - 1; i++) {
        if (rs[i].v === 1) assert.ok(rs[i].len >= 2, `${kind}#${seed}: on run of ${rs[i].len}`);
        if (rs[i].v === 1 && rs[i + 1] && !rs[i + 1].last) assert.ok(rs[i].len + rs[i + 1].len >= 5, `${kind}#${seed}: blink of ${rs[i].len + rs[i + 1].len} frames`);
      }
    }
  }
});

test("lights blink irregularly and out of step", () => {
  for (const kind of ["L", "D", "H", "P"]) {
    const seen = new Set();
    for (let seed = 1; seed <= 40; seed++) seen.add([...ledPattern(kind, seed)].join(""));
    assert.ok(seen.size >= 38, `${kind}: 40 lights give ${seen.size} different patterns`);
    for (let seed = 1; seed <= 40; seed++) {
      const lit = ledPattern(kind, seed).reduce((n, v) => n + v, 0);
      assert.ok(lit > LED_FRAMES * 0.12 && lit < LED_FRAMES * 0.88, `${kind}#${seed} lit ${lit}/${LED_FRAMES}`);
    }
  }
  // Within one loop each kind has several different run lengths, not a metronome.
  for (const kind of ["L", "D", "H"]) {
    const lens = new Set(runs(ledPattern(kind, 7)).map((r) => `${r.v}:${r.len}`));
    assert.ok(lens.size >= 5, `${kind} run lengths ${[...lens]}`);
  }
  // Status lights stay on nearly all the time.
  for (let seed = 1; seed <= 40; seed++) {
    const lit = ledPattern("S", seed).reduce((n, v) => n + v, 0);
    assert.ok(lit >= LED_FRAMES - 4, `S#${seed}`);
  }
  // Two racks of the same model and the lights on one rack differ.
  const a = ledsFor("/rooms/servers/sprites/rack1.png", "servers:52,89");
  const b = ledsFor("/rooms/servers/sprites/rack1.png", "servers:300,89");
  assert.equal(a.length, b.length);
  assert.notEqual(a[10].seed, b[10].seed);
  const sameFrame = (leds) => leds.filter((l) => l.kind !== "S").map((l) => (ledOn(l.kind, l.seed, 40) ? 1 : 0)).join("");
  assert.notEqual(sameFrame(a), sameFrame(b));
  const ones = sameFrame(a).split("").filter((c) => c === "1").length;
  const total = sameFrame(a).length;
  assert.ok(ones > total * 0.2 && ones < total * 0.8, `${ones}/${total} lit at one instant`);
  assert.equal(ledsFor("/rooms/servers/sprites/rack1.png", "servers:52,89"), a, "cached, so the canvas does not redraw for nothing");
  assert.equal(ledsFor("/rooms/servers/sprites/nope.png"), null);
});

test("every light sits inside its sprite, on the right kind, and the lamp colours are valid", () => {
  for (const [key, sites] of Object.entries(LED_SITES)) {
    const url = `${key}.png`;
    assert.ok(existsSync(publicFile(url)), url);
    const { w, h } = pngSize(url);
    assert.ok(sites.length > 0, key);
    for (const [x, y, lw, lh, kind, on, off] of sites) {
      assert.ok(x >= 0 && y >= 0 && x + lw <= w && y + lh <= h, `${key}: ${x},${y} ${lw}x${lh} outside ${w}x${h}`);
      assert.ok(LED_KINDS.includes(kind), `${key}: kind ${kind}`);
      assert.match(on, /^#[0-9a-f]{6}$/);
      assert.match(off, /^#[0-9a-f]{6}$/);
      assert.notEqual(on, off);
    }
  }
  assert.ok(hasLeds("/rooms/servers/sprites/cray1.png"));
  assert.ok(hasLeds("/rooms/servers/sprites/xmp.png"));
  assert.ok(hasLeds("/rooms/bench/sprites/cases/haf932.png"));
  assert.ok(sites("rack1") > 100 && sites("rack4") > 60);
  assert.deepEqual(new Set(LED_SITES["/rooms/servers/sprites/cray1"].map((s) => s[4])), new Set(["P"]));
  assert.deepEqual(new Set(LED_SITES["/rooms/servers/sprites/xmp"].map((s) => s[4])), new Set(["P"]));
  function sites(n) { return LED_SITES[`/rooms/servers/sprites/${n}`].length; }
});

test("a room variant is exactly its sprite's size, so a light's sprite pixel is the room pixel", () => {
  for (const room of [BENCH_ROOM, SERVERS_ROOM]) {
    for (const slot of room.slots) {
      for (const v of slot.variants || []) {
        if (!v.sprite || !hasLeds(v.sprite)) continue;
        const { w, h } = pngSize(v.sprite);
        assert.deepEqual([v.w, v.h], [w, h], `${v.sprite} in ${slot.id}`);
      }
    }
  }
});

test("lit lamps on cases: green power lights stay on, the red disk light on the open tower flickers", () => {
  const mid = LED_SITES["/rooms/bench/sprites/case-mid"];
  assert.deepEqual(mid.map((s) => s[4]), ["S", "H"]);
  for (const [k, sites] of Object.entries(LED_SITES)) {
    if (!k.includes("/cases/")) continue;
    assert.equal(sites.length, 1, k);
    assert.equal(sites[0][4], "H", k);
  }
});

// ---- strips -------------------------------------------------------------

test("every strip is 24 sprites wide, the same height as its sprite", () => {
  const pairs = [];
  for (const id of [...TAIL_FAN_CARDS, ...TAIL_BLOWER_CARDS]) pairs.push([`/rooms/mine/tail-${id}.png`, tailStrip(id)]);
  for (const [sprite, { strip }] of Object.entries(FAN_STRIPS)) pairs.push([sprite, strip]);
  for (const v of BENCH_ROOM.monitorDisplay.monitors) {
    for (const slot of BENCH_ROOM.slots) {
      for (const variant of slot.variants || []) {
        if (variant.unlockId !== v.unlockId || !variant.screenVariants) continue;
        for (const s of Object.values(variant.screenVariants)) pairs.push([s.sprite, screenStrip(s.sprite, "color")]);
      }
    }
  }
  assert.ok(pairs.length >= 8 + 3 + 9);
  const wall = pngSize("/rooms/mine/fan-2021-strip.png");
  assert.deepEqual(wall, { w: 42 * ROOM_FRAMES, h: 40 });
  for (const [sprite, strip] of pairs) {
    assert.ok(existsSync(publicFile(strip)), strip);
    const a = pngSize(sprite);
    const b = pngSize(strip);
    assert.deepEqual(b, { w: a.w * ROOM_FRAMES, h: a.h }, strip);
  }
});

test("the mine fans: open-air, vented and blower tails all have a strip, and the mine plays them", () => {
  assert.deepEqual(TAIL_FAN_CARDS, ["raster3060", "raster3090", "raster4090", "alder6990"]);
  assert.deepEqual(TAIL_BLOWER_CARDS, ["artix5870", "artix5970", "alder7970", "raster1080"]);
  for (const id of [...TAIL_FAN_CARDS, ...TAIL_BLOWER_CARDS]) {
    assert.equal(tailStrip(id), `/rooms/mine/tail-${id}-strip.png`);
  }
  assert.equal(tailStrip("unknown-card"), null);
  const layout = mineLayout({ biz: [], facilities: { mine: { "rack-t6": 1, raster3060: 2, artix5870: 1 } } });
  assert.ok(layout.frames.length >= 1);
  const jsx = src("src/components/game/MineRoom.jsx");
  assert.match(jsx, /tailStrip\(/);
  assert.match(jsx, /wallFanFor\(/);
  assert.match(jsx, /data-mine-wall-fan/);
  assert.match(jsx, /running && \(layout\.total > 0 \|\| wallFan \|\| anyAmbient\)/, "fans only turn while the mine runs");
  assert.ok(wallFanFor("/rooms/mine/base-2021.png"));
  assert.equal(wallFanFor("/rooms/mine/base-2011.png"), null);
  assert.equal(wallFanFor("/rooms/mine/base-2017.png"), null);
});

test("every installed mine GPU slot gets an animation overlay, and the 5870 exhaust is visible", () => {
  const gpus = PARTS.filter((p) => p.kind === "gpu" && p.fits.includes("mine"));
  assert.ok(gpus.length >= 8, "expected every mine card type");
  for (const p of gpus) {
    const url = tailStrip(p.id);
    assert.ok(url, `${p.id} has no tail strip`);
    assert.ok(existsSync(publicFile(url)), url);
  }
  const layout = mineLayout({
    biz: [],
    facilities: { mine: { "rack-t12": 1, alder6990: 2, artix5870: 1, raster3060: 3, raster3090: 3, raster4090: 3 } },
  });
  const cards = layout.frames.flatMap((f) => f.cards);
  assert.equal(cards[0].cardId, "artix5870", "bottom-row slot 0 is the 5870 in this fill order");
  for (const [i, c] of cards.entries()) {
    assert.ok(tailStrip(c.cardId), `slot ${i} (${c.cardId}) has no animation overlay`);
  }
  const png = readPng("/rooms/mine/tail-artix5870-strip.png");
  const fw = png.w / ROOM_FRAMES;
  let max = 0;
  for (let y = 0; y < png.h; y++) {
    for (let x = 0; x < fw; x++) {
      let lo = 255, hi = 0;
      for (let f = 0; f < ROOM_FRAMES; f++) {
        const i = (y * png.w + f * fw + x) * 4;
        const L = 0.299 * png.data[i] + 0.587 * png.data[i + 1] + 0.114 * png.data[i + 2];
        lo = Math.min(lo, L); hi = Math.max(hi, L);
      }
      max = Math.max(max, hi - lo);
    }
  }
  assert.ok(max >= 20, `5870 exhaust range ${max} is still invisible at phone size`);
});

test("the case fans: the open AT desktop, the open tower and the HAF 932 have one", () => {
  assert.equal(fanStrip("/rooms/bench/sprites/cases/haf932.png"), "/rooms/bench/sprites/cases/haf932-strip.png");
  assert.equal(fanStrip("/rooms/bench/sprites/case-atdesk-open.png"), "/rooms/bench/sprites/case-atdesk-open-strip.png");
  assert.equal(fanStrip("/rooms/bench/sprites/case-mid.png"), "/rooms/bench/sprites/case-mid-strip.png");
  assert.equal(fanStrip("/rooms/bench/sprites/cases/mesh.png"), null, "a mesh front shows no blades");
});

test("the CRT: scan lines and a phosphor drift, nothing that flashes; a flat panel keeps its still", () => {
  assert.equal(screenStrip("/rooms/bench/sprites/screens/y-5151-green.png", "green"), "/rooms/bench/sprites/screens/y-5151-green-strip.png");
  assert.equal(screenStrip("/rooms/bench/sprites/screens/y-5151-green.png", "lcd_oled"), null);
  assert.equal(monitorFlickerKind("27-inch IPS HDR, no flicker", "color"), "lcd_oled");
  for (const name of ["y-5151-green", "y-8513-color", "y-ms3d-amber"]) {
    const url = `/rooms/bench/sprites/screens/${name}-strip.png`;
    const png = readPng(url);
    const fw = png.w / ROOM_FRAMES;
    const luma = Array.from({ length: ROOM_FRAMES }, (_, f) => frameLuma(png, f, fw));
    const mean = luma.reduce((a, b) => a + b, 0) / luma.length;
    let worst = 0;
    for (let f = 0; f < ROOM_FRAMES; f++) worst = Math.max(worst, Math.abs(luma[f] - luma[(f + 1) % ROOM_FRAMES]));
    assert.ok(worst / mean < 0.03, `${name}: neighbouring frames differ by ${((worst / mean) * 100).toFixed(1)}%`);
    assert.ok(Math.max(...luma) / Math.min(...luma) < 1.1, `${name}: the whole loop stays within 10% brightness`);
  }
  const jsx = src("src/components/game/FacilityRoom.jsx");
  assert.doesNotMatch(jsx, /FLICKER/, "the old 0.48-opacity strobe is gone");
  assert.doesNotMatch(jsx, /opacity:\s*brightness/);
});

test("the Cray panel lights are slow and calm", () => {
  for (const key of ["/rooms/servers/sprites/cray1", "/rooms/servers/sprites/xmp"]) {
    const sites = LED_SITES[key];
    assert.ok(sites.length >= 7, key);
    for (const [, , , , kind] of sites) assert.equal(kind, "P");
  }
  for (let seed = 1; seed <= 100; seed++) {
    const rs = runs(ledPattern("P", seed)).filter((r) => !r.first && !r.last);
    for (const r of rs) assert.ok(r.len >= 4, `P#${seed} run ${r.len}`);
  }
});

test("the new motion is in How to Play, with the reduced-motion note", () => {
  const text = (id) => HOWTO_GUIDES.find((g) => g.id === id).lines.join(" ");
  assert.match(text("howto-servers"), /lights blink.*Reduce motion/s);
  assert.match(text("howto-bench"), /fan that spins.*scan line.*Reduce motion/s);
  assert.match(text("howto-mine"), /fan blades.*Reduce motion/s);
  assert.equal(normalizePrefs({}).roomAnim, true);
  assert.equal(normalizePrefs({ roomAnim: false }).roomAnim, false);
  const settings = src("src/components/game/SettingsControls.jsx");
  assert.match(settings, /data-room-anim/);
  assert.match(settings, /ROOM ANIMATIONS/);
});


// ---- pixel lock, era shading, flicker, dust, doors ----------------------

function rgbaFromPng(url) {
  const png = readPng(url);
  const { w, h, bpp, data } = png;
  const out = new Uint8ClampedArray(w * h * 4);
  for (let i = 0, p = 0; i < w * h; i++, p += bpp) {
    const o = i * 4;
    out[o] = data[p];
    out[o + 1] = data[p + 1];
    out[o + 2] = data[p + 2];
    out[o + 3] = bpp === 4 ? data[p + 3] : 255;
  }
  return { w, h, data: out };
}

function pixel(rgba, x, y) {
  const i = (y * rgba.w + x) * 4;
  return [rgba.data[i], rgba.data[i + 1], rgba.data[i + 2]];
}

function isBrass(c) {
  const [r, g, b] = c;
  return r > 120 && g > 80 && r > b + 30 && g > b && r - b > 40;
}

test("strip layers are pixel-locked: one exact-size canvas per strip, never an offset <img>", () => {
  const strip = src("src/components/game/RoomStrip.jsx");
  // the frame is blitted 1:1 from the strip into a canvas one frame wide
  assert.match(strip, /ctx\.drawImage\(img, show \* fw, 0, fw, fh, 0, 0, fw, fh\)/);
  assert.match(strip, /imageSmoothingEnabled = false/);
  assert.doesNotMatch(strip, /left: `\$\{-show \* 100}%`/, "left:-N*100% on an <img> still shifts pixels at fractional device scales");
  assert.doesNotMatch(strip, /translateX\(-`?\$\{?\(show \* 100\) \/ frames/);
  const room = src("src/components/game/FacilityRoom.jsx");
  assert.doesNotMatch(room, /translateX\(-\$\{?\(show \* 100\) \/ n/);
});

test("every era of every room has a shading entry, derived from that backdrop", () => {
  const eras = listShadeEras();
  const rooms = new Map();
  for (const e of eras) {
    assert.ok(e.backdrop && e.era && e.room, JSON.stringify(e));
    assert.ok(existsSync(publicFile(e.backdrop)), e.backdrop);
    rooms.set(e.room, (rooms.get(e.room) || 0) + 1);
  }
  assert.equal(rooms.get("servers"), 4);
  assert.ok(rooms.get("bench") >= 1);
  assert.equal(rooms.get("mine"), 3);
  assert.equal(rooms.get("storage"), 4);
  for (const e of eras) {
    const { w, h, data } = rgbaFromPng(e.backdrop);
    assert.ok(lightSourcesFor(e.backdrop), `${e.backdrop} has no LIGHT_SOURCES entry`);
    const lit = lightingFromPixels(data, w, h, lightSourcesFor(e.backdrop));
    assert.equal(lit.w, w);
    assert.equal(lit.scaleR.length, w * h);
    const mid = shadeChannels(128, 128, 128, Math.floor(w / 2), Math.floor(h / 2), lit);
    assert.ok(mid.every((v) => v >= 0 && v <= 255));
  }
});

function litBy(url) {
  const { w, h, data } = rgbaFromPng(url);
  return { w, h, data, lit: lightingFromPixels(data, w, h, lightSourcesFor(url)) };
}

test("registered light sources sit on real lamp / window pixels, and only where the art has them", () => {
  for (const [url, s] of Object.entries(LIGHT_SOURCES)) {
    const im = rgbaFromPng(url);
    if (s.hanging) {
      const c = pixel(im, s.hanging.x, s.hanging.y);
      assert.ok(luma(c) > 170 && c[0] > c[2] + 25, `${url}: no bright warm bulb at ${s.hanging.x},${s.hanging.y} (${c})`);
    }
    if (s.desk) {
      let green = 0;
      for (let y = s.desk.y - 12; y <= s.desk.y + 4; y++) {
        for (let x = s.desk.x - 14; x <= s.desk.x + 14; x++) {
          const [r, g, b] = pixel(im, x, y);
          if (g > r + 20 && g > b + 25) green++;
        }
      }
      assert.ok(green > 20, `${url}: no green lamp shade near the desk lamp point (${green})`);
    }
    if (s.window) {
      const [x0, y0, x1, y1] = s.window.frame;
      let bright = 0, n = 0;
      for (let y = y0 + 6; y < y1 - 6; y += 2) for (let x = x0 + 6; x < x1 - 6; x += 2) { n++; if (luma(pixel(im, x, y)) > 110) bright++; }
      assert.ok(bright / n > 0.45, `${url}: window frame ${s.window.frame} is not mostly glass (${bright}/${n})`);
    }
  }
  assert.ok(LIGHT_SOURCES["/rooms/servers/base-raised.png"].hanging);
  assert.equal(LIGHT_SOURCES["/rooms/servers/base-1930s.png"].hanging, undefined);
  assert.ok(LIGHT_SOURCES["/rooms/bench/base.png"].desk);
  // the BitBark coin / orange doors / fluorescent tubes are not lamps
  assert.deepEqual(LIGHT_SOURCES["/rooms/mine/base-2017.png"], {});
  assert.deepEqual(LIGHT_SOURCES["/rooms/mine/base-2021.png"], {});
  for (const g of ["g1", "g2", "g3", "g4"]) {
    const s = LIGHT_SOURCES[`/rooms/servers-storage/base-${g}.png`];
    assert.equal(s.hanging, undefined);
    assert.equal(s.desk, undefined);
  }
});

function luma(c) {
  return 0.299 * c[0] + 0.587 * c[1] + 0.114 * c[2];
}

test("lamp flicker stays inside ±3-4% and does not strobe", () => {
  const vals = Array.from({ length: 120 }, (_, f) => lampFlicker(f, 1, 120));
  for (const v of vals) {
    assert.ok(v >= 1 - 0.04 - 1e-9 && v <= 1 + 0.04 + 1e-9, v);
  }
  let worst = 0;
  for (let i = 0; i < vals.length; i++) worst = Math.max(worst, Math.abs(vals[i] - vals[(i + 1) % vals.length]));
  assert.ok(worst < 0.015, `adjacent-frame jump ${worst} would read as a strobe`);
  assert.ok(Math.max(...vals) - Math.min(...vals) > 0.04, "the loop actually varies");
  assert.equal(FLICKER_AMP, 0.035);
});

test("dust motes drift in the air beside a window: never inside the glass or frame, never in a room with no window", () => {
  const { lit } = litBy("/rooms/bench/base.png");
  assert.ok(lit.shaft);
  const [fx0, fy0, fx1, fy1] = lit.shaft.frame;
  for (const frame of [0, 12, 60, 111, 200]) {
    const motes = dustMotes(frame, lit);
    assert.equal(motes.length, DUST_COUNT);
    for (const m of motes) {
      assert.equal(lit.shaft.mask[m.y * lit.w + m.x], 1, `mote at ${m.x},${m.y} left the zone`);
      const inFrame = m.x >= fx0 - 3 && m.x <= fx1 + 3 && m.y >= fy0 - 3 && m.y <= fy1 + 3;
      assert.ok(!inFrame, `mote at ${m.x},${m.y} is inside the window glass/frame`);
    }
  }
  for (const url of ["/rooms/mine/base-2011.png", "/rooms/mine/base-2017.png", "/rooms/mine/base-2021.png"]) {
    assert.deepEqual(dustMotes(12, litBy(url).lit), [], `${url} has no window, so no dust`);
  }
});

test("dust motes loop seamlessly: the last frame flows into the first, with no snap", () => {
  const { lit } = litBy("/rooms/bench/base.png");
  assert.equal(DUST_LOOP, 120);
  const pos = (f) => dustMotes(f, lit, DUST_LOOP).map((m) => [m.x, m.y, m.alpha ?? 1]);
  assert.deepEqual(pos(0), pos(DUST_LOOP), "frame 0 and frame loop must match");
  const step = (a, b) => Math.max(0, ...a.map((p, i) => Math.hypot(p[0] - b[i][0], p[1] - b[i][1]) + Math.abs(p[2] - b[i][2])));
  let typical = 0;
  for (let f = 0; f < DUST_LOOP - 1; f++) typical = Math.max(typical, step(pos(f), pos(f + 1)));
  const wrap = step(pos(DUST_LOOP - 1), pos(0));
  assert.ok(typical > 0, "motes actually move");
  assert.ok(wrap <= typical + 1e-9, `wrap step ${wrap} exceeds typical frame step ${typical}`);
});

test("lamp pool, desk glow and screen spill fall smoothly to zero: no clipped rectangles", () => {
  const raised = litBy("/rooms/servers/base-raised.png").lit;
  const pool = lampPoolPixels(raised, 1.03);
  const { w, h } = raised;
  const alphaAt = (arr, x, y) => arr[(y * w + x) * 4 + 3];
  let max = 0;
  for (let i = 3; i < pool.length; i += 4) max = Math.max(max, pool[i]);
  assert.ok(max > 20 && max < 140, `pool peak alpha ${max}`);
  // every pixel the pool touches is within its radius, and alpha at the radius edge is ~0
  const R = raised.hangingLamp.radius;
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
    if (alphaAt(pool, x, y) > 0) assert.ok(Math.hypot(x - raised.hangingLamp.cx, y - raised.hangingLamp.cy) <= R + 1);
  }
  // no hard step: neighbouring alphas differ by a small amount
  let step = 0;
  for (let y = 0; y < h; y++) for (let x = 1; x < w; x++) step = Math.max(step, Math.abs(alphaAt(pool, x, y) - alphaAt(pool, x - 1, y)));
  assert.ok(step <= 14, `pool has a hard edge (step ${step})`);

  const bench = litBy("/rooms/bench/base.png").lit;
  for (const f of [1 + FLICKER_AMP, 1 - FLICKER_AMP]) {
    const glow = deskLampGlowPixels(bench, f);
    let s = 0, mx = 0;
    for (let y = 0; y < h; y++) for (let x = 1; x < bench.w; x++) {
      const a = glow[(y * bench.w + x) * 4 + 3], b = glow[(y * bench.w + x - 1) * 4 + 3];
      s = Math.max(s, Math.abs(a - b)); mx = Math.max(mx, a);
    }
    assert.ok(mx > 8 && mx <= 40, `desk glow peak ${mx}`);
    assert.ok(s <= 5, `desk glow has a hard edge (step ${s})`);
    // nothing at the glow bounds
    const R2 = bench.deskLamp.radius;
    for (let y = 0; y < h; y++) for (let x = 0; x < bench.w; x++) {
      if (glow[(y * bench.w + x) * 4 + 3] > 0) assert.ok(Math.hypot(x - bench.deskLamp.cx, (y - bench.deskLamp.cy) * 1.1) < R2);
    }
  }
  assert.equal(deskLampGlowPixels(bench, 1).every((v) => v === 0), true, "no change at steady brightness");

  const rect = { x: 150, y: 90, w: 30, h: 20, r: 90, g: 220, b: 120 };
  const spill = glowSpill([rect], 0, bench);
  let rs = 0;
  const inRect = (x, y) => x >= rect.x && x < rect.x + rect.w && y >= rect.y && y < rect.y + rect.h;
  for (let y = 0; y < h; y++) for (let x = 1; x < bench.w; x++) if (!inRect(x, y) && !inRect(x - 1, y)) rs = Math.max(rs, Math.abs(spill[(y * bench.w + x) * 4 + 3] - spill[(y * bench.w + x - 1) * 4 + 3]));
  assert.ok(rs <= 14, `screen spill steps ${rs}`);
  assert.equal(spill[(rect.y + 5) * bench.w * 4 + (rect.x + 5) * 4 + 3], 0, "nothing is drawn over the screen itself");
  assert.equal(spill[((rect.y + 5) * bench.w + rect.x - SPILL_REACH) * 4 + 3], 0, "zero at the reach");
  assert.ok(spill[((rect.y + 5) * bench.w + rect.x - 2) * 4 + 3] > 0);
});

test("a moth keeps its shape and darkness in the lamp light; only its glint takes the lamp colour", () => {
  const lamp = { cx: 20, cy: 20, color: [233, 189, 106] };
  const px = new Uint8ClampedArray(8 * 4);
  const put = (i, r, g, b, a = 255) => { px.set([r, g, b, a], i * 4); };
  put(0, 60, 50, 40);        // dark wing
  put(1, 120, 100, 80);      // mid wing
  put(2, 250, 230, 150);     // glint
  put(3, 0, 0, 0, 0);        // empty
  catchLampLight(px, 8, 1, 18, 20, lamp, 1, { frames: 1 });
  assert.ok(px[0] < 100 && px[1] < 90, `dark wing washed out: ${[px[0], px[1], px[2]]}`);
  assert.ok(px[4] < 175, `mid wing turned beige: ${px[4]}`);
  assert.ok(px[0] < px[4] && px[4] < px[8], "tonal order (dark < mid < glint) is kept");
  assert.equal(px[15], 0);
});

test("room doors are full height with the knob about 36 in above the sill, in every era", () => {
  const PX_PER_IN = 1.06;
  const cases = [
    // [url, x0, y0, x1, y1 inclusive-ish, knobX, knobY]
    ["/rooms/servers/base-1930s.png", 6, 57, 45, 146, 37, 109],
    ["/rooms/servers/base-1950s.png", 6, 57, 45, 146, 37, 109],
    ["/rooms/servers/base-raised.png", 6, 57, 45, 146, 37, 109],
    ["/rooms/servers/base-datacenter.png", 6, 57, 45, 146, 37, 109],
    ["/rooms/servers-storage/base-g1.png", 16, 47, 46, 132, 42, 94],
    ["/rooms/servers-storage/base-g2.png", 16, 47, 46, 132, 42, 94],
    ["/rooms/servers-storage/base-g3.png", 16, 47, 46, 132, 42, 94],
    ["/rooms/servers-storage/base-g4.png", 16, 47, 46, 132, 42, 94],
    ["/rooms/bench/base.png", 4, 46, 44, 146, 39, 108],
  ];
  for (const [url, x0, y0, x1, y1, kx, ky] of cases) {
    const im = rgbaFromPng(url);
    const h = y1 - y0; // 85 or 89
    assert.ok(h >= 64, `${url}: door only ${h} px tall`);
    // ~80 in at 1.06 px/in is ~85 px; allow the slightly shorter bench door (66 px ~ 62 in of a residential door, already full-height to its floor).
    if (!url.includes("bench")) assert.ok(h >= 80, `${url}: ${h} px is shorter than an 80-inch door`);
    const fromSill = y1 - ky;
    const inches = fromSill / PX_PER_IN;
    assert.ok(inches >= 30 && inches <= 42, `${url}: knob ${fromSill} px (~${inches.toFixed(0)} in) off the sill`);
    assert.ok(isBrass(pixel(im, kx, ky)) || isBrass(pixel(im, kx, ky + 1)), `${url}: no brass knob at ${kx},${ky} (${pixel(im, kx, ky)})`);
  }
});

// ---------------------------------------------------------------- GD-55: disks, coolant, switches, PSUs
// Pixels of frame f of a strip, and how many differ between two frames.
const framePx = (png, f, fw) => {
  const out = Buffer.alloc(fw * png.h * 4);
  for (let y = 0; y < png.h; y++) {
    for (let x = 0; x < fw; x++) {
      const i = (y * png.w + f * fw + x) * png.bpp;
      const o = (y * fw + x) * 4;
      out[o] = png.data[i]; out[o + 1] = png.data[i + 1]; out[o + 2] = png.data[i + 2]; out[o + 3] = png.bpp === 4 ? png.data[i + 3] : 255;
    }
  }
  return out;
};
const diffPx = (a, b) => {
  let n = 0;
  for (let i = 0; i < a.length; i += 4) if (a[i] !== b[i] || a[i + 1] !== b[i + 1] || a[i + 2] !== b[i + 2]) n++;
  return n;
};
// The loop closes: frame 23 -> 0 changes about as much as any other step.
function assertSeamlessStrip(url, spriteUrl, { minChanging = 8, frames = ROOM_FRAMES } = {}) {
  const png = readPng(url);
  const still = readPng(spriteUrl);
  assert.equal(png.w, still.w * frames, `${url}: ${frames} frames of the sprite size`);
  assert.equal(png.h, still.h);
  const f = Array.from({ length: frames }, (_, i) => framePx(png, i, still.w));
  const steps = f.map((_, i) => diffPx(f[i], f[(i + 1) % frames]));
  const typical = Math.max(...steps.slice(0, frames - 1));
  assert.ok(steps[frames - 1] <= typical + 2, `${url}: last->first step ${steps[frames - 1]} is bigger than any other step ${typical}`);
  const base = framePx(still, 0, still.w);
  const moving = new Set();
  for (const fr of f) for (let i = 0; i < fr.length; i += 4) if (fr[i] !== base[i] || fr[i + 1] !== base[i + 1] || fr[i + 2] !== base[i + 2]) moving.add(i);
  assert.ok(moving.size >= minChanging, `${url}: only ${moving.size} pixels ever change`);
  for (const fr of f) for (let i = 3; i < fr.length; i += 4) assert.equal(fr[i], base[i], `${url}: alpha changed (the silhouette must not move)`);
  return { f, base, moving, w: still.w, h: still.h };
}

test("storage disks: ramac, packs and bare hard drives get a strip; solid-state parts and cabinets do not spin", () => {
  assert.deepEqual(STORAGE_STRIP_PARTS, ["ramac", "pack2311", "pack3330", "barracuda2", "disk10k", "cheetah15", "hdd1t", "he6"]);
  let seen = 0;
  for (const g of ["g1", "g2", "g3", "g4"]) {
    for (const id of STORAGE_STRIP_PARTS) {
      const sprite = `/rooms/servers-storage/${g}/${id}.png`;
      if (!existsSync(publicFile(sprite))) continue;
      assertSeamlessStrip(sprite.replace(/\.png$/, "-strip.png"), sprite, { minChanging: 8, frames: PACK_STRIP_PARTS.includes(id) ? PACK_ANIM.frames : ROOM_FRAMES });
      seen++;
    }
  }
  assert.ok(seen >= 20, `expected a strip per era group and part, saw ${seen}`);
  const owned = { ramac: 1, pack2311: 1, pack3330: 1, disk3380: 1, ssd2t: 1, he6: 1, thumper: 1 };
  const layout = storageLayout({ biz: [], facilities: { servers: owned }, techDone: [], erasPaid: [] , erasOpened: [] });
  for (const it of layout.items) {
    if (STORAGE_STRIP_PARTS.includes(it.partId)) {
      assert.ok(it.strip && it.animation?.frames === (PACK_STRIP_PARTS.includes(it.partId) ? 120 : 24) && it.animation?.durationMs === 70, `${it.partId} plays its strip on the shared clock`);
      assert.ok(existsSync(publicFile(it.strip)), it.strip);
    } else if (it.partId !== "tape") {
      assert.ok(!it.strip, `${it.partId} must not spin`);
    }
  }
});

test("storage disk art: RAMAC arm and pack heads move, platters shimmer, bare drives only turn the platter", () => {
  const r = assertSeamlessStrip("/rooms/servers-storage/g1/ramac-strip.png", "/rooms/servers-storage/g1/ramac.png", { minChanging: 100, frames: 120 });
  // The arm block travels: its old spot is window-dark again in a frame where it is up.
  assert.notDeepEqual(r.f[0], r.f[10], "the access arm moved");
  const hdd = assertSeamlessStrip("/rooms/servers-storage/g3/disk10k-strip.png", "/rooms/servers-storage/g3/disk10k.png", { minChanging: 12 });
  // Platter only: every changing pixel is inside the 11 px platter box around the hub.
  const xs = [...hdd.moving].map((i) => ((i / 4) % hdd.w) | 0);
  const ys = [...hdd.moving].map((i) => ((i / 4 / hdd.w) | 0));
  assert.ok(Math.max(...xs) - Math.min(...xs) <= 8 && Math.max(...ys) - Math.min(...ys) <= 8, "a bare drive changes only its platter");
});

test("coolant flow only where pipes are drawn: Cray EX hoses, chiller hose stubs, the Fluorinert sight window", () => {
  assert.deepEqual(Object.keys(COOLANT_STRIPS).sort(), ["/rooms/servers/sprites/chiller.png", "/rooms/servers/sprites/crayex.png"]);
  assert.equal(coolantStrip("/rooms/servers/sprites/crayex.png"), "/rooms/servers/sprites/crayex-strip.png");
  assert.equal(spriteStrip("/rooms/servers/sprites/crayex.png"), "/rooms/servers/sprites/crayex-strip.png");
  assert.equal(spriteStrip("/rooms/servers/sprites/psu400.png"), "/rooms/servers/sprites/psu400-strip.png");
  assert.equal(coolantStrip("/rooms/servers/sprites/freon.png"), null, "Freon draws no pipe");
  assert.equal(coolantStrip("/rooms/servers/sprites/cdu.png"), null, "no CDU sprite exists yet");
  const ex = assertSeamlessStrip("/rooms/servers/sprites/crayex-strip.png", "/rooms/servers/sprites/crayex.png", { minChanging: 800 });
  // Pulses only ever tint the blue and red hoses: every changed pixel is blue-ish or red-ish in the sprite.
  for (const i of ex.moving) {
    const r = ex.base[i], g = ex.base[i + 1], b = ex.base[i + 2];
    assert.ok((b >= 110 && b - r >= 60) || (r >= 110 && r - b >= 60), `non-hose pixel changed at ${i / 4} (${r},${g},${b})`);
  }
  const ch = assertSeamlessStrip("/rooms/servers/sprites/chiller-strip.png", "/rooms/servers/sprites/chiller.png", { minChanging: 8 });
  for (const i of ch.moving) assert.ok(((i / 4) % ch.w) <= 7, "chiller pulse stays on the hose stubs");
  const fl = assertSeamlessStrip("/rooms/servers/sprites/fluorinert-strip.png", "/rooms/servers/sprites/fluorinert.png", { minChanging: 30 });
  for (const i of fl.moving) {
    const x = (i / 4) % fl.w, y = ((i / 4 / fl.w) | 0);
    assert.ok(x >= 10 && x <= 25 && y >= 6 && y <= 17, `bubble outside the sight window at ${x},${y}`);
  }
  const room = src("src/lib/rooms/serversRoom.js");
  assert.match(room, /fluorinert-strip\.png/);
});

test("PSU fans show only where a grille is drawn: the two machine-room PSUs", () => {
  for (const n of ["psu400", "psuAT"]) {
    const url = `/rooms/servers/sprites/${n}.png`;
    assert.equal(fanStrip(url), `/rooms/servers/sprites/${n}-strip.png`);
    const r = assertSeamlessStrip(`/rooms/servers/sprites/${n}-strip.png`, url, { minChanging: 20 });
    // Only the grille holes change (the left half of the box).
    for (const i of r.moving) assert.ok(((i / 4) % r.w) < r.w / 2, `${n}: something outside the grille changed`);
  }
  assert.equal(fanStrip("/rooms/servers/sprites/mgset.png"), null);
  assert.equal(fanStrip("/rooms/servers/sprites/labfan.png"), null, "the lab fan is not a PSU (listed as an open question)");
});

test("port and drive lights: switches and storage cabinets blink with the colours drawn on them", () => {
  for (const n of ["l-nexus5000", "l-is4", "l-edr", "l-quantum"]) {
    const sites = LED_SITES[`/rooms/servers/sprites/${n}`];
    assert.equal(sites.length, 8, `${n}: eight lit ports`);
    const png = readPng(`/rooms/servers/sprites/${n}.png`);
    for (const [x, y, , , kind, on] of sites) {
      assert.ok(["S", "L"].includes(kind));
      const i = (y * png.w + x) * png.bpp;
      const hex = "#" + [0, 1, 2].map((k) => png.data[i + k].toString(16).padStart(2, "0")).join("");
      assert.equal(on, hex, `${n} light at ${x},${y} must be the sprite colour`);
    }
  }
  assert.ok(LED_SITES["/rooms/servers/sprites/l-nexus5000"].every((s) => s[4] === "L"), "Ethernet ports blink with traffic");
  assert.ok(LED_SITES["/rooms/servers/sprites/l-is4"].some((s) => s[4] === "S"), "InfiniBand ports hold a steady link light");
  const parts = ["ramac", "disk3380", "disk3390", "nearline", "faserver", "thumper", "iodrive"];
  let found = 0;
  for (const g of ["g1", "g2", "g3", "g4"]) {
    for (const id of parts) {
      const key = `/rooms/servers-storage/${g}/${id}`;
      if (!existsSync(publicFile(`${key}.png`))) continue;
      assert.ok(LED_SITES[key]?.length, `${key} has lights`);
      found++;
    }
  }
  assert.ok(found >= 14);
  assert.ok(hasLeds("/rooms/servers/sprites/fluorinert.png"));
  assert.equal(hasLeds("/rooms/servers-storage/g4/ssd2t.png"), false, "an SSD with no lamp drawn gets none");
});

test("the storage room runs on the shared clock: lights and strips, same battery rules", () => {
  const jsx = src("src/components/game/FacilityRoom.jsx");
  const fn = jsx.slice(jsx.indexOf("export function StorageRoom"));
  assert.match(fn, /useRoomFrame\(/);
  assert.match(fn, /anyLeds \? LED_FRAMES/);
  assert.match(fn, /<LedLayer/);
  assert.doesNotMatch(fn, /requestAnimationFrame|setInterval/);
});

test("every blink pattern is periodic: read as a loop, no on-run is under 2 frames across the seam", () => {
  for (const kind of LED_KINDS) {
    for (let seed = 1; seed <= 300; seed++) {
      const p = ledPattern(kind, seed);
      const n = p.length;
      // Rotate so the loop starts on a run boundary, then check every run, the seam included.
      let start = 0;
      while (start < n && p[start] === p[(start + n - 1) % n]) start++;
      if (start >= n) continue;
      for (let k = 0; k < n; ) {
        const i = (start + k) % n;
        let len = 1;
        while (len < n - k && p[(i + len) % n] === p[i]) len++;
        if (kind !== "S" && p[i] === 1) assert.ok(len >= 2, `${kind}#${seed}: on run of ${len} at ${i}`);
        k += len;
      }
    }
  }
});

test("explicit lamp sites: scripts/art/leds/<id>.json replaces the detected lamps (path documented)", () => {
  const py = src("scripts/art/room_leds.py");
  assert.match(py, /EXPLICIT = ROOT \/ "scripts\/art\/leds"/);
  assert.match(py, /table\.update\(explicit_sites\(\)\)/);
  assert.ok(existsSync(fileURLToPath(new URL("../../scripts/art/leds/README.md", import.meta.url))));
});


// ---- GD-55 round 2: disk packs that really seek, moths, shadows, backdrop clean-up ------------
const lumaOf = (fr, i) => fr[i] + fr[i + 1] + fr[i + 2];
const runsOf = (arr) => {
  const out = [];
  for (const v of arr) {
    if (out.length && out[out.length - 1].v === v) out[out.length - 1].len++;
    else out.push({ v, len: 1 });
  }
  return out;
};

test("the RAMAC arm withdraws, runs the stack to a new disk, then goes back in, at irregular times", () => {
  const sprite = "/rooms/servers-storage/g1/ramac.png";
  const png = readPng("/rooms/servers-storage/g1/ramac-strip.png");
  const still = readPng(sprite);
  const base = framePx(still, 0, still.w);
  const at = (fr, x, y) => [fr[(y * still.w + x) * 4], fr[(y * still.w + x) * 4 + 1], fr[(y * still.w + x) * 4 + 2]];
  const blk = at(base, 34, 23);
  const bar = at(base, 28, 23);
  const same = (a, b) => Math.abs(a[0] - b[0]) + Math.abs(a[1] - b[1]) + Math.abs(a[2] - b[2]) <= 6;
  const pose = (fr) => {
    let top = -1;
    for (let y = 8; y < 44; y++) if (same(at(fr, 36, y), blk)) { top = y; break; }
    assert.ok(top >= 0, "the arm block is drawn in every frame");
    const row = top + 2;
    let x = 33;
    while (x > 20 && same(at(fr, x - 1, row), bar)) x--;
    return { top, x };
  };
  const poses = Array.from({ length: 120 }, (_, i) => pose(framePx(png, i, still.w)));
  const disks = new Set(poses.map((p) => p.top));
  assert.ok(disks.size >= 6, `the arm visits ${disks.size} disk positions`);
  assert.ok(new Set(poses.map((p) => p.x)).size >= 6, "and several track depths");
  for (let i = 1; i < 120; i++) {
    if (poses[i].top !== poses[i - 1].top) assert.ok(poses[i].x >= 31 && poses[i - 1].x >= 31, `frame ${i}: the carriage moves with the arm still inside the platters`);
  }
  const pauses = runsOf(poses.map((p) => `${p.top},${p.x}`)).filter((r) => r.len > 1).map((r) => r.len);
  assert.ok(new Set(pauses).size >= 5, `irregular dwell times: ${[...new Set(pauses)]}`);
  assert.deepEqual(poses[119], poses[0], "the loop ends in the pose it starts in");
});

test("disk pack heads: one comb, same depth in every gap, many depths, irregular pauses, loop closes", () => {
  for (const [name, gaps, left] of [["pack2311", [9, 11, 13], 5], ["pack3330", [9, 11, 13, 15, 17], 5]]) {
    const sprite = `/rooms/servers-storage/g1/${name}.png`;
    const png = readPng(`/rooms/servers-storage/g1/${name}-strip.png`);
    const still = readPng(sprite);
    const base = framePx(still, 0, still.w);
    const depthOf = (fr, y) => {
      let n = 0;
      for (let x = left; x < still.w; x++) {
        const i = (y * still.w + x) * 4;
        if (lumaOf(fr, i) < lumaOf(base, i) - 40) n++;
        else break;
      }
      return n;
    };
    const depths = [];
    for (let f = 0; f < 120; f++) {
      const fr = framePx(png, f, still.w);
      const d = gaps.map((y) => depthOf(fr, y));
      assert.ok(d.every((v) => v === d[0]), `${name} frame ${f}: heads at different depths ${d}`);
      depths.push(d[0]);
    }
    assert.ok(new Set(depths).size >= 7, `${name}: ${new Set(depths).size} head positions`);
    assert.equal(depths[119], depths[0], `${name}: the loop ends at the depth it starts at`);
    const pauses = new Set(runsOf(depths).filter((r) => r.len > 1).map((r) => r.len));
    assert.ok(pauses.size >= 5, `${name}: pauses ${[...pauses]}`);
    assert.ok(runsOf(depths).length >= 14, `${name}: ${runsOf(depths).length} seeks`);
  }
});

test("bare hard drives: all 24 phases of the platter glint differ, and the change is big enough to see", () => {
  for (const id of ["barracuda2", "disk10k", "cheetah15", "hdd1t", "he6"]) {
    const sprite = `/rooms/servers-storage/g4/${id}.png`;
    const png = readPng(`/rooms/servers-storage/g4/${id}-strip.png`);
    const still = readPng(sprite);
    const f = Array.from({ length: 24 }, (_, i) => framePx(png, i, still.w));
    assert.equal(new Set(f.map((x) => x.join(","))).size, 24, `${id}: some phases repeat`);
    for (let i = 0; i < 24; i++) assert.ok(diffPx(f[i], f[(i + 1) % 24]) >= 8, `${id}: step ${i} changes under 8 pixels`);
  }
});

test("the storage room loop is a whole number of every strip and of the lamp loop", () => {
  const owned = { tape: 1, ramac: 1, pack2311: 1, pack3330: 1, he6: 1 };
  const layout = storageLayout({ biz: [], facilities: { servers: owned }, techDone: [], erasPaid: [], erasOpened: [] });
  for (const lf of [0, LED_FRAMES]) {
    const n = storageLoopFrames(layout, lf);
    assert.equal(n % 120, 0);
    assert.equal(n % 24, 0);
  }
  assert.equal(storageLoopFrames({ items: [{ animation: TAPE_ANIM }] }, 0), 24);
});

test("the lamp strip no longer carries moths: their corner (x < 80, rows 5+) is clear in every frame", () => {
  const png = readPng("/rooms/servers/sprites/lamp-motes-strip.png");
  const w = png.w / 24;
  for (let f = 0; f < 24; f++) {
    for (let y = 5; y < png.h; y++) {
      for (let x = 0; x < 80; x++) assert.equal(png.data[(y * png.w + f * w + x) * 4 + 3], 0, `frame ${f} ${x},${y}`);
    }
  }
});

// Moths drawn by code (src/lib/rooms/moths.js, Dec 15, 2026): a 120-frame loop
// with even, small steps, so they no longer jump 1-5 px in bursts.
test("moths loop seamlessly over 120 frames: position and wing pose at frame 120 equal frame 0", () => {
  assert.equal(MOTH_LOOP, 120);
  assert.equal(MOTH_LOOP % 24, 0, "a whole number of strip turns");
  assert.equal(MOTH_LOOP, LED_FRAMES, "same period as the room's 120-frame clock");
  for (const f of [0, 1, 59, 119]) {
    assert.deepEqual(mothsAt(f + MOTH_LOOP), mothsAt(f));
    assert.deepEqual(mothsAt(f + 7 * MOTH_LOOP), mothsAt(f));
    assert.deepEqual(mothsAt(f - MOTH_LOOP), mothsAt(f));
  }
  assert.deepEqual(mothsAt(-1), mothsAt(119));
  assert.deepEqual(mothsAt(2.9), mothsAt(2), "fractional frames don't land between steps");
});

test("moths move evenly: every step, including 119 -> 0, is at most 1 px, and they keep flying", () => {
  for (let k = 0; k < 2; k++) {
    const pos = new Set();
    let still = 0;
    for (let f = 0; f < MOTH_LOOP; f++) {
      const a = mothsAt(f)[k];
      const b = mothsAt(f + 1)[k];
      const step = Math.max(Math.abs(a.x - b.x), Math.abs(a.y - b.y));
      assert.ok(step <= 1, `moth ${k} jumps ${step} px at frame ${f} -> ${f + 1}`);
      if (step === 0) still++;
      pos.add(`${a.x},${a.y}`);
    }
    assert.ok(pos.size >= 40, `moth ${k} only visits ${pos.size} spots`);
    assert.ok(still <= MOTH_LOOP / 2, `moth ${k} stands still on ${still} frames`);
  }
});

test("moths stay inside their corner of the lamp slot, below the lamp glints", () => {
  for (let f = 0; f < MOTH_LOOP; f++) {
    for (const m of mothsAt(f)) {
      assert.ok(m.x >= MOTH_AREA.x0 && m.x + MOTH_W <= MOTH_AREA.x1, `x ${m.x} at frame ${f}`);
      assert.ok(m.y >= MOTH_AREA.y0 && m.y + MOTH_H <= MOTH_AREA.y1, `y ${m.y} at frame ${f}`);
    }
  }
});

test("moths flap up, flat, down, flat, the two out of step, and keep the approved 7x5 shapes", () => {
  const poses = Array.from({ length: 8 }, (_, f) => mothsAt(f).map((m) => m.pose));
  assert.deepEqual(poses.slice(0, 4).map((p) => p[0]), ["up", "flat", "down", "flat"]);
  assert.deepEqual(poses.slice(0, 4).map((p) => p[1]), ["down", "flat", "up", "flat"]);
  for (const pose of ["up", "flat", "down"]) {
    const px = mothPixels(pose);
    assert.ok(px.length >= 7 && px.length <= 20, `${pose}: ${px.length} pixels`);
    for (const { dx, dy, rgba } of px) {
      assert.ok(dx >= 0 && dx < MOTH_W && dy >= 0 && dy < MOTH_H);
      assert.equal(rgba[3], 255, "no translucent pixels");
    }
    assert.ok(px.length / (MOTH_W * MOTH_H) <= 0.72, `${pose}: no opaque box`);
  }
  const buf = new Uint8ClampedArray(206 * 68 * 4).fill(9);
  paintMoths(buf, 206, 68, 0);
  let opaque = 0;
  for (let i = 3; i < buf.length; i += 4) if (buf[i]) opaque++;
  const want = mothsAt(0).reduce((n, m) => n + mothPixels(m.pose).length, 0);
  assert.equal(opaque, want, "paint clears the buffer and draws exactly the two moths");
});

test("a machine sprite gets exactly one floor shadow: its own baked one, or the shared one", () => {
  const rows = (url) => {
    const p = readPng(url);
    const bakedRows = [];
    for (let y = Math.max(0, p.h - 8); y < p.h; y++) {
      let semi = 0;
      for (let x = 0; x < p.w; x++) {
        const a = p.data[(y * p.w + x) * 4 + 3];
        if (a > 0 && a < 200) semi++;
      }
      if (semi > p.w * 0.25) bakedRows.push(y);
    }
    return bakedRows.length;
  };
  const seen = new Set();
  for (const slot of SERVERS_ROOM.slots) for (const v of slot.variants) {
    if (!v.sprite || !v.unlockId || /^l-/.test(v.unlockId)) continue;
    const bottom = v.y + v.h;
    if (!(bottom >= 125 && bottom <= 192 && v.h >= 24) || seen.has(v.sprite)) continue;
    seen.add(v.sprite);
    const baked = rows(v.sprite) > 0;
    assert.equal(NO_BAKED_SHADOW.has(v.sprite), !baked, `${v.sprite}: ${baked ? "has a baked shadow, so the room must not add one" : "has none, so the room must add one"}`);
  }
  assert.ok(seen.size >= 30);
});

test("the shared floor shadow is smooth: no checkerboard dither", () => {
  const p = readPng("/rooms/shared/floor-shadow.png");
  for (let y = 0; y < p.h; y++) {
    for (let x = 1; x < p.w - 1; x++) {
      const a = (dx) => p.data[(y * p.w + x + dx) * 4 + 3];
      assert.ok(!(a(-1) === a(1) && Math.abs(a(0) - a(1)) > 30), `alpha alternates at ${x},${y}`);
    }
  }
});

test("server backdrops: no pole under the calendar, no ring marks, ceiling pipe runs the whole width, door has no stair", () => {
  for (const name of ["base-1950s", "base-raised", "base-datacenter"]) {
    const url = `/rooms/servers/${name}.png`;
    const p = readPng(url);
    const lum = (x, y) => lumaOf(p.data, (y * p.w + x) * p.bpp);
    // the black pole at x57 y62-105 and the notice rectangle are gone
    let pole = 0;
    for (let y = 62; y <= 105; y++) if (lum(57, y) < lum(56, y) - 30 && lum(57, y) < lum(58, y) - 30) pole++;
    assert.ok(pole <= 6, `${name}: ${pole} dark pole pixels in column 57`);
    let rectEdge = 0;
    for (let y = 45; y <= 60; y++) if (Math.abs(lum(53, y) - lum(52, y)) > 40) rectEdge++;
    assert.ok(rectEdge <= 2, `${name}: the baked notice is still there`);
    // ring marks: nothing much brighter than the wall around it
    for (const cy of [74, 104]) {
      let max = 0, avg = 0;
      for (let y = cy - 5; y <= cy + 5; y++) for (let x = 85; x <= 94; x++) { max = Math.max(max, lum(x, y)); avg += lum(x, y); }
      avg /= 121;
      assert.ok(max < avg + 60, `${name}: ring mark at y${cy}`);
    }
    // the ceiling pipe: rows 6 and 7 are the pipe colours all the way across
    for (let x = 0; x < p.w; x++) {
      const i6 = (6 * p.w + x) * p.bpp, i7 = (7 * p.w + x) * p.bpp;
      const c6 = [p.data[i6], p.data[i6 + 1], p.data[i6 + 2]].join();
      assert.ok(c6 === "56,42,32" || c6 === "38,30,26", `${name}: pipe gap at x${x} row 6 (${c6})`);
      assert.equal([p.data[i7], p.data[i7 + 1], p.data[i7 + 2]].join(), "38,30,26", `${name}: pipe gap at x${x} row 7`);
    }
  }
  const doors = src("scripts/art/fix_room_doors.py");
  assert.match(doors, /^STEPS = 0$/m, "the door stair that led to nothing stays removed");
});
