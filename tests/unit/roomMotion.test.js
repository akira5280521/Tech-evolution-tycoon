// Servers room motion and the amber shortage cue (owner, Dec 18, 2026).
import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { inflateSync } from "node:zlib";
import { serversMotion, amberLit, AMBER_ON, AMBER_OFF, AMBER_PULSE, roomAlert, ALERT_LABEL, ALERT_LIMITS } from "../../src/lib/roomMotion.js";
import { SHORT_CLEAR } from "../../src/lib/hqFill.js";

const st = (servers) => ({ facilities: { servers, bench: {}, mine: {}, cluster: {} }, techDone: [] });

// Minimal PNG reader (8-bit RGB/RGBA), as in roomAnimations.test.js.
function readPng(src) {
  const b = readFileSync(new URL(`../../public${src}`, import.meta.url));
  const w = b.readUInt32BE(16);
  const h = b.readUInt32BE(20);
  const bpp = b[25] === 6 ? 4 : b[25] === 2 ? 3 : 0;
  assert.ok(bpp, `${src}: colour type ${b[25]}`);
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
  return { w, h, px: (x, y) => Array.from(out.subarray((y * w + x) * bpp, (y * w + x) * bpp + bpp)) };
}

test("an empty room neither runs nor is short", () => {
  assert.deepEqual(serversMotion(st({})), { running: false, short: false });
});

test("tabulators need no power: they always run and are never short", () => {
  assert.deepEqual(serversMotion(st({ tab601: 3 })), { running: true, short: false });
});

test("a Cray with no power or cooling is idle and short", () => {
  assert.deepEqual(serversMotion(st({ cray1: 1 })), { running: false, short: true });
});

test("a Cray with power but too little Freon runs part speed and is short (cooling)", () => {
  assert.deepEqual(serversMotion(st({ cray1: 1, ups: 1, freon: 1 })), { running: true, short: true });
});

test("a powered, cooled Cray runs and is not short", () => {
  assert.deepEqual(serversMotion(st({ cray1: 1, ups: 1, freon: 2, disk3380: 2 })), { running: true, short: false });
});

test("only power or cooling count, as on 4F: a disk or link shortage is not amber", () => {
  assert.equal(serversMotion(st({ cray1: 1, ups: 1, freon: 2 })).short, false); // short of disk
  const racks = { xc30: 1, rack1: 1, rack4: 1, calx: 1, psu1200: 4, liquid: 4, ups: 3, chiller: 2, cdu: 1 }; // short of link
  assert.deepEqual(serversMotion(st(racks)), { running: true, short: false });
});

test("amber holds until every power and cooling bar reaches SHORT_CLEAR", () => {
  assert.ok(SHORT_CLEAR > 1);
  // Exactly enough: not short when fresh, but a room that was amber stays amber
  // until it has SHORT_CLEAR spare.
  const exact = st({ cray1: 1, ups: 1, freon: 2, disk3380: 2 });
  assert.equal(serversMotion(exact, false).short, false);
  assert.equal(serversMotion(exact, true).short, true);
  const spare = st({ cray1: 1, ups: 1, freon: 3, mgset: 1, disk3380: 2 });
  assert.equal(serversMotion(spare, true).short, false);
});

test("bad input reads as an empty room", () => {
  assert.deepEqual(serversMotion(null), { running: false, short: false });
  assert.deepEqual(serversMotion({ facilities: "x" }), { running: false, short: false });
});

test("the pulse is 12 frames bright then 12 dim, and frame 0 is bright", () => {
  assert.equal(AMBER_PULSE, 24);
  assert.equal(amberLit(0), true);
  assert.equal(amberLit(11), true);
  assert.equal(amberLit(12), false);
  assert.equal(amberLit(23), false);
  assert.equal(amberLit(24), true);
  assert.equal(amberLit(120), true);
  assert.equal(amberLit(NaN), true);
});

test("the amber colours are 4F's lamp pixels", () => {
  const png = readPng("/rooms/hq/v5/4f/tab-bench1-amber.png");
  const seen = new Set();
  for (let y = 0; y < png.h; y++) {
    for (let x = 0; x < png.w; x++) {
      const [r, g, b, a] = png.px(x, y);
      if (a === 0) continue;
      seen.add("#" + [r, g, b].map((k) => k.toString(16).padStart(2, "0")).join(""));
    }
  }
  assert.deepEqual([...seen].sort(), [AMBER_OFF, AMBER_ON].sort());
});

// Room-frame shortage sign (owner, Dec 19, 2026).
const bars = (list) => ({ bars: list.map(([id, made, need]) => ({ id, made, need })) });

test("roomAlert: servers, mine and cluster only; labels NO POWER and SHORT", () => {
  assert.deepEqual(Object.keys(ALERT_LIMITS).sort(), ["cluster", "mine", "servers"]);
  assert.deepEqual(ALERT_LABEL, { nopower: "NO POWER", short: "SHORT" });
  assert.equal(roomAlert(st({ cray1: 1 }), "bench"), null);
});

test("roomAlert: no power, short, fed and empty rooms", () => {
  assert.equal(roomAlert(st({ cray1: 1 }), "servers"), "nopower");
  assert.equal(roomAlert(st({ cray1: 1, ups: 1, freon: 1 }), "servers"), "short", "short of Freon");
  assert.equal(roomAlert(st({ cray1: 1, ups: 1, freon: 3, mgset: 1, disk3380: 2 }), "servers"), null);
  assert.equal(roomAlert(st({ cray1: 1, ups: 1, freon: 3, mgset: 1 }), "servers"), null, "short of disk only: no sign");
  assert.equal(roomAlert(st({}), "servers"), null);
  const cluster = { facilities: { servers: {}, bench: {}, mine: {}, cluster: { tensorH100: 4 } }, techDone: [] };
  assert.equal(roomAlert(cluster, "cluster"), "nopower");
  cluster.facilities.cluster = { tensorH100: 4, psu1600: 24, liquid: 24 };
  assert.equal(roomAlert(cluster, "cluster"), null);
});

test("roomAlert: the mine and cluster use POWER and HEAT; memory and network don't count", () => {
  assert.equal(roomAlert({}, "mine", null, bars([["power", 700, 700], ["heat", 600, 700], ["memory", 0, 4]])), "short");
  assert.equal(roomAlert({}, "cluster", null, bars([["power", 600, 600], ["heat", 600, 600], ["memory", 0, 32], ["network", 0, 42]])), null);
  assert.equal(roomAlert({}, "cluster", null, bars([["power", 0, 600], ["heat", 0, 600]])), "nopower");
});

test("roomAlert: SHORT holds until power and cooling reach SHORT_CLEAR", () => {
  const exact = bars([["power", 100, 100], ["cooling", 100, 100]]);
  assert.equal(roomAlert({}, "servers", null, exact), null);
  assert.equal(roomAlert({}, "servers", "short", exact), "short");
  assert.equal(roomAlert({}, "servers", "nopower", exact), "short");
  const spare = bars([["power", 100 * SHORT_CLEAR, 100], ["cooling", 100 * SHORT_CLEAR, 100]]);
  assert.equal(roomAlert({}, "servers", "short", spare), null);
});
