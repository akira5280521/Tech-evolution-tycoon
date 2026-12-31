import { createContext, useContext, useEffect, useLayoutEffect, useRef, useState } from "react";
import { fullMoney } from "@/lib/fullNumber";
import { Link, useLocation, useNavigate } from "@tanstack/react-router";
import { Lightbulb, Settings, TriangleAlert } from "lucide-react";
import { hintPage, screenHint } from "@/lib/screenHint";
import { businessIncomePerSecond, incomePerSecond, overclockOn } from "@/lib/empire";
import { spaceOnScreen, spaceOpen } from "@/lib/world";
import { money } from "@/lib/gameConfig";
import { alertCountLabel, alertItems, eraHud } from "@/lib/hudFigures";
import { MOON_ROCKS_ICON, moonOf } from "@/lib/moonRocks";
import { inGameMonth } from "@/lib/research";
import { monthName } from "@/lib/releaseMonths";
import { PREFS_EVENT } from "@/lib/gamePrefs";
import { HUB_LABEL, HUB_ROUTE } from "@/lib/hub";
import { backTarget, floorForPath, floorLinks, parseDest } from "@/lib/hqNav";
import { HQ_EXPANSIONS, expansionStatus } from "@/lib/hqFloors";
import { barWidth, progressLabel } from "@/lib/progress";
import BottomTabs from "./BottomTabs";
import { ItemHelp, TipCard } from "./HintSheet";
import NewsTicker from "./NewsTicker";
import { useGameState } from "./GameState";
import FloorArt from "./FloorArt";
import WorldToggle from "./WorldToggle";

// px sizes and a capped width, with the label shrinking to fit, so a large
// phone text size never makes BACK crowd or clip the page title (Dec 30,
// 2026). Same size at 100%.
export function BackButton({ to = "/" }) {
  const dest = parseDest(to);
  const ref = useFitText("< BACK", "span", undefined, FIGURE_FLOOR);
  return (
    <Link
      ref={ref}
      to={dest.to}
      hash={dest.hash || undefined}
      data-back=""
      className="inline-flex min-h-[48px] max-w-[96px] shrink-0 items-center overflow-hidden whitespace-nowrap border-2 border-[var(--game-border-strong)] bg-[var(--game-panel)] px-[12px] font-pixel text-[0.55rem] text-[var(--game-fg)] shadow-[3px_3px_0_0_#000]"
    >
      <span data-back-label>&lt; BACK</span>
    </Link>
  );
}

// R&D points, short enough for the status bar.
export function rdPoints(n) {
  const v = Number(n) || 0;
  return v < 1000 ? v.toFixed(1) : money(v).replace(/^\$/, "");
}

// The one compact status bar at the top of every screen: cash, then one line
// with the era (left), income, R&D points and the calendar month (right).
// The parent sticks this block to the top so it stays visible while the page
// scrolls. The NEXT goal and starter goal live on the GAME screen only.
// The lightbulb (T3 item 64): tap for one line on what to do next on this
// screen. It glows softly when nothing is earning, but never opens by itself.
function HintBulb({ state }) {
  const location = useLocation();
  const page = hintPage(location.pathname, location.hash);
  const [open, setOpen] = useState(false);
  useEffect(() => { setOpen(false); }, [page]);
  useEffect(() => {
    if (!open) return undefined;
    const t = setTimeout(() => setOpen(false), 8000);
    return () => clearTimeout(t);
  }, [open]);
  const hint = screenHint(state, page);
  return (
    <>
      <button
        type="button"
        data-hint-bulb={hint.stuck ? "glow" : "idle"}
        aria-label="Hint for this screen"
        aria-expanded={open}
        onClick={() => setOpen((v) => !v)}
        className={`hit48 flex h-[24px] w-[24px] items-center justify-center border-2 ${open ? "border-[var(--game-accent)] text-[var(--game-accent)]" : "border-[var(--game-border-strong)] text-[var(--game-muted)]"} ${hint.stuck && !open ? "hint-glow" : ""}`}
      >
        <Lightbulb className="h-[16px] w-[16px]" aria-hidden="true" />
      </button>
      {open && hint.text && (
        <button
          type="button"
          data-hint-line
          onClick={() => setOpen(false)}
          className="absolute left-0 right-0 top-full z-40 mt-1 border-2 border-[var(--game-accent)] bg-[var(--game-card)] px-2 py-1 text-left font-term text-base leading-5 text-[var(--game-fg)] shadow-[3px_3px_0_0_#000]"
        >
          {hint.text}
        </button>
      )}
    </>
  );
}

// The shared top of every screen (UI redesign R1, Andrew Dec 22, 2026):
// a top bar (gear to SETTINGS, EARTH | SPACE with its "+$X waiting" cue, the
// alert badge), then a 3-column stats bar: cash and income, the era (with the
// month), and Moon Rocks once Space is open (R&D points under them; R&D
// points take the column before that). Figures come from src/lib
// (hudFigures.js, empire.js): nothing is summed here.
function HudTopBar({ state }) {
  const navigate = useNavigate();
  const { switchWorld } = useGameState();
  const alerts = alertItems(state, Date.now());
  const count = alertCountLabel(alerts.length);
  const first = alerts[0];
  return (
    // Icon buttons in px, not rem (Dec 30, 2026): the phone's text zoom grows
    // every rem, and gear, bulb and badge then squeezed EARTH | SPACE into
    // itself and the badge. Same sizes at 100%.
    <div data-hud-top className="relative flex h-[48px] items-center gap-[8px]">
      <button
        type="button"
        data-hud-gear
        aria-label="Settings"
        title="Settings"
        onClick={() => navigate({ to: "/more", hash: "settings" })}
        className="flex h-[48px] w-[48px] shrink-0 items-center justify-center border-2 border-[var(--game-border-strong)] bg-[var(--game-panel)] text-[var(--game-muted)] shadow-[2px_2px_0_0_#000] hover:text-[var(--game-accent)]"
      >
        <Settings className="h-[20px] w-[20px]" aria-hidden="true" />
      </button>
      {/* The hint bulb sits beside the gear; its line opens under the bar. */}
      {/* 4 px each side plus the row's 8 px gap: the bulb's 48 px touch
          area stays clear of the gear and the switch. */}
      <div className="flex shrink-0 items-center px-[4px]">
        <HintBulb state={state} />
      </div>
      <div className="min-w-0 flex-1">
        <WorldToggle state={state} onSwitch={switchWorld} />
      </div>
      <button
        type="button"
        data-hud-alert={alerts.length}
        aria-label={alerts.length ? `${alerts.length} thing${alerts.length === 1 ? "" : "s"} ready. Go to the first.` : "Nothing waiting"}
        title={alerts.length ? "Ready" : "Nothing waiting"}
        disabled={!first}
        onClick={() => first && navigate({ to: first.to })}
        className={`flex h-[48px] w-[56px] shrink-0 items-center justify-center gap-1 border-2 shadow-[2px_2px_0_0_#000] ${first ? "border-[var(--game-danger)] bg-[var(--game-danger)] text-white" : "border-[var(--game-border)] bg-[var(--game-panel)] text-[var(--game-dim)]"}`}
      >
        <TriangleAlert className="h-[16px] w-[16px] shrink-0" aria-hidden="true" />
        <span data-hud-alert-count className="w-4 font-pixel text-[0.55rem] leading-4 tabular-nums">{count}</span>
      </button>
    </div>
  );
}

// Fit text to its box at any font size. The Android app follows the phone's
// font scale (MainActivity text zoom up to 200%), so a label that fits at 100%
// can clip at 115-130% ("EARTH CA", "UPGRAD": OnePlus 15, Dec 30, 2026).
//
// Second pass (Dec 30, 2026, after the eadda454 sideload still clipped):
// - sizes are written in rem, so whatever scales the page's text (WebView
//   text zoom, the in-game text size) scales them too, and each step comes
//   from the measured widths (clientWidth / scrollWidth), not a fixed 4%;
// - the floor is 45% of the label's own size;
// - a part with data-short swaps to that shorter text (shown by CSS, so the
//   DOM text and aria-labels stay whole) once the floor still clips;
// - useFitText refits whenever the text really changes size (ResizeObserver
//   on the parts), on load, on coming back to the app and a little after
//   mount, not only on a window resize: text zoom can land after the first
//   fit with no resize event at all.
// At 100% nothing overflows and nothing changes. Line heights are fixed, so
// rows keep their height. Returns the scale used (1 = untouched).
export const FIT_FLOOR = 0.45;
// Figures (cash, the decade, R&D), the ERA row, EARTH | SPACE and sub-tab
// names may go further, to 35%, before they would clip at Android's largest
// text size (200%) on a 320-360 px phone.
export const FIGURE_FLOOR = 0.35;
// The era name ("Quantum Servers") and EARTH | SPACE have the least room:
// 25%, so even at 200% on a 320 px phone they shrink instead of clipping.
export const TIGHT_FLOOR = 0.25;

function rootPx() {
  return parseFloat(getComputedStyle(document.documentElement).fontSize) || 16;
}

export function fitText(box, parts, minRatio = FIT_FLOOR) {
  if (!box) return 1;
  const targets = parts && parts.length ? parts : [box];
  for (const el of targets) {
    el.style.fontSize = "";
    el.style.removeProperty("--fit-short-size");
    el.removeAttribute("data-fit-use-short");
  }
  const over = () => box.scrollWidth - box.clientWidth > 0.5;
  if (!over()) return 1;
  const root = rootPx();
  const base = targets.map((el) => (parseFloat(getComputedStyle(el).fontSize) || 0) / root);
  const set = (scale) => targets.forEach((el, n) => {
    if (!base[n]) return;
    const size = `${(base[n] * scale).toFixed(4)}rem`;
    if (el.hasAttribute("data-fit-use-short")) el.style.setProperty("--fit-short-size", size);
    else el.style.fontSize = size;
  });
  const shrink = () => {
    let scale = 1;
    set(1);
    for (let i = 0; i < 10 && over() && scale > minRatio; i++) {
      scale = Math.max(minRatio, scale * (box.clientWidth / box.scrollWidth) * 0.98);
      set(scale);
    }
    return scale;
  };
  let scale = shrink();
  if (!over()) return scale;
  // Still clipping at the floor: the short labels, again from full size.
  const shorts = targets.filter((el) => el.hasAttribute("data-short"));
  if (!shorts.length) return scale;
  for (const el of shorts) {
    el.setAttribute("data-fit-use-short", "");
    el.style.fontSize = "0px";
  }
  scale = shrink();
  return Math.min(scale, 0.999);
}

// Run `fit` again whenever the text may have changed size: the parts resize
// (text zoom, fonts, a new value), the window resizes, the page finishes
// loading, the app comes back to the front, and 1 s and 3 s after mount.
// At most once a frame.
function useRefit(ref, fit, selector) {
  useEffect(() => {
    let frame = 0;
    let alive = true;
    const run = () => {
      if (!alive || frame) return;
      frame = requestAnimationFrame(() => {
        frame = 0;
        if (alive && ref.current) fit(ref.current);
      });
    };
    const box = ref.current;
    const ro = typeof ResizeObserver === "function" ? new ResizeObserver(run) : null;
    if (ro && box) {
      ro.observe(box);
      for (const el of selector ? box.querySelectorAll(selector) : []) ro.observe(el);
    }
    const onVisible = () => {
      if (document.visibilityState === "visible") run();
    };
    window.addEventListener("resize", run);
    window.addEventListener("load", run);
    document.addEventListener("visibilitychange", onVisible);
    const timers = [1000, 3000].map((ms) => setTimeout(run, ms));
    try {
      document.fonts?.ready?.then(run);
    } catch {
      // no font loading API: the other triggers are enough
    }
    return () => {
      alive = false;
      if (frame) cancelAnimationFrame(frame);
      ro?.disconnect();
      timers.forEach(clearTimeout);
      window.removeEventListener("resize", run);
      window.removeEventListener("load", run);
      document.removeEventListener("visibilitychange", onVisible);
    };
  }, [ref, fit, selector]);
}

// The hook form: refit when the text changes and on every trigger above.
// `selector` picks the parts to shrink inside the box; onFit gets the scale.
export function useFitText(key, selector, onFit, min = FIT_FLOOR) {
  const ref = useRef(null);
  const fitRef = useRef(null);
  fitRef.current = (box) => {
    const scale = fitText(box, selector ? [...box.querySelectorAll(selector)] : null, min);
    onFit?.(scale, box);
  };
  const [fit] = useState(() => (box) => fitRef.current?.(box));
  useLayoutEffect(() => {
    if (ref.current) fit(ref.current);
  }, [key, selector, fit]);
  useRefit(ref, fit, selector);
  return ref;
}

export function CashTicker({ state, cps: given }) {
  // Space on screen (Space Age C2): Space's cash and its businesses' income;
  // Earth's plants are paused, so their share isn't in it. The era and month
  // stay Earth's (the company calendar is shared).
  const space = spaceOnScreen(state);
  const cps = space ? businessIncomePerSecond(state, Date.now()) : given;
  const era = eraHud(state);
  const when = inGameMonth(state);
  const oc = overclockOn(state, Date.now());
  const rocks = spaceOpen(state);
  // Below 340 px the labels drop to 0.4rem so "R&D POINTS" keeps its last S
  // (UI R2, Dec 25, 2026); 360 and 412 px are unchanged.
  const label = "font-pixel text-[0.45rem] max-[339px]:text-[0.4rem] leading-3 text-[var(--game-muted)] whitespace-nowrap";
  const cashLabelFit = useFitText(`${oc}:${space}`, "span");
  const cashFit = useFitText(money(state.cash), undefined, undefined, FIGURE_FLOOR);
  const eraRowFit = useFitText(`${when.month}:${when.year}`, "span", undefined, FIGURE_FLOOR);
  const rdLabelFit = useFitText(String(rocks), "span");
  const rdFit = useFitText(rocks ? money(moonOf(state).have) : rdPoints(state.data), undefined, undefined, FIGURE_FLOOR);
  const decadeFit = useFitText(era.decade, undefined, undefined, FIGURE_FLOOR);
  const rateFit = useFitText(money(cps), undefined, undefined, FIGURE_FLOOR);
  const eraNameFit = useFitText(era.name, undefined, undefined, TIGHT_FLOOR);
  const rdSmallFit = useFitText(rdPoints(state.data), undefined, undefined, FIGURE_FLOOR);
  return (
    <div data-cash-ticker className="space-y-1">
      <HudTopBar state={state} />
      <div data-cash-panel data-status-bar className="relative grid grid-cols-[1.2fr_1fr_0.95fr_28px] border-2 border-[var(--game-border-strong)] bg-[var(--game-bg-deep)] shadow-[3px_3px_0_0_#000]">
        <div data-hud-col="cash" className="min-w-0 px-1.5 py-1">
          {/* One fixed label slot: an Overclock takes it over, so the bar
              never changes height. */}
          <p ref={cashLabelFit} className="flex h-3 items-center gap-1 overflow-hidden">
            {oc ? (
              <span data-overclock aria-label={`Overclocked x1.5, ${Math.ceil((state.lab.overclockUntil - Date.now()) / 60000)} min left`} className={`${label} text-[var(--game-accent)]`}>OC x1.5 · {Math.ceil((state.lab.overclockUntil - Date.now()) / 60000)}m</span>
            ) : (
              <>
                {/* Last resort at a very large phone font: "CASH" (Dec 30, 2026). */}
                <span data-cash-label data-short="CASH" className={label}>{space ? "SPACE" : "EARTH"} CASH</span>
                {space && <span data-cash-world="space" className="sr-only">SPACE</span>}
                <span data-overclock className="hidden" />
              </>
            )}
          </p>
          <p ref={cashFit} data-cash data-exact={fullMoney(state.cash)} className="truncate whitespace-nowrap font-term text-xl leading-6 text-[var(--game-gold,var(--game-accent))] tabular-nums">{money(state.cash)}</p>
          <p ref={rateFit} data-cash-rate data-exact={`${fullMoney(cps)}/s`} className="truncate whitespace-nowrap font-term text-base leading-4 text-[var(--game-success)] tabular-nums">
            <span data-cash-rate-value>+{money(cps)}/s</span>
          </p>
        </div>
        {/* Below 340 px the ERA column trims its padding and gap so "Dec 2019" fits
            (Dec 25, 2026); 360 and 412 px keep px-1.5 and gap-1. */}
        <div data-hud-col="era" className="min-w-0 border-l-2 border-[var(--game-border)] px-1.5 max-[339px]:px-1 py-1">
          <p ref={eraRowFit} data-era-row className="flex h-3 items-center gap-1 max-[339px]:gap-0.5 overflow-hidden">
            {/* The word ERA goes first when the row still clips at the floor. */}
            <span data-era-word data-short="" className={label}>ERA</span>
            <span data-calendar-month data-month={when.month} className={`${label} text-[var(--game-fg)]`}>{monthName(when.month)} {when.year}</span>
          </p>
          <p ref={decadeFit} data-era-progress aria-label={era.decade ? `Current era: ${era.decade}, ${era.name}` : "Current era"} className="truncate whitespace-nowrap font-term text-xl leading-6 text-[var(--game-fg)] tabular-nums">{era.decade}</p>
          <p ref={eraNameFit} data-era-name className="truncate whitespace-nowrap font-term text-base leading-4 text-[var(--game-muted)]">{era.name}</p>
        </div>
        <div data-hud-col={rocks ? "moon" : "rd"} className="min-w-0 border-l-2 border-[var(--game-border)] px-1.5 py-1">
          <p ref={rdLabelFit} className="flex h-3 items-center overflow-hidden">
            <span data-short={rocks ? "ROCKS" : "R&D"} className={label}>{rocks ? "MOON ROCKS" : "R&D POINTS"}</span>
          </p>
          {rocks ? (
            <p ref={rdFit} data-hud-moon className="flex items-center gap-1 truncate whitespace-nowrap font-term text-xl leading-6 text-[var(--game-accent)] tabular-nums">
              <img src={MOON_ROCKS_ICON} alt="" width={16} height={16} className="pixel-art h-[16px] w-[16px] shrink-0" />
              {money(moonOf(state).have).replace(/^\$/, "")}
            </p>
          ) : (
            <p ref={rdFit} aria-hidden="true" className="truncate whitespace-nowrap font-term text-xl leading-6 text-[var(--game-accent)] tabular-nums">{rdPoints(state.data)}</p>
          )}
          <p ref={rdSmallFit} data-rd-points aria-label={`R&D points: ${rdPoints(state.data)}`} className="truncate whitespace-nowrap font-term text-base leading-4 text-[var(--game-muted)] tabular-nums">R&amp;D {rdPoints(state.data)}</p>
        </div>
        {/* Its own narrow column, so the hint bulb and the help mark never
            cover a figure. */}
        <div data-hud-col="help" className="flex flex-col items-center justify-start border-l-2 border-[var(--game-border)] py-0.5">
          <ItemHelp kind="money" state={state} name="the money panel" className="my-0" />
        </div>
      </div>
      <NewsTicker state={state} />
    </div>
  );
}

// The most of the screen (above the tab bar) the sticky money bar may take.
// Past this, with big text or a short landscape screen, it scrolls with the
// page instead so it never hides what the player is reading.
const HUD_MAX_SHARE = 0.35;

// Money and the news ticker, stuck to the top of the screen while it fits.
// Publishes its height as --hud-h (0 when it isn't sticky) for anything that
// sticks below it.
export function StickyHud({ state, cps }) {
  const ref = useRef(null);
  const [fits, setFits] = useState(true);
  useEffect(() => {
    const el = ref.current;
    if (!el || typeof window === "undefined") return undefined;
    const root = document.documentElement;
    const update = () => {
      const h = Math.ceil(el.getBoundingClientRect().height);
      const bar = parseFloat(getComputedStyle(root).getPropertyValue("--tabbar-h")) || 0;
      const ok = h <= (window.innerHeight - bar) * HUD_MAX_SHARE;
      setFits(ok);
      root.style.setProperty("--hud-h", `${ok ? h : 0}px`);
    };
    update();
    const ro = typeof ResizeObserver === "function" ? new ResizeObserver(update) : null;
    ro?.observe(el);
    window.addEventListener("resize", update);
    window.addEventListener("orientationchange", update);
    window.addEventListener(PREFS_EVENT, update);
    return () => {
      ro?.disconnect();
      window.removeEventListener("resize", update);
      window.removeEventListener("orientationchange", update);
      window.removeEventListener(PREFS_EVENT, update);
      root.style.setProperty("--hud-h", "0px");
    };
  }, []);
  return (
    <div ref={ref} data-sticky-hud data-hud-fits={fits ? "yes" : "no"} className="hud-sticky safe-top safe-x px-3 pb-1">
      <div className="mx-auto max-w-4xl">
        <CashTicker state={state} cps={cps} />
      </div>
    </div>
  );
}

// A page shown inside another menu's sub-tab (BOARD inside BOOST, RUNS inside
// PROGRESS, the garage inside the bench) renders only its content: the outer
// menu already has the title, BACK and sub-tabs (T3 item 14).
export const EmbedCtx = createContext(false);
export function Embedded({ children }) {
  return <EmbedCtx.Provider value={true}>{children}</EmbedCtx.Provider>;
}

// Where you are, from HQ (T3 item 32; floor bar Dec 9, 2026): one tap to any
// HQ floor, 5F down to B2, with this screen's floor lit and
// a floor that isn't built yet (3F before Home Computers) dimmed. Every
// button is at least 48 x 48; on a narrow phone the one row scrolls sideways,
// so every floor stays reachable. HQ itself is
// reached by the HQ bottom tab only (Dec 10, 2026: one trigger per place).
// The page title shrinks before it would run under BACK at a large phone
// text size (Dec 30, 2026).
function ScreenTitle({ title }) {
  const ref = useFitText(String(title), undefined, undefined, FIGURE_FLOOR);
  return <h1 ref={ref} className="title-glow overflow-hidden whitespace-pre-line font-pixel text-sm leading-6 text-[var(--game-accent)]">{title}</h1>;
}

function FloorLabel({ label }) {
  const ref = useFitText(label, undefined, undefined, FIGURE_FLOOR);
  return (
    <span ref={ref} data-floor-label className="block w-full overflow-hidden whitespace-nowrap text-center">
      {label}
    </span>
  );
}

function Breadcrumb({ title }) {
  const { state } = useGameState();
  const location = useLocation();
  const here = floorForPath(location.pathname);
  const name = String(title || "").replace(/\s+/g, " ").trim();
  const benchBuilt = expansionStatus(state, HQ_EXPANSIONS[0]) === "built";
  const barRef = useRef(null);
  // Brings the current floor into view by moving the floor bar sideways only,
  // never the page (scrollIntoView would move the page too when the bar is
  // above or below the screen).
  useLayoutEffect(() => {
    const bar = barRef.current;
    if (!bar) return undefined;
    const reveal = () => {
      const chip = bar.querySelector("[data-floor-current]");
      if (!chip || bar.scrollWidth <= bar.clientWidth) return;
      const rect = bar.getBoundingClientRect();
      const cs = getComputedStyle(bar);
      const b = { left: rect.left + (parseFloat(cs.paddingLeft) || 0), right: rect.right - (parseFloat(cs.paddingRight) || 0) };
      const c = chip.getBoundingClientRect();
      if (c.left < b.left) bar.scrollLeft -= Math.ceil(b.left - c.left);
      else if (c.right > b.right) bar.scrollLeft += Math.ceil(c.right - b.right);
    };
    reveal();
    if (typeof ResizeObserver === "undefined") return undefined;
    const ro = new ResizeObserver(reveal);
    ro.observe(bar);
    return () => ro.disconnect();
  }, [here]);
  return (
    // One row of floors (5F to B2) at every width and text size. Each chip
    // stays at least 48 x 48; when they don't fit, this row scrolls sideways
    // and the cut-off chip at its edge shows that more floors follow (Dec 31,
    // 2026).
    <nav ref={barRef} data-breadcrumb data-floor-bar aria-label={`HQ floors. You are in ${name}`} className="floor-bar mb-1 flex flex-nowrap gap-[4px]">
      {floorLinks().map((f) => {
        const current = f.id === here;
        const locked = f.id === "bench" && !benchBuilt;
        // px, not rem: at a large phone text size the floor chips grew to fill
        // the screen (Dec 30, 2026). Same sizes at 100%.
        const base = "flex min-h-[48px] min-w-[48px] max-w-[56px] flex-1 basis-0 items-center justify-center overflow-hidden whitespace-nowrap border-2 px-[2px] font-pixel text-[0.55rem]";
        if (locked) {
          return (
            <span key={f.id} data-floor-link={f.id} data-floor-locked="" aria-disabled="true" title={`${f.label} ${f.title}: not built yet`} className={`${base} border-[var(--game-border)] text-[var(--game-dim)] opacity-50`}>
              <FloorLabel label={f.label} />
            </span>
          );
        }
        const look = current
          ? "border-[var(--game-accent)] bg-[var(--game-accent)] text-black"
          : "border-[var(--game-border-strong)] bg-[var(--game-panel)] text-[var(--game-fg)]";
        return (
          <Link
            key={f.id}
            to={f.to}
            data-floor-link={f.id}
            data-floor-current={current ? "" : undefined}
            aria-current={current ? "page" : undefined}
            aria-label={`${f.label} ${f.title}`}
            className={`${base} ${look}`}
          >
            <FloorLabel label={f.label} />
          </Link>
        );
      })}
    </nav>
  );
}

export default function ScreenShell({ title, subtitle, children, backTo, titleIcon, floor } = {}) {
  const embedded = useContext(EmbedCtx);
  const { state } = useGameState();
  const location = useLocation();
  if (embedded) return <div data-embedded className="space-y-3">{children}</div>;
  const cps = incomePerSecond(state, Date.now());
  const backDest = backTo ?? backTarget(location.pathname) ?? "/";
  return (
    <div className="screen-shell game-clip-x min-h-screen bg-[var(--game-bg)] text-[var(--game-fg)]">
      <div className="crt-scanlines pointer-events-none fixed inset-0 z-50 opacity-30" />
      <StickyHud state={state} cps={cps} />
      {/* The page title scrolls away; only money and the ticker stay. */}
      <header className="safe-x border-b-2 border-[var(--game-border)] bg-[var(--game-bg)] px-3 pb-3 pt-2">
        <div className="mx-auto max-w-4xl">
          {/* The floor bar only on screens that are HQ floors (not MORE > SETTINGS / HOW TO PLAY). */}
          {floorForPath(location.pathname) && floorForPath(location.pathname) !== "hq" && <Breadcrumb title={title} />}
          <div className="flex items-start justify-between gap-3">
            <div className="flex min-w-0 items-center gap-2.5">
              {titleIcon && (
                <img
                  src={titleIcon}
                  alt=""
                  width={32}
                  height={32}
                  data-title-icon
                  className="pixel-art h-8 w-8 shrink-0"
                />
              )}
              <div className="min-w-0">
                <ScreenTitle title={title} />
                {subtitle && <p className="mt-2 font-term text-lg leading-6 text-[var(--game-muted)]">{subtitle}</p>}
              </div>
            </div>
            <BackButton to={backDest} />
          </div>
        </div>
      </header>
      <main className="safe-x mx-auto max-w-4xl space-y-3 px-3 py-4">
        {floor && <FloorArt floor={floor} className="h-28" />}
        {children}
      </main>
      <BottomTabs />
      <TipCard />
    </div>
  );
}

// Fits a pixel-font tab label inside its button. Keeps the full words when
// they fit, shrinks by whole pixels if they don't, and only then uses a short
// form. The ready-dot on a tab is ignored when measuring.
const TAB_FONT_MIN = 6;

export function TabLabel({ text, short, keepSize = false }) {
  const ref = useRef(null);
  useLayoutEffect(() => {
    const el = ref.current;
    if (!el) return;
    const fit = () => {
      // Sizes in rem, so the phone's text zoom scales them too (Dec 30,
      // 2026: "MUSEU" on a OnePlus 15 with a larger font).
      const root = rootPx();
      const apply = (label, size) => {
        if (el.textContent !== label) el.textContent = label;
        el.style.fontSize = size ? `${(size / root).toFixed(4)}rem` : "";
      };
      // Height is allowed to wrap onto another line (the tab grows). Only a
      // line that is wider than the padded box counts as overflow.
      const overflows = () => el.scrollWidth - el.clientWidth > 0.5;
      // The floor is 45% of the label's own size (it was a flat 6 px, which a
      // zoomed 8 px label reached too soon).
      let low = TAB_FONT_MIN;
      const shrink = (label, floor) => {
        apply(label, "");
        const start = parseFloat(getComputedStyle(el).fontSize) || 8;
        // 35% here: five PROGRESS names share one row at 200% text.
        low = start * FIGURE_FLOOR;
        const min = floor ?? low;
        let size = start;
        apply(label, size);
        for (let i = 0; i < 10 && size > min && overflows(); i++) {
          size = Math.max(min, size * (el.clientWidth / el.scrollWidth) * 0.98);
          apply(label, size);
        }
        return !overflows();
      };
      // keepSize: try the full label, then the short one, at the normal size.
      if (keepSize) {
        if (shrink(text, Infinity)) {
          el.removeAttribute("data-tab-short");
          return;
        }
        if (short && short !== text && shrink(short, Infinity)) {
          el.setAttribute("data-tab-short", short);
          return;
        }
      }
      if (shrink(text)) {
        el.removeAttribute("data-tab-short");
        return;
      }
      if (short && short !== text && shrink(short)) {
        el.setAttribute("data-tab-short", short);
        return;
      }
      apply(short || text, low);
      if (short && short !== text) el.setAttribute("data-tab-short", short);
    };
    fit();
    // Refit when the text really changes size, not only on a resize: the
    // text zoom can land after this first fit (Dec 30, 2026).
    let frame = 0;
    const run = () => {
      if (frame) return;
      frame = requestAnimationFrame(() => {
        frame = 0;
        fit();
      });
    };
    const ro = new ResizeObserver(run);
    ro.observe(el);
    const onVisible = () => document.visibilityState === "visible" && run();
    window.addEventListener("load", run);
    document.addEventListener("visibilitychange", onVisible);
    const timers = [1000, 3000].map((ms) => setTimeout(run, ms));
    document.fonts?.ready?.then(run);
    return () => {
      ro.disconnect();
      if (frame) cancelAnimationFrame(frame);
      timers.forEach(clearTimeout);
      window.removeEventListener("load", run);
      document.removeEventListener("visibilitychange", onVisible);
    };
  }, [text, short, keepSize]);
  return (
    <span ref={ref} data-tab-label className="block w-full overflow-hidden whitespace-normal text-center">
      {text}
    </span>
  );
}

// Sub-tabs under a menu's title (T3 item 14: title + BACK, sub-tabs, content).
// tabs: [{ id, label, short?, dot?, locked? }]. A locked tab is greyed with "Coming soon".
// keepSize (opt-in, R&D LAB only, Dec 26, 2026): a label that does not fit
// at the normal size switches to its short label at that size instead of
// shrinking, so the row keeps one font size. Other menus are unchanged.
export function SubTabs({ tabs, active, onPick, name = "menu", keepSize = false }) {
  return (
    // Five tabs (BOOST with CONTRACTS, Dec 7, 2026): one row of five when
    // the labels fit, else three columns over two rows (.subtabs-five in
    // index.css; Dec 9, 2026, labels were clipped on a phone). TabLabel
    // still shrinks or shortens a label that is a little too wide. Other
    // menus are unchanged.
    <div className={tabs.length === 5 ? "subtabs-five-wrap" : undefined}>
    <div data-sub-tabs={name} role="tablist" className={tabs.length === 5 ? "subtabs-five" : `grid gap-2 ${tabs.length >= 4 ? "grid-cols-4" : tabs.length === 3 ? "grid-cols-3" : "grid-cols-2"}`}>
      {tabs.map((tab) => (
        <button
          key={tab.id}
          type="button"
          role="tab"
          aria-label={tab.label}
          aria-selected={active === tab.id}
          aria-disabled={tab.locked ? "true" : undefined}
          data-sub-tab={tab.id}
          onClick={() => !tab.locked && onPick(tab.id)}
          // Padding and height in px so a large phone text size leaves the
          // name its room (Dec 30, 2026). Same sizes at 100%.
          className={`relative min-h-[48px] min-w-0 border-2 ${tabs.length === 5 ? "px-[4px]" : "px-[6px]"} py-[4px] text-center font-pixel text-[0.5rem] leading-4 shadow-[3px_3px_0_0_#000] ${
            tab.locked
              ? "cursor-not-allowed border-[var(--game-border)] text-[var(--game-dim)]"
              : active === tab.id
              ? "border-[var(--game-accent)] bg-[var(--game-accent)] text-black"
              : "border-[var(--game-border-strong)] bg-[var(--game-panel)] text-[var(--game-muted)]"
          }`}
        >
          <TabLabel text={tab.label} short={tab.short} keepSize={keepSize} />
          {tab.locked && <span className="block font-term text-xs leading-4">Coming soon</span>}
          {tab.dot && <span data-sub-tab-dot aria-label="ready" className="absolute -right-1 -top-1 h-2.5 w-2.5 border border-black bg-[var(--game-danger)]" />}
        </button>
      ))}
    </div>
    </div>
  );
}

export function Panel({ children, className = "" }) {
  return (
    <section className={`border-2 border-[var(--game-border-strong)] bg-[var(--game-card)] p-3 shadow-[4px_4px_0_0_#000] ${className}`}>
      {children}
    </section>
  );
}

export function GoldButton({ children, disabled, onClick, dataAttr }) {
  return (
    <button
      type="button"
      disabled={disabled}
      onClick={onClick}
      data-action={dataAttr}
      className={`min-h-12 w-full border-2 px-3 py-2 text-center shadow-[3px_3px_0_0_#000] ${
        disabled
          ? "cursor-not-allowed border-[var(--game-border)] bg-[var(--game-panel)] text-[var(--game-dim)]"
          : "border-[var(--game-accent)] bg-[var(--game-accent)] text-black"
      }`}
    >
      {children}
    </button>
  );
}

// A pixel-style progress bar for a timed job: chunky blocks that fill as it
// runs, with "42% · 1h 12m left" under it. `progress` is from lib/progress.
export function ProgressBar({ progress, label, dataAttr = "" }) {
  if (!progress) return null;
  const text = progressLabel(progress);
  return (
    <div data-progress-bar={dataAttr} data-pct={progress.pct} className="mt-2">
      <div
        role="progressbar"
        aria-label={label || "Progress"}
        aria-valuemin={0}
        aria-valuemax={100}
        aria-valuenow={progress.pct}
        className="h-4 border-2 border-[var(--game-border-strong)] bg-[var(--game-bg)] p-px shadow-[2px_2px_0_0_#000]"
      >
        <div
          className="h-full bg-[var(--game-accent)] transition-[width] duration-1000 ease-linear motion-reduce:transition-none"
          style={{
            width: `${barWidth(progress)}%`,
            backgroundImage: "repeating-linear-gradient(90deg, transparent 0 6px, rgba(0,0,0,0.35) 6px 8px)",
          }}
        />
      </div>
      <p data-progress-text className="mt-1 truncate font-term text-base leading-5 tabular-nums text-[var(--game-muted)]">{text}</p>
    </div>
  );
}
