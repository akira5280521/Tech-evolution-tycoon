import { useEffect, useLayoutEffect, useRef, useState } from "react";
import { useLocation, useNavigate } from "@tanstack/react-router";
import { currentCoach, stepTarget, stepText } from "@/lib/tutorial";

const PAD = 6;
const GAP = 12;

function readRect(selector) {
  if (!selector || typeof document === "undefined") return null;
  const el = document.querySelector(selector);
  if (!el) return null;
  const r = el.getBoundingClientRect();
  if (r.width === 0 && r.height === 0) return null;
  // A target inside the sticky money bar (the buy-amount button) is always
  // on screen; anything else can slide under it.
  const inHud = !!el.closest?.("[data-sticky-hud]");
  return { top: r.top, left: r.left, width: r.width, height: r.height, el, inHud };
}

// The band of the screen a target can really be seen and tapped in: below the
// sticky money bar and above the bottom tab bar.
function screenBand() {
  const root = getComputedStyle(document.documentElement);
  const hud = parseFloat(root.getPropertyValue("--hud-h")) || 0;
  const bar = parseFloat(root.getPropertyValue("--tabbar-h"));
  return { top: hud, bottom: window.innerHeight - (Number.isFinite(bar) ? bar : 0) };
}

// Whether the player can see and tap the target right now (Dec 30, 2026:
// on a phone, RUN IT stayed pinned over the list while the camp scrolled
// away, and GO 8/13 sat behind the tab bar at 412x915).
function targetShown(rect) {
  if (!rect) return false;
  const band = screenBand();
  const top = rect.inHud ? 0 : band.top;
  return rect.top + rect.height > top + 4 && rect.top < band.bottom - 4;
}

function prefersReducedMotion() {
  try {
    return window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  } catch {
    return false;
  }
}

// Keep the bubble on screen and off the thing the player has to tap. In
// landscape the tab bar sits on the left, so the bubble starts to the right of it.
function placeBubble({ rect, bubbleH, vw, vh, floor, width, minLeft, ceiling = 8 }) {
  const gap = GAP;
  const maxLeft = Math.max(minLeft, vw - width - 12);
  const leftOf = (target) => {
    if (!target) return Math.max(minLeft, (vw - width) / 2);
    return Math.min(Math.max(minLeft, target.left + target.width / 2 - width / 2), maxLeft);
  };
  if (!rect) return { top: Math.max(ceiling, Math.min((floor - bubbleH) / 2, Math.max(ceiling, floor - bubbleH))), left: leftOf(null) };
  // A short landscape screen has no room to stack a tall bubble under a
  // control. Park it beside a narrow target (the picture, BUY, Hire) instead.
  if (vh < 500 && rect.width < 220 && rect.left + rect.width + gap + 200 < vw - 12) {
    const left = Math.min(Math.max(minLeft, rect.left + rect.width + gap), Math.max(minLeft, vw - width - 12));
    let top = rect.top;
    if (top + bubbleH > floor) top = Math.max(8, floor - bubbleH);
    if (left >= rect.left + rect.width) return { top, left };
  }
  const below = rect.top + rect.height + PAD + gap;
  const above = rect.top - PAD - gap - bubbleH;
  const overlaps = (top) => top < rect.top + rect.height + PAD && top + bubbleH > rect.top - PAD;
  const fits = (top) => top >= ceiling && top + bubbleH <= floor && !overlaps(top);
  let top = rect.top + rect.height / 2 < vh / 2 ? below : above;
  if (!fits(top)) {
    const alt = top === below ? above : below;
    if (fits(alt)) top = alt;
  }
  if (!fits(top)) {
    const spaceAbove = rect.top - PAD - gap - ceiling;
    const spaceBelow = floor - (rect.top + rect.height + PAD + gap);
    top = spaceBelow >= spaceAbove ? below : above;
  }
  top = Math.max(ceiling, Math.min(top, Math.max(ceiling, floor - bubbleH)));
  return { top, left: leftOf(rect) };
}

// The tutorial's coach mark: dims the screen around one target and explains
// it in a bubble. Never blocks play: taps go through to the game everywhere.
export default function CoachMark({ state, onNext, onSkip }) {
  const coach = currentCoach(state);
  const step = coach?.step;
  const selector = stepTarget(step, state);
  const text = stepText(step, state);
  const [rect, setRect] = useState(null);
  const [view, setView] = useState({ w: 0, h: 0 });
  const bubbleRef = useRef(null);
  const [bubbleH, setBubbleH] = useState(160);
  const scrolledFor = useRef(null);
  const navigate = useNavigate();
  const location = useLocation();
  // Off its target (scrolled away, or another screen) the card shrinks to a
  // pill. `settled` gives a new step a moment to find its target first, and
  // `expanded` is the pill tapped on a screen with no way back.
  const stepKey = step ? `${step.id}:${selector || ""}` : "";
  const [settled, setSettled] = useState(false);
  const [expanded, setExpanded] = useState(false);
  const [pinTick, setPinTick] = useState(0);
  useEffect(() => {
    setSettled(false);
    setExpanded(false);
    if (!stepKey) return undefined;
    const t = setTimeout(() => setSettled(true), 700);
    return () => clearTimeout(t);
  }, [stepKey]);

  // Follow the target as the page scrolls, rotates or reflows. The selector
  // changes mid-step when the thing to tap changes (picture, then a button).
  useEffect(() => {
    if (!step) return undefined;
    let alive = true;
    const update = () => {
      if (!alive) return;
      const next = readRect(selector);
      setRect((prev) => {
        if (!next && !prev) return prev;
        if (next && prev && Math.abs(next.top - prev.top) < 0.5 && Math.abs(next.left - prev.left) < 0.5 && Math.abs(next.width - prev.width) < 0.5 && Math.abs(next.height - prev.height) < 0.5) return prev;
        return next;
      });
      setView((prev) => (prev.w === window.innerWidth && prev.h === window.innerHeight ? prev : { w: window.innerWidth, h: window.innerHeight }));
    };
    update();
    const iv = setInterval(update, 250);
    // Scroll fires many times a frame on a phone, and each update reads the
    // target's box (a forced layout) and sets state. Do it at most once per
    // frame (audit Dec 5, 2026).
    let frame = 0;
    const onScroll = () => {
      if (frame) return;
      frame = requestAnimationFrame(() => {
        frame = 0;
        update();
      });
    };
    window.addEventListener("scroll", onScroll, { passive: true });
    window.addEventListener("resize", update);
    return () => {
      alive = false;
      clearInterval(iv);
      if (frame) cancelAnimationFrame(frame);
      window.removeEventListener("scroll", onScroll);
      window.removeEventListener("resize", update);
    };
  }, [step, selector]);

  // Bring the target into view when a step starts. A second pass runs after the
  // tab bar restores scroll (it jumps back to the top a moment after navigation)
  // so a short landscape screen doesn't leave the target under the bubble.
  // Since Dec 30, 2026 the target ends up fully inside the band between the
  // sticky money bar and the tab bar (MATERIALS 6/13 slid under the money bar;
  // GO 8/13 sat behind the tab bar at 412x915), checked a few times while
  // images load and the tab bar restores scroll.
  useEffect(() => {
    if (!step) return undefined;
    const key = `${step.id}:${selector || ""}:${location.pathname}:${pinTick}`;
    const pin = (last) => {
      const found = readRect(selector);
      if (!found) return;
      const r = found.el.getBoundingClientRect();
      const band = screenBand();
      if (window.innerHeight < 500) {
        const desired = band.top + 8;
        if (Math.abs(r.top - desired) > 12) window.scrollBy({ top: r.top - desired, behavior: "auto" });
        return;
      }
      if (scrolledFor.current === key) return;
      // A target in the money bar can't scroll; it is always shown.
      if (found.inHud) {
        scrolledFor.current = key;
        return;
      }
      const top = band.top + 8;
      const bottom = band.bottom - 12;
      // Done when the target is in the band and the card fits above or
      // below it there. On a 320x640 phone a target in the middle of the band
      // leaves no room either side, so the card covered it (BUY 2/13).
      const bh = bubbleRef.current?.offsetHeight || 180;
      const room = r.top - PAD - GAP - bh >= top || r.bottom + PAD + GAP + bh <= bottom;
      if (r.top >= top && r.bottom <= bottom && room) {
        // Checked again by the later passes: the tab bar may still restore
        // scroll after this.
        if (last) scrolledFor.current = key;
        return;
      }
      // Bring the target up to just under the money bar, with the card
      // below it (or as high as the page goes).
      window.scrollBy({ top: r.top - (top + PAD), behavior: "auto" });
      if (last) scrolledFor.current = key;
    };
    // The player's own scrolling wins: stop pinning once they touch the page.
    let touched = false;
    const mine = () => {
      touched = true;
    };
    window.addEventListener("wheel", mine, { passive: true });
    window.addEventListener("touchmove", mine, { passive: true });
    const timers = [0, 450, 1000, 1600, 2400].map((ms, i, all) => setTimeout(() => !touched && pin(i === all.length - 1), ms));
    return () => {
      timers.forEach(clearTimeout);
      window.removeEventListener("wheel", mine);
      window.removeEventListener("touchmove", mine);
    };
  }, [step, selector, location.pathname, pinTick]);

  useLayoutEffect(() => {
    if (bubbleRef.current) setBubbleH(bubbleRef.current.offsetHeight);
  });

  if (!step || state.offlineReport) return null;

  const vw = view.w || (typeof window !== "undefined" ? window.innerWidth : 390);
  const vh = view.h || (typeof window !== "undefined" ? window.innerHeight : 800);
  // Keep clear of the bottom tab bar (its real height, set by BottomTabs).
  // In landscape the bar is on the left and --tabbar-h is 0.
  let barH = 132;
  let minLeft = 12;
  if (typeof document !== "undefined" && typeof window !== "undefined") {
    const v = parseFloat(getComputedStyle(document.documentElement).getPropertyValue("--tabbar-h"));
    if (Number.isFinite(v)) barH = v + 12;
    const nav = document.querySelector("nav[aria-label='Main navigation']");
    if (nav) {
      const r = nav.getBoundingClientRect();
      if (r.height > r.width && r.left <= 1 && r.right > 40) minLeft = Math.ceil(r.right) + 8;
    }
  }
  const width = Math.min(vw - minLeft - 12, 380);
  const floor = vh - barH;
  const hudH = typeof document !== "undefined" ? parseFloat(getComputedStyle(document.documentElement).getPropertyValue("--hud-h")) || 0 : 0;
  // Keep the card off the sticky money bar too, unless the target is in it.
  const ceiling = rect?.inHud ? 8 : Math.max(8, hudH + 8);
  let placed = placeBubble({ rect, bubbleH, vw, vh, floor, width, minLeft, ceiling });
  // No room beside the target below the money bar (it is at the end of a
  // short page): going over the money bar beats covering the target.
  const covers = (p) => rect && p.top < rect.top + rect.height + PAD && p.top + bubbleH > rect.top - PAD;
  if (covers(placed) && ceiling > 8) placed = placeBubble({ rect, bubbleH, vw, vh, floor, width, minLeft, ceiling: 8 });
  const { top, left } = placed;

  const n = coach.index;
  const total = coach.total;
  const away = !!selector && (!rect || !targetShown(rect));
  const pill = settled && away && !(expanded && !rect);
  const backHome = () => {
    setExpanded(false);
    if (step.home && location.pathname !== step.home) {
      navigate({ to: step.home });
    } else if (!rect) {
      setExpanded(true);
      return;
    }
    scrolledFor.current = null;
    setPinTick((t) => t + 1);
  };
  if (pill) {
    // The pill takes the place of the status line under the tab bar
    // ("Offline earning ... Next: ..."), which is only text, so it covers no
    // control on any screen. Without that line (landscape), it floats above
    // the bottom edge on the right.
    const foot = typeof document !== "undefined" ? document.querySelector("[data-status-footer]")?.getBoundingClientRect() : null;
    // From the top of that line to the bottom edge (the phone's gesture bar
    // space below it included), so it never reaches the tab buttons.
    const style = foot && foot.height
      ? { top: foot.top, left: foot.left, width: foot.width, height: Math.max(foot.height, vh - foot.top) }
      : { top: Math.max(8, vh - 56), right: 12, minHeight: 48 };
    return (
      <button
        type="button"
        data-coach={step.id}
        data-coach-pill
        aria-label={`Tutorial step ${n} of ${total}: ${step.title}. Show me.`}
        onClick={backHome}
        className="fixed z-40 flex items-center justify-center border-2 border-[var(--game-accent)] bg-[var(--game-card)] px-3 font-pixel text-[0.5rem] leading-4 text-[var(--game-accent)]"
        style={style}
      >
        TUTORIAL {n}/{total} · SHOW ME
      </button>
    );
  }
  // The highlight stops at the money bar's bottom edge: drawn above the
  // sticky bar, a target half scrolled under it framed the cash figure
  // ($100.40 during 2/13 on a OnePlus 15, Dec 31, 2026). A target inside the
  // bar (the X1 button) keeps its full frame.
  const spotTop = rect ? (rect.inHud ? rect.top - PAD : Math.max(rect.top - PAD, hudH)) : 0;
  const spotBottom = rect ? rect.top + rect.height + PAD : 0;
  return (
    <>
      {rect ? (
        <div
          aria-hidden="true"
          data-coach-spot
          data-coach-spot-cut={spotTop > rect.top - PAD ? "" : undefined}
          className="coach-spot pointer-events-none fixed z-30 border-4 border-[var(--game-accent)]"
          style={{
            top: spotTop,
            left: rect.left - PAD,
            width: rect.width + PAD * 2,
            height: Math.max(0, spotBottom - spotTop),
            boxShadow: "0 0 0 9999px rgba(0, 0, 0, 0.55)",
          }}
        />
      ) : (
        <div aria-hidden="true" className="pointer-events-none fixed inset-0 z-30 bg-black/55" />
      )}
      <div
        ref={bubbleRef}
        role="dialog"
        aria-live="polite"
        aria-label={`Tutorial step ${n} of ${total}: ${step.title}`}
        data-coach={step.id}
        data-coach-side={top + bubbleH / 2 < vh / 2 ? "top" : "bottom"}
        className="fixed z-40 border-4 border-[var(--game-accent)] bg-[var(--game-card)] p-3 shadow-[6px_6px_0_0_#000]"
        style={{ top, left, width }}
      >
        <div className="flex items-baseline justify-between gap-2">
          <h2 className="font-pixel text-[0.6rem] leading-5 text-[var(--game-accent)]">{step.title}</h2>
          <span className="shrink-0 font-term text-base leading-5 text-[var(--game-muted)]">
            {n}/{total}
          </span>
        </div>
        <p className="mt-2 font-term text-lg leading-6 text-[var(--game-fg)]">{text}</p>
        <div className="mt-3 flex flex-wrap items-center justify-between gap-2">
          <button
            type="button"
            data-coach-skip
            onClick={onSkip}
            className="min-h-12 px-1 font-term text-base leading-5 text-[var(--game-muted)] underline"
          >
            {coach.kind === "tour" ? "Skip" : "Skip tutorial"}
          </button>
          {(step.manual || state.tutorial?.replay) && (
            <button
              type="button"
              data-coach-next
              onClick={() => onNext(step.id)}
              className="min-h-12 border-2 border-[var(--game-accent)] bg-[var(--game-accent)] px-3 font-pixel text-[0.55rem] text-[var(--game-accent-fg)] shadow-[3px_3px_0_0_#000]"
            >
              {step.button || "NEXT"}
            </button>
          )}
        </div>
      </div>
    </>
  );
}
