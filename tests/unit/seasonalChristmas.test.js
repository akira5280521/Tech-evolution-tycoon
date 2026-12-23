// HQ Christmas overlay (Andrew, Dec 21, 2026): Dec 1-31 date gate, the
// Holiday decorations setting (Auto / On / Off), the ?xmas=on|off dev
// override, the Lobby cat Santa hat per decade, and the 13 overlay PNGs.
import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync, readdirSync, existsSync } from "node:fs";
import { inflateSync } from "node:zlib";
import {
  LOBBY_CAT_HAT_POS,
  LOBBY_CAT_HAT_SIZE,
  XMAS_STEP_MS,
  christmasOn,
  isChristmasSeason,
  lobbyCatHatPos,
  normalizeChristmasPref,
  xmasOverlaySrc,
  xmasUrlOverride,
} from "../../src/lib/seasonal.js";
import { normalizePrefs } from "../../src/lib/gamePrefs.js";
import { LOBBY_DECADES } from "../../src/lib/hqLobby.js";

const at = (y, m, d, hh = 12) => new Date(y, m - 1, d, hh, 0, 0);
const DEC = at(2026, 12, 15);
const JUL = at(2026, 7, 4);

test("Auto is on from Dec 1 to Dec 31 and off on Nov 30 and Jan 1", () => {
  assert.equal(christmasOn(at(2026, 12, 1, 0), "auto", ""), true);
  assert.equal(christmasOn(at(2026, 12, 31, 23), "auto", ""), true);
  assert.equal(christmasOn(at(2026, 11, 30, 23), "auto", ""), false);
  assert.equal(christmasOn(at(2027, 1, 1, 0), "auto", ""), false);
  assert.equal(christmasOn(JUL, "auto", ""), false);
  assert.equal(isChristmasSeason(DEC), true);
  assert.equal(isChristmasSeason(JUL), false);
});

test("Holiday decorations On / Off override the date; unknown values act as Auto", () => {
  assert.equal(christmasOn(JUL, "on", ""), true);
  assert.equal(christmasOn(DEC, "off", ""), false);
  assert.equal(christmasOn(DEC, "auto", ""), true);
  assert.equal(christmasOn(JUL, "bogus", ""), false);
  assert.equal(normalizeChristmasPref("nope"), "auto");
  assert.equal(normalizePrefs({}).christmas, "auto");
  assert.equal(normalizePrefs({ christmas: "on" }).christmas, "on");
  assert.equal(normalizePrefs({ christmas: "off" }).christmas, "off");
  assert.equal(normalizePrefs({ christmas: "maybe" }).christmas, "auto");
});

test("?xmas=on / ?xmas=off win over the setting and the date", () => {
  assert.equal(xmasUrlOverride("?xmas=on"), "on");
  assert.equal(xmasUrlOverride("?a=1&xmas=OFF"), "off");
  assert.equal(xmasUrlOverride("?xmas=maybe"), null);
  assert.equal(xmasUrlOverride(""), null);
  assert.equal(christmasOn(JUL, "auto", "?xmas=on"), true);
  assert.equal(christmasOn(JUL, "off", "?xmas=on"), true);
  assert.equal(christmasOn(DEC, "auto", "?xmas=off"), false);
  assert.equal(christmasOn(DEC, "on", "?xmas=off"), false);
  assert.equal(christmasOn(JUL, "on", "?xmas=other"), true);
});

test("the twinkle steps about once a second and frames map to a-d", () => {
  assert.ok(XMAS_STEP_MS >= 900 && XMAS_STEP_MS <= 1000);
  assert.deepEqual([0, 1, 2, 3, 4, 5].map((f) => xmasOverlaySrc("2f", f)), [
    "/rooms/hq/xmas/xmas-2f-a.png", "/rooms/hq/xmas/xmas-2f-b.png", "/rooms/hq/xmas/xmas-2f-c.png",
    "/rooms/hq/xmas/xmas-2f-d.png", "/rooms/hq/xmas/xmas-2f-a.png", "/rooms/hq/xmas/xmas-2f-b.png",
  ]);
});

// Dec 22, 2026: on the shared 25 px cat's head (src/lib/roomCast.js), 10x6.
test("the Lobby cat Santa hat has a position for all 10 decades, on the shared cat's head", () => {
  assert.deepEqual(Object.keys(LOBBY_CAT_HAT_POS).map(Number), LOBBY_DECADES);
  const want = {
    1930: [165, 91], 1940: [165, 91], 1950: [165, 91], 1960: [165, 91], 1970: [173, 94],
    1980: [167, 90], 1990: [169, 90], 2000: [169, 90], 2010: [171, 90], 2020: [173, 90],
  };
  for (const d of LOBBY_DECADES) {
    const p = lobbyCatHatPos(d);
    assert.deepEqual([p.x, p.y], want[d], d + "s hat");
    assert.ok(p.x >= 0 && p.x + LOBBY_CAT_HAT_SIZE.w <= 360 && p.y >= 0 && p.y + LOBBY_CAT_HAT_SIZE.h <= 240);
  }
  assert.deepEqual(LOBBY_CAT_HAT_SIZE, { w: 10, h: 6 });
});

// Minimal PNG reader (8-bit RGBA, not interlaced), as in hqLobbyMotion.test.js.
function readPng(file) {
  const b = readFileSync(file);
  const w = b.readUInt32BE(16);
  const h = b.readUInt32BE(20);
  assert.equal(b[24], 8, "8-bit");
  assert.equal(b[25], 6, "RGBA");
  assert.equal(b[28], 0, "not interlaced");
  const idat = [];
  for (let o = 8; o < b.length; ) {
    const len = b.readUInt32BE(o);
    if (b.toString("ascii", o + 4, o + 8) === "IDAT") idat.push(b.subarray(o + 8, o + 8 + len));
    o += 12 + len;
  }
  const raw = inflateSync(Buffer.concat(idat));
  const bpp = 4;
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
  return { w, h, px: out };
}

const DIR = new URL("../../public/rooms/hq/xmas/", import.meta.url);
const EXPECT = {
  "xmas-lobby-a.png": [360, 240], "xmas-lobby-b.png": [360, 240], "xmas-lobby-c.png": [360, 240], "xmas-lobby-d.png": [360, 240],
  "xmas-lobby-cat-hat.png": [10, 6],
  "xmas-2f-a.png": [360, 200], "xmas-2f-b.png": [360, 200], "xmas-2f-c.png": [360, 200], "xmas-2f-d.png": [360, 200],
  "xmas-b1-a.png": [360, 200], "xmas-b1-b.png": [360, 200], "xmas-b1-c.png": [360, 200], "xmas-b1-d.png": [360, 200],
};

test("the 13 overlay PNGs exist at the right size, binary alpha, no pure white or black", () => {
  const files = readdirSync(DIR).filter((f) => f.endsWith(".png")).sort();
  assert.deepEqual(files, Object.keys(EXPECT).sort());
  for (const f of files) {
    assert.ok(existsSync(new URL(f, DIR)));
    const { w, h, px } = readPng(new URL(f, DIR));
    assert.deepEqual([w, h], EXPECT[f], f);
    let opaque = 0;
    const colors = new Set();
    for (let i = 0; i < px.length; i += 4) {
      const a = px[i + 3];
      assert.ok(a === 0 || a === 255, f + ": alpha " + a);
      if (a === 0) continue;
      opaque++;
      const [r, g, b] = [px[i], px[i + 1], px[i + 2]];
      assert.ok(!(r === 255 && g === 255 && b === 255), f + ": #FFFFFF");
      assert.ok(!(r === 0 && g === 0 && b === 0), f + ": #000000");
      assert.ok(!(r >= 0xfd && g >= 0xfb && b >= 0xf7), f + ": too bright");
      colors.add((r << 16) | (g << 8) | b);
    }
    assert.ok(opaque > 20, f + " has art");
    assert.ok(colors.size <= 64, f + " colors " + colors.size);
  }
});

test("Option B: 2F and B1 carry mini-lights inside the phone-crop rows 76-167", () => {
  for (const room of ["2f", "b1"]) {
    for (const fr of ["a", "b", "c", "d"]) {
      const { w, px } = readPng(new URL("xmas-" + room + "-" + fr + ".png", DIR));
      let inCrop = 0;
      for (let y = 110; y < 150; y++) for (let x = 0; x < w; x++) if (px[(y * w + x) * 4 + 3]) inCrop++;
      // stockings + cat hat + the new mini-light strand
      assert.ok(inCrop > 300, room + " " + fr + " crop pixels " + inCrop);
    }
  }
});

test("the overlay is wired as a separate layer and leaves LedLayer / SHORT lamps alone", () => {
  const comp = readFileSync(new URL("../../src/components/game/HqChristmasOverlay.jsx", import.meta.url), "utf8");
  assert.match(comp, /pointer-events-none/);
  assert.match(comp, /data-xmas-overlay/);
  assert.match(comp, /data-xmas-frame/);
  assert.match(comp, /useRoomFrame\(on, XMAS_STEP_MS/);
  const lobby = readFileSync(new URL("../../src/components/game/HqLobby.jsx", import.meta.url), "utf8");
  assert.match(lobby, /<HqChristmasOverlay floor="lobby" decade=\{decade\} \/>/);
  const floor = readFileSync(new URL("../../src/components/game/FloorArt.jsx", import.meta.url), "utf8");
  assert.match(floor, /\(room === "2f" \|\| room === "b1"\) && <HqChristmasOverlay floor=\{room\} \/>/);
  const settings = readFileSync(new URL("../../src/components/game/SettingsControls.jsx", import.meta.url), "utf8");
  assert.match(settings, /HOLIDAY DECORATIONS/);
  assert.match(settings, /data-christmas-pref/);
  const howto = readFileSync(new URL("../../src/lib/howto.js", import.meta.url), "utf8");
  assert.match(howto, /HOLIDAY DECORATIONS/);
});
