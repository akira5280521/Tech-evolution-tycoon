// Q1 seasonal overlays (draft, Dec 23, 2026): New Year's, Valentine's Day and
// St. Patrick's Day date windows (no overlaps, exact boundaries), the Holiday
// decorations setting and ?season= / ?xmas= overrides, cat props anchored to
// the shared roomCast.js 0.5x cats, and the 66 overlay / prop PNGs.
import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync, readdirSync } from "node:fs";
import { inflateSync } from "node:zlib";
import {
  Q1_SEASONS,
  Q1_WINDOWS,
  SEASON_CAT_PROP,
  SEASON_ROOMS,
  SEASON_ROOM_SIZE,
  SEASON_STEP_MS,
  activeSeason,
  benchCatSpotId,
  christmasOn,
  lobbyCatSpotId,
  q1SeasonOn,
  seasonCatPropAt,
  seasonOverlaySrc,
  seasonUrlOverride,
} from "../../src/lib/seasonal.js";
import { ROOM_CATS, catBox, catHatAt } from "../../src/lib/roomCast.js";
import { BENCH_ROOM } from "../../src/lib/rooms/benchSlots.js";

const at = (y, m, d, hh = 12) => new Date(y, m - 1, d, hh, 0, 0);

test("Q1 date windows: exact boundaries, inclusive", () => {
  assert.equal(q1SeasonOn(at(2027, 1, 1, 0)), "newyear");
  assert.equal(q1SeasonOn(at(2027, 1, 7, 23)), "newyear");
  assert.equal(q1SeasonOn(at(2027, 1, 8, 0)), null);
  assert.equal(q1SeasonOn(at(2027, 2, 7, 23)), null);
  assert.equal(q1SeasonOn(at(2027, 2, 8, 0)), "valentine");
  assert.equal(q1SeasonOn(at(2027, 2, 14, 23)), "valentine");
  assert.equal(q1SeasonOn(at(2027, 2, 15, 0)), null);
  assert.equal(q1SeasonOn(at(2027, 3, 10, 23)), null);
  assert.equal(q1SeasonOn(at(2027, 3, 11, 0)), "patrick");
  assert.equal(q1SeasonOn(at(2027, 3, 17, 23)), "patrick");
  assert.equal(q1SeasonOn(at(2027, 3, 18, 0)), null);
  // Leap day sits between the windows.
  assert.equal(q1SeasonOn(at(2028, 2, 29)), null);
  assert.deepEqual(Q1_WINDOWS, { newyear: [0, 1, 7], valentine: [1, 8, 14], patrick: [2, 11, 17] });
});

test("no day of the year shows two holidays (Q1 windows and December)", () => {
  for (const year of [2027, 2028]) {
    for (let t = new Date(year, 0, 1, 12); t.getFullYear() === year; t = new Date(year, t.getMonth(), t.getDate() + 1, 12)) {
      const hits = Q1_SEASONS.filter((id) => q1SeasonOn(t) === id).length + (christmasOn(t, "auto", "") ? 1 : 0);
      assert.ok(hits <= 1, t.toDateString());
      if (christmasOn(t, "auto", "")) assert.equal(activeSeason(t, "auto", ""), null);
    }
  }
  // Jan 1 is New Year's, not Christmas (December ended Dec 31).
  assert.equal(christmasOn(at(2027, 1, 1), "auto", ""), false);
  assert.equal(activeSeason(at(2026, 12, 31, 23), "auto", ""), null);
});

test("Holiday decorations Off hides Q1; On keeps Christmas only; ?season= and ?xmas= overrides", () => {
  const ny = at(2027, 1, 3);
  assert.equal(activeSeason(ny, "auto", ""), "newyear");
  assert.equal(activeSeason(ny, "off", ""), null);
  assert.equal(activeSeason(ny, "on", ""), null);
  assert.equal(activeSeason(at(2027, 7, 4), "auto", ""), null);
  assert.equal(activeSeason(at(2027, 7, 4), "off", "?season=valentine"), "valentine");
  assert.equal(activeSeason(ny, "auto", "?season=off"), null);
  assert.equal(activeSeason(ny, "auto", "?season=PATRICK"), "patrick");
  assert.equal(activeSeason(ny, "auto", "?season=easter"), "newyear");
  assert.equal(activeSeason(ny, "auto", "?xmas=on&season=newyear"), null);
  assert.equal(activeSeason(at(2026, 12, 20), "auto", "?xmas=off&season=patrick"), "patrick");
  assert.equal(seasonUrlOverride("?a=1&season=newyear"), "newyear");
  assert.equal(seasonUrlOverride(""), null);
});

test("overlay paths cycle frames a-d", () => {
  assert.ok(SEASON_STEP_MS >= 900 && SEASON_STEP_MS <= 1000);
  assert.deepEqual([0, 1, 2, 3, 4].map((f) => seasonOverlaySrc("patrick", "5f", f)), [
    "/rooms/hq/seasonal/patrick-5f-a.png", "/rooms/hq/seasonal/patrick-5f-b.png", "/rooms/hq/seasonal/patrick-5f-c.png",
    "/rooms/hq/seasonal/patrick-5f-d.png", "/rooms/hq/seasonal/patrick-5f-a.png",
  ]);
});

test("cat props are anchored to the shared 0.5x cat heads in Lobby, B1, 5F, 2F and 3F", () => {
  const lobby = [1930, 1940, 1950, 1960, 1970, 1980, 1990, 2000, 2010, 2020].map((d) => lobbyCatSpotId(d));
  assert.equal(lobbyCatSpotId("bogus"), "lobby-1970s");
  for (const season of Q1_SEASONS) {
    for (const id of [...lobby, "b1", "5f", "2f", "3f"]) {
      const p = seasonCatPropAt(season, id);
      const hat = catHatAt(ROOM_CATS[id]);
      const spec = SEASON_CAT_PROP[season].sit;
      assert.equal(p.pose, "sit", id);
      assert.deepEqual([p.x, p.y], [hat.x + spec.dx, hat.y + spec.dy], season + " " + id);
      const box = catBox(ROOM_CATS[id]);
      // Horizontally over the cat, vertically reaching its ears / head top.
      assert.ok(p.x >= box.x - 1 && p.x + p.w <= box.x + box.w + 1, season + " " + id + " over head");
      assert.ok(p.y + p.h >= box.y && p.y + p.h <= box.y + 5, season + " " + id + " sits on the head");
    }
    const lie = seasonCatPropAt(season, "3f-start");
    const lb = catBox(ROOM_CATS["3f-start"]);
    const ls = SEASON_CAT_PROP[season].lie;
    assert.equal(lie.pose, "lie");
    assert.deepEqual([lie.x, lie.y], [lb.x + ls.dx, lb.y + ls.dy]);
    assert.ok(lie.y + lie.h >= lb.y && lie.y + lie.h <= lb.y + 4, season + " lying cat head");
  }
});

test("3F bench cat spot follows the bench cat slot's own variants", () => {
  const slot = BENCH_ROOM.slots.find((s) => s.id === "cat");
  const start = slot.variants.filter((v) => v.sprite.endsWith("cat-start.png"));
  const sit = slot.variants.filter((v) => v.sprite.endsWith("/cat.png"));
  assert.equal(benchCatSpotId([]), null);
  assert.equal(benchCatSpotId(start), "3f-start");
  assert.equal(benchCatSpotId(sit), "3f");
  for (const v of start) assert.deepEqual([v.x, v.y], [catBox(ROOM_CATS["3f-start"]).x, catBox(ROOM_CATS["3f-start"]).y]);
  for (const v of sit) assert.deepEqual([v.x, v.y], [catBox(ROOM_CATS["3f"]).x, catBox(ROOM_CATS["3f"]).y]);
});

// Minimal PNG reader (8-bit RGBA, not interlaced), as in seasonalChristmas.test.js.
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

const DIR = new URL("../../public/rooms/hq/seasonal/", import.meta.url);
const EXPECT = {};
for (const s of Q1_SEASONS) {
  for (const r of SEASON_ROOMS) for (const f of "abcd") EXPECT[s + "-" + r + "-" + f + ".png"] = [SEASON_ROOM_SIZE[r].w, SEASON_ROOM_SIZE[r].h];
  for (const pose of ["sit", "lie"]) {
    const p = SEASON_CAT_PROP[s][pose];
    EXPECT[s + "-cat-" + pose + ".png"] = [p.w, p.h];
  }
}

test("the 66 Q1 PNGs exist at the room's exact size, binary alpha, no pure white or black", () => {
  // The seasonal folder is shared with the Q4 overlays (Halloween,
  // Thanksgiving, December 5F / 3F extras, witch / pilgrim hats).
  const files = readdirSync(DIR).filter((f) => f.endsWith(".png") && Q1_SEASONS.some((q) => f.startsWith(q + "-"))).sort();
  assert.equal(Object.keys(EXPECT).length, 66);
  assert.deepEqual(files, Object.keys(EXPECT).sort());
  for (const f of files) {
    const { w, h, px } = readPng(new URL(f, DIR));
    assert.deepEqual([w, h], EXPECT[f], f);
    let opaque = 0, clear = 0;
    const colors = new Set();
    for (let i = 0; i < px.length; i += 4) {
      const a = px[i + 3];
      assert.ok(a === 0 || a === 255, f + ": alpha " + a);
      if (a === 0) { clear++; continue; }
      opaque++;
      const [r, g, b] = [px[i], px[i + 1], px[i + 2]];
      assert.ok(!(r === 255 && g === 255 && b === 255), f + ": #FFFFFF");
      assert.ok(!(r === 0 && g === 0 && b === 0), f + ": #000000");
      assert.ok(!(r >= 0xfd && g >= 0xfb && b >= 0xf7), f + ": too bright");
      colors.add((r << 16) | (g << 8) | b);
    }
    assert.ok(opaque > 15, f + " has art");
    assert.ok(clear > 0, f + " is transparent");
    assert.ok(colors.size <= 64, f + " colors " + colors.size);
  }
});

test("frames b-d differ from frame a only by twinkle colours, never by moving pixels (no panning)", () => {
  for (const s of Q1_SEASONS) for (const r of SEASON_ROOMS) {
    const a = readPng(new URL(s + "-" + r + "-a.png", DIR));
    for (const f of "bcd") {
      const o = readPng(new URL(s + "-" + r + "-" + f + ".png", DIR));
      let changed = 0;
      for (let i = 0; i < a.px.length; i += 4) {
        assert.equal(a.px[i + 3], o.px[i + 3], s + " " + r + " " + f + ": alpha mask moved");
        if (a.px[i] !== o.px[i] || a.px[i + 1] !== o.px[i + 1] || a.px[i + 2] !== o.px[i + 2]) changed++;
      }
      assert.ok(changed > 0, s + " " + r + " " + f + " twinkles");
    }
  }
});

test("the Q1 overlay is wired as a separate layer on the Lobby, 2F, B1, 5F and 3F", () => {
  const comp = readFileSync(new URL("../../src/components/game/HqSeasonalOverlay.jsx", import.meta.url), "utf8");
  assert.match(comp, /pointer-events-none/);
  assert.match(comp, /data-season-overlay/);
  assert.match(comp, /useRoomFrame\(!!season, SEASON_STEP_MS/);
  assert.match(comp, /const f = reduce \? 0 : frame;/);
  const lobby = readFileSync(new URL("../../src/components/game/HqLobby.jsx", import.meta.url), "utf8");
  assert.match(lobby, /<HqSeasonalOverlay floor="lobby" decade=\{decade\} \/>/);
  const floor = readFileSync(new URL("../../src/components/game/FloorArt.jsx", import.meta.url), "utf8");
  assert.match(floor, /\(room === "2f" \|\| room === "b1"\) && <HqSeasonalOverlay floor=\{room\} \/>/);
  assert.match(floor, /<HqSeasonalOverlay floor="5f" \/>/);
  const fac = readFileSync(new URL("../../src/components/game/FacilityRoom.jsx", import.meta.url), "utf8");
  assert.match(fac, /<HqSeasonalOverlay floor="3f" catSpot=/);
});
