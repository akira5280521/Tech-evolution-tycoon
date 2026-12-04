// Shared room animation helpers (the layered rooms and the mine room).
import { useEffect, useRef, useState } from "react";
import { isPageHidden } from "@/lib/pageVisibility";
import { ROOM_FRAMES, ROOM_FRAME_MS, clockActive, startRoomClock } from "@/lib/roomClock";

export function useReducedMotion() {
  const [reduce, setReduce] = useState(() =>
    typeof window !== "undefined" && window.matchMedia("(prefers-reduced-motion: reduce)").matches,
  );
  useEffect(() => {
    const mq = window.matchMedia("(prefers-reduced-motion: reduce)");
    const on = () => setReduce(mq.matches);
    on();
    mq.addEventListener?.("change", on);
    return () => mq.removeEventListener?.("change", on);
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
      isHidden: isPageHidden,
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

