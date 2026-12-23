// HQ lobby motion (owner, Dec 18, 2026): small animation strips laid over
// each decade's lobby picture (/rooms/hq/lobby/lobby-<decade>s.png, 360 x 240).
// Drawn by scripts/art/lobby_motion.py; strips in /rooms/hq/lobby/motion/.
// Frame 0 of every strip is the picture's own pixels, so a still lobby is
// exactly the approved art, and every frame uses only that picture's colours.
//
//   cat     the desk cat blinks (every decade)
//   lamp    the elevator floor-indicator arrow or number blinks (1950s on)
//   dial    the 1930s/1940s dial needles swing as the cars move
//   clock   a second hand ticks round the 1940s and 1950s clocks
//   door    a band of light crosses the door glass now and then
//
// Positions are in picture pixels (top-left of the 360 x 240 picture).
// Sequences run on the shared 70 ms room clock; every one divides LOOP.
import { lobbyDecade } from "./hqLobby.js";
import { playerYear } from "./eraYear.js";

export const LOBBY_MOTION_DIR = "/rooms/hq/lobby/motion";
export const LOBBY_LOOP = 120;

function runs(list) {
  const out = [];
  for (const [value, count] of list) for (let i = 0; i < count; i++) out.push(value);
  return out;
}

// Strip frame for each room-clock frame, per kind.
export const LOBBY_SEQ = {
  cat: runs([[0, 57], [1, 2], [0, 61]]),
  dial: runs([[0, 10], [1, 10], [2, 10], [1, 10], [0, 10], [1, 10], [2, 10], [1, 10], [0, 10], [1, 10], [2, 10], [1, 10]]),
  clock: runs([[0, 10], [1, 10], [2, 10], [3, 10], [4, 10], [5, 10], [6, 10], [7, 10], [8, 10], [9, 10], [10, 10], [11, 10]]),
  lamp: runs([[0, 8], [1, 8], [0, 8], [1, 8], [0, 8], [1, 8], [0, 8], [1, 8], [0, 8], [1, 8], [0, 8], [1, 8], [0, 8], [1, 8], [0, 8]]),
  door: runs([[0, 96], [1, 4], [2, 4], [3, 4], [4, 4], [5, 4], [6, 4]]),
};

export const LOBBY_MOTION = {
  1930: [
    { name: "cat", x: 167, y: 99, w: 7, h: 1, frames: 2, seq: "cat" },
    { name: "dial-l", x: 216, y: 59, w: 8, h: 10, frames: 3, seq: "dial" },
    { name: "dial-r", x: 281, y: 59, w: 8, h: 10, frames: 3, seq: "dial" },
  ],
  1940: [
    { name: "cat", x: 167, y: 99, w: 7, h: 1, frames: 2, seq: "cat" },
    { name: "dial-l", x: 219, y: 58, w: 6, h: 6, frames: 3, seq: "dial" },
    { name: "dial-r", x: 280, y: 60, w: 4, h: 3, frames: 3, seq: "dial" },
    { name: "clock", x: 129, y: 63, w: 17, h: 16, frames: 12, seq: "clock" },
  ],
  1950: [
    { name: "cat", x: 167, y: 99, w: 7, h: 1, frames: 2, seq: "cat" },
    { name: "lamp-l", x: 209, y: 58, w: 8, h: 8, frames: 2, seq: "lamp" },
    { name: "clock", x: 157, y: 73, w: 7, h: 7, frames: 12, seq: "clock" },
    { name: "door", x: 13, y: 72, w: 37, h: 76, frames: 7, seq: "door" },
  ],
  1960: [
    { name: "cat", x: 167, y: 99, w: 7, h: 1, frames: 2, seq: "cat" },
    { name: "lamp-l", x: 206, y: 57, w: 7, h: 11, frames: 2, seq: "lamp" },
  ],
  1970: [
    { name: "cat", x: 175, y: 102, w: 7, h: 1, frames: 2, seq: "cat" },
    { name: "lamp-l", x: 219, y: 60, w: 8, h: 8, frames: 2, seq: "lamp" },
  ],
  1980: [
    { name: "cat", x: 169, y: 98, w: 7, h: 1, frames: 2, seq: "cat" },
    { name: "lamp-l", x: 209, y: 58, w: 9, h: 6, frames: 2, seq: "lamp" },
    { name: "door", x: 10, y: 70, w: 43, h: 81, frames: 7, seq: "door" },
  ],
  1990: [
    { name: "cat", x: 171, y: 98, w: 7, h: 1, frames: 2, seq: "cat" },
    { name: "lamp-l", x: 209, y: 58, w: 9, h: 6, frames: 2, seq: "lamp" },
    { name: "door", x: 16, y: 79, w: 6, h: 56, frames: 7, seq: "door" },
  ],
  2000: [
    { name: "cat", x: 171, y: 98, w: 7, h: 1, frames: 2, seq: "cat" },
    { name: "lamp-l", x: 209, y: 58, w: 9, h: 6, frames: 2, seq: "lamp" },
    { name: "door", x: 10, y: 70, w: 42, h: 81, frames: 7, seq: "door" },
  ],
  2010: [
    { name: "cat", x: 173, y: 98, w: 7, h: 1, frames: 2, seq: "cat" },
    { name: "lamp-l", x: 207, y: 60, w: 9, h: 7, frames: 2, seq: "lamp" },
    { name: "door", x: 11, y: 71, w: 40, h: 86, frames: 7, seq: "door" },
  ],
  2020: [
    { name: "cat", x: 175, y: 98, w: 7, h: 1, frames: 2, seq: "cat" },
    { name: "lamp-l", x: 207, y: 60, w: 8, h: 7, frames: 2, seq: "lamp" },
    { name: "door", x: 10, y: 70, w: 40, h: 90, frames: 7, seq: "door" },
  ],
};

export function lobbyMotionLayers(decade) {
  return (LOBBY_MOTION[decade] || []).map((l) => ({ ...l, src: `${LOBBY_MOTION_DIR}/${decade}s-${l.name}-strip.png` }));
}

export function lobbyMotionFor(state) {
  return lobbyMotionLayers(lobbyDecade(playerYear(state)));
}

// The frame a layer shows at room-clock frame `clock`: 0 (the still) under
// reduced motion and for anything unknown.
export function lobbyFrame(layer, clock, reduce = false) {
  const seq = LOBBY_SEQ[layer?.seq];
  if (reduce || !seq || !seq.length) return 0;
  const f = seq[((Math.floor(clock) % seq.length) + seq.length) % seq.length];
  return Number.isInteger(f) && f >= 0 && f < layer.frames ? f : 0;
}
