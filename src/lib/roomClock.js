// The room animation clock, kept free of React so it can be tested.
//
// API: one shared loop for every animated room (storage reels, mine fans,
// rack and case lights, Cray lights, CRT roll, lamp flicker, dust).
// `startRoomClock({ frames, durationMs, onFrame, isHidden, visibility, timers })`
// advances `onFrame` once per `durationMs`. The approved reel is 24 frames
// at ROOM_FRAME_MS (70 ms, ~14 fps, a 1.68 s loop). LED_FRAMES is 120
// (five reel turns) so lights stay in step when this wraps.
//
// The clock is a setTimeout chain at that frame rate. It never uses
// requestAnimationFrame, so a 144 Hz phone is not billed 144 times a
// second for a 14 fps strip. No CSS animation, filter, blur or box-shadow
// is used to move a strip (see StripLayer: one exact-size canvas blit).
//
// The clock
//   - does nothing at all when the room is off-screen (no timer, battery),
//   - stops while the page is hidden (visibilitychange, WebView pause via
//     isPageHidden / setNativeHidden) and restarts when it comes back,
//   - stops while a panel covers the room (`setRoomCovered(true)`),
//   - never starts when the player asked for reduced motion or turned
//     Room animations off in Settings (frame 0 stays).
//
// LIGHT_SOURCES (lib/rooms/roomShade.js) and tailStrip / FAN_STRIPS /
// screenStrip (lib/rooms/roomAnim.js) are the registries later art
// branches should hook: add a backdrop entry, or a strip for a new card,
// and the clock plus tests pick it up.
import { isPageHidden } from "./pageVisibility.js";


export const ROOM_FRAMES = 24;
export const ROOM_FRAME_MS = 70;
export const ROOM_LOOP_MS = ROOM_FRAMES * ROOM_FRAME_MS;
// Rack and case lights need a longer pattern than one 1.68 s turn or the
// blinking reads as a loop. It is a whole number of reel turns so the strip
// animations (frame % 24) stay in step when this one wraps.
export const LED_FRAMES = ROOM_FRAMES * 5;

// A sheet or modal over the room. Dispatches visibilitychange so a stopped
// clock can resume when the panel closes (same path as a hidden tab).
let roomCovered = false;
export function setRoomCovered(on) {
  const next = !!on;
  if (roomCovered === next) return;
  roomCovered = next;
  if (typeof document !== "undefined") document.dispatchEvent(new Event("visibilitychange"));
}
export function isRoomCovered() {
  return roomCovered;
}
export function isRoomClockIdle() {
  return roomCovered || isPageHidden();
}


// Should the clock run at all?
export function clockActive({ animate, reduce, onScreen, frames }) {
  return !!animate && !reduce && onScreen !== false && frames > 1;
}

// Starts the loop. Returns { stop }. `timers` and `isHidden` are injectable
// for tests; `visibility` is the object that fires "visibilitychange".
export function startRoomClock({ frames, durationMs, onFrame, isHidden, visibility, timers = { set: (fn, ms) => setTimeout(fn, ms), clear: (id) => clearTimeout(id) } }) {
  let timer = 0;
  let current = 0;
  const step = () => {
    timer = 0;
    if (isHidden()) return;
    current = (current + 1) % frames;
    onFrame(current);
    timer = timers.set(step, durationMs);
  };
  const onVis = () => {
    if (!isHidden() && !timer) timer = timers.set(step, durationMs);
  };
  timer = timers.set(step, durationMs);
  visibility?.addEventListener("visibilitychange", onVis);
  return {
    stop() {
      if (timer) timers.clear(timer);
      timer = 0;
      visibility?.removeEventListener("visibilitychange", onVis);
    },
  };
}

// The strip frame to show: the held frame 0 with reduced motion.
export function stripFrame(frame, frames, reduce) {
  return reduce ? 0 : ((frame % frames) + frames) % frames;
}
