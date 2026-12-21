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
// so the 13x8 Santa hat sprite is placed per decade (top-left, picture pixels
// of the 360x240 lobby). Template-matched on the approved v3 previews; the hat
// stays 5 rows above the cat blink strip in every decade.
export const LOBBY_CAT_HAT_SIZE = { w: 13, h: 8 };
export const LOBBY_CAT_HAT_POS = Object.freeze({
  1930: { x: 168, y: 77 },
  1940: { x: 168, y: 77 },
  1950: { x: 168, y: 77 },
  1960: { x: 168, y: 77 },
  1970: { x: 176, y: 80 },
  1980: { x: 170, y: 76 },
  1990: { x: 172, y: 76 },
  2000: { x: 172, y: 76 },
  2010: { x: 174, y: 76 },
  2020: { x: 176, y: 76 },
});

export function lobbyCatHatPos(decade) {
  return LOBBY_CAT_HAT_POS[decade] || LOBBY_CAT_HAT_POS[1970];
}
