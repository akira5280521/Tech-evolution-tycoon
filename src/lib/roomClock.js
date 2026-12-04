// The room animation clock, kept free of React so it can be tested.
//
// One loop for every animated room (the storage reels, the mine fans, rack
// and case lights, the Cray lights, the CRT roll): `frames` steps of
// `durationMs` each. The reel spin Andrew approved on Dec 4, 2026 is 24 frames
// at 70 ms (a 1.68 s loop). The clock
//   - does nothing at all when the room is off-screen (no timer, battery),
//   - stops while the page is hidden and restarts when it comes back,
//   - never starts when the player asked for reduced motion (frame 0 stays).

export const ROOM_FRAMES = 24;
export const ROOM_FRAME_MS = 70;
export const ROOM_LOOP_MS = ROOM_FRAMES * ROOM_FRAME_MS;
// Rack and case lights need a longer pattern than one 1.68 s turn or the
// blinking reads as a loop. It is a whole number of reel turns so the strip
// animations (frame % 24) stay in step when this one wraps.
export const LED_FRAMES = ROOM_FRAMES * 5;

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
