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
  // Dev / tester check for the July overlay: ?summer=on hides Christmas so the
  // two never stack (only matters in December or with Holiday decorations ON).
  // An explicit ?xmas=on above still wins.
  if (summerUrlOverride(search) === "on") return false;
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
  if (url) {
    if (url === "off") return null;
    // An explicit ?season= never stacks on the Christmas overlay (December in
    // Auto, or Holiday decorations ON); add ?xmas=off to preview it then.
    return christmasOn(now, pref, search) ? null : url;
  }
  // ?spring=on forces Spring / Easter, so the Q1 overlay steps aside (never
  // two holidays at once).
  if (springUrlOverride(search) === "on" && !christmasOn(now, pref, search)) return null;
  // ?summer=on forces July 4th, so the Q1 overlay steps aside (never two
  // holidays at once) unless Christmas is showing instead.
  if (summerUrlOverride(search) === "on" && !christmasOn(now, pref, search)) return null;
  if (normalizeChristmasPref(pref) !== "auto") return null;
  return q1SeasonOn(now);
}

export function seasonOverlaySrc(season, room, frame = 0) {
  const f = SEASON_FRAMES[((frame % 4) + 4) % 4];
  // Q4: the December extras for 5F and 3F live in the seasonal folder as xmas-*.
  if (season === "christmas") return SEASON_DIR + "/xmas-" + room + "-" + f + ".png";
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

// ---------------------------------------------------------------------------
// Spring / Easter HQ overlay (Q2 seasonal overlays, draft for Andrew's review).
// Transparent overlays for the HQ Lobby (G), B1 Archives & Museum, 2F R&D Lab,
// 5F Boardroom and the 3F bench, plus a bunny-ear band on the shared 25 px cat
// (src/lib/roomCast.js) in each of those rooms.
//
//   Auto  on from Mar 20 to Apr 30 by the device's local calendar date (every
//         Easter Sunday, Mar 22 - Apr 25, falls inside), off otherwise.
//   On    always on.   Off  always off.
//   ?spring=on / ?spring=off in the page URL wins over both (dev / tester).
// It shares the Settings "Holiday decorations" choice (Auto / On / Off) with
// Christmas. Holiday decorations ON keeps showing the December overlay all
// year (as shipped in 0.0.40), so Spring / Easter steps aside whenever the
// Christmas overlay is on and the two never stack. To preview it in December,
// use ?spring=on&xmas=off. The art is static (one frame, "a"), so reduced
// motion and Room animations off always show that one frame.

export const SPRING_DIR = "/rooms/hq/spring";
export const SPRING_FRAMES = ["a"];
// Local calendar window, inclusive: [month (1-12), day].
export const SPRING_START = Object.freeze([3, 20]);
export const SPRING_END = Object.freeze([4, 30]);
export const SPRING_ROOMS = Object.freeze({
  lobby: { w: 360, h: 240 },
  b1: { w: 360, h: 200 },
  "2f": { w: 360, h: 200 },
  "5f": { w: 360, h: 200 },
  "3f": { w: 360, h: 200 },
});

export function springUrlOverride(search) {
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
    const v = new URLSearchParams(String(s).replace(/^[^?]*\?/, "")).get(
      "spring",
    );
    const k = v === null ? null : v.trim().toLowerCase();
    return k === "on" || k === "off" ? k : null;
  } catch {
    return null;
  }
}

// Mar 20 to Apr 30 on the local calendar?
export function isSpringSeason(now = new Date()) {
  const d = now instanceof Date ? now : new Date(now);
  if (Number.isNaN(d.getTime())) return false;
  const md = (d.getMonth() + 1) * 100 + d.getDate();
  return (
    md >= SPRING_START[0] * 100 + SPRING_START[1] &&
    md <= SPRING_END[0] * 100 + SPRING_END[1]
  );
}

// Should the Spring / Easter overlay show?
// ?spring=off > December overlay on (never stacks) > ?spring=on > Holiday
// decorations Off > Mar 20 - Apr 30 date gate (Auto).
export function springOn(now = new Date(), pref = "auto", search = undefined) {
  const url = springUrlOverride(search);
  if (url === "off") return false;
  // An explicit ?season=newyear|valentine|patrick wins over ?spring=on.
  const q1 = seasonUrlOverride(search);
  if (q1 && q1 !== "off") return false;
  // ?summer=on forces July 4th, so Spring / Easter steps aside (never two
  // holidays at once) unless Christmas is showing instead.
  if (
    url !== "on" &&
    summerUrlOverride(search) === "on" &&
    !christmasOn(now, pref, search)
  )
    return false;
  // ?spring=on forces Spring / Easter on, but still never stacks on December.
  if (url === "on") return !christmasOn(now, pref, search);
  if (normalizeChristmasPref(pref) === "off") return false;
  if (christmasOn(now, pref, search)) return false;
  return isSpringSeason(now);
}

// The overlay picture for a room. Static art: every frame index is frame "a".
export function springOverlaySrc(room) {
  return SPRING_DIR + "/spring-" + room + "-a.png";
}
export const SPRING_EARS_SRC = SPRING_DIR + "/spring-cat-ears.png";
export const SPRING_EARS_LIE_SRC = SPRING_DIR + "/spring-cat-ears-lie.png";
export const SPRING_EARS_SIZE = Object.freeze({ w: 10, h: 9 });
export const SPRING_EARS_LIE_SIZE = Object.freeze({ w: 9, h: 7 });

// Bunny-ear band top-left for a roomCast cat spot. Sitting cats use the Santa
// hat anchor (catHatAt) and the band sits where the hat brim sits, with the
// ears rising 3 rows higher. The lying 3F starter cat gets the smaller band
// over its head on the left.
export function springEarsAt(spot) {
  const hat = catHatAt(spot);
  if (spot?.pose === "lie")
    return { x: hat.x - 1, y: hat.y - 2, ...SPRING_EARS_LIE_SIZE, lie: true };
  return { x: hat.x, y: hat.y - 3, ...SPRING_EARS_SIZE, lie: false };
}

export function lobbySpringEarsPos(decade) {
  return springEarsAt(
    ROOM_CATS["lobby-" + decade + "s"] || ROOM_CATS["lobby-1970s"],
  );
}

// 3F bench: which cat is drawn (benchSlots.js slot "cat"), from its sprite.
export function benchSpringEars(catSprite) {
  if (!catSprite) return null;
  if (catSprite.endsWith("/cat-start.png"))
    return springEarsAt(ROOM_CATS["3f-start"]);
  if (catSprite.endsWith("/cat.png")) return springEarsAt(ROOM_CATS["3f"]);
  return null;
}

// July 4th / Summer HQ decorations (seasonal prep, Dec 23, 2026): transparent
// red, white and blue pennant bunting on the HQ Lobby (G), B1 Archives &
// Museum, 5F Executive Suite, 2F R&D Lab and 3F Workbench, with an Uncle Sam
// top hat on each sitting cat (a straw boater on the 3F starter cat lying on
// the bench). Same rules as Christmas: the Holiday decorations setting
// (Auto / On / Off) and a ?summer=on|off dev override.
//
//   Auto  on from Jul 1 to Jul 31 by the device's local calendar date.
//   On    always on.   Off  always off.
//   ?summer=on / ?summer=off in the page URL wins over both.
// Christmas keeps priority: when the Christmas overlay shows (December in
// Auto, or Holiday decorations ON), the summer overlay stays hidden, unless
// ?summer=on asks for the summer overlay (then Christmas hides instead).
export const SUMMER_FRAMES = ["a", "b", "c", "d"];
// Same ~0.95 s step as the Christmas twinkle: a few sparkles change in place.
export const SUMMER_STEP_MS = XMAS_STEP_MS;
export const SUMMER_DIR = "/rooms/hq/summer";
export const SUMMER_ROOMS = ["lobby", "b1", "5f", "2f", "3f"];
export const SUMMER_SIZES = Object.freeze({
  lobby: { w: 360, h: 240 },
  b1: { w: 360, h: 200 },
  "5f": { w: 360, h: 200 },
  "2f": { w: 360, h: 200 },
  "3f": { w: 360, h: 200 },
});

export function summerUrlOverride(search) {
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
    const v = new URLSearchParams(String(s).replace(/^[^?]*\?/, "")).get("summer");
    const k = v === null ? null : v.trim().toLowerCase();
    return k === "on" || k === "off" ? k : null;
  } catch {
    return null;
  }
}

// Is July on the local calendar? Jul 1 (month 6, day 1) to Jul 31.
export function isSummerSeason(now = new Date()) {
  const d = now instanceof Date ? now : new Date(now);
  return !Number.isNaN(d.getTime()) && d.getMonth() === 6;
}

// Should the HQ summer overlay show?
// URL override > Holiday decorations setting > July date gate (Auto),
// and never on top of the Christmas overlay.
export function summerOn(now = new Date(), pref = "auto", search = undefined) {
  const url = summerUrlOverride(search);
  let want;
  if (url) want = url === "on";
  else {
    const p = normalizeChristmasPref(pref);
    // Holiday decorations ON pins Christmas all year; summer only shows then
    // if Christmas is switched off by its own ?xmas=off override.
    // With ?xmas=off the date decides, so July only (never all year).
    want =
      p === "off"
        ? false
        : p === "on" && xmasUrlOverride(search) !== "off"
          ? false
          : isSummerSeason(now);
  }
  if (!want) return false;
  // ?xmas=on always wins (never two holidays).
  if (xmasUrlOverride(search) === "on") return false;
  // An explicit ?season=newyear|valentine|patrick wins over ?summer=on.
  const q1 = seasonUrlOverride(search);
  if (q1 && q1 !== "off") return false;
  // ?spring=on forces Spring / Easter, so summer steps aside unless Christmas
  // would be showing (then spring itself steps aside).
  // An explicit ?spring=on wins over the July overlay.
  if (springUrlOverride(search) === "on" && !christmasOn(now, pref, search)) return false;
  if (url === "on") return true;
  return !christmasOn(now, pref, search);
}

export function summerOverlaySrc(room, frame = 0) {
  const f = SUMMER_FRAMES[((frame % 4) + 4) % 4];
  return SUMMER_DIR + "/summer-" + room + "-" + f + ".png";
}
export const SUMMER_CAT_HAT_SRC = SUMMER_DIR + "/summer-cat-hat.png";
export const SUMMER_LIE_HAT_SRC = SUMMER_DIR + "/summer-cat-lie-hat.png";
// 10x7 Uncle Sam top hat; 11x4 straw boater for the lying cat.
export const SUMMER_CAT_HAT_SIZE = Object.freeze({ w: 10, h: 7 });
export const SUMMER_LIE_HAT_SIZE = Object.freeze({ w: 11, h: 4 });
// Top-left from the sitting cat's top-left: x + 2 like the Santa hat, one row
// higher (y - 4) so the 7-row hat's brim lands where the 6-row Santa brim does.
export const SUMMER_HAT_OFFSET = Object.freeze({ x: 2, y: -4 });
// Straw boater on the lying starter cat: over its head at the left end.
export const SUMMER_LIE_HAT_OFFSET = Object.freeze({ x: -1, y: -3 });

// Hat positions come from the shared cat spots (src/lib/roomCast.js), so the
// summer hats stay on the 25 px cat wherever it sits.
export function summerSitHatAt(spot) {
  const box = catBox(spot);
  return { x: box.x + SUMMER_HAT_OFFSET.x, y: box.y + SUMMER_HAT_OFFSET.y };
}
export function summerLieHatAt(spot) {
  const box = catBox(spot);
  return { x: box.x + SUMMER_LIE_HAT_OFFSET.x, y: box.y + SUMMER_LIE_HAT_OFFSET.y };
}

// Lobby desk cat hat, per decade (the cat moves between decade pictures).
export const SUMMER_LOBBY_HAT_POS = Object.freeze(
  Object.fromEntries(
    Object.keys(ROOM_CATS)
      .filter((k) => k.startsWith("lobby-"))
      .map((k) => [Number(k.slice(6, 10)), Object.freeze(summerSitHatAt(ROOM_CATS[k]))]),
  ),
);
export function summerLobbyHatPos(decade) {
  return SUMMER_LOBBY_HAT_POS[decade] || SUMMER_LOBBY_HAT_POS[1970];
}

// Which 3F bench cat is drawn: its sprite tells the pose (null = no cat yet).
export function summerBenchCatPose(sprite) {
  if (sprite === "/rooms/bench/sprites/cat-start.png") return "lie";
  if (sprite === "/rooms/bench/sprites/cat.png") return "sit";
  return null;
}

// ---------------------------------------------------------------------------
// Q4 seasonal overlays (Andrew, Dec 23, 2026): Halloween in October and
// Thanksgiving / Autumn in November, on the HQ Lobby (G), B1 Archives, 5F
// Executive Suite, 2F R&D Lab and 3F Workbench. They follow the same Holiday
// decorations setting as December: Auto = the local calendar month, Off hides
// every holiday, On keeps December's "always Christmas" behaviour.
// December also reaches 5F and 3F now (string lights + Santa hats on the
// shared 25 px cats), placed from src/lib/roomCast.js.
//
// Rebased onto Q1 + Q2 + Q3: the Q4 overlay never stacks on another holiday.
// It shows Christmas (for the 5F / 3F extras) exactly when christmasOn() does,
// and Halloween / Thanksgiving only when no other holiday overlay is forced
// by ?season=newyear|valentine|patrick, ?spring=on or ?summer=on.
// ?xmas=on always wins.

export const Q4_ROOM_SIZE = SEASON_ROOM_SIZE;

// Local calendar month: October (Halloween), November (Thanksgiving / Autumn).
export function isHalloweenSeason(now = new Date()) {
  const d = now instanceof Date ? now : new Date(now);
  return !Number.isNaN(d.getTime()) && d.getMonth() === 9;
}
export function isThanksgivingSeason(now = new Date()) {
  const d = now instanceof Date ? now : new Date(now);
  return !Number.isNaN(d.getTime()) && d.getMonth() === 10;
}

// "christmas" | "halloween" | "thanksgiving" | null.
// Christmas follows christmasOn() (so ?xmas=on, the setting On, and December
// in Auto give "christmas"; ?summer=on hides it as on main). Holiday
// decorations Off: none. ?xmas=off hides December only, so the date decides.
// An explicit preview of another holiday steps Q4 aside (never two at once).
export function activeHoliday(now = new Date(), pref = "auto", search = undefined) {
  if (christmasOn(now, pref, search)) return "christmas";
  if (normalizeChristmasPref(pref) === "off") return null;
  const q1 = seasonUrlOverride(search);
  if (q1 && q1 !== "off") return null;
  if (springUrlOverride(search) === "on") return null;
  if (summerUrlOverride(search) === "on") return null;
  if (isHalloweenSeason(now)) return "halloween";
  if (isThanksgivingSeason(now)) return "thanksgiving";
  return null;
}

// Cat hats: 10 px wide like the Santa hat. Each hat's brim sits on the same
// rows as the Santa hat's brim, so a taller hat (witch 9 px, pilgrim 7 px)
// starts higher above the head.
export const CAT_HATS = Object.freeze({
  christmas: { src: XMAS_LOBBY_HAT_SRC, w: 10, h: 6 },
  halloween: { src: SEASON_DIR + "/witch-hat.png", w: 10, h: 9 },
  thanksgiving: { src: SEASON_DIR + "/pilgrim-hat.png", w: 10, h: 7 },
});
const SANTA_H = 6;

// Hat top-left for a roomCast spot. Sitting cats use catHatAt (x + 2, 3 rows
// above the head); the lying 3F cat wears it at x + 0, 3 rows above its head.
export function catHatPos(spot, holiday) {
  const hat = CAT_HATS[holiday];
  if (!spot || !hat) return null;
  const lift = hat.h - SANTA_H;
  if (spot.pose === "lie") {
    const box = catBox(spot);
    return { x: box.x, y: box.y - 3 - lift, w: hat.w, h: hat.h };
  }
  const at = catHatAt(spot);
  return { x: at.x, y: at.y - lift, w: hat.w, h: hat.h };
}

// The cat spots a room can show: the Lobby has one per decade, 3F has the
// lying starter cat and the sitting later cat.
export function roomCatSpots(room, decade, benchPose) {
  if (room === "lobby") {
    const spot = ROOM_CATS["lobby-" + decade + "s"] || ROOM_CATS["lobby-1970s"];
    return [{ id: "lobby-" + decade, spot }];
  }
  if (room === "3f") {
    if (benchPose === "lie") return [{ id: "3f-start", spot: ROOM_CATS["3f-start"] }];
    if (benchPose === "sit") return [{ id: "3f", spot: ROOM_CATS["3f"] }];
    return [];
  }
  return ROOM_CATS[room] ? [{ id: room, spot: ROOM_CATS[room] }] : [];
}

// ---------------------------------------------------------------------------
// Unified holiday picker & Start Screen seasonal overlays (Option A).
// Exposes all 8 holidays through one helper while keeping activeHoliday()
// unchanged for Q4's HqQ4Overlay and unit tests.

export const ALL_HOLIDAYS = Object.freeze([
  "newyear",
  "valentine",
  "stpatrick",
  "easter",
  "july4",
  "halloween",
  "thanksgiving",
  "christmas",
]);

export const START_SCREEN_DIR = "/start-screen";

const HOLIDAY_ALIASES = Object.freeze({
  newyear: "newyear",
  valentine: "valentine",
  patrick: "stpatrick",
  stpatrick: "stpatrick",
  easter: "easter",
  spring: "easter",
  july4: "july4",
  summer: "july4",
  halloween: "halloween",
  thanksgiving: "thanksgiving",
  christmas: "christmas",
  xmas: "christmas",
});

function readSearchString(search) {
  let s = search;
  if (s === undefined) {
    if (typeof window === "undefined") return "";
    s = window.location.search || "";
    const hash = window.location.hash || "";
    const q = hash.indexOf("?");
    if (!s && q >= 0) s = hash.slice(q);
  }
  return s ? String(s) : "";
}

// Explicit ?holiday=<id|off> (or extended ?season=<id> beyond Q1) for previewing
// any of the 8 holidays on the Start Screen. Returns holiday id, "off", or null.
export function holidayUrlOverride(search) {
  const s = readSearchString(search);
  if (!s) return null;
  try {
    const params = new URLSearchParams(s.replace(/^[^?]*\?/, ""));
    const h = params.get("holiday");
    if (h !== null) {
      const k = h.trim().toLowerCase();
      if (k === "off") return "off";
      if (HOLIDAY_ALIASES[k]) return HOLIDAY_ALIASES[k];
    }
    const sec = params.get("season");
    if (sec !== null) {
      const k = sec.trim().toLowerCase();
      // Q1 values ("newyear", "valentine", "patrick", "off") are handled by activeSeason;
      // extended names ("stpatrick", "easter", "july4", "halloween", "thanksgiving", "christmas")
      // also work here for convenient previewing.
      if (k !== "off" && !Q1_SEASONS.includes(k) && HOLIDAY_ALIASES[k]) {
        return HOLIDAY_ALIASES[k];
      }
    }
    return null;
  } catch {
    return null;
  }
}

// Unified active holiday across all 8 holidays, or null.
// Honors:
//   - ?xmas=on always wins -> "christmas"
//   - Explicit ?holiday=<id|off> or extended ?season=<id>
//   - Settings Holiday decorations: On -> "christmas" year-round, Off -> null,
//     Auto -> exact local calendar window with zero stacking across 2026-2027.
//   - Existing ?xmas=off, ?season=newyear|valentine|patrick, ?spring=on, ?summer=on.
export function currentHoliday(now = new Date(), pref = "auto", search = undefined) {
  if (xmasUrlOverride(search) === "on") return "christmas";
  const explicit = holidayUrlOverride(search);
  if (explicit === "off") return null;
  if (explicit) return explicit;
  if (christmasOn(now, pref, search)) return "christmas";
  const q1 = activeSeason(now, pref, search);
  if (q1) return q1 === "patrick" ? "stpatrick" : q1;
  if (springOn(now, pref, search)) return "easter";
  if (summerOn(now, pref, search)) return "july4";
  const q4 = activeHoliday(now, pref, search);
  if (q4) return q4;
  return null;
}

export function startScreenOverlaySrc(holiday) {
  return holiday && ALL_HOLIDAYS.includes(holiday)
    ? START_SCREEN_DIR + "/seasonal/" + holiday + ".png"
    : null;
}
