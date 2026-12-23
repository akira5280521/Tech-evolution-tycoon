// HQ July 4th / Summer overlay (seasonal prep, Dec 23, 2026): Jul 1-31 date
// gate, the Holiday decorations setting (Auto / On / Off), the ?summer=on|off
// dev override, Christmas priority, the cat hats on the shared roomCast.js
// 25 px cat (Lobby per decade, B1, 5F, 2F, 3F sitting and lying), and the 22
// overlay PNGs (size, binary alpha, palette, frame-a still, in-place twinkle).
import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync, readdirSync } from "node:fs";
import { inflateSync } from "node:zlib";
import {
  SUMMER_CAT_HAT_SIZE,
  SUMMER_LIE_HAT_SIZE,
  SUMMER_LOBBY_HAT_POS,
  SUMMER_SIZES,
  SUMMER_STEP_MS,
  christmasOn,
  isSummerSeason,
  summerBenchCatPose,
  summerLieHatAt,
  summerLobbyHatPos,
  summerOn,
  summerOverlaySrc,
  summerSitHatAt,
  summerUrlOverride,
} from "../../src/lib/seasonal.js";
import { ROOM_CATS, catBox, catHatAt } from "../../src/lib/roomCast.js";
import { LOBBY_DECADES } from "../../src/lib/hqLobby.js";

const at = (y, m, d, hh = 12) => new Date(y, m - 1, d, hh, 0, 0);

test("Auto is on from Jul 1 to Jul 31 and off on Jun 30 and Aug 1", () => {
  assert.equal(summerOn(at(2027, 7, 1, 0), "auto", ""), true);
  assert.equal(summerOn(at(2027, 7, 4), "auto", ""), true);
  assert.equal(summerOn(at(2027, 7, 31, 23), "auto", ""), true);
  assert.equal(summerOn(at(2027, 6, 30, 23), "auto", ""), false);
  assert.equal(summerOn(at(2027, 8, 1, 0), "auto", ""), false);
  assert.equal(summerOn(at(2026, 12, 15), "auto", ""), false);
  assert.equal(isSummerSeason(at(2027, 7, 15)), true);
  assert.equal(isSummerSeason(at(2027, 6, 15)), false);
  assert.equal(isSummerSeason("not a date"), false);
});

test("Holiday decorations On / Off: On shows summer unless Christmas shows; Off hides it", () => {
  // Holiday decorations ON shows Christmas all year, so summer never shows under ON.
  assert.equal(summerOn(at(2027, 7, 4), "off", ""), false);
  assert.equal(summerOn(at(2027, 7, 4), "bogus", ""), true);
  assert.equal(summerOn(at(2027, 3, 3), "bogus", ""), false);
  // Holiday decorations ON means Christmas all year, so summer stays hidden.
  assert.equal(christmasOn(at(2027, 7, 4), "on", ""), true);
  assert.equal(summerOn(at(2027, 7, 4), "on", ""), false);
  // ...unless Christmas is turned off by its own URL override.
  assert.equal(summerOn(at(2027, 7, 4), "on", "?xmas=off"), true);
});

test("?summer=on / ?summer=off win over the setting and the date, but never cover Christmas", () => {
  assert.equal(summerUrlOverride("?summer=on"), "on");
  assert.equal(summerUrlOverride("?a=1&summer=OFF"), "off");
  assert.equal(summerUrlOverride("?summer=maybe"), null);
  assert.equal(summerUrlOverride(""), null);
  assert.equal(summerOn(at(2027, 3, 3), "auto", "?summer=on"), true);
  assert.equal(summerOn(at(2027, 3, 3), "off", "?summer=on"), true);
  assert.equal(summerOn(at(2027, 7, 4), "auto", "?summer=off"), false);
  // ?summer=on asks for summer even while Christmas would show, but an explicit
  // ?xmas=on always wins (same rule as Q1 / Q2: never two holidays).
  assert.equal(summerOn(at(2027, 7, 4), "auto", "?summer=on&xmas=on"), false);
  assert.equal(christmasOn(at(2027, 7, 4), "auto", "?summer=on&xmas=on"), true);
  assert.equal(summerOn(at(2026, 12, 15), "auto", "?summer=on"), true);
  assert.equal(christmasOn(at(2026, 12, 15), "auto", "?summer=on"), false);
  assert.equal(christmasOn(at(2026, 12, 15), "auto", "?summer=off"), true);
  assert.equal(christmasOn(at(2026, 12, 15), "on", ""), true);
  assert.equal(summerOn(at(2026, 12, 15), "auto", "?summer=on&xmas=off"), true);
});

test("the sparkle steps about once a second and frames map to a-d", () => {
  assert.ok(SUMMER_STEP_MS >= 900 && SUMMER_STEP_MS <= 1000);
  assert.deepEqual([0, 1, 2, 3, 4, 5].map((f) => summerOverlaySrc("5f", f)), [
    "/rooms/hq/summer/summer-5f-a.png", "/rooms/hq/summer/summer-5f-b.png", "/rooms/hq/summer/summer-5f-c.png",
    "/rooms/hq/summer/summer-5f-d.png", "/rooms/hq/summer/summer-5f-a.png", "/rooms/hq/summer/summer-5f-b.png",
  ]);
});

test("summer cat hats are anchored to the shared roomCast.js cat in the Lobby (10 decades), B1, 5F, 2F and 3F", () => {
  assert.deepEqual(Object.keys(SUMMER_LOBBY_HAT_POS).map(Number), LOBBY_DECADES);
  for (const d of LOBBY_DECADES) {
    const santa = catHatAt(ROOM_CATS[`lobby-${d}s`]);
    const p = summerLobbyHatPos(d);
    // same x as the Santa hat, one row higher (7-row top hat vs 6-row Santa hat)
    assert.deepEqual([p.x, p.y], [santa.x, santa.y - 1], d + "s summer hat");
    assert.ok(p.x >= 0 && p.x + SUMMER_CAT_HAT_SIZE.w <= 360 && p.y >= 0 && p.y + SUMMER_CAT_HAT_SIZE.h <= 240);
  }
  for (const room of ["b1", "5f", "2f", "3f"]) {
    const santa = catHatAt(ROOM_CATS[room]);
    const p = summerSitHatAt(ROOM_CATS[room]);
    assert.deepEqual([p.x, p.y], [santa.x, santa.y - 1], room + " summer hat");
  }
  const lie = catBox(ROOM_CATS["3f-start"]);
  assert.deepEqual(summerLieHatAt(ROOM_CATS["3f-start"]), { x: lie.x - 1, y: lie.y - 3 });
  assert.deepEqual(SUMMER_CAT_HAT_SIZE, { w: 10, h: 7 });
  assert.deepEqual(SUMMER_LIE_HAT_SIZE, { w: 11, h: 4 });
  assert.equal(summerBenchCatPose("/rooms/bench/sprites/cat.png"), "sit");
  assert.equal(summerBenchCatPose("/rooms/bench/sprites/cat-start.png"), "lie");
  assert.equal(summerBenchCatPose(null), null);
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


const DIR = new URL("../../public/rooms/hq/summer/", import.meta.url);
const EXPECT = {};
for (const room of ["lobby", "2f", "b1", "5f", "3f"]) {
  for (const f of "abcd") EXPECT[`summer-${room}-${f}.png`] = [SUMMER_SIZES[room].w, SUMMER_SIZES[room].h];
}
EXPECT["summer-cat-hat.png"] = [10, 7];
EXPECT["summer-cat-lie-hat.png"] = [11, 4];

test("the 22 summer overlay PNGs exist at the exact room size, binary alpha, no pure white or black", () => {
  const files = readdirSync(DIR).filter((f) => f.endsWith(".png")).sort();
  assert.deepEqual(files, Object.keys(EXPECT).sort());
  assert.equal(files.length, 22);
  for (const f of files) {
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

test("frames b-d only twinkle in place: same silhouette as frame a, a few pixels change colour", () => {
  for (const room of ["lobby", "2f", "b1", "5f", "3f"]) {
    const a = readPng(new URL(`summer-${room}-a.png`, DIR));
    for (const f of "bcd") {
      const b = readPng(new URL(`summer-${room}-${f}.png`, DIR));
      let changed = 0;
      for (let i = 0; i < a.px.length; i += 4) {
        assert.equal(a.px[i + 3], b.px[i + 3], `${room}-${f}: alpha differs at pixel ${i / 4} (silhouette moved)`);
        if (a.px[i] !== b.px[i] || a.px[i + 1] !== b.px[i + 1] || a.px[i + 2] !== b.px[i + 2]) changed++;
      }
      assert.ok(changed > 0 && changed < 80, `${room}-${f}: ${changed} twinkle pixels`);
    }
  }
});

// Every opaque pixel of the hat sprite is in the overlay at (x, y).
function hatDrawnAt(over, hat, x, y) {
  let opaque = 0;
  for (let hy = 0; hy < hat.h; hy++) {
    for (let hx = 0; hx < hat.w; hx++) {
      const s = (hy * hat.w + hx) * 4;
      if (hat.px[s + 3] !== 255) continue;
      opaque++;
      const d = ((y + hy) * over.w + (x + hx)) * 4;
      for (let c = 0; c < 4; c++) if (over.px[d + c] !== hat.px[s + c]) return `mismatch at ${x + hx},${y + hy}`;
    }
  }
  return opaque > 20 ? "" : "empty hat";
}

test("the baked Uncle Sam hats sit on the B1, 5F and 2F cats in every frame", () => {
  const hat = readPng(new URL("summer-cat-hat.png", DIR));
  assert.deepEqual([hat.w, hat.h], [SUMMER_CAT_HAT_SIZE.w, SUMMER_CAT_HAT_SIZE.h]);
  for (const room of ["b1", "5f", "2f"]) {
    const p = summerSitHatAt(ROOM_CATS[room]);
    for (const f of "abcd") {
      const over = readPng(new URL(`summer-${room}-${f}.png`, DIR));
      assert.equal(hatDrawnAt(over, hat, p.x, p.y), "", `${room}-${f}: hat on the cat`);
    }
  }
  const lie = readPng(new URL("summer-cat-lie-hat.png", DIR));
  assert.deepEqual([lie.w, lie.h], [SUMMER_LIE_HAT_SIZE.w, SUMMER_LIE_HAT_SIZE.h]);
});

test("bunting stays inside the phone-crop rows on the floor banners (B1, 5F, 2F, 3F)", () => {
  for (const room of ["b1", "5f", "2f", "3f"]) {
    const { w, h, px } = readPng(new URL(`summer-${room}-a.png`, DIR));
    let inCrop = 0;
    for (let y = 64; y < 167; y++) for (let x = 0; x < w; x++) if (px[(y * w + x) * 4 + 3]) inCrop++;
    assert.ok(inCrop > 150, `${room}: ${inCrop} overlay pixels inside rows 64-166`);
    assert.equal(h, 200);
  }
});

test("the summer overlay is wired as a separate layer on the Lobby, B1, 5F, 2F and the 3F bench", () => {
  const comp = readFileSync(new URL("../../src/components/game/HqSummerOverlay.jsx", import.meta.url), "utf8");
  assert.match(comp, /pointer-events-none/);
  assert.match(comp, /data-summer-overlay/);
  assert.match(comp, /data-summer-frame/);
  assert.match(comp, /useRoomFrame\(on, SUMMER_STEP_MS/);
  assert.match(comp, /const f = reduce \? 0 : frame;/);
  const lobby = readFileSync(new URL("../../src/components/game/HqLobby.jsx", import.meta.url), "utf8");
  assert.match(lobby, /<HqSummerOverlay floor="lobby" decade=\{decade\} \/>/);
  const floor = readFileSync(new URL("../../src/components/game/FloorArt.jsx", import.meta.url), "utf8");
  assert.match(floor, /\(room === "b1" \|\| room === "5f" \|\| room === "2f"\) && <HqSummerOverlay floor=\{room\} \/>/);
  const bench = readFileSync(new URL("../../src/components/game/FacilityRoom.jsx", import.meta.url), "utf8");
  assert.match(bench, /room\.facilityId === "bench" &&/);
  assert.match(bench, /<HqSummerOverlay floor="3f" benchCat=/);
  const howto = readFileSync(new URL("../../src/lib/howto.js", import.meta.url), "utf8");
  assert.match(howto, /In July the HQ Lobby/);
});
