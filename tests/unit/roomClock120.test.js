// 120-frame room clock for lamp flicker and window dust (Dec 23, 2026).
// lampFlicker and dustMotes (lib/rooms/roomShade.js) are written for a 120-frame
// period. A room that ran the 24-frame clock jumped back to frame 0 a fifth of
// the way through that period: the 2011 mine hanging lamp stepped ~0.023 at the
// wrap (limit 0.015) and window dust motes jumped 10-12 px. Rooms whose backdrop
// has a hanging lamp, desk lamp or window shaft now run the 120-frame clock
// (LED_FRAMES). 120 is a whole number of 24-frame strip turns, so every strip
// stays in step, and reduced motion / Room animations off still hold frame 0.
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import sharp from "sharp";
import { ROOM_FRAMES, LED_FRAMES, stripFrame } from "../../src/lib/roomClock.js";
import {
  lightingFromPixels,
  lightSourcesFor,
  lampFlicker,
  dustMotes,
  DUST_LOOP,
} from "../../src/lib/rooms/roomShade.js";
import { storageLoopFrames, storageLayout, TAPE_ANIM } from "../../src/lib/rooms/storageRoom.js";

const src = (p) => readFileSync(fileURLToPath(new URL(`../../${p}`, import.meta.url)), "utf8");

async function litBy(url) {
  const { data, info } = await sharp(fileURLToPath(new URL(`../../public${url}`, import.meta.url)))
    .ensureAlpha()
    .raw()
    .toBuffer({ resolveWithObject: true });
  return lightingFromPixels(new Uint8ClampedArray(data), info.width, info.height, lightSourcesFor(url));
}

const DUST_ROOMS = [
  "/rooms/bench/base.png",
  "/rooms/servers/base-1930s.png",
  "/rooms/servers-storage/base-g1.png",
  "/rooms/servers-storage/base-g2.png",
  "/rooms/servers-storage/base-g3.png",
  "/rooms/servers-storage/base-g4.png",
];

test("the 120-frame clock is a whole number of 24-frame strip turns", () => {
  assert.equal(ROOM_FRAMES, 24);
  assert.equal(LED_FRAMES, 120);
  assert.equal(LED_FRAMES % ROOM_FRAMES, 0);
  assert.equal(DUST_LOOP, LED_FRAMES);
});

test("lamp flicker wrap on the 120-frame clock stays within the 0.015 limit", () => {
  for (const seed of [1, 3]) {
    const v = (f) => lampFlicker(f, seed);
    let typical = 0;
    for (let f = 0; f < LED_FRAMES - 1; f++) typical = Math.max(typical, Math.abs(v(f) - v(f + 1)));
    const wrap = Math.abs(v(LED_FRAMES - 1) - v(0));
    assert.ok(wrap < 0.015, `seed ${seed}: 120-frame wrap ${wrap}`);
    assert.ok(wrap <= typical + 1e-12 || wrap < 0.015, `seed ${seed}: wrap ${wrap} vs step ${typical}`);
  }
  // The old 24-frame clock: the hanging-lamp seed jumped past the limit at reset.
  assert.ok(Math.abs(lampFlicker(ROOM_FRAMES - 1, 1) - lampFlicker(0, 1)) > 0.015);
});

test("window dust has no loop jump on the 120-frame clock, in every room with a window shaft", async () => {
  for (const url of DUST_ROOMS) {
    const lit = await litBy(url);
    assert.ok(lit.shaft, `${url} has a window shaft`);
    const pos = (f) => dustMotes(f, lit).map((m) => [m.x, m.y, m.alpha ?? 1]);
    const step = (a, b) => Math.max(0, ...a.map((p, i) => Math.hypot(p[0] - b[i][0], p[1] - b[i][1]) + Math.abs(p[2] - b[i][2])));
    let typical = 0;
    for (let f = 0; f < LED_FRAMES - 1; f++) typical = Math.max(typical, step(pos(f), pos(f + 1)));
    const wrap120 = step(pos(LED_FRAMES - 1), pos(0));
    const wrap24 = step(pos(ROOM_FRAMES - 1), pos(0));
    assert.ok(wrap120 <= typical + 1e-9, `${url}: 120-frame wrap ${wrap120} exceeds typical step ${typical}`);
    assert.ok(wrap120 <= 1 + 1e-9, `${url}: 120-frame wrap ${wrap120} px`);
    assert.ok(wrap24 > 6, `${url}: the old 24-frame wrap (${wrap24}) was the jump being fixed`);
  }
});

test("24-frame strips stay in step on the 120-frame clock, including across the wrap", () => {
  for (let f = 0; f < LED_FRAMES; f++) {
    assert.equal(stripFrame(f, ROOM_FRAMES, false), f % ROOM_FRAMES);
    assert.equal(stripFrame(f, ROOM_FRAMES, true), 0, "reduced motion holds frame 0");
  }
  assert.equal(stripFrame(LED_FRAMES, ROOM_FRAMES, false), stripFrame(0, ROOM_FRAMES, false));
  // 120-frame strips (storage packs) also close on the wrap.
  assert.equal(stripFrame(LED_FRAMES - 1, LED_FRAMES, false), LED_FRAMES - 1);
  assert.equal(stripFrame(LED_FRAMES, LED_FRAMES, false), 0);
});

test("rooms with lamp flicker or window dust run the 120-frame clock", async () => {
  const mine = src("src/components/game/MineRoom.jsx");
  assert.match(mine, /useRoomFrame\(running && \(layout\.total > 0 \|\| wallFan \|\| anyAmbient\), ROOM_FRAME_MS, anyAmbient \? LED_FRAMES : ROOM_FRAMES\)/);
  assert.match(mine, /import \{ ROOM_FRAMES, LED_FRAMES, ROOM_FRAME_MS \} from "@\/lib\/roomClock"/);

  const fac = src("src/components/game/FacilityRoom.jsx");
  const layered = fac.slice(fac.indexOf("function LayeredRoom"), fac.indexOf("export function StorageRoom"));
  assert.match(layered, /useRoomFrame\(animate, ROOM_FRAME_MS, anyLeds \|\| anyMoths \|\| anyAmbient \? LED_FRAMES : ROOM_FRAMES\)/);
  const storage = fac.slice(fac.indexOf("export function StorageRoom"));
  assert.match(storage, /storageLoopFrames\(layout, \(anyLeds \? LED_FRAMES : 0\) \|\| \(anyAmbient \? LED_FRAMES : 0\)\) \|\| ROOM_FRAMES/);

  // Every ambient condition is the same one RoomAmbient draws from.
  for (const jsx of [mine, fac]) {
    assert.match(jsx, /anyAmbient = !!\(lighting && \(lighting\.hangingLamp \|\| lighting\.deskLamp \|\| lighting\.shaft\)\)/);
  }

  // The backdrops that carry flicker or dust really do report ambient light.
  for (const url of [...DUST_ROOMS, "/rooms/mine/base-2011.png", "/rooms/servers/base-1950s.png", "/rooms/servers/base-raised.png", "/rooms/servers/base-datacenter.png"]) {
    const lit = await litBy(url);
    assert.ok(lit.hangingLamp || lit.deskLamp || lit.shaft, `${url} has ambient light`);
  }
  for (const url of ["/rooms/mine/base-2017.png", "/rooms/mine/base-2021.png"]) {
    const lit = await litBy(url);
    assert.ok(!(lit.hangingLamp || lit.deskLamp || lit.shaft), `${url} has no ambient light, keeps the 24-frame clock`);
  }
});

test("the storage loop with dust is 120 frames (or a multiple), a whole number of every strip", () => {
  assert.equal(storageLoopFrames({ items: [{ animation: TAPE_ANIM }] }, LED_FRAMES) % LED_FRAMES, 0);
  assert.equal(storageLoopFrames({ items: [] }, LED_FRAMES), LED_FRAMES);
  const owned = { tape: 1, ramac: 1, pack2311: 1 };
  const layout = storageLayout({ biz: [], facilities: { servers: owned }, techDone: [], erasPaid: [], erasOpened: [] });
  const n = storageLoopFrames(layout, LED_FRAMES);
  assert.equal(n % 120, 0);
  assert.equal(n % 24, 0);
});

test("reduced motion and Room animations off still hold frame 0 on the 120-frame clock", () => {
  const ambient = src("src/components/game/RoomAmbient.jsx");
  assert.match(ambient, /reduce \? 1 : lampFlicker\(frame, 1\)/);
  assert.match(ambient, /hasShaft && !reduce/);
  const hook = src("src/components/game/roomFrame.js");
  assert.match(hook, /if \(!animate \|\| reduce \|\| frames <= 1\) setFrame\(0\)/);
});
