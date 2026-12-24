// Q4 seasonal HQ overlays (Andrew, Dec 23, 2026): Halloween (Oct 1-31) and
// Thanksgiving / Autumn (Nov 1-30) date windows, the Holiday decorations
// setting, and December reaching 5F and 3F. Every overlay PNG is checked for
// its room's exact size, binary alpha and palette limits, and every cat hat
// (Santa, witch, pilgrim) is checked against the shared roomCast.js 0.5x
// cat spots in the Lobby, B1, 5F, 2F and 3F.
import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync, readdirSync } from "node:fs";
import { inflateSync } from "node:zlib";
import {
  CAT_HATS,
  LOBBY_CAT_HAT_POS,
  Q4_ROOM_SIZE,
  activeHoliday,
  catHatPos,
  christmasOn,
  isHalloweenSeason,
  isThanksgivingSeason,
  roomCatSpots,
  seasonOverlaySrc,
} from "../../src/lib/seasonal.js";
import { ROOM_CATS, catHatAt } from "../../src/lib/roomCast.js";
import { LOBBY_DECADES } from "../../src/lib/hqLobby.js";

const at = (y, m, d, hh = 12) => new Date(y, m - 1, d, hh, 0, 0);

test("Auto: Halloween Oct 1-31, Thanksgiving / Autumn Nov 1-30, Christmas Dec 1-31, nothing else", () => {
  assert.equal(activeHoliday(at(2026, 9, 30, 23), "auto", ""), null);
  assert.equal(activeHoliday(at(2026, 10, 1, 0), "auto", ""), "halloween");
  assert.equal(activeHoliday(at(2026, 10, 31, 23), "auto", ""), "halloween");
  assert.equal(activeHoliday(at(2026, 11, 1, 0), "auto", ""), "thanksgiving");
  assert.equal(activeHoliday(at(2026, 11, 26, 12), "auto", ""), "thanksgiving");
  assert.equal(activeHoliday(at(2026, 11, 30, 23), "auto", ""), "thanksgiving");
  assert.equal(activeHoliday(at(2026, 12, 1, 0), "auto", ""), "christmas");
  assert.equal(activeHoliday(at(2026, 12, 31, 23), "auto", ""), "christmas");
  assert.equal(activeHoliday(at(2027, 1, 1, 0), "auto", ""), null);
  assert.equal(activeHoliday(at(2027, 7, 4), "auto", ""), null);
  assert.equal(isHalloweenSeason(at(2027, 10, 15)), true);
  assert.equal(isThanksgivingSeason(at(2027, 11, 15)), true);
  assert.equal(isHalloweenSeason(at(2027, 11, 15)), false);
  assert.equal(isThanksgivingSeason("not a date"), false);
});

test("Holiday decorations Off hides every holiday; On and ?xmas=on keep December's always-Christmas", () => {
  for (const [m, d] of [[10, 15], [11, 15], [12, 15], [7, 4]]) {
    assert.equal(activeHoliday(at(2026, m, d), "off", ""), null);
    assert.equal(activeHoliday(at(2026, m, d), "on", ""), "christmas");
    assert.equal(activeHoliday(at(2026, m, d), "auto", "?xmas=on"), "christmas");
  }
  assert.equal(activeHoliday(at(2026, 12, 15), "auto", "?xmas=off"), null);
  assert.equal(activeHoliday(at(2026, 10, 15), "auto", "?xmas=off"), "halloween");
  assert.equal(activeHoliday(at(2026, 10, 15), "bogus", ""), "halloween");
  // December keeps the shipped christmasOn() answer in Auto.
  for (const [m, d] of [[11, 30], [12, 1], [12, 31], [1, 1]]) {
    assert.equal(activeHoliday(at(2026, m, d), "auto", "") === "christmas", christmasOn(at(2026, m, d), "auto", ""));
  }
});

test("overlay sources cycle frames a-d", () => {
  assert.deepEqual([0, 1, 2, 3, 4].map((f) => seasonOverlaySrc("halloween", "5f", f)), [
    "/rooms/hq/seasonal/halloween-5f-a.png", "/rooms/hq/seasonal/halloween-5f-b.png",
    "/rooms/hq/seasonal/halloween-5f-c.png", "/rooms/hq/seasonal/halloween-5f-d.png",
    "/rooms/hq/seasonal/halloween-5f-a.png",
  ]);
  assert.equal(seasonOverlaySrc("christmas", "3f", 1), "/rooms/hq/seasonal/xmas-3f-b.png");
  assert.equal(seasonOverlaySrc("thanksgiving", "lobby", -1), "/rooms/hq/seasonal/thanksgiving-lobby-d.png");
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
  const px = (x, y) => {
    const i = (y * w + x) * bpp;
    return [out[i], out[i + 1], out[i + 2], out[i + 3]];
  };
  return { w, h, px, out };
}

const SEASON_DIR = new URL("../../public/rooms/hq/seasonal/", import.meta.url);
const XMAS_DIR = new URL("../../public/rooms/hq/xmas/", import.meta.url);

function expectPngs(dir, expect) {
  // The seasonal folder is shared with the Q1 overlays (New Year's,
  // Valentine's, St. Patrick's) on main, so check the expected files exist.
  const present = new Set(readdirSync(dir).filter((f) => f.endsWith(".png")));
  const files = Object.keys(expect).sort();
  for (const f of files) assert.ok(present.has(f), f + " missing");
  for (const f of files) {
    const { w, h, out } = readPng(new URL(f, dir));
    assert.deepEqual([w, h], expect[f], f);
    let opaque = 0;
    let partial = 0;
    const colors = new Set();
    for (let i = 0; i < out.length; i += 4) {
      const a = out[i + 3];
      if (a !== 0 && a !== 255) partial++;
      if (a === 0) continue;
      opaque++;
      const [r, g, b] = [out[i], out[i + 1], out[i + 2]];
      assert.ok(!(r === 255 && g === 255 && b === 255), f + ": #FFFFFF");
      assert.ok(!(r === 0 && g === 0 && b === 0), f + ": #000000");
      assert.ok(!(r >= 0xfd && g >= 0xfb && b >= 0xf7), f + ": too bright");
      colors.add((r << 16) | (g << 8) | b);
    }
    assert.equal(partial, 0, f + ": binary alpha");
    assert.ok(opaque > 20, f + " has art");
    assert.ok(colors.size <= 64, f + " colors " + colors.size);
  }
}

test("the 50 Q4 overlay PNGs exist at the exact room size, binary alpha, no pure white or black", () => {
  const expect = { "witch-hat.png": [10, 9], "pilgrim-hat.png": [10, 7] };
  for (const room of Object.keys(Q4_ROOM_SIZE)) {
    const { w, h } = Q4_ROOM_SIZE[room];
    for (const f of "abcd") {
      expect["halloween-" + room + "-" + f + ".png"] = [w, h];
      expect["thanksgiving-" + room + "-" + f + ".png"] = [w, h];
    }
  }
  for (const room of ["5f", "3f"]) for (const f of "abcd") expect["xmas-" + room + "-" + f + ".png"] = [360, 200];
  assert.equal(Object.keys(expect).length, 50);
  expectPngs(SEASON_DIR, expect);
});

test("the December overlay PNGs (Lobby, 2F, B1, Lobby Santa hat) keep their exact sizes", () => {
  expectPngs(XMAS_DIR, {
    "xmas-lobby-a.png": [360, 240], "xmas-lobby-b.png": [360, 240], "xmas-lobby-c.png": [360, 240], "xmas-lobby-d.png": [360, 240],
    "xmas-lobby-cat-hat.png": [10, 6],
    "xmas-2f-a.png": [360, 200], "xmas-2f-b.png": [360, 200], "xmas-2f-c.png": [360, 200], "xmas-2f-d.png": [360, 200],
    "xmas-b1-a.png": [360, 200], "xmas-b1-b.png": [360, 200], "xmas-b1-c.png": [360, 200], "xmas-b1-d.png": [360, 200],
  });
});

test("every frame differs from frame a only inside fixed pixels (twinkle / flicker, nothing pans)", () => {
  for (const prefix of ["halloween", "thanksgiving"]) {
    for (const room of Object.keys(Q4_ROOM_SIZE)) {
      const a = readPng(new URL(prefix + "-" + room + "-a.png", SEASON_DIR));
      for (const f of "bcd") {
        const b = readPng(new URL(prefix + "-" + room + "-" + f + ".png", SEASON_DIR));
        let changed = 0;
        let moved = 0;
        for (let y = 0; y < a.h; y++) {
          for (let x = 0; x < a.w; x++) {
            const pa = a.px(x, y), pb = b.px(x, y);
            if (pa.join() === pb.join()) continue;
            changed++;
            // Lights change colour in place. Only a candle flame tip may
            // appear or vanish (its 1 px tip leans or shortens), never a
            // decoration moving somewhere else.
            if (pa[3] === 0 || pb[3] === 0) {
              const tip = [pa, pb].find((q) => q[3] !== 0);
              const flame = tip && ((tip[0] === 0xfb && tip[1] === 0xe6 && tip[2] === 0xa0));
              if (!flame) moved++;
            }
          }
        }
        assert.ok(changed > 0, prefix + " " + room + " " + f + " twinkles");
        assert.equal(moved, 0, prefix + " " + room + " " + f + ": pixels moved");
        assert.ok(changed < 400, prefix + " " + room + " " + f + ": only small light changes");
      }
    }
  }
});

test("cat hats: Santa, witch and pilgrim hats sit on the shared 0.5x cat heads in Lobby, B1, 5F, 2F and 3F", () => {
  for (const h of ["christmas", "halloween", "thanksgiving"]) {
    const hat = readPng(new URL("../../public" + CAT_HATS[h].src, import.meta.url));
    assert.deepEqual([hat.w, hat.h], [CAT_HATS[h].w, CAT_HATS[h].h], h + " hat size");
  }
  // Lobby: every decade, Santa spot equals the shipped Lobby hat position;
  // taller hats share its left edge and brim line.
  for (const d of LOBBY_DECADES) {
    const [{ spot }] = roomCatSpots("lobby", d);
    const santa = catHatPos(spot, "christmas");
    assert.deepEqual([santa.x, santa.y], [LOBBY_CAT_HAT_POS[d].x, LOBBY_CAT_HAT_POS[d].y], d + "s Santa");
    assert.deepEqual([santa.x, santa.y], [catHatAt(spot).x, catHatAt(spot).y]);
    for (const h of ["halloween", "thanksgiving"]) {
      const p = catHatPos(spot, h);
      assert.equal(p.x, santa.x);
      assert.equal(p.y + p.h, santa.y + santa.h, d + "s " + h + " brim lines up with the Santa brim");
    }
  }
  for (const room of ["b1", "5f", "2f", "3f"]) {
    const [{ spot }] = roomCatSpots(room, 1970, "sit");
    const santa = catHatPos(spot, "christmas");
    assert.deepEqual([santa.x, santa.y], [catHatAt(ROOM_CATS[room]).x, catHatAt(ROOM_CATS[room]).y], room);
    for (const h of ["halloween", "thanksgiving"]) {
      const p = catHatPos(spot, h);
      assert.equal(p.x, santa.x, room + " " + h);
      assert.equal(p.y + p.h, santa.y + santa.h, room + " " + h + " brim");
      assert.ok(p.y >= 0 && p.x + p.w <= 360 && p.y + p.h <= 200, room + " " + h + " inside the room");
    }
  }
  // 3F lying starter cat: hat on its head at the left of the lying sprite.
  const [{ spot: lie }] = roomCatSpots("3f", 1970, "lie");
  assert.equal(lie, ROOM_CATS["3f-start"]);
  assert.deepEqual(catHatPos(lie, "christmas"), { x: 176, y: 89, w: 10, h: 6 });
  assert.deepEqual(catHatPos(lie, "halloween"), { x: 176, y: 86, w: 10, h: 9 });
  assert.deepEqual(catHatPos(lie, "thanksgiving"), { x: 176, y: 88, w: 10, h: 7 });
  assert.deepEqual(roomCatSpots("3f", 1970, null), []);
});

test("the December 2F and B1 overlays still carry the Santa hat on the shared cat (#294 sync)", () => {
  const hat = readPng(new URL("xmas-lobby-cat-hat.png", XMAS_DIR));
  for (const room of ["b1", "2f"]) {
    const want = catHatAt(ROOM_CATS[room]);
    for (const f of "abcd") {
      const over = readPng(new URL("xmas-" + room + "-" + f + ".png", XMAS_DIR));
      let checked = 0;
      for (let y = 0; y < hat.h; y++) {
        for (let x = 0; x < hat.w; x++) {
          const s = hat.px(x, y);
          if (s[3] === 0) continue;
          checked++;
          assert.deepEqual(over.px(want.x + x, want.y + y).slice(0, 3), s.slice(0, 3), room + "-" + f + " hat pixel " + x + "," + y);
        }
      }
      assert.ok(checked > 20);
    }
  }
});

test("the Q4 overlay is wired as a separate, tap-through layer on all five rooms", () => {
  const comp = readFileSync(new URL("../../src/components/game/HqQ4Overlay.jsx", import.meta.url), "utf8");
  assert.match(comp, /pointer-events-none/);
  assert.match(comp, /data-season-overlay/);
  assert.match(comp, /useRoomFrame\(on, SEASON_STEP_MS/);
  assert.match(comp, /const f = reduce \? 0 : frame/);
  const lobby = readFileSync(new URL("../../src/components/game/HqLobby.jsx", import.meta.url), "utf8");
  assert.match(lobby, /<HqQ4Overlay room="lobby" decade=\{decade\} \/>/);
  const floor = readFileSync(new URL("../../src/components/game/FloorArt.jsx", import.meta.url), "utf8");
  assert.match(floor, /\(room === "2f" \|\| room === "b1"\) && <HqQ4Overlay room=\{room\} \/>/);
  assert.match(floor, /<HqQ4Overlay room="5f" xmasExtra \/>/);
  const bench = readFileSync(new URL("../../src/components/game/FacilityRoom.jsx", import.meta.url), "utf8");
  assert.match(bench, /<HqQ4Overlay room="3f" benchPose=\{benchCatPose\} xmasExtra \/>/);
});

test("zero stacking: Q4 steps aside for explicit previews of other holidays, and ?xmas=on always wins", async () => {
  const { activeSeason, springOn, summerOn } = await import("../../src/lib/seasonal.js");
  for (const [m, d, q4] of [[10, 15, "halloween"], [11, 15, "thanksgiving"]]) {
    assert.equal(activeHoliday(at(2026, m, d), "auto", ""), q4);
    for (const q of ["?season=newyear", "?season=valentine", "?season=patrick", "?spring=on", "?summer=on"]) {
      assert.equal(activeHoliday(at(2026, m, d), "auto", q), null, q4 + " " + q);
    }
    assert.equal(activeHoliday(at(2026, m, d), "auto", "?season=off"), q4);
    assert.equal(activeHoliday(at(2026, m, d), "on", "?xmas=off"), q4);
    assert.equal(activeHoliday(at(2026, m, d), "auto", "?season=newyear&xmas=on"), "christmas");
  }
  // Across 2026-2027 at most one holiday overlay is ever active on a day.
  for (const y of [2026, 2027]) {
    for (let t = new Date(y, 0, 1, 12); t.getFullYear() === y; t = new Date(y, t.getMonth(), t.getDate() + 1, 12)) {
      for (const pref of ["auto", "on", "off"]) {
        const q4 = activeHoliday(t, pref, "");
        const shown = [
          christmasOn(t, pref, ""),
          !!activeSeason(t, pref, ""),
          springOn(t, pref, ""),
          summerOn(t, pref, ""),
          q4 === "halloween" || q4 === "thanksgiving",
        ].filter(Boolean).length;
        assert.ok(shown <= 1, t.toDateString() + " " + pref + ": " + shown + " holidays");
        if (pref === "on") assert.equal(q4, "christmas");
        if (pref === "off") assert.equal(q4, null);
      }
    }
  }
});
