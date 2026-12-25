// One-time tips (tutorial part 2). After the first-session tutorial, each new
// feature explains itself the first time it shows up, in plain words, for
// players who have never played an idle game. A tip shows once, on the page
// it belongs to, one at a time; "GOT IT" marks it seen and "No more tips"
// turns them all off (More > How to Play turns them back on).
//
// Like the tutorial, tips add no money or speed. They only explain.

import { BUSINESSES, FOREMAN_COST, investorsFor, managerNeed, shortMaterial } from "./gameConfig.js";
import { forkCost, managerPrice, singularityMult, upgradeOffer, upgradesOf } from "./empire.js";
import { currentCoach, tutorialActive } from "./tutorial.js";
import { facilityUnlocked } from "./facilities.js";
import { queueSlots, serverOutput } from "./research.js";
import { HUB_LABEL } from "./hub.js";
import { earthBiz, earthLifetime, spaceOnScreen, spaceOpen } from "./world.js";

const maxOwned = (s) => Math.max(0, ...earthBiz(s).map((b) => b?.owned || 0));

function upgradeAffordable(s) {
  return BUSINESSES.some((cfg, i) => {
    if ((earthBiz(s)[i]?.owned || 0) <= 0) return false;
    const up = upgradesOf(s, cfg.id);
    return !up.rev && s.cash >= upgradeOffer(i).rev.cost;
  });
}

// Owned enough to hire, but the cash on hand (not a free-manager token) is short.
function hireBlockedByCash(s) {
  if (!s || s.challenge?.id === "noboss") return false;
  return BUSINESSES.some((_, i) => {
    const st = earthBiz(s)[i];
    if (!st || st.manager) return false;
    if ((st.owned || 0) < managerNeed(i)) return false;
    const price = managerPrice(s, i);
    return price > 0 && (Number(s.cash) || 0) < price;
  });
}

function forkReady(s) {
  const pts = s.singularities || 0;
  return (s.investors || 0) >= forkCost(pts) && singularityMult(pts + 1) > singularityMult(pts);
}

// page: "game", "boost", "boost#<tab>", "progress#<tab>", "research",
// "facilities", "rigs" (HQ) or "more#<section>".
// target: optional CSS selector to outline while the tip is up.
// when: checked against the live game state; omitted means "on first visit".
export const TIPS = [
  // ---- Game screen, roughly in the order a new player meets them ----
  {
    id: "bubble",
    page: "game",
    title: "A STOCK BUBBLE",
    text: "This web stock grows every second, but it will pop when the timer runs out. Tap CASH OUT before then to keep the money.",
    target: "[data-bubble]",
    when: (s) => !!s.bubble,
  },
  {
    id: "prestige",
    page: "game",
    title: "YOU CAN PRESTIGE",
    text: "You can now recruit investors. A prestige starts you over: it wipes your businesses, cash and upgrades, but every investor makes everything earn more, forever. Your next run goes much faster. Waiting a bit longer gets you more investors. It's in UPGRADES > PRESTIGE.",
    target: '[data-tab="boost"]',
    when: (s) => !s.challenge && !s.prestiged && investorsFor(earthLifetime(s)) >= 1,
  },
  {
    id: "fork",
    page: "game",
    title: "A BIGGER RESET",
    text: "You have enough investors to fork the timeline in UPGRADES > BONUSES. It's like a prestige, but it spends investors to give you a big multiplier that you keep forever, and opens another research slot.",
    target: '[data-tab="boost"]',
    when: (s) => !s.challenge && forkReady(s),
  },
  {
    // Space Age C2 (Andrew, Dec 20, 2026): once, after the first fork; it waits
    // behind the prestige and fork tips (tips.spec.js order).
    id: "space-open",
    page: "game",
    title: "THE SPACE AGE",
    text: "Your fork opened a second world. Tap SPACE at the top to run a new ladder of businesses with its own cash, starting with one Sounding Rocket. Investors, forks, tokens, badges and R&D are shared. Switching back pays the world you left for its time away, at half speed, up to your away cap.",
    target: "[data-world-toggle]",
    space: "both",
    when: (s) => spaceOpen(s) && !s.challenge,
  },
  {
    id: "running-low",
    page: "game",
    title: "RUNNING LOW",
    text: "A business has run out of a material, so it has stopped paying. Buy more of the row that makes it, hire that row's manager, or buy its ×3 upgrade on the UPGRADES tab to make 3 times as much.",
    target: "[data-supply]",
    when: (s) => !!shortMaterial(s) && earthLifetime(s) > 0,
  },
  {
    id: "hire-cash",
    page: "game",
    title: "HIRE WITH CASH",
    text: "The Hire button lights when you own enough of that business and have the cash on hand: the big CASH number at the top, not what you've earned this run. A manager keeps that business running by itself, even while you're away.",
    target: "[data-cash-panel]",
    when: (s) => hireBlockedByCash(s),
  },
  {
    id: "foreman",
    page: "game",
    title: "HIRE THE FOREMAN",
    text: "You can afford the Foreman, a perk in UPGRADES > UPGRADES. He adds a RUN ALL button that starts every business at once, so you don't have to tap each one.",
    target: '[data-tab="boost"]',
    when: (s) => !s.foreman && s.cash >= FOREMAN_COST,
  },
  {
    id: "buy-modes",
    page: "game",
    title: "BUY MORE AT ONCE",
    text: "Tap the buy-amount button to change how many one BUY gets. It cycles X1, X10, X25, X50, X75, X100, then MAX, which spends all your cash.",
    target: "[data-buy-modes]",
    when: (s) => maxOwned(s) >= 10 && !(s.tutorial?.seen || []).includes("modes"),
  },
  {
    id: "upgrades",
    page: "game",
    title: "UPGRADES",
    text: "Tap UPGRADES. An upgrade makes one business pay more or run faster, and it costs cash.",
    target: '[data-tab="boost"]',
    when: (s) => upgradeAffordable(s),
  },
  {
    id: "speedups",
    page: "game",
    title: "SPEED-UPS",
    text: "Milestones come at 25, 50, 75, 100, 150 and 200. At 25, 50 and 100 a business runs twice as fast; at 75, 150 and 200 it pays more.",
    target: "[data-buy-modes]",
    when: (s) => maxOwned(s) >= 25,
  },
  {
    id: "tokens",
    page: "game",
    title: "ERA TOKENS",
    text: "You earned era tokens. You get them for new eras, milestones and finished projects. Spend them in the shop in UPGRADES > BONUSES. The Daily Crate there is free once a day.",
    target: '[data-tab="boost"]',
    when: (s) => (s.tokens || 0) >= 1,
  },
  {
    id: "research",
    page: "game",
    title: "R&D POINTS",
    text: `Your punch-card machine in ${HUB_LABEL} makes R&D points. Tap R&D and spend them on a bonus you keep. Research servers make far more later.`,
    target: '[data-tab="research"]',
    when: (s) => (s.data || 0) >= 1 && serverOutput(s).perSecond > 0,
  },
  {
    id: "tech",
    page: "game",
    title: "THE TECH TIMELINE",
    text: "R&D LAB > TECH lists real inventions to research with R&D points. One runs at a time, on a timer that keeps going while the app is closed. \"Requires 1985\" means your company hasn't reached that year yet. \"Research X first\" means finish the one before it.",
    target: '[data-tab="research"]',
    when: (s) => (s.data || 0) >= 1,
  },
  {
    id: "servers",
    page: "game",
    title: "RESEARCH SERVERS",
    text: `Tap ${HUB_LABEL} in the bar below, then RESEARCH SERVERS, for the punch-card machine and later research servers. Buy a machine, then give it power and cooling.`,
    target: '[data-tab="hq"]',
    when: (s) => facilityUnlocked(s, "servers"),
  },
  {
    id: "mine-open",
    page: "game",
    title: "BITBARK MINE",
    text: `The Bitbark mine opened under ${HUB_LABEL}. Milk crates came with it. Buy an Artix 5870 mining card, then enough power and cooling. It adds a little extra income, and runs slower if power or cooling can't keep up.`,
    target: '[data-tab="hq"]',
    when: (s) => facilityUnlocked(s, "mine"),
  },
  {
    id: "cluster-open",
    page: "game",
    title: "TRAINING CLUSTER",
    text: `The training cluster opened under ${HUB_LABEL}. Buy graphics cards, memory, power and cooling. A bigger model needs more memory, and it runs slower if power or cooling can't keep up.`,
    target: '[data-tab="hq"]',
    when: (s) => facilityUnlocked(s, "cluster"),
  },
  {
    id: "challenges",
    page: "game",
    title: "CHALLENGES",
    text: "Tap MORE, then PROGRESS > RUNS, for an optional challenge, one run with special rules. Win it for +10% income forever.",
    target: '[data-tab="more"]',
    when: (s) => !!s.prestiged,
  },
  {
    id: "more-tab",
    page: "game",
    title: "A BADGE",
    text: "You earned a badge. Tap MORE, then PROGRESS > BADGES, to see it.",
    target: '[data-tab="more"]',
    when: (s) => (s.badgesEarned || []).length > 0,
  },

  // ---- First visit to each tab ----
  {
    id: "page-boost",
    page: "boost",
    title: "UPGRADES",
    text: "Each business has two upgrades. One pays 3 times as much, one runs twice as fast. They cost cash. The Foreman perk is at the top. One installs at a time (12 s); other BUYs count down. NOW shows boosts on a timer, BONUSES what you keep for good, PRESTIGE starting over for investors.",
  },
  {
    id: "page-board",
    page: "boost#bonuses",
    title: "YOUR BONUSES",
    text: "This adds up what boosts your income. Tap a ? for any word. The token shop is further down.",
  },
  {
    id: "page-runs",
    page: "progress#runs",
    title: "CHALLENGES & PROJECTS",
    text: "A challenge is one optional run with special rules. Mega-projects finish on their own when you reach their goal. Both pay a bonus you keep.",
  },
  {
    id: "queue-slot",
    page: "research",
    title: "RESEARCH QUEUE",
    text: "Your first queue slot is open. On TECH, tap ADD TO QUEUE on a project while another runs: it waits here and starts by itself when the lab is free. A queued row counts down to when it starts, or says why it is waiting.",
    target: "[data-queue-slot='1']",
    when: (s) => queueSlots(s) >= 1,
  },
  {
    id: "page-research",
    page: "research",
    title: "R&D",
    text: "QUEUE shows what is being researched and what waits next. TECH holds the whole timeline, SPECIALTY a bonus you keep, and LAB PROJECTS ways to spend spare points.",
  },
  {
    id: "page-tech",
    page: "research",
    when: (s) => (s.tutorial?.opened || []).includes("tech"),
    title: "RESEARCH, ONE AT A TIME",
    text: "Pick a project and tap START. It costs R&D points and finishes on its own, even with the app closed. More servers make the timer run faster. Processor and graphics projects unlock the next chip generation's pay.",
  },
  {
    id: "page-hq",
    page: "rigs",
    title: "HQ",
    text: "Your company, floor by floor. The lobby changes with your era; tap it, or a floor, and it grows. Each card is a department with Archives in the basement (B1); tap a room to go there. A red dot means something is ready; a padlock says what opens a room. The HQ HUB button in the bottom bar brings you back.",
  },
  {
    id: "page-prestige",
    page: "boost#prestige",
    title: "PRESTIGE",
    text: "Prestige starts your run over for investors, and every investor makes everything earn more, forever. The guide says when it would at least double them.",
  },
  {
    id: "page-facilities",
    page: "facilities",
    title: "YOUR PLANTS",
    text: "Each plant shows what's holding it back: power, cooling, memory or more cards. Research servers make R&D points; the mine and cluster add a little income. In the mine, research bigger frames to hold more cards, and tap a rack for its hash rate. Parts are lost when you prestige.",
  },
  {
    id: "page-badges",
    page: "progress#badges",
    title: "BADGES",
    text: "Badges are goals to aim for. History cards are in the MUSEUM tab, right here in PROGRESS.",
  },
  {
    id: "page-museum",
    page: "progress#museum",
    title: "THE MUSEUM",
    text: "Every piece of hardware in the game, room by room. Tap one to read about it; dark ones are still to find. Finish a room for its badge.",
  },
  {
    id: "page-more",
    page: "more#settings",
    title: "MORE",
    text: "Change sound and text size here. How to Play explains any word. Stats, badges and the Hardware Museum are in PROGRESS, beside HOW TO PLAY.",
  },
];

export function tipsOn(state) {
  return !state?.tutorial?.tipsOff;
}

// The tip to show on this page now, or null.
export function currentTip(state, page) {
  if (!state || !tipsOn(state) || tutorialActive(state) || currentCoach(state)) return null;
  if (state.offlineReport || state.dilemma || state.prestigeReport) return null;
  const seen = state.tutorial?.tips || [];
  // A tip that has been on screen stays up until GOT IT, even if what
  // raised it has passed (paper flowing again, a bin no longer FULL). So it
  // can't vanish unread and come back on the next shortage: each tip shows
  // once per save.
  const shown = state.tutorial?.tipsShown || [];
  for (const id of shown) {
    if (seen.includes(id)) continue;
    const tip = TIPS.find((t) => t.id === id);
    if (tip && tip.page === page) return tip;
  }
  // With Space on screen only the Space tips show: Earth's wait on Earth.
  const space = spaceOnScreen(state);
  for (const tip of TIPS) {
    if (tip.page !== page || seen.includes(tip.id)) continue;
    if (space && !tip.space) continue;
    if (tip.when && !tip.when(state)) continue;
    return tip;
  }
  return null;
}
