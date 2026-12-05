// Shared room animation helpers (the layered rooms and the mine room).
import { useEffect, useLayoutEffect, useRef, useState } from "react";
import { ROOM_FRAMES, ROOM_FRAME_MS, clockActive, startRoomClock, isRoomClockIdle } from "@/lib/roomClock";
import { readPrefs, PREFS_EVENT } from "@/lib/gamePrefs";

function motionOff() {
  const os = typeof window !== "undefined" && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const prefOff = typeof window !== "undefined" && readPrefs().roomAnim === false;
  return !!(os || prefOff);
}

export function useReducedMotion() {
  // OS Reduce motion, or Room animations off in Settings, both hold frame 0.
  // Read in the layout effect (before paint), never while drawing.
  const [reduce, setReduce] = useState(false);
  useLayoutEffect(() => {
    const mq = window.matchMedia("(prefers-reduced-motion: reduce)");
    const on = () => setReduce(motionOff());
    on();
    mq.addEventListener?.("change", on);
    window.addEventListener(PREFS_EVENT, on);
    return () => {
      mq.removeEventListener?.("change", on);
      window.removeEventListener(PREFS_EVENT, on);
    };
  }, []);
  return reduce;
}

// 24-frame, 70 ms loop (lib/roomClock.js). Pauses when the page is hidden, the
// room is off-screen, or the player asked for reduced motion (holds frame 0).
export function useRoomFrame(animate, durationMs = ROOM_FRAME_MS, frames = ROOM_FRAMES) {
  const reduce = useReducedMotion();
  const ref = useRef(null);
  const [frame, setFrame] = useState(0);
  const [onScreen, setOnScreen] = useState(true);
  useEffect(() => {
    const el = ref.current;
    if (!el || typeof IntersectionObserver !== "function") return undefined;
    const io = new IntersectionObserver((entries) => setOnScreen(entries.some((e) => e.isIntersecting)), { threshold: 0 });
    io.observe(el);
    return () => io.disconnect();
  }, []);
  useEffect(() => {
    if (!clockActive({ animate, reduce, onScreen, frames })) {
      // Off-screen (T5 item 45, battery): no timer at all. Reduced motion, or
      // nothing to animate: hold frame 0.
      if (!animate || reduce || frames <= 1) setFrame(0);
      return undefined;
    }
    const clock = startRoomClock({
      frames,
      durationMs,
      onFrame: setFrame,
      isHidden: isRoomClockIdle,
      visibility: typeof document !== "undefined" ? document : null,
    });
    return () => clock.stop();
  }, [animate, durationMs, frames, reduce, onScreen]);
  return { frame, ref, reduce };
}

export function layerStyle(x, y, w, h, room) {
  return {
    left: `${(x / room.width) * 100}%`,
    top: `${(y / room.height) * 100}%`,
    width: `${(w / room.width) * 100}%`,
    height: `${(h / room.height) * 100}%`,
  };
}

