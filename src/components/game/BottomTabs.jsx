import { useEffect, useRef, useState } from "react";
import { useLocation, useNavigate } from "@tanstack/react-router";
import { Building2, Factory, Menu, Microscope, Zap } from "lucide-react";
import { HUB_ROUTE, hubOpen } from "@/lib/hub";
import { money } from "@/lib/gameConfig";
import { offlinePerHour } from "@/lib/hudFigures";
import { nextGoal, nextGoalLabel } from "@/lib/nextGoal";
import { isHqHub, isViaHq, noteHqOpenFrom, setViaHq, subscribeHqNav, tabIsActive } from "@/lib/hqNav";
import { useGameState } from "./GameState";
import { RESEARCH_MS } from "@/lib/gameConfig";
import { barWidth, techProgress, timedProgress } from "@/lib/progress";
import { researchSpeed } from "@/lib/research";
import { readyDots, tabHasDot } from "@/lib/ready";
import { ReadyDot } from "./ReadyDot";
import { useFitText } from "./chrome";

// Five buttons in one row. UI redesign R1 (Andrew, Dec 22, 2026): FACTORY,
// R&D LAB, HQ HUB, UPGRADES, MORE, in that order, the active one lit gold.
// The ids (game, research, hq, boost, more) stay as they were.
// PROGRESS (runs, badges, museum, stats) lives in MORE; /progress still works
// and lights the MORE button.
const TABS = [
  { id: "game", label: "FACTORY", to: "/", icon: Factory, isActive: (p) => p === "/" },
  { id: "research", label: "R&D LAB", to: "/research", icon: Microscope, isActive: (p) => p.startsWith("/research") || p.startsWith("/tech") },
  { id: "hq", label: "HQ HUB", to: HUB_ROUTE, icon: Building2, open: hubOpen, isActive: (p) => p.startsWith(HUB_ROUTE) || p.startsWith("/facilities") || p.startsWith("/garage") },
  { id: "boost", label: "UPGRADES", to: "/boost", icon: Zap, isActive: (p) => p.startsWith("/boost") || p.startsWith("/board") },
  { id: "more", label: "MORE", to: "/more", icon: Menu, isActive: (p) => p.startsWith("/more") || p.startsWith("/settings") || p.startsWith("/progress") || p.startsWith("/runs") || p.startsWith("/badges") || p.startsWith("/museum") },
];

const tabScroll = Object.fromEntries(TABS.map((tab) => [tab.id, 0]));
const tabStacks = Object.fromEntries(TABS.map((tab) => [tab.id, []]));

// Tell the page how tall the tab bar really is (taller with big system text or a 3-button navigation bar), so the end of
// every page can scroll clear of it. In landscape the bar sits on the left
// and takes no bottom space.
function useTabBarHeight(ref) {
  useEffect(() => {
    const el = ref.current;
    if (!el || typeof window === "undefined") return undefined;
    const root = document.documentElement;
    const update = () => {
      const r = el.getBoundingClientRect();
      // A wide bar is the bottom tab bar. Don't require r.bottom to match
      // innerHeight: on some phones the visual viewport is shorter, which
      // used to report --tabbar-h as 0 and park sheets under the tabs.
      const bottomBar = r.width > r.height;
      root.style.setProperty("--tabbar-h", `${bottomBar ? Math.ceil(r.height) : 0}px`);
    };
    update();
    const ro = typeof ResizeObserver === "function" ? new ResizeObserver(update) : null;
    // border-box: the safe-area padding changes the outer size, not the content.
    ro?.observe(el, { box: "border-box" });
    window.addEventListener("resize", update);
    window.addEventListener("orientationchange", update);
    return () => {
      ro?.disconnect();
      window.removeEventListener("resize", update);
      window.removeEventListener("orientationchange", update);
    };
  }, [ref]);
}

// The bottom status line (UI redesign R1): what the world on screen earns per
// hour with the app closed, and the next goal. One fixed line.
function StatusLine({ state }) {
  const perHour = offlinePerHour(state, Date.now());
  const goal = nextGoalLabel(nextGoal(state));
  // Shrinks to fit at a large phone text size before it would ellipsize
  // the "Next:" goal (Dec 30, 2026).
  const ref = useFitText(`${money(perHour)}|${goal || ""}`, "span");
  return (
    <p ref={ref} data-status-footer className="tab-status mx-auto h-5 max-w-4xl truncate whitespace-nowrap px-2 text-center font-term text-sm leading-5 text-[var(--game-muted)] tabular-nums">
      <span data-offline-rate>Offline earning: {money(perHour)}/hr</span>
      {goal ? <span data-status-goal> · {goal}</span> : null}
    </p>
  );
}

// A bottom-tab name that shrinks to fit its column when the phone's font
// scale is up, so UPGRADES never clips to "UPGRAD" (Dec 30, 2026). Button
// heights and icons are in px, so the tab bar keeps its height at any text
// size (same sizes at 100%).
// Short names (Jan 1, 2027, OnePlus 15: "UPGRAD" clipped, R&D LAB and HQ HUB
// crowded) when the full one would go under 70% of its size; the button
// keeps the full name on aria-label. A tab whose name had to shrink drops
// its side padding. FACTORY and MORE have no short name, so they shrink to
// the usual 45% floor.
const NAV_SHORT = { "R&D LAB": "R&D", "HQ HUB": "HQ", UPGRADES: "UPGRD" };
const NAV_FLOOR = 0.7;
function NavLabel({ label }) {
  const ref = useFitText(label, undefined, (scale, box) => {
    const button = box.closest("[data-tab]");
    if (!button) return;
    if (scale < 1) button.setAttribute("data-fit-cramped", "");
    else button.removeAttribute("data-fit-cramped");
  }, NAV_SHORT[label] ? NAV_FLOOR : undefined);
  return (
    <span
      ref={ref}
      data-short={NAV_SHORT[label]}
      data-tab-label
      className="w-full min-w-0 overflow-hidden whitespace-nowrap text-center font-pixel text-[0.5rem] max-[339px]:text-[0.45rem] uppercase leading-tight tracking-normal"
    >
      {label}
    </span>
  );
}

export default function BottomTabs() {
  const { pathname, hash } = useLocation();
  const navigate = useNavigate();
  const navRef = useRef(null);
  const { state } = useGameState();
  const [fromHq, setFromHq] = useState(isViaHq);
  useEffect(() => subscribeHqNav(() => setFromHq(isViaHq())), []);
  useTabBarHeight(navRef);
  const dots = readyDots(state);

  // When a tab's route becomes active, restore the position it left off at.
  // The small delay lets the 200ms screen transition finish rendering first.
  useEffect(() => {
    const tab = TABS.find((t) => tabIsActive(t, pathname, fromHq));
    if (!tab) return undefined;
    const id = setTimeout(() => window.scrollTo(0, tabScroll[tab.id]), 250);
    return () => clearTimeout(id);
  }, [pathname, fromHq]);

  const select = (tab) => {
    const active = TABS.find((t) => tabIsActive(t, pathname, fromHq));
    if (active && active.id !== tab.id) {
      tabScroll[active.id] = window.scrollY; // save the leaving tab's position
      // Save the leaving tab's deepest route so it can be restored later.
      const stack = tabStacks[active.id];
      if (pathname !== active.to && stack[stack.length - 1] !== pathname) stack.push(pathname);
    }
    if (tab.id === "hq") {
      // Opening HQ from its own tab: remember this screen as the parent,
      // unless we are already inside HQ (a floor opened from the hub).
      if (!isHqHub(pathname) && !isViaHq()) noteHqOpenFrom(pathname, hash);
    } else {
      setViaHq(false);
    }
    if (active && active.id === tab.id) {
      // Re-selecting the active tab resets it to its root route and top.
      tabStacks[tab.id] = [];
      tabScroll[tab.id] = 0;
      if (tab.id === "hq") setViaHq(false);
      navigate({ to: tab.to });
      window.scrollTo(0, 0);
      return;
    }
    // Returning to a tab resumes its saved nested route, if it has one.
    const stack = tabStacks[tab.id];
    const next = stack.length > 0 ? stack[stack.length - 1] : tab.to;
    if (tab.id === "hq") setViaHq(false);
    navigate({ to: next });
  };

  return (
    <>
    <div className="status-scrim" aria-hidden="true" />
    <nav
      ref={navRef}
      aria-label="Main navigation"
      className="safe-nav fixed inset-x-0 bottom-0 z-30 w-full border-t-2 border-[var(--game-border)] bg-[var(--game-bg)]"
    >
      <div className="tab-bar mx-auto flex max-w-4xl">
        {TABS.map((tab) => {
          const active = tabIsActive(tab, pathname, fromHq);
          const Icon = tab.icon;
          // Locked until reached: greyed out, "???", and not tappable.
          if (tab.open && !tab.open(state) && !active) {
            return (
              <span
                key={tab.id}
                aria-disabled="true"
                aria-label="Locked"
                data-tab={tab.id}
                data-locked=""
                className="flex min-h-[44px] min-w-0 flex-1 basis-0 select-none flex-col items-center justify-center gap-1 overflow-hidden px-0.5 py-1.5 text-[var(--game-dim)] opacity-60"
              >
                <Icon className="h-[20px] w-[20px] shrink-0" aria-hidden="true" />
                <span data-tab-label className="w-full min-w-0 text-center font-pixel text-[0.5rem] max-[339px]:text-[0.45rem] leading-tight">???</span>
              </span>
            );
          }
          // R & D: a thin bar while a specialty or a TECH project is researched.
          // useGame paints on the 250 ms tick while a TECH job runs, and the
          // fill eases between paints, so the bar visibly creeps.
          const job = tab.id !== "research" ? null : state?.researchJob?.startedAt ? timedProgress(state.researchJob.startedAt, RESEARCH_MS) : state?.techJob ? techProgress(state.techJob, researchSpeed(state)) : null;
          return (
            <button
              key={tab.id}
              type="button"
              onClick={() => select(tab)}
              aria-current={active ? "page" : undefined}
              aria-label={tab.label}
              title={tab.label}
              data-tab={tab.id}
              className={`relative flex min-h-[44px] min-w-0 flex-1 basis-0 select-none flex-col items-center justify-center gap-1 overflow-hidden px-0.5 py-1.5 ${
                active
                  ? "bg-[var(--game-panel)] text-[var(--game-accent)] shadow-[inset_0_0_0_2px_var(--game-accent)]"
                  : "text-[var(--game-muted)] hover:text-[var(--game-accent)]"
              }`}
            >
              <Icon className="h-[20px] w-[20px] shrink-0" aria-hidden="true" />
              {/* Pixel type is wide. On a narrow phone, or when the system text
                  size is bumped, the label ellipsizes inside its own column
                  instead of painting over the next tab. Under 360px the label
                  is clipped to the icon and the button name stays on aria-label. */}
              <NavLabel label={tab.label} />
              <ReadyDot show={tabHasDot(dots, tab.id)} testId={tab.id} />
              {job && job.pct < 100 && (
                <span data-tab-progress data-pct={job.pct} aria-hidden="true" className="absolute inset-x-2 bottom-0.5 h-1 bg-[var(--game-border)]">
                  <span data-tab-fill className="block h-full bg-[var(--game-accent)] transition-[width] duration-1000 ease-linear motion-reduce:transition-none" style={{ width: `${barWidth(job)}%` }} />
                </span>
              )}
            </button>
          );
        })}
      </div>
      <StatusLine state={state} />
    </nav>
    </>
  );
}