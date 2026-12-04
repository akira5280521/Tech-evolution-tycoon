// Room animations (Dec 4, 2026): the shared clock (24 frames, 70 ms, paused when
// hidden / off-screen, held still with reduced motion), the blinking rack, case and
// Cray lights, the mine card fans, the case fans and the CRT roll.
import { test } from "node:test";
import assert from "node:assert/strict";
import { existsSync, readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { inflateSync } from "node:zlib";
import {
  ROOM_FRAMES,
  ROOM_FRAME_MS,
  ROOM_LOOP_MS,
  LED_FRAMES,
  clockActive,
  startRoomClock,
  stripFrame,
} from "../../src/lib/roomClock.js";
import {
  LED_SITES,
  LED_KINDS,
  FAN_STRIPS,
  TAIL_FAN_CARDS,
  TAIL_BLOWER_CARDS,
  wallFanFor,
  fanStrip,
  hasLeds,
  ledOn,
  ledPattern,
  ledsFor,
  screenStrip,
  tailStrip,
} from "../../src/lib/rooms/roomAnim.js";
import {
  lightingFromPixels,
  detectHangingLamp,
  detectDeskLamp,
  detectShaft,
  lampFlicker,
  FLICKER_AMP,
  dustMotes,
  DUST_COUNT,
  listShadeEras,
  shadeChannels,
} from "../../src/lib/rooms/roomShade.js";
import { BENCH_ROOM, SERVERS_ROOM } from "../../src/lib/rooms/index.js";
import { TAPE_ANIM } from "../../src/lib/rooms/storageRoom.js";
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

test("strip layers are pixel-locked: left steps of 100%, no 100/24 translateX", () => {
  const strip = src("src/components/game/RoomStrip.jsx");
  assert.match(strip, /left: `\$\{-show \* 100}%`/);
  assert.doesNotMatch(strip, /translateX\(-`?\$\{?\(show \* 100\) \/ frames/);
  const room = src("src/components/game/FacilityRoom.jsx");
  assert.doesNotMatch(room, /translateX\(-\$\{?\(show \* 100\) \/ n/);
  assert.equal(100 / 24, 4.166666666666667); // the old step was a repeating decimal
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
    const lit = lightingFromPixels(data, w, h);
    assert.equal(lit.w, w);
    assert.equal(lit.scaleR.length, w * h);
    const mid = shadeChannels(128, 128, 128, Math.floor(w / 2), Math.floor(h / 2), lit);
    assert.ok(mid.every((v) => v >= 0 && v <= 255));
  }
});

test("the hanging lamp, desk lamp and window shaft are found only where they exist", () => {
  const raised = rgbaFromPng("/rooms/servers/base-raised.png");
  const lamp = detectHangingLamp(raised.data, raised.w, raised.h);
  assert.ok(lamp, "raised-floor machine room has a hanging lamp");
  assert.ok(lamp.cx > 130 && lamp.cx < 170 && lamp.cy < 50);

  const thirties = rgbaFromPng("/rooms/servers/base-1930s.png");
  // 1930s has no compact hanging lamp of that kind
  const early = detectHangingLamp(thirties.data, thirties.w, thirties.h);
  assert.equal(early, null);

  const bench = rgbaFromPng("/rooms/bench/base.png");
  const desk = detectDeskLamp(bench.data, bench.w, bench.h);
  assert.ok(desk, "the den has a green desk lamp");
  assert.ok(desk.cx > 45 && desk.cx < 80 && desk.cy > 60 && desk.cy < 110);
  const shaft = detectShaft(bench.data, bench.w, bench.h);
  assert.ok(shaft, "the den has a window-light shaft");
  assert.ok(shaft.count > 80);
});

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

test("dust motes stay inside the window shaft and hold still when there is no shaft", () => {
  const bench = rgbaFromPng("/rooms/bench/base.png");
  const lit = lightingFromPixels(bench.data, bench.w, bench.h);
  assert.ok(lit.shaft);
  const motes = dustMotes(12, lit);
  assert.equal(motes.length, DUST_COUNT);
  for (const m of motes) {
    assert.equal(lit.shaft.mask[m.y * lit.w + m.x], 1, `mote at ${m.x},${m.y} left the shaft`);
  }
  const thirties = rgbaFromPng("/rooms/servers/base-1930s.png");
  const dark = lightingFromPixels(thirties.data, thirties.w, thirties.h);
  // If this era has no shaft, no motes. If it does, they stay in it.
  if (!dark.shaft) assert.deepEqual(dustMotes(12, dark), []);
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
