// The case the player built the bench PC with, drawn flat from the front on
// the desk (audit follow-up, Dec 4, 2026). The sprites are cut from the case
// icons by scripts/art/bench_case_fronts.py, so they match the case art in the
// parts list. Before this the room only ever drew the AT desktop and tower.
//
// Three cases already have their own slots, so this slot only fills the gaps:
//  - k-atdesk is drawn by "case-primary" from the first Home Computer on.
//  - k-attower is drawn by "case-primary" from 50 Home Computers; below that
//    this slot draws it, so a built tower is never missing from the desk.
//  - k-babyat also stands beside the desk from 100 Home Computers
//    ("case-babyat"); below that this slot draws it.
// Whole computers with a built-in case (Power Mac 6100, iMac) have their own
// fronts here too; they are drawn when that board is in the bench stock.

import { BOARD_FRONTS, BOARD_GENERIC } from "./benchBoards.js";

// [width, height] of each sprite in room units (the room is 360 x 200).
export const CASE_FRONTS = {
  "k-570x": [43, 62],
  "k-800d": [51, 66],
  "k-900d": [53, 66],
  "k-airflow": [47, 56],
  "k-attower": [42, 64],
  "k-atxfull": [49, 66],
  "k-atxmid": [47, 56],
  "k-babyat": [30, 48],
  "k-btx": [43, 56],
  "k-cosmos": [50, 66],
  "k-defines": [44, 62],
  "k-h440": [41, 56],
  "k-haf932": [51, 66],
  "k-itx": [33, 36],
  "k-lancool": [42, 56],
  "k-m1": [24, 36],
  "k-matx": [40, 48],
  "k-mesh": [49, 66],
  "k-meshifyc": [41, 56],
  "k-north": [43, 56],
  "k-northxl": [50, 66],
  "k-nr200": [31, 36],
  "k-o11": [50, 58],
  "k-o11v": [47, 56],
  "k-o11xl": [54, 66],
  "k-p180": [41, 56],
  "k-pc60": [43, 56],
  "k-phantom": [51, 66],
  "k-r4": [42, 56],
  "k-sonata": [44, 56],
  "k-stacker": [43, 58],
  "k-torture": [59, 44],
  "k-xaser": [42, 58],
  "k-xt": [76, 34],
  "k-y60": [44, 56],
  // Built-in cases on whole-computer boards (not k-* parts). Sprites from
  // scripts/art/bench_mac_fronts.py.
  "b-pm6100": [124, 26],
  "b-imac": [60, 60],
};

// Where the case stands: centred on the desk where the old AT desktop sits,
// resting on the desk top (the desktop's bottom edge is y 112).
export const CASE_CENTER_X = 122;
export const CASE_BOTTOM_Y = 112;

const ONLY_BELOW = { "k-attower": 49, "k-babyat": 99 };

export const BUILT_CASE_SLOT = {
  id: "built-case",
  flavor: false,
  z: 20,
  variantRule: "last match wins",
  variants: Object.entries(CASE_FRONTS).map(([id, [w, h]]) => {
    const condition = { partId: id };
    if (ONLY_BELOW[id] != null) Object.assign(condition, { generatorId: "homepc", maxOwned: ONLY_BELOW[id] });
    return {
      sprite: `/rooms/bench/sprites/cases/${id.slice(2)}.png`,
      unlockId: id,
      x: Math.round(CASE_CENTER_X - w / 2),
      y: CASE_BOTTOM_Y - h,
      w,
      h,
      condition,
    };
  }),
};

// A PC built with no case part (a bare or whole-computer board, as every
// 1970s board is) drew an empty desk while the PC was built and online
// (tester, Dec 9, 2026). This slot stands the board itself on the desk
// where a case would be, cut from its icon by
// scripts/art/bench_board_fronts.py. Any case on the bench wins (its own
// slot draws it), and a board with a front of its own (CASE_FRONTS) is drawn
// there. A board whose icon isn't drawn yet shows the generic board.
// b-scp200b (the 1979 8086 S-100 board, #268) was missing from BOARD_FRONTS
// and fell back to generic.png; its front is cut from its v5 icon the same
// way (0.0.40 quick wins, Dec 20, 2026).
const FRONTED = new Set(Object.keys(CASE_FRONTS).filter((id) => id.startsWith("b-")));

const boardVariant = (id, [w, h], sprite, condition) => ({
  sprite,
  unlockId: id,
  x: Math.round(CASE_CENTER_X - w / 2),
  y: CASE_BOTTOM_Y - h,
  w,
  h,
  condition,
});

export function builtBoardSlot(boardIds, caseIds) {
  const CASE_IDS = [...caseIds];
  const bare = boardIds.filter((id) => !FRONTED.has(id));
  const generic = boardVariant(null, BOARD_GENERIC, "/rooms/bench/sprites/boards/generic.png", { anyParts: bare, noParts: CASE_IDS });
  delete generic.unlockId;
  return {
    id: "built-board",
    flavor: false,
    z: 20,
    variantRule: "last match wins",
    variants: [
      generic,
      ...Object.entries(BOARD_FRONTS).map(([id, size]) => boardVariant(id, size, `/rooms/bench/sprites/boards/${id.slice(2)}.png`, { partId: id, noParts: CASE_IDS })),
    ],
  };
}
