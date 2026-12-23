// Room animations (Dec 4, 2026): blinking rack, case and Cray lights, the mine
// card fans, the case fans and the CRT roll. Timing is lib/roomClock.js (the
// 24-frame, 70 ms loop of the approved storage reels); everything here is pure
// so the tests can check it.
import { LED_SITES } from "./roomLeds.js";
import { LED_FRAMES, ROOM_FRAMES } from "../roomClock.js";

export { LED_SITES, LED_FRAMES, ROOM_FRAMES };
export const LED_KINDS = ["S", "L", "D", "H", "P"];

// Run lengths in frames (70 ms each) for each kind of light. Every "on" run is
// at least 2 frames so nothing flashes frame by frame, and a light is a 1-2
// pixel dot, far below the size where flashing matters.
const RUNS = {
  S: { on: [14, 40], off: [2, 4], dropoutChance: 0.35 }, // steady; at most one short drop-out a loop
  L: { on: [3, 8], off: [2, 6] },                        // link activity
  D: { on: [2, 5], off: [3, 11] },                       // drive activity: short bursts, uneven gaps
  H: { on: [2, 6], off: [5, 22] },                       // case hard-disk light: longer gaps
  P: { on: [5, 12], off: [4, 11] },                      // Cray panel lights: slow and calm
};

// FNV-1a, so a seed is the same on every phone.
export function hashSeed(text) {
  let h = 2166136261;
  for (let i = 0; i < text.length; i++) {
    h ^= text.charCodeAt(i);
    h = Math.imul(h, 16777619);
  }
  return h >>> 0;
}

function rng(seed) {
  let s = (seed >>> 0) || 1;
  return () => {
    s ^= s << 13; s >>>= 0;
    s ^= s >>> 17;
    s ^= s << 5; s >>>= 0;
    return s / 4294967296;
  };
}

const cache = new Map();

// One light's on/off pattern over the LED loop: a Uint8Array of LED_FRAMES.
export function ledPattern(kind, seed) {
  const key = `${kind}:${seed}`;
  if (cache.has(key)) return cache.get(key);
  const spec = RUNS[kind] || RUNS.L;
  const rand = rng(hashSeed(key));
  const span = (r) => r[0] + Math.floor(rand() * (r[1] - r[0] + 1));
  const out = new Uint8Array(LED_FRAMES);
  if (kind === "S") {
    out.fill(1);
    if (rand() < spec.dropoutChance) {
      const at = Math.floor(rand() * (LED_FRAMES - spec.off[1]));
      const len = span(spec.off);
      for (let i = 0; i < len; i++) out[at + i] = 0;
    }
  } else {
    let on = rand() < 0.5;
    let i = 0;
    while (i < LED_FRAMES) {
      const len = span(on ? spec.on : spec.off);
      for (let k = 0; k < len && i < LED_FRAMES; k++, i++) out[i] = on ? 1 : 0;
      on = !on;
    }
  }
  if (kind !== "S") cyclicOnRuns(out);
  cache.set(key, out);
  return out;
}

// The pattern is a loop: its last run runs into its first. Cut off at the loop
// end, a run can be shorter than the minimum (a 1-frame flash across the seam).
// Read the runs cyclically and turn any on-run under 2 frames off, so the
// pattern is strictly periodic and the seam is as calm as any other blink.
function cyclicOnRuns(out) {
  const n = out.length;
  let changed = true;
  while (changed) {
    changed = false;
    let start = 0;
    while (start < n && out[start] === out[(start + n - 1) % n]) start++;
    if (start >= n) return; // one run all the way round
    for (let k = 0; k < n; ) {
      const i = (start + k) % n;
      let len = 1;
      while (len < n - k && out[(i + len) % n] === out[i]) len++;
      if (out[i] === 1 && len < 2) {
        out[i] = 0;
        changed = true;
      }
      k += len;
    }
  }
}

export function ledOn(kind, seed, frame) {
  const p = ledPattern(kind, seed);
  return p[((frame % LED_FRAMES) + LED_FRAMES) % LED_FRAMES] === 1;
}

// The lights of one placed machine: each light gets its own seed from the
// sprite, its index and where the machine stands, so two racks of the same kind
// (and every light on one rack) blink out of step.
const ledCache = new Map();
export function ledsFor(spriteUrl, salt = "") {
  const key = String(spriteUrl || "").replace(/\.png$/, "");
  const sites = LED_SITES[key];
  if (!sites) return null;
  const ck = `${key}|${salt}`;
  if (!ledCache.has(ck)) {
    ledCache.set(ck, sites.map(([x, y, w, h, kind, on, off], i) => ({ x, y, w, h, kind, on, off, seed: hashSeed(`${key}#${i}#${salt}`) })));
  }
  return ledCache.get(ck);
}

export function hasLeds(spriteUrl) {
  return !!LED_SITES[String(spriteUrl || "").replace(/\.png$/, "")];
}

// Where a screen's rolling-scanline strip lives. The LCD/OLED kind has no strip.
export function screenStrip(spriteUrl, kind) {
  if (kind === "lcd_oled") return null;
  return String(spriteUrl).replace(/\.png$/, "-strip.png");
}

// Mine card tails with motion from the tail end: open-air cards show blades
// through the fin gaps; closed-tail blower cards get a slow exhaust pulse.
export const TAIL_FAN_CARDS = ["raster3060", "raster3090", "raster4090", "alder6990"];
export const TAIL_BLOWER_CARDS = ["artix5870", "artix5970", "alder7970", "raster1080"];
export function tailStrip(cardId) {
  return TAIL_FAN_CARDS.includes(cardId) || TAIL_BLOWER_CARDS.includes(cardId)
    ? `/rooms/mine/tail-${cardId}-strip.png`
    : null;
}

// Era backdrops that have a visible wall fan. Only the 2021 mine room does
// today (2011 is a breaker panel, 2017 a louvered window); detection lives in
// scripts/art/room_anim.py so a later era can be added the same way.
export const WALL_FANS = {
  "/rooms/mine/base-2021.png": { strip: "/rooms/mine/fan-2021-strip.png", x: 302, y: 34, w: 42, h: 40 },
};
export function wallFanFor(baseUrl) {
  return WALL_FANS[baseUrl] || null;
}

// Bench case art that has a fan you can see, and its strip.
export const FAN_STRIPS = {
  "/rooms/bench/sprites/case-atdesk-open.png": { strip: "/rooms/bench/sprites/case-atdesk-open-strip.png", what: "PSU fan" },
  "/rooms/bench/sprites/case-mid.png": { strip: "/rooms/bench/sprites/case-mid-strip.png", what: "PSU fan" },
  "/rooms/bench/sprites/cases/haf932.png": { strip: "/rooms/bench/sprites/cases/haf932-strip.png", what: "230 mm front fan" },
  // Machine-room PSUs (GD-55): the grille's holes show the blades turning behind
  // them (scripts/art/room_anim2.py). Only the two PSU sprites that draw a grille.
  "/rooms/servers/sprites/psu400.png": { strip: "/rooms/servers/sprites/psu400-strip.png", what: "PSU fan behind the grille" },
  "/rooms/servers/sprites/psuAT.png": { strip: "/rooms/servers/sprites/psuAT-strip.png", what: "PSU fan behind the grille" },
};
export function fanStrip(spriteUrl) {
  return FAN_STRIPS[spriteUrl]?.strip || null;
}

// Coolant flow (GD-55): only where pipes or hoses are really drawn. The Cray EX
// blade hoses and manifold (blue supply down, red return up) and the chiller's
// red/blue hose stubs. The Fluorinert unit's sight window has its own strip on its
// room slot (serversRoom.js). No CDU sprite exists yet, so a CDU has no flow.
export const COOLANT_STRIPS = {
  "/rooms/servers/sprites/crayex.png": { strip: "/rooms/servers/sprites/crayex-strip.png", what: "blade hoses and manifold" },
  "/rooms/servers/sprites/chiller.png": { strip: "/rooms/servers/sprites/chiller-strip.png", what: "hose stubs" },
};
export function coolantStrip(spriteUrl) {
  return COOLANT_STRIPS[spriteUrl]?.strip || null;
}
// Machine-room cooling and power sprites that used to stand still (Draft PR B,
// scripts/art/cooling_power_strips.py): the rack fan's blades turn behind its
// fixed cross guard, the room air conditioner's fan turns behind its guard, the
// motor-generator set's two run lamps breathe, and the Freon unit's louvre slots
// shimmer in place. 24 frames on the shared room clock; frame 0 is the resting
// pose (the still itself for mgset and freon), which reduced motion holds.
export const COOLING_POWER_STRIPS = {
  "/rooms/servers/sprites/labfan.png": { strip: "/rooms/servers/sprites/labfan-strip.png", what: "fan blades behind the cross guard" },
  "/rooms/servers/sprites/mgset.png": { strip: "/rooms/servers/sprites/mgset-strip.png", what: "two run lamps breathing" },
  "/rooms/servers/sprites/roomac.png": { strip: "/rooms/servers/sprites/roomac-strip.png", what: "fan blades behind the guard" },
  "/rooms/servers/sprites/roomac-floor.png": { strip: "/rooms/servers/sprites/roomac-floor-strip.png", what: "fan blades behind the guard" },
  "/rooms/servers/sprites/freon.png": { strip: "/rooms/servers/sprites/freon-strip.png", what: "cool shimmer in the louvre slots" },
};
export function coolingPowerStrip(spriteUrl) {
  return COOLING_POWER_STRIPS[spriteUrl]?.strip || null;
}
// Any strip a placed sprite gets from these registries (fan, then coolant,
// then the cooling / power strips).
export function spriteStrip(spriteUrl) {
  return fanStrip(spriteUrl) || coolantStrip(spriteUrl) || coolingPowerStrip(spriteUrl);
}

// Machine sprites that carry no soft shadow of their own (the bottom rows are fully opaque or empty).
// The room draws /rooms/shared/floor-shadow.png under exactly these; every other machine sprite
// has its shadow baked in, so a second one would double it. A unit test keeps the two sets disjoint.
export const NO_BAKED_SHADOW = new Set([
  "/rooms/servers/sprites/cray1.png",
  "/rooms/servers/sprites/xmp.png",
  "/rooms/servers/sprites/mark1.png",
  "/rooms/servers/sprites/roomac.png",
  "/rooms/servers/sprites/roomac-floor.png",
]);
