// Spring / Easter HQ overlay (Q2 seasonal overlays, draft for review):
// Mar 20 - Apr 30 date gate, the shared Holiday decorations setting, the
// ?spring=on|off dev override, no stacking with the December overlay, the
// bunny-ear bands on the shared roomCast.js 0.5x cats (Lobby, B1, 5F, 2F, 3F),
// and the 7 overlay PNGs.
import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync, readdirSync } from "node:fs";
import { inflateSync } from "node:zlib";
import {
  SPRING_EARS_LIE_SIZE,
  SPRING_EARS_SIZE,
  benchSpringEars,
  christmasOn,
  isSpringSeason,
  lobbySpringEarsPos,
  springEarsAt,
  springOn,
  springOverlaySrc,
  springUrlOverride,
} from "../../src/lib/seasonal.js";
import { ROOM_CATS, catHatAt } from "../../src/lib/roomCast.js";
import { LOBBY_DECADES } from "../../src/lib/hqLobby.js";

const at = (y, m, d, hh = 12) => new Date(y, m - 1, d, hh, 0, 0);

test("Auto is on from Mar 20 to Apr 30 and off on Mar 19 and May 1", () => {
  assert.equal(springOn(at(2027, 3, 20, 0), "auto", ""), true);
  assert.equal(springOn(at(2027, 4, 30, 23), "auto", ""), true);
  assert.equal(springOn(at(2027, 3, 19, 23), "auto", ""), false);
  assert.equal(springOn(at(2027, 5, 1, 0), "auto", ""), false);
  assert.equal(springOn(at(2027, 3, 28), "auto", ""), true); // Easter Sunday 2027
  assert.equal(springOn(at(2028, 4, 16), "auto", ""), true); // Easter Sunday 2028
  assert.equal(isSpringSeason(at(2030, 2, 28)), false);
  assert.equal(isSpringSeason(at(2028, 2, 29)), false);
  assert.equal(isSpringSeason("not a date"), false);
});

test("every Easter Sunday 2024-2040 falls inside the window", () => {
  // Anonymous Gregorian algorithm.
  const easter = (y) => {
    const a = y % 19,
      b = Math.floor(y / 100),
      c = y % 100;
    const d = Math.floor(b / 4),
      e = b % 4,
      f = Math.floor((b + 8) / 25);
    const g = Math.floor((b - f + 1) / 3),
      h = (19 * a + b - d - g + 15) % 30;
    const i = Math.floor(c / 4),
      k = c % 4,
      l = (32 + 2 * e + 2 * i - h - k) % 7;
    const m = Math.floor((a + 11 * h + 22 * l) / 451);
    const month = Math.floor((h + l - 7 * m + 114) / 31),
      day = ((h + l - 7 * m + 114) % 31) + 1;
    return at(y, month, day);
  };
  for (let y = 2024; y <= 2040; y++)
    assert.equal(isSpringSeason(easter(y)), true, "Easter " + y);
});

test("Holiday decorations Off hides it; On keeps the December overlay and Spring steps aside", () => {
  assert.equal(springOn(at(2027, 4, 1), "off", ""), false);
  assert.equal(springOn(at(2027, 4, 1), "auto", ""), true);
  assert.equal(springOn(at(2027, 4, 1), "on", ""), false);
  assert.equal(christmasOn(at(2027, 4, 1), "on", ""), true);
  assert.equal(springOn(at(2027, 4, 1), "bogus", ""), true);
  // never both at once, every day of 2027, every setting
  for (const pref of ["auto", "on", "off"]) {
    for (
      let t = at(2027, 1, 1).getTime();
      t < at(2028, 1, 1).getTime();
      t += 86400000
    ) {
      const d = new Date(t);
      assert.ok(
        !(springOn(d, pref, "") && christmasOn(d, pref, "")),
        pref + " " + d.toDateString(),
      );
    }
  }
});

test("?spring=on / ?spring=off win over the setting and the date", () => {
  assert.equal(springUrlOverride("?spring=on"), "on");
  assert.equal(springUrlOverride("?a=1&spring=OFF"), "off");
  assert.equal(springUrlOverride("?spring=maybe"), null);
  assert.equal(springUrlOverride(""), null);
  assert.equal(springOn(at(2027, 7, 4), "auto", "?spring=on"), true);
  assert.equal(springOn(at(2027, 7, 4), "off", "?spring=on"), true);
  assert.equal(springOn(at(2027, 4, 1), "auto", "?spring=off"), false);
  assert.equal(springOn(at(2027, 4, 1), "auto", "?xmas=on"), false);
  // ?spring=on never stacks on the December overlay: in December, or with
  // Holiday decorations On, or with ?xmas=on, it stays off unless xmas=off.
  assert.equal(springOn(at(2026, 12, 23), "auto", "?spring=on"), false);
  assert.equal(springOn(at(2027, 7, 4), "on", "?spring=on"), false);
  assert.equal(springOn(at(2027, 7, 4), "auto", "?spring=on&xmas=on"), false);
  assert.equal(springOn(at(2026, 12, 23), "auto", "?spring=on&xmas=off"), true);
  assert.equal(springOn(at(2026, 12, 23), "on", "?spring=on&xmas=off"), true);
  for (const q of ["?spring=on", "?spring=on&xmas=on", "?spring=on&xmas=off"]) {
    for (const pref of ["auto", "on", "off"]) {
      for (const d of [at(2026, 12, 23), at(2027, 4, 1), at(2027, 7, 4)]) {
        assert.ok(
          !(springOn(d, pref, q) && christmasOn(d, pref, q)),
          pref + " " + q,
        );
      }
    }
  }
});

test("overlay paths: one static frame a per room", () => {
  assert.deepEqual(
    ["lobby", "b1", "2f", "5f", "3f"].map((r) => springOverlaySrc(r)),
    [
      "/rooms/hq/spring/spring-lobby-a.png",
      "/rooms/hq/spring/spring-b1-a.png",
      "/rooms/hq/spring/spring-2f-a.png",
      "/rooms/hq/spring/spring-5f-a.png",
      "/rooms/hq/spring/spring-3f-a.png",
    ],
  );
});

test("bunny-ear bands sit on the shared 25 px cat heads in Lobby, B1, 5F, 2F and 3F", () => {
  assert.deepEqual(SPRING_EARS_SIZE, { w: 10, h: 9 });
  assert.deepEqual(SPRING_EARS_LIE_SIZE, { w: 9, h: 7 });
  const wantLobby = {
    1930: [165, 88],
    1940: [165, 88],
    1950: [165, 88],
    1960: [165, 88],
    1970: [173, 91],
    1980: [167, 87],
    1990: [169, 87],
    2000: [169, 87],
    2010: [171, 87],
    2020: [173, 87],
  };
  for (const d of LOBBY_DECADES) {
    const hat = catHatAt(ROOM_CATS["lobby-" + d + "s"]);
    const p = lobbySpringEarsPos(d);
    assert.deepEqual([p.x, p.y], wantLobby[d], d + "s ears");
    assert.deepEqual(
      [p.x, p.y],
      [hat.x, hat.y - 3],
      d + "s ears follow the Santa hat anchor",
    );
    assert.ok(p.x >= 0 && p.x + p.w <= 360 && p.y >= 0 && p.y + p.h <= 240);
  }
  const want = {
    b1: [126, 150],
    "5f": [169, 130],
    "2f": [299, 137],
    "3f": [270, 70],
  };
  for (const [room, xy] of Object.entries(want)) {
    const p = springEarsAt(ROOM_CATS[room]);
    assert.deepEqual([p.x, p.y], xy, room + " ears");
    const hat = catHatAt(ROOM_CATS[room]);
    assert.deepEqual(
      [p.x, p.y],
      [hat.x, hat.y - 3],
      room + " ears follow the Santa hat anchor",
    );
    // the band's bottom row lands on the cat's head, inside the cat box
    assert.ok(p.y + p.h - 1 >= ROOM_CATS[room].feet - 24);
  }
  const lie = springEarsAt(ROOM_CATS["3f-start"]);
  assert.deepEqual(
    [lie.x, lie.y, lie.w, lie.h, lie.lie],
    [177, 87, 9, 7, true],
  );
  assert.deepEqual(
    benchSpringEars("/rooms/bench/sprites/cat.png"),
    springEarsAt(ROOM_CATS["3f"]),
  );
  assert.deepEqual(benchSpringEars("/rooms/bench/sprites/cat-start.png"), lie);
  assert.equal(benchSpringEars(null), null);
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
  for (let o = 8; o < b.length;) {
    const len = b.readUInt32BE(o);
    if (b.toString("ascii", o + 4, o + 8) === "IDAT")
      idat.push(b.subarray(o + 8, o + 8 + len));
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
        const pa = Math.abs(pp - a),
          pb = Math.abs(pp - up),
          pc = Math.abs(pp - c);
        p = pa <= pb && pa <= pc ? a : pb <= pc ? up : c;
      }
      out[y * stride + x] = (v + p) & 255;
    }
  }
  return { w, h, px: out };
}

const DIR = new URL("../../public/rooms/hq/spring/", import.meta.url);
const EXPECT = {
  "spring-lobby-a.png": [360, 240],
  "spring-b1-a.png": [360, 200],
  "spring-2f-a.png": [360, 200],
  "spring-5f-a.png": [360, 200],
  "spring-3f-a.png": [360, 200],
  "spring-cat-ears.png": [10, 9],
  "spring-cat-ears-lie.png": [9, 7],
};

test("the 7 Spring overlay PNGs exist at the room's exact size, binary alpha, no pure white or black", () => {
  const files = readdirSync(DIR)
    .filter((f) => f.endsWith(".png"))
    .sort();
  assert.deepEqual(files, Object.keys(EXPECT).sort());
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

test("each room overlay carries a garland in the upper wall band (like the December lights) and floor props", () => {
  for (const room of ["lobby", "b1", "2f", "5f", "3f"]) {
    const { w, h, px } = readPng(new URL("spring-" + room + "-a.png", DIR));
    let top = 0,
      low = 0;
    for (let y = 0; y < h; y++)
      for (let x = 0; x < w; x++) {
        if (!px[(y * w + x) * 4 + 3]) continue;
        if (y < 76) top++;
        else low++;
      }
    assert.ok(top > 150, room + " garland pixels " + top);
    assert.ok(low > 40, room + " lower decor pixels " + low);
  }
});

test("the overlay is wired as a separate layer on Lobby, B1, 2F, 5F and the 3F bench", () => {
  const comp = readFileSync(
    new URL("../../src/components/game/HqSpringOverlay.jsx", import.meta.url),
    "utf8",
  );
  assert.match(comp, /pointer-events-none/);
  assert.match(comp, /data-spring-overlay/);
  assert.match(comp, /data-spring-frame="a"/);
  assert.doesNotMatch(comp, /useRoomFrame/);
  const lobby = readFileSync(
    new URL("../../src/components/game/HqLobby.jsx", import.meta.url),
    "utf8",
  );
  assert.match(lobby, /<HqSpringOverlay room="lobby" decade=\{decade\} \/>/);
  const floor = readFileSync(
    new URL("../../src/components/game/FloorArt.jsx", import.meta.url),
    "utf8",
  );
  assert.match(
    floor,
    /\(room === "2f" \|\| room === "b1" || room === "5f"\) && <HqSpringOverlay room=\{room\} \/>/,
  );
  const fac = readFileSync(
    new URL("../../src/components/game/FacilityRoom.jsx", import.meta.url),
    "utf8",
  );
  assert.match(fac, /room\.facilityId === "bench" &&/);
  assert.match(fac, /<HqSpringOverlay room="3f"/);
});
