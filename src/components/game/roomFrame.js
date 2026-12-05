// Shared room animation helpers (the layered rooms and the mine room).
import { useEffect, useRef, useState } from "react";
import { isPageHidden } from "@/lib/pageVisibility";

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

// 24-frame, 70 ms loop. Pauses when the page is hidden, the room is off-screen,
// or the player asked for reduced motion (holds frame 0).
export function useRoomFrame(animate, durationMs, frames) {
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
    if (!animate || reduce || frames <= 1) {
      setFrame(0);
      return undefined;
    }
    // Off-screen: no timer at all (T5 item 45, battery). On screen: wake once
    // per frame step instead of every display frame, and stop while hidden.
    if (!onScreen) return undefined;
    let timer = 0;
    let current = 0;
    const step = () => {
      timer = 0;
      if (isPageHidden()) return;
      current = (current + 1) % frames;
      setFrame(current);
      timer = setTimeout(step, durationMs);
    };
    const onVis = () => {
      if (!isPageHidden() && !timer) timer = setTimeout(step, durationMs);
    };
    timer = setTimeout(step, durationMs);
    document.addEventListener("visibilitychange", onVis);
    return () => {
      clearTimeout(timer);
      document.removeEventListener("visibilitychange", onVis);
    };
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

