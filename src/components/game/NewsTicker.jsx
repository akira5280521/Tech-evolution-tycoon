import { useEffect, useMemo, useRef, useState } from "react";
import { currentEraIndex, headlinesFor } from "@/lib/empire";
import { nextHeadline, snapRefreshRate, tripFor } from "@/lib/tickerMotion";

// Scrolls slowly enough to read. Hold a finger (or the mouse) on it to pause.
// Headlines follow the era the player has reached, newest first.
//
// Each headline is its own small span with its own compositor animation
// (el.animate on transform), moving in whole device pixels at a constant
// px/s. The next one launches when the previous one's tail clears the gap, so
// a new headline joins at the next slot and nothing on screen jumps. See
// src/lib/tickerMotion.js for why (Android WebView after PR #190).

const PAD = 12; // px-3: where the first headline sits when the ticker opens

let refreshRate = null; // measured once per page
function measureRefreshRate() {
  if (refreshRate) return Promise.resolve(refreshRate);
  return new Promise((resolve) => {
    const times = [];
    const tick = (t) => {
      times.push(t);
      if (times.length < 24) return requestAnimationFrame(tick);
      const gaps = times.slice(1).map((v, i) => v - times[i]).sort((a, b) => a - b);
      refreshRate = snapRefreshRate(1000 / gaps[Math.floor(gaps.length / 2)]);
      resolve(refreshRate);
    };
    requestAnimationFrame(tick);
  });
}

export default function NewsTicker({ state }) {
  const [held, setHeld] = useState(false);
  const [hovered, setHovered] = useState(false);
  const era = currentEraIndex(state);
  const prestiged = !!(state?.prestiged || (state?.investors || 0) > 0);
  const newsKey = (state?.news || []).map((entry) => entry.id).join("|");
  // Rebuilt when a new era opens or a one-time headline is filed, not every tick.
  // eslint-disable-next-line react-hooks/exhaustive-deps
  const lines = useMemo(() => headlinesFor(state), [era, prestiged, newsKey]);

  const laneRef = useRef(null);
  const itemsRef = useRef(null);
  const linesRef = useRef(lines);
  const freshRef = useRef([]);
  const holdRef = useRef(false);
  const applyPauseRef = useRef(() => {});

  // New headlines go next; the ones already moving are left alone.
  useEffect(() => {
    const before = linesRef.current;
    if (before === lines) return;
    const fresh = lines.filter((text) => !before.includes(text));
    freshRef.current = [...fresh, ...freshRef.current.filter((text) => lines.includes(text) && !fresh.includes(text))];
    linesRef.current = lines;
  }, [lines]);

  useEffect(() => {
    holdRef.current = held || hovered;
    applyPauseRef.current();
  }, [held, hovered]);

  useEffect(() => {
    const lane = laneRef.current;
    const items = itemsRef.current;
    if (!lane || !items || typeof items.animate !== "function") return undefined;
    const root = document.documentElement;
    const reduce = window.matchMedia?.("(prefers-reduced-motion: reduce)");
    let hz = refreshRate || 60;
    let alive = true;
    let running = false;
    let timer = 0;
    let lead = null; // the newest item: its animation and trip
    let lastShown = null;
    let ready = false; // refresh rate measured

    const paused = () => holdRef.current || root.hasAttribute("data-paused");

    const stop = () => {
      running = false;
      clearTimeout(timer);
      lead = null;
      for (const el of [...items.children]) {
        el.getAnimations().forEach((a) => a.cancel());
        el.remove();
      }
    };

    // Launch one headline, already `elapsed` ms into its trip.
    const spawn = (elapsed) => {
      const text = nextHeadline(linesRef.current, lastShown, freshRef.current);
      if (text == null) return;
      freshRef.current = freshRef.current.filter((t) => t !== text);
      lastShown = text;
      const el = document.createElement("span");
      el.className = "news-item";
      el.textContent = text;
      items.appendChild(el);
      const trip = tripFor({
        width: el.getBoundingClientRect().width,
        lane: lane.clientWidth,
        dpr: window.devicePixelRatio || 1,
        hz,
      });
      const move = el.animate(
        [{ transform: `translate3d(${trip.start}px,0,0)` }, { transform: `translate3d(${trip.start - trip.distance}px,0,0)` }],
        { duration: trip.duration, easing: `steps(${trip.steps}, end)`, fill: "both" },
      );
      move.currentTime = Math.min(elapsed, trip.duration);
      move.onfinish = () => el.remove();
      if (paused()) move.pause();
      lead = { move, trip };
    };

    const leadRemaining = () => lead.trip.slot - (lead.move.currentTime ?? 0);

    // Launch the next headline when the lead's tail has cleared the gap. Timer
    // lateness is folded back in as elapsed time, so the spacing stays exact.
    const schedule = () => {
      clearTimeout(timer);
      if (!alive || !running || !lead || paused()) return;
      let remaining = leadRemaining();
      for (let guard = 0; remaining <= 0 && guard < 50; guard++) {
        spawn(-remaining);
        remaining = leadRemaining();
      }
      timer = setTimeout(schedule, Math.max(16, remaining));
    };

    const start = () => {
      if (!alive || !ready || running || reduce?.matches || lane.clientWidth === 0) return;
      running = true;
      spawn(0);
      if (!lead) return;
      // Open with the first headline at the left, like a ticker already running.
      const { start: from, distance, duration } = lead.trip;
      lead.move.currentTime = Math.max(0, ((from - PAD) / distance) * duration);
      schedule();
    };

    applyPauseRef.current = () => {
      const p = paused();
      for (const el of items.children) {
        for (const a of el.getAnimations()) {
          if (p && a.playState === "running") a.pause();
          else if (!p && a.playState === "paused") a.play();
        }
      }
      if (p) clearTimeout(timer);
      else schedule();
    };

    const watchPause = new MutationObserver(() => applyPauseRef.current());
    watchPause.observe(root, { attributes: true, attributeFilter: ["data-paused"] });
    const onMotion = () => (reduce.matches ? stop() : start());
    reduce?.addEventListener?.("change", onMotion);
    // The lane can open later (first layout, reduced motion turned off).
    // Moving headlines keep going on a resize; new ones read the new width.
    const watchSize = typeof ResizeObserver === "function" ? new ResizeObserver(() => start()) : null;
    watchSize?.observe(lane);

    measureRefreshRate().then((rate) => {
      hz = rate;
      ready = true;
      start();
    });

    return () => {
      alive = false;
      stop();
      watchPause.disconnect();
      watchSize?.disconnect();
      reduce?.removeEventListener?.("change", onMotion);
      applyPauseRef.current = () => {};
    };
  }, []);

  const hold = () => setHeld(true);
  const release = () => setHeld(false);
  return (
    <div
      ref={laneRef}
      data-news
      aria-label="News ticker. Press and hold to pause."
      onPointerDown={hold}
      onPointerUp={release}
      onPointerCancel={release}
      onPointerEnter={(event) => {
        if (event.pointerType === "mouse") setHovered(true);
      }}
      onPointerLeave={(event) => {
        release();
        if (event.pointerType === "mouse") setHovered(false);
      }}
      onContextMenu={(event) => event.preventDefault()}
      className={`news-ticker relative h-8 select-none overflow-hidden border-2 border-[var(--game-border-strong)] bg-[var(--game-card)] shadow-[4px_4px_0_0_#000] ${held || hovered ? "is-paused" : ""}`}
    >
      <p className="truncate px-3 text-center font-pixel text-[0.55rem] uppercase leading-8 text-[var(--game-muted)] motion-safe:hidden">{lines[0]}</p>
      <div className="news-ticker-track hidden font-pixel text-[0.55rem] uppercase leading-8 text-[var(--game-muted)] motion-safe:block">
        <span className="sr-only">{lines.join(" · ")}</span>
        <div ref={itemsRef} aria-hidden="true" />
      </div>
    </div>
  );
}
