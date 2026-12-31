// First-session tutorial: a short guided start for players new to idle games.
//
// Each step points at one thing on the Game screen and finishes when the
// player does that thing (checked from the game state, so it also works after
// offline catch-up or loading a save). It never blocks play: taps pass
// through, and an experienced player who just plays sees finished steps skip.
// A replay waits for a tap on each step so nothing flies past.
//
// The tutorial adds no money or speed; it only explains.

import { BUSINESSES, costOf, eraOpen, managerNeed, money } from "./gameConfig.js";
import { HUB_LABEL, HUB_ROUTE } from "./hub.js";
import { HQ_DIRECTORY } from "./hqFloors.js";
import { FIRST_RESEARCH_ID } from "./research.js";
import { STARTER_PART_ID, facilityUnlocked } from "./facilities.js";
import { earthBiz, earthLifetime } from "./world.js";

const indexOf = (id) => BUSINESSES.findIndex((cfg) => cfg.id === id);
const ownedOf = (state, id) => earthBiz(state)[indexOf(id)]?.owned || 0;
const managerOf = (state, id) => !!earthBiz(state)[indexOf(id)]?.manager;

// Same price hire() charges, without importing empire.js (that file imports
// this one). A free-manager token makes the next hire cost nothing.
function managerCash(state, index) {
  if (state?.shop?.freeManager) return 0;
  const cost = BUSINESSES[index]?.managerCost;
  return Number.isFinite(cost) ? cost : Infinity;
}

function canAfford(state, id) {
  const index = indexOf(id);
  const cfg = BUSINESSES[index];
  if (!cfg) return false;
  const cost = costOf(cfg, ownedOf(state, id), 1, state);
  return Number.isFinite(cost) && (state?.cash || 0) >= cost;
}

const paperOpen = (state) => eraOpen(state, indexOf("paper"));

// target: a CSS selector, or a function of state when the thing to tap changes
// (the picture until a button lights, then the button). text works the same way.
export const TUTORIAL_STEPS = [
  {
    id: "run",
    title: "RUN IT",
    text: "Tap the Timber Camp picture to run the business. The bar fills, then it pays you cash.",
    target: '[data-tile="timber"]',
    // The screen the step lives on: away from it, the card shrinks to a pill
    // that brings the player back (Dec 30, 2026).
    home: "/",
    done: (s) => earthLifetime(s) > 0 || (s.careerEarnings || 0) > 0,
  },
  {
    id: "buy",
    title: "BUY",
    // Copy tightened after the OnePlus 15 playtest (Dec 30, 2026): say which
    // button, which business and which number.
    text: (s) => (canAfford(s, "timber")
      ? "Tap BUY to buy one more Timber Camp. BUY uses your CASH (top left)."
      : "Tap the Timber Camp picture until BUY lights up. BUY uses your CASH (top left)."),
    home: "/",
    target: (s) => (canAfford(s, "timber") ? '[data-buy="timber"]' : '[data-tile="timber"]'),
    done: (s) => ownedOf(s, "timber") >= 2,
  },
  {
    id: "modes",
    title: "HOW MANY",
    // Finishes when the amount is back at X1 (GameScreen), so the rest of the
    // tutorial never runs on X10: Paper Mill read "BUY ×10 $1.62K" (Dec 30).
    text: (s) => (String(s?.buyMode || "x1") === "x1"
      ? "The X1 button sets how many each BUY tap gets: X10, X25, X50, X75, X100, then MAX (all your cash). Tap it now."
      : `Now ${String(s.buyMode).toUpperCase()}. Keep tapping it until it says X1 again, so BUY gets one at a time.`),
    target: "[data-buy-modes]",
    home: "/",
  },
  {
    id: "hire",
    title: "HIRE",
    text: (s) => {
      const index = indexOf("timber");
      const owned = ownedOf(s, "timber");
      const need = managerNeed(index);
      if (owned < need) {
        return canAfford(s, "timber")
          ? `Tap BUY until you own ${need} Timber Camps (you have ${owned}). Then you can hire a manager.`
          : `Tap the Timber Camp picture until BUY lights up. At ${need} Timber Camps (you have ${owned}) you can hire a manager.`;
      }
      const price = money(managerCash(s, index));
      if ((s?.cash || 0) < managerCash(s, index)) return `Tap the Timber Camp picture to earn cash. When CASH reaches ${price}, tap Hire.`;
      return `Tap Hire. It costs ${price} of your CASH, and the manager runs Timber Camp for you.`;
    },
    home: "/",
    target: (s) => {
      const index = indexOf("timber");
      if (ownedOf(s, "timber") < managerNeed(index)) return canAfford(s, "timber") ? '[data-buy="timber"]' : '[data-tile="timber"]';
      if ((s?.cash || 0) < managerCash(s, index)) return '[data-tile="timber"]';
      return '[data-hire="timber"]';
    },
    done: (s) => managerOf(s, "timber"),
  },
  {
    id: "next",
    title: "NEXT BUSINESS",
    text: (s) => {
      const owned = ownedOf(s, "timber");
      if (!paperOpen(s)) {
        return canAfford(s, "timber")
          ? `Tap BUY until you own 10 Timber Camps (you have ${owned}). At 10, Paper Mill opens.`
          : `Wait for CASH to grow, then tap BUY until you own 10 Timber Camps (you have ${owned}). At 10, Paper Mill opens.`;
      }
      const paperNeed = managerNeed(indexOf("paper"));
      const why = `Its manager unlocks at ${paperNeed} Paper Mills. Timber Camp's unlocked at ${managerNeed(indexOf("timber"))} because your first business starts easier.`;
      const cfg = BUSINESSES[indexOf("paper")];
      const price = cfg ? money(costOf(cfg, ownedOf(s, "paper"), 1, s)) : "";
      if (!canAfford(s, "paper")) return `Paper Mill is open. Your manager is earning: when CASH reaches ${price}, tap BUY on Paper Mill. ${why}`;
      return `Tap BUY on Paper Mill. ${why}`;
    },
    home: "/",
    target: (s) => {
      if (!paperOpen(s)) return canAfford(s, "timber") ? '[data-buy="timber"]' : '[data-tile="timber"]';
      if (!canAfford(s, "paper")) return '[data-tile="timber"]';
      return '[data-buy="paper"]';
    },
    done: (s) => ownedOf(s, "paper") >= 1,
  },
  {
    id: "materials",
    title: "MATERIALS",
    text: "Tap the wood count in the MATERIALS panel. Paper Mill turns Timber Camp's wood into paper, and stops paying if the wood runs out.",
    target: "[data-supply]",
    home: "/",
  },
  {
    id: "hq",
    title: "HEADQUARTERS",
    text: `Tap ${HUB_LABEL} HUB in the bar below. ${HUB_LABEL} is your company building: one card per department, floor by floor, with the lobby picture on the ground floor between 1F and B1 and the Archives in the basement (B1).`,
    target: '[data-tab="hq"]',
    done: (s) => !!(s.tutorial?.opened || []).includes("hq"),
  },
  {
    id: "hq-go",
    title: "GO",
    // Names the floor card the GO button sits on (hqFloors.js), not the room
    // behind it (Dec 30, 2026).
    text: () => {
      const floor = HQ_DIRECTORY.find((f) => f.id === "plants");
      return `Each card is a floor, and the lobby grows as you head in. Scroll to ${floor ? `${floor.floor} ${floor.title}` : "the machine room floor"} and tap its GO > button. Your research machines are there.`;
    },
    home: HUB_ROUTE,
    target: "[data-action='go-servers']",
    done: (s) => !!(s.tutorial?.opened || []).includes("servers"),
  },
  {
    id: "servers",
    title: "RESEARCH SERVERS",
    text: "Tap RESEARCH SERVERS. This room holds the machines that make R&D points.",
    target: "[data-hub-item='servers']",
    done: (s) => !!(s.tutorial?.opened || []).includes("servers"),
  },
  {
    id: "starter",
    title: "THE PUNCH-CARD MACHINE",
    text: "Tap BUY on the Inland 601. It is cheap, and it starts making R&D points at once. You need those points to research hardware in R&D LAB > TECH.",
    target: "[data-action='buy-tab601']",
    done: (s) => (s.facilities?.servers?.[STARTER_PART_ID] || 0) > 0,
  },
  {
    id: "tech",
    title: "THE TECH TIMELINE",
    text: "Tap R&D LAB in the bar below, then TECH. TECH lists real inventions to research with R&D points.",
    target: '[data-sub-tab="tech"], [data-tab="research"]',
    done: (s) => !!(s.tutorial?.opened || []).includes("tech"),
  },
  {
    id: "project",
    title: "FIRST RESEARCH",
    text: "Tap the Hollerith tabulator to start it. It is the first project, and it keeps going while the app is closed.",
    target: "[data-action='research-tab-hollerith']",
    done: (s) => (s.techDone || []).includes(FIRST_RESEARCH_ID) || s.techJob?.id === FIRST_RESEARCH_ID || s.techJob2?.id === FIRST_RESEARCH_ID,
  },
  {
    id: "later",
    title: "WHAT'S AHEAD",
    text: `Other plants open later: the PC Build Bench, then the Bitbark Mine, then the training cluster. A short guide walks you through each one when it unlocks. They are on HQ's HARDWARE floor. UPGRADES holds upgrades and prestige, MORE > PROGRESS your runs, badges and the museum, and MORE > HOW TO PLAY explains every word. Three badges are earned by finishing the mega-project of the same name: TRANSCONTINENTAL CABLE, NATIONAL MAINFRAME and ORBITAL ARRAY. Hardware and research from a year you have not reached shows as a dark shape with a thin rim of light, marked ??? with the year it needs.`,
    target: '[data-tab="research"]',
    manual: true,
    button: "DONE",
  },
];

export function stepTarget(step, state) {
  if (!step) return null;
  const target = typeof step.target === "function" ? step.target(state) : step.target;
  return target || null;
}

export function stepText(step, state) {
  if (!step) return "";
  return typeof step.text === "function" ? step.text(state) : step.text;
}

// tips / tipsOff belong to the one-time feature tips (src/lib/tips.js).
export function blankTutorial() {
  return { seen: [], done: false, skipped: false, replay: false, tips: [], tipsOff: false, tipsShown: [], opened: [], toursSeen: [], toursSkipped: [], toursDone: [], toursReady: false };
}

// Read a saved tutorial record. A save from before the tutorial existed counts
// as finished when it has any real progress, so existing players aren't shown it.
export function readTutorial(raw, hasProgress) {
  if (!raw || typeof raw !== "object") {
    return { ...blankTutorial(), done: !!hasProgress };
  }
  const ids = new Set(TUTORIAL_STEPS.map((step) => step.id));
  return {
    seen: Array.isArray(raw.seen) ? raw.seen.filter((id) => ids.has(id)) : [],
    done: !!raw.done,
    skipped: !!raw.skipped,
    replay: !!raw.replay,
    tips: Array.isArray(raw.tips) ? raw.tips.filter((id) => typeof id === "string").slice(0, 100) : [],
    tipsOff: !!raw.tipsOff,
    tipsShown: Array.isArray(raw.tipsShown) ? raw.tipsShown.filter((id) => typeof id === "string").slice(0, 100) : [],
    opened: Array.isArray(raw.opened) ? raw.opened.filter((id) => typeof id === "string").slice(0, 20) : [],
    toursSeen: Array.isArray(raw.toursSeen) ? raw.toursSeen.filter((id) => typeof id === "string").slice(0, 40) : [],
    toursSkipped: Array.isArray(raw.toursSkipped) ? raw.toursSkipped.filter((id) => typeof id === "string").slice(0, 20) : [],
    toursDone: Array.isArray(raw.toursDone) ? raw.toursDone.filter((id) => typeof id === "string").slice(0, 20) : [],
    // Kept, so a tour left half-way (closed the app) picks up again instead
    // of being marked done on the next load.
    toursReady: !!raw.toursReady,
  };
}

export function tutorialActive(state) {
  const t = state?.tutorial;
  return !!t && !t.done && !t.skipped;
}

// The step to show now, or null. Steps already done (by action or by tap)
// are passed over, so a player who is ahead skips straight to where they are.
// On a replay every step waits for a tap, so nothing flies past.
export function currentTutorialStep(state) {
  if (!tutorialActive(state)) return null;
  const t = state.tutorial;
  for (const step of TUTORIAL_STEPS) {
    if (t.seen.includes(step.id)) continue;
    if (!t.replay && !step.manual && step.done?.(state)) continue;
    return step;
  }
  return null;
}

// True once every step is satisfied and the replay isn't holding them open.
// The last step has no separate Done button: doing it finishes the tutorial.
export function tutorialCleared(state) {
  if (!tutorialActive(state) || state.tutorial.replay) return false;
  return currentTutorialStep(state) == null;
}

export function stepNumber(step) {
  return TUTORIAL_STEPS.findIndex((s) => s.id === step?.id) + 1;
}

// Short guides that fire once when a facility first unlocks this career.
export const FACILITY_TOURS = [
  {
    id: "tour-servers",
    facilityId: "servers",
    when: (s) => facilityUnlocked(s, "servers"),
    route: "/facilities/servers",
    steps: [
      { id: "servers-room", title: "MACHINE ROOM", text: "Mainframes opened the rest of this room. Research a computer in R&D LAB > TECH, then come back here to buy it. A new computer takes a few minutes to deliver and install before it comes online, even with the app closed.", target: "[data-facility='servers']", manual: true },
      { id: "servers-kit", title: "POWER AND COOLING", text: "Each machine-room computer needs power and cooling: 1 to 5 units of each, as its card says. A motor-generator or room air conditioner gives 1 unit; later Chippewas need the cooling their maker used (Freon, Fluorinert, chilled water). Research those under POWER and COOLING, then a tape or disk once you have researched one.", target: "[data-facility='servers']", manual: true },
      { id: "servers-storage", title: "STORAGE ROOM", text: "Tap STORAGE ROOM above the picture to see the tapes and disks you own, drawn as the real drives and media in a room that changes with your era. Cabinets stand on the floor and small media and drives sit on the shelves. Each shows once with xN for how many you have; the newest 3 cabinets and 6 shelf items show, and a +N tag counts the other kinds.", target: "[data-sub-tabs='servers-room']", manual: true },
      { id: "servers-upgrades", title: "SERVER UPGRADES", text: "Later, the SERVER UPGRADES tab adds memory, CPUs and accelerators that make every room or rack machine a little faster. One of each kind; a newer one replaces the old.", target: "[data-facility='servers']", manual: true },
      { id: "servers-status", title: "ROOM STATUS", text: "Under the room, ROOM STATUS shows compute, storage, heat and power. Each bar is what the room makes; the white marker is what it needs. A bar that stops short of its marker turns red and says what to add; when it names a part, tap it to jump to that part below. While one coolant is short, HEAT shows just that coolant against its own machines, the same numbers as the red box. If a bigger part is the better buy but not researched yet, the box points you to its TECH project.", target: "[data-room-status='servers']", manual: true, button: "DONE" },
    ],
  },
  {
    id: "tour-bench",
    facilityId: "bench",
    when: (s) => facilityUnlocked(s, "bench"),
    route: "/facilities/bench",
    steps: [
      { id: "bench-intro", title: "PC BUILD BENCH", text: "The lab builds one PC at a time. It needs a board, a CPU that fits that board's socket, and memory that fits its slots.", target: "[data-facility='bench']", manual: true },
      { id: "bench-parts", title: "FIT THE PARTS", text: "Start with a board, then a CPU for its socket, then memory for its slots. The bench tells you if something doesn't fit, and greys out what a whole computer already includes. Each tab lists every part your year has reached, oldest to newest. The PC makes R&D points.", target: "[data-facility='bench']", manual: true },
      { id: "bench-status", title: "ROOM STATUS", text: "ROOM STATUS under the bench shows the PC's speed, memory, CPU heat and power against their limits. A red bar says what to add.", target: "[data-room-status='bench']", manual: true, button: "DONE" },
    ],
  },
  {
    id: "tour-mine",
    facilityId: "mine",
    when: (s) => facilityUnlocked(s, "mine"),
    route: "/facilities/mine",
    steps: [
      { id: "mine-intro", title: "BITBARK MINE", text: "Graphics cards here mint Bitbark, a game coin that stays in the game. It adds a little extra income. Milk crates came with the plant and hold 4 cards.", target: "[data-facility='mine']", manual: true },
      { id: "mine-buy", title: "BUY A CARD", text: "There is no starter card. You already researched the Artix 5870: buy one here, then enough power and cooling so it can run.", target: "[data-facility='mine']", manual: true },
      { id: "mine-run", title: "POWER AND COOLING", text: "ROOM STATUS under the room shows hash, power, heat and memory. The plant runs slower if power or cooling can't keep up: a bar that stops short of its marker turns red and says what to add; tap it to jump to that part.", target: "[data-room-status='mine']", manual: true },
      { id: "mine-frames", title: "BIGGER FRAMES", text: "Crates hold 4 cards. Research bigger frames in R&D LAB > TECH and buy them here: 6, then 8, then 12. Cards fill oldest type first, left to right. A second frame appears when the first is full. A +N chip counts the rest.", target: "[data-facility='mine']", manual: true },
      { id: "mine-tap", title: "TAP A RACK", text: "Tap a rack to see its card: hash rate, power draw, efficiency, and the cards face-out with their fans spinning. Heat and power for the whole mine are underneath. CLOSE puts the card away.", target: "[data-mine-rack='A']", manual: true, button: "DONE" },
    ],
  },
  {
    id: "tour-cluster",
    facilityId: "cluster",
    when: (s) => facilityUnlocked(s, "cluster"),
    route: "/facilities/cluster",
    steps: [
      { id: "cluster-intro", title: "TRAINING CLUSTER", text: "The cluster trains a model and bills the studio. A bigger model needs more memory.", target: "[data-facility='cluster']", manual: true },
      { id: "cluster-run", title: "CARDS AND MEMORY", text: "Buy graphics cards, memory, power and cooling. ROOM STATUS under the room shows each one against its limit and says what to add, including RAM for the next model size; tap the red box to jump to that part.", target: "[data-room-status='cluster']", manual: true, button: "DONE" },
    ],
  },
];

export function tourSteps() {
  return FACILITY_TOURS.flatMap((tour) => tour.steps);
}

// The coach to show now: the first-session tutorial first, then one facility
// tour at a time, in unlock order.
export function currentCoach(state) {
  const first = currentTutorialStep(state);
  if (first) {
    return { kind: "tutorial", tourId: null, step: first, index: stepNumber(first), total: TUTORIAL_STEPS.length, route: null };
  }
  if (tutorialActive(state)) return null;
  const rec = state?.tutorial;
  const skipped = rec?.toursSkipped || [];
  const done = rec?.toursDone || [];
  const seen = rec?.toursSeen || [];
  for (const tour of FACILITY_TOURS) {
    if (skipped.includes(tour.id) || done.includes(tour.id)) continue;
    if (!tour.when(state)) continue;
    for (let i = 0; i < tour.steps.length; i++) {
      const step = tour.steps[i];
      if (seen.includes(step.id)) continue;
      return { kind: "tour", tourId: tour.id, step, index: i + 1, total: tour.steps.length, route: tour.route };
    }
  }
  return null;
}

export function markOpened(state, id) {
  if (!state?.tutorial || !id) return false;
  const opened = state.tutorial.opened || [];
  if (opened.includes(id)) return false;
  state.tutorial = { ...state.tutorial, opened: [...opened, id] };
  return true;
}
