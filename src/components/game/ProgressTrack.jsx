import { useEffect, useLayoutEffect, useRef, useState } from "react";
import { isPageHidden } from "@/lib/pageVisibility";

// A cycle shorter than this is a flicker, not a bar. Show a living full bar.
const FAST_CYCLE_MS = 500;

// The fill follows the cycle clock, not the game tick. While a cycle runs the
// bar is a CSS animation (.cycle-fill: scaleX 0 -> 1) with the cycle's length
// as its duration and a negative delay for the time already gone, so the GPU
// moves it and no script runs per frame. Until Dec 5, 2026 every bar ran its
// own requestAnimationFrame loop writing scaleX about 30 times a second, which
// cost the main thread a layer update every frame on a phone.
//
// The bar element is keyed by its cycle: a new cycle mounts a fresh element,
// so the animation starts in step. Off-screen bars pause (.is-offscreen), and
// the bar mounts again (re-reading the clock) when it scrolls back into view
// or the app comes back, so a pause never leaves it behind the clock.
export default function ProgressTrack({ cycleMs, progress, cycleStart, active, loop, holdUntil }) {
  const rootRef = useRef(null);
  const barRef = useRef(null);
  const [epoch, setEpoch] = useState(0);
  const [offscreen, setOffscreen] = useState(false);
  const [held, setHeld] = useState(false);
  const safe = cycleMs > 0 ? cycleMs : 1;
  const fast = !!(active && safe < FAST_CYCLE_MS);
  const running = !fast && !!active && cycleStart > 0;
  // A bar that isn't animating: part-way through a paused manual run, full
  // for a moment after a manual payout (holdUntil), or empty.
  const staticPct = running || fast ? 0 : active ? Math.min(1, Math.max(0, progress) / safe) : held ? 1 : 0;

  // Start the animation where the cycle clock is: a negative delay of the
  // time already gone. Runs before paint, so the first frame is in step.
  useLayoutEffect(() => {
    const el = barRef.current;
    if (!running || !el) return;
    const elapsed = Math.max(0, Date.now() - cycleStart);
    const into = loop ? elapsed % safe : Math.min(elapsed, safe);
    el.style.animationDelay = `-${Math.round(into)}ms`;
  }, [running, cycleStart, safe, loop, epoch]);

  // After a manual payout the bar stays full until holdUntil.
  useLayoutEffect(() => {
    if (running || active || !holdUntil) {
      setHeld(false);
      return undefined;
    }
    const left = holdUntil - Date.now();
    if (left <= 0) {
      setHeld(false);
      return undefined;
    }
    setHeld(true);
    const t = setTimeout(() => setHeld(false), left);
    return () => clearTimeout(t);
  }, [running, active, holdUntil]);

  // Pause off-screen; mount again in step when it comes back into view or the
  // app returns from the background (html[data-paused] pauses it meanwhile).
  useEffect(() => {
    if (!running) return undefined;
    const root = rootRef.current;
    let wasVisible = true;
    const io =
      typeof IntersectionObserver === "function" && root
        ? new IntersectionObserver((entries) => {
            const visible = entries.some((e) => e.isIntersecting);
            setOffscreen(!visible);
            if (visible && !wasVisible) setEpoch((n) => n + 1);
            wasVisible = visible;
          })
        : null;
    if (io && root) io.observe(root);
    const onVis = () => {
      if (!isPageHidden()) setEpoch((n) => n + 1);
    };
    document.addEventListener("visibilitychange", onVis);
    return () => {
      io?.disconnect();
      document.removeEventListener("visibilitychange", onVis);
    };
  }, [running]);

  return (
    <div
      ref={rootRef}
      data-bar
      data-pct={fast ? 100 : running ? undefined : Math.round(staticPct * 100)}
      data-full={fast || (!running && staticPct >= 0.999) ? "1" : "0"}
      className="relative h-5 w-full overflow-hidden border-2 border-[var(--game-border-strong)] bg-[var(--game-bg)]"
    >
      {fast ? (
        <div className="cycle-shimmer h-full w-full" />
      ) : running ? (
        <div
          key={`${cycleStart}:${safe}:${loop ? 1 : 0}:${epoch}`}
          ref={barRef}
          data-bar-anim
          className={`cycle-clock cycle-fill h-full w-full bg-[var(--game-accent)] ${loop ? "" : "cycle-once"} ${offscreen ? "is-offscreen" : ""}`}
          style={{ animationDuration: `${Math.round(safe)}ms` }}
        />
      ) : (
        <div className="cycle-clock h-full w-full bg-[var(--game-accent)]" style={{ transform: `scaleX(${staticPct})` }} />
      )}
      <div className="pointer-events-none absolute inset-0 bg-[repeating-linear-gradient(45deg,transparent_0px,transparent_4px,rgba(0,0,0,0.35)_4px,rgba(0,0,0,0.35)_8px)]" />
    </div>
  );
}
