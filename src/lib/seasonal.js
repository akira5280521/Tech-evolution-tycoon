import { ROOM_CATS, catBox, catHatAt } from "./roomCast.js";
// Seasonal HQ decorations (Andrew, Dec 21, 2026): a transparent Christmas
// overlay on the HQ Lobby (G), 2F R&D Lab and B1 Archives & Museum.
//
//   Auto  on from Dec 1 to Dec 31 by the device's local calendar date
//         (the same local-date reading as lib/anniversaries.js), off otherwise.
//   On    always on.   Off  always off.
//   ?xmas=on / ?xmas=off in the page URL wins over both (dev / tester check).
//
// Pure functions only (no React), so the unit tests can drive them directly.

export const CHRISTMAS_PREFS = ["auto", "on", "off"];
export const XMAS_FRAMES = ["a", "b", "c", "d"];
// ~0.95 s per step on the shared room clock: a cozy staggered blink, not a strobe.
export const XMAS_STEP_MS = 950;
export const XMAS_DIR = "/rooms/hq/xmas";

export function normalizeChristmasPref(v) {
  return CHRISTMAS_PREFS.includes(v) ? v : "auto";
}

// "on" / "off" from ?xmas=... (also read from a hash query, just in case), else null.
export function xmasUrlOverride(search) {
  let s = search;
  if (s === undefined) {
    if (typeof window === "undefined") return null;
    s = window.location.search || "";
    const hash = window.location.hash || "";
    const q = hash.indexOf("?");
    if (!s && q >= 0) s = hash.slice(q);
  }
  if (!s) return null;
  try {
    const v = new URLSearchParams(String(s).replace(/^[^?]*\?/, "")).get("xmas");
    const k = v === null ? null : v.trim().toLowerCase();
    return k === "on" || k === "off" ? k : null;
  } catch {
    return null;
  }
}

// Is December on the local calendar? Dec 1 (month 11, day 1) to Dec 31.
export function isChristmasSeason(now = new Date()) {
  const d = now instanceof Date ? now : new Date(now);
  return !Number.isNaN(d.getTime()) && d.getMonth() === 11;
}

// Should the HQ Christmas overlay show?
// URL override > Holiday decorations setting > December date gate (Auto).
export function christmasOn(now = new Date(), pref = "auto", search = undefined) {
  const url = xmasUrlOverride(search);
  if (url) return url === "on";
  const p = normalizeChristmasPref(pref);
  if (p === "on") return true;
  if (p === "off") return false;
  return isChristmasSeason(now);
}

// Overlay picture for a floor and twinkle frame (0-3 -> a-d).
export function xmasOverlaySrc(floor, frame = 0) {
  const f = XMAS_FRAMES[((frame % 4) + 4) % 4];
  return XMAS_DIR + "/xmas-" + floor + "-" + f + ".png";
}
export const XMAS_LOBBY_HAT_SRC = XMAS_DIR + "/xmas-lobby-cat-hat.png";

// The Lobby desk cat sits in a different spot in each decade's lobby picture,
// so the 10x6 Santa hat sprite is placed per decade (top-left, picture pixels
// of the 360x240 lobby). Since Dec 22, 2026 every room has the same 25 px cat
// (src/lib/roomCast.js); the hat sits 3 rows above its head, 2 px in.
export const LOBBY_CAT_HAT_SIZE = { w: 10, h: 6 };
export const LOBBY_CAT_HAT_POS = Object.freeze({
  1930: { x: 165, y: 91 },
  1940: { x: 165, y: 91 },
  1950: { x: 165, y: 91 },
  1960: { x: 165, y: 91 },
  1970: { x: 173, y: 94 },
  1980: { x: 167, y: 90 },
  1990: { x: 169, y: 90 },
  2000: { x: 169, y: 90 },
  2010: { x: 171, y: 90 },
  2020: { x: 173, y: 90 },
});

export function lobbyCatHatPos(decade) {
  return LOBBY_CAT_HAT_POS[decade] || LOBBY_CAT_HAT_POS[1970];
}

// ---------------------------------------------------------------------------
// Q1 seasonal overlays (draft for Andrew's review, Dec 23, 2026): New Year's,
// Valentine's Day and St. Patrick's Day. Same architecture as the December
// Christmas overlay above: a transparent per-room overlay PNG (4 twinkle
// frames a-d, frame a held for reduced motion / Room animations off), on the
// HQ Lobby (G), 2F R&D Lab, B1 Archives, 5F Executive Suite and 3F Workbench.
//
// Date windows (device local calendar, inclusive), no overlaps with each
// other or with December:
//   New Year's        Jan 1  - Jan 7
//   Valentine's Day   Feb 8  - Feb 14
//   St. Patrick's Day Mar 11 - Mar 17
// They follow the same Settings > DISPLAY > HOLIDAY DECORATIONS choice:
//   Auto  on inside the window.   Off  never.
//   On    keeps its December meaning (Christmas always), so no Q1 overlay.
//   ?season=newyear | valentine | patrick forces one (dev / tester check),
//   ?season=off hides them. ?xmas=on always wins (never two holidays).

export const Q1_SEASONS = ["newyear", "valentine", "patrick"];
export const SEASON_FRAMES = ["a", "b", "c", "d"];
export const SEASON_STEP_MS = 950;
export const SEASON_DIR = "/rooms/hq/seasonal";
export const SEASON_ROOMS = ["lobby", "2f", "b1", "5f", "3f"];
export const SEASON_ROOM_SIZE = Object.freeze({
  lobby: { w: 360, h: 240 },
  "2f": { w: 360, h: 200 },
  b1: { w: 360, h: 200 },
  "5f": { w: 360, h: 200 },
  "3f": { w: 360, h: 200 },
});
// [month index, first day, last day], inclusive.
export const Q1_WINDOWS = Object.freeze({
  newyear: [0, 1, 7],
  valentine: [1, 8, 14],
  patrick: [2, 11, 17],
});

// Which Q1 holiday's window holds this local date, or null.
export function q1SeasonOn(now = new Date()) {
  const d = now instanceof Date ? now : new Date(now);
  if (Number.isNaN(d.getTime())) return null;
  for (const id of Q1_SEASONS) {
    const [m, a, b] = Q1_WINDOWS[id];
    if (d.getMonth() === m && d.getDate() >= a && d.getDate() <= b) return id;
  }
  return null;
}

// "newyear" | "valentine" | "patrick" | "off" from ?season=..., else null.
export function seasonUrlOverride(search) {
  let s = search;
  if (s === undefined) {
    if (typeof window === "undefined") return null;
    s = window.location.search || "";
    const hash = window.location.hash || "";
    const q = hash.indexOf("?");
    if (!s && q >= 0) s = hash.slice(q);
  }
  if (!s) return null;
  try {
    const v = new URLSearchParams(String(s).replace(/^[^?]*\?/, "")).get("season");
    const k = v === null ? null : v.trim().toLowerCase();
    return k === "off" || Q1_SEASONS.includes(k) ? k : null;
  } catch {
    return null;
  }
}

// The Q1 holiday to show, or null.
// ?xmas=on > ?season= > Holiday decorations Off / On > Auto date window.
export function activeSeason(now = new Date(), pref = "auto", search = undefined) {
  if (xmasUrlOverride(search) === "on") return null;
  const url = seasonUrlOverride(search);
  if (url) return url === "off" ? null : url;
  if (normalizeChristmasPref(pref) !== "auto") return null;
  return q1SeasonOn(now);
}

export function seasonOverlaySrc(season, room, frame = 0) {
  const f = SEASON_FRAMES[((frame % 4) + 4) % 4];
  return SEASON_DIR + "/" + season + "-" + room + "-" + f + ".png";
}

export function seasonCatPropSrc(season, pose = "sit") {
  return SEASON_DIR + "/" + season + "-cat-" + (pose === "lie" ? "lie" : "sit") + ".png";
}

// Cat prop sizes (px) and where each goes, relative to the shared cat.
// Sitting cats: offset from the Santa hat's top-left (roomCast catHatAt), so
// every prop is anchored to the same 0.5x head. Lying 3F start cat: offset
// from the lying cat's top-left.
export const SEASON_CAT_PROP = Object.freeze({
  newyear: { sit: { w: 9, h: 11, dx: 0, dy: -5 }, lie: { w: 7, h: 9, dx: 0, dy: -7 } },
  valentine: { sit: { w: 7, h: 4, dx: 1, dy: -1 }, lie: { w: 7, h: 4, dx: 1, dy: -3 } },
  patrick: { sit: { w: 9, h: 8, dx: 0, dy: -2 }, lie: { w: 7, h: 7, dx: 1, dy: -5 } },
});

// Prop box {src, pose, x, y, w, h} for a ROOM_CATS spot id, or null.
export function seasonCatPropAt(season, spotId) {
  const spot = ROOM_CATS[spotId];
  const spec = SEASON_CAT_PROP[season];
  if (!spot || !spec) return null;
  const pose = spot.pose === "lie" ? "lie" : "sit";
  const p = spec[pose];
  let ax, ay;
  if (pose === "lie") {
    const box = catBox(spot);
    ax = box.x;
    ay = box.y;
  } else {
    const hat = catHatAt(spot);
    ax = hat.x;
    ay = hat.y;
  }
  return { src: seasonCatPropSrc(season, pose), pose, x: ax + p.dx, y: ay + p.dy, w: p.w, h: p.h };
}

// Lobby desk cat spot id for a decade (1930..2020).
export function lobbyCatSpotId(decade) {
  const id = "lobby-" + Number(decade) + "s";
  return ROOM_CATS[id] ? id : "lobby-1970s";
}

// 3F bench cat: which shared cat is drawn, from the bench cat slot's placed
// variants ("last match wins"), or null when no cat shows.
export function benchCatSpotId(variants) {
  if (!variants || !variants.length) return null;
  const v = variants[variants.length - 1];
  return v && /cat-start\.png$/.test(v.sprite || "") ? "3f-start" : "3f";
}
