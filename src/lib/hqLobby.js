// The HQ lobby picture (Andrew, Dec 5, 2026): a 360x240 pixel lobby on the ground floor
// of HQ, one per decade. It shows rows 40-239 at rest (the same 200 rows as the
// floor strips); a tap grows the window to the full 240 rows (+20%), pinned to
// the floor, so the ceiling and the company sign slide into view. The lobby
// follows the newest era the company has reached, by that era's real year.
// Everything before the 1940s shares the 1930s Art Deco lobby. The 1970s
// picture is the one Andrew approved; the other nine were drawn to match it.
import { playerYear } from "./eraYear.js";

export const LOBBY_W = 360;
export const LOBBY_REST_ROWS = 200;
export const LOBBY_FULL_ROWS = 240;
// How long the grow takes, and the stepped (pixel) feel of it: 8 whole steps.
export const LOBBY_GROW_MS = 400;
export const LOBBY_GROW_STEPS = 8;

export const LOBBY_DECADES = [1930, 1940, 1950, 1960, 1970, 1980, 1990, 2000, 2010, 2020];

export const HQ_LOBBY_ART = Object.fromEntries(LOBBY_DECADES.map((d) => [d, `/rooms/hq/lobby/lobby-${d}s.png`]));

// The directory board painted in every lobby, top floor first: the HQ
// directory in src/lib/hqFloors.js (repainted Dec 6, 2026 with
// scripts/art/lobby_directory.py).
export const LOBBY_DIRECTORY = ["5F EXEC", "4F MACHINES", "3F WORKBENCH", "2F R&D LAB", "1F MATERIALS", "B1 ARCHIVES", "B2 WAREHOUSE"];

// The decade of the newest era reached: 1941 Relay -> 1940s, 1951 Mainframes
// -> 1950s, 1971 Microprocessors -> 1970s. Before 1940 (the loom, punch cards,
// materials, radio valves) and a brand-new run use the 1930s lobby.
export function lobbyDecade(year) {
  const y = Number(year) || 0;
  const d = Math.floor(y / 10) * 10;
  return Math.min(LOBBY_DECADES[LOBBY_DECADES.length - 1], Math.max(LOBBY_DECADES[0], d));
}

export function hqLobbyArt(year) {
  return HQ_LOBBY_ART[lobbyDecade(year)];
}

export function lobbyFor(state) {
  const decade = lobbyDecade(playerYear(state));
  return { decade, era: `${decade}s`, src: HQ_LOBBY_ART[decade] };
}

// The visible window as padding-top of a box as wide as the art: percent of
// the width, so rows/360 keeps the pixels square at any phone width.
export function lobbyWindowPct(rows) {
  return (rows / LOBBY_W) * 100;
}

// Which floor a tapped link belongs to (the card's data-hq-floor id).
export function pickedFloor(el) {
  return el?.closest?.("[data-hq-floor]")?.getAttribute?.("data-hq-floor") || null;
}
